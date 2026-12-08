# Cyronius/ocr-cleaner-v1

## Resumen

OCR cleaner v1 es un modelo experimental de correccion posterior de texto OCR en ingles, desarrollado por Cyronius y publicado en Hugging Face bajo licencia dual MIT o Apache-2.0. Se trata de un modelo extremadamente pequeno, con solo 649.675 parametros (2,6 MB en safetensors fp32), disenado para reparar errores tipicos de reconocimiento optico de caracteres: confusiones como `rn` por `m` o `1` por `l`, caracteres perdidos o sobrantes, palabras unidas o separadas, espacios espurios, cambios de mayusculas y guiones de fin de linea. Funciona en CPU y procesa unos 28.000 caracteres por segundo en un solo hilo.

La relevancia de este modelo reside en su arquitectura, no en su tamano. Es un transformer con bucle (looped transformer) que aplica un numero adaptativo de pasos por caracter, con una biblioteca de 8 operaciones compartidas (pequenas MLP) seleccionadas por un router y un mecanismo de parada aprendido. Cada caracter de entrada puede emitir entre 0 y 2 caracteres de salida, lo que permite borrar, insertar y dividir caracteres en una sola pasada del codificador. Segun la model card, este diseno supera a un bloque en bucle 8 veces mas ancho con aproximadamente 1/12 del computo y a transformers MoE estandar de 4 a 15 veces su tamano en esta tarea.

El modelo esta entrenado exclusivamente con dano sintetico sobre texto web en ingles (un shard de FineWeb-Edu, unos 490M caracteres) y el propio autor lo marca como experimental. Reduce la tasa de error de caracteres (CER) del 4,28% al 0,79-0,98% en dano normal y del 16,4% al 4,4% en dano severo, corrigiendo el 84% de los caracteres danados. Es una herramienta ligera y barata computacionalmente para preprocesar pipelines de OCR, no un modelo generativo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (looped transformer), biblioteca de 8 operaciones (MLP) seleccionadas por router, computo adaptativo por caracter con parada aprendida |
| Parametros totales | 649.675 (0,65M) |
| Parametros activos | No aplica (no es MoE clasico; usa router sobre biblioteca de operaciones compartidas) |
| Longitud de contexto | Ventanas de hasta ~110 caracteres, sin solapamiento |
| Tipos de cuantizacion | No disponible (pesos en fp32; no se documentan variantes GGUF u otras) |
| Idiomas soportados | Ingles (ASCII imprimible) |
| Licencia | Dual MIT o Apache-2.0 (a eleccion); el Hub lista Apache-2.0 |
| Formato de pesos | safetensors (fp32, 2,6 MB) + config.json |

## Arquitectura y entrenamiento

El modelo es un transformer con bucle en el que cada caracter de entrada actua como token. En cada paso, cada caracter atiende al resto y un router selecciona una de 8 operaciones aprendidas (MLP pequenas compartidas entre todos los pasos) para ese caracter. Cada caracter decide cuando ha terminado mediante una probabilidad de parada aprendida: los caracteres limpios paran tras unos 3 pasos y los danados tras unos 5, sin que se le indique cuales estan danados. Los caracteres finalizados dejan de consumir computo y sus claves y valores de atencion se cachean. Cada caracter de entrada emite entre 0 y 2 caracteres de salida, lo que permite eliminar, insertar y dividir caracteres en una sola pasada.

El entrenamiento uso un shard de FineWeb-Edu (`sample/10BT/000_00000.parquet`, licencia ODC-By 1.0) normalizado a ASCII, con unos 490M caracteres muestreados como 2M ventanas de ~100 caracteres. El dano es sintetico: confusiones de caracteres, divisiones y fusiones tipo `rn`/`m`, deleciones, inserciones de espacios y motas (`.,'~^-|:`), cambios de mayusculas, guiones espurios, lineas envueltas y guiones de corte. Aproximadamente el 4% de los caracteres estan danados de media (tasa log-uniforme del 1% al 15%; el 15% de las ventanas estan limpias). Se entrenaron 40k pasos con batch 128, AdamW y bf16. La funcion de perdida combina entropia cruzada sobre las dos ranuras de salida por caracter en cada paso, ponderada por la distribucion de parada (PonderNet), mas un coste por paso esperado y un termino KL hacia una distribucion geometrica de parada. Sin ese prior de parada, segun el autor, la biblioteca de operaciones nunca aprendia a detenerse.

## Capacidades

- Correccion de errores OCR en texto en ingles: confusiones de caracteres (`rn` a `m`, `1` a `l`, `0` a `O`), caracteres perdidos y sobrantes, palabras unidas y separadas, espacios espurios, cambios de mayusculas y guiones de fin de linea.
- Reconstruccion de texto con lineas envueltas: los saltos de linea simples se interpretan como lineas continuadas y se unen; las lineas en blanco separan parrafos y se conservan.
- Insercion y borrado de caracteres: cada caracter de entrada puede emitir 0, 1 o 2 caracteres de salida, permitiendo dividir (`rn` a `m`) y restaurar letras perdidas.
- Computo adaptativo: los caracteres limpios se procesan con menos pasos que los danados, reduciendo coste sin intervencion externa.
- Ejecucion en CPU: no requiere GPU y procesa unos 28.000 caracteres por segundo en un solo hilo.
- No soporta tool calling, agentes, razonamiento multi-paso generativo, vision, audio ni modo thinking. No es un modelo de chat ni de generacion libre.

## Casos de uso

- Preprocesado de pipelines de OCR masivo: insertar el modelo como etapa de limpieza tras un motor OCR (Tesseract, EasyOCR, etc.) para reducir errores de caracteres antes de indexar o analizar el texto, gracias a su bajo coste en CPU y a su velocidad de ~28.000 caracteres/s por hilo.
- Limpieza de corpus web para entrenamiento: aplicar el modelo a texto extraido de paginas con OCR deficiente para normalizar confusiones tipicas (`rn`/`m`, `1`/`l`) antes de alimentar un corpus de preentrenamiento, dado que fue entrenado sobre texto web educativo.
- Digitalizacion de documentos escaneados en ingles: corregir texto de libros o articulos digitalizados donde los guiones de fin de linea y las lineas envueltas rompen la continuidad del texto, ya que el modelo une lineas simples y elimina guiones de corte.
- Normalizacion de texto para motores de busqueda o RAG: limpiar pasajes OCR antes de generar embeddings, reduciendo tokens corruptos que degradan la recuperacion semantica; su ventana de ~110 caracteres permite procesar por fragmentos.
- Correccion en sistemas embebidos o de bajo recursos: al ocupar 2,6 MB y ejecutarse en CPU, puede desplegarse en entornos sin GPU o con memoria limitada donde no cabe un modelo mayor.
- Investigacion en arquitecturas eficientes: servir como referencia reproducible de transformer con bucle, computo adaptativo y router sobre biblioteca de operaciones, util para estudiar alternativas a MoE en tareas de transformacion a nivel de caracter.
- Limpieza de transcripciones de formularios o registros escaneados en ingles: corregir caracteres confundidos en campos de texto libre antes de validacion automatica, aceptando revision humana por el riesgo de cambios en palabras poco frecuentes.

## Benchmarks y rendimiento

Resultados de la model card (CER sobre texto retenido con ~4% de caracteres danados; "severo" ~16%):

| Metrica | Valor |
|---|---|
| CER, dano normal (4,3% de caracteres) | 4,28% a 0,79-0,98% |
| CER, dano severo (16,4% de caracteres) | 16,4% a 4,4% |
| Caracteres danados corregidos | 84% |
| Velocidad | ~28.000 caracteres/s en un hilo de CPU |

Comparativa de arquitecturas (experimento previo, mismo modelo de dano, sin saltos de linea, entrenamiento mas corto; CER con ~4% de dano):

| Modelo | Parametros | Computo MLP por paso | CER | Caracteres danados corregidos | Pasos limpio/danado | CER severo |
|---|---|---|---|---|---|---|
| Biblioteca de 8 operaciones (este diseno) | 0,65M | 1x | 1,17% | 69,5% | 2,7 / 4,9 | 5,70% |
| Bloque en bucle simple | 0,19M | 1x | 1,27% | 65,4% | 2,7 / 4,2 | 6,35% |
| Bloque en bucle simple, 8x mas ancho | 0,65M | 8x | 1,18% | 68,3% | 4,5 / 7,0 | 5,95% |
| MoE estandar, 4 capas x 8 expertos | 2,42M | 1x | 1,27% | 66,3% | 2,1 / 2,8 | 6,30% |
| MoE estandar, 16 capas x 8 expertos | 9,52M | 1x | 1,20% | 67,8% | 3,3 / 5,5 | 6,08% |

El autor indica que, sobre 3 semillas, cada semilla de la biblioteca de operaciones supero a cada semilla del bloque simple en todas las metricas (CER 1,17-1,18% frente a 1,27-1,30%). Al barajar las elecciones del router en test, los caracteres danados corregidos caen del 69,5% al 47,8% (del 84% al 47% en v1), lo que demuestra que el enrutamiento se usa de forma efectiva.

## Requisitos de hardware

- VRAM: no requiere GPU; los pesos ocupan 2,6 MB en fp32 y el modelo esta pensado para CPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. En GPU el beneficio seria marginal por el tamano y el procesamiento por caracter.
- Cabe en cualquier GPU consumer y en entornos sin GPU; el cuello de botella es la CPU y el bucle por caracter.
- Opciones de despliegue: script `ocr_clean.py` incluido por el autor, con dependencias de `torch` y `safetensors`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no es un modelo generativo de texto).
- Latencia y throughput: ~28.000 caracteres/s en un solo hilo de CPU; el modo rapido detiene el computo de caracteres finalizados, con CER entre 0,79% y 0,98% segun se evalue con presupuesto completo de pasos o en modo rapido.

## Comparativa con modelos similares

No se dispone de modelos comparables directos en la informacion proporcionada. La model card compara internamente con variantes de su propia arquitectura (bloque en bucle simple y MoE estandar de 2,42M y 9,52M de parametros), pero no con modelos publicos de correccion OCR de terceros.

| Modelo | Parametros | Contexto | CER (dano normal) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OCR cleaner v1 | 0,65M | ~110 caracteres | 0,79-0,98% | MIT o Apache-2.0 | Hugging Face |
| Bloque en bucle simple (interno) | 0,19M | ~110 caracteres | 1,27% | No aplica | No publicado |
| MoE estandar 16x8 (interno) | 9,52M | ~110 caracteres | 1,20% | No aplica | No publicado |

## Limitaciones y advertencias

- Dano sintetico: entrenado sobre dano OCR sintetico, no sobre salida real de escaneres. Los motores OCR reales producen errores con otras estadisticas (maquetacion, fuentes, calidad de escaneo), por lo que cabe esperar ganancias menores en escaneos reales que las de la tabla.
- Solo ingles y ASCII imprimible; los caracteres no ASCII se leen como `?`. Entrenado sobre texto web, no sobre impresos antiguos, tablas ni codigo.
- Riesgo de alucinacion de palabras: puede cambiar palabras correctas pero poco frecuentes por otras comunes. No debe usarse donde la redaccion exacta sea critica sin revision humana.
- Dependencia del contexto: algunos errores solo se corrigen dentro de un pasaje mas largo. Por ejemplo, "The cornmittee met on Tuesday to cliscuss the budget" aislado sale como "The committee met on Tuesday to daiscuss the budget", mientras que en un pasaje mas largo "cliscuss" se corrige a "discuss".
- Puede fusionar espacios reales (`era in` a `erain`) o dejar espacios espurios.
- Ventanas de ~110 caracteres sin solapamiento: el dano que cruza el borde de una ventana no se repara.
- Modelo marcado como experimental por el autor; no recomendado para produccion sin validacion sobre el dominio objetivo.
- Licencia dual MIT o Apache-2.0: permisiva para uso comercial, pero el campo de metadatos del Hub solo refleja Apache-2.0; conviene revisar los ficheros `LICENSE-MIT` y `LICENSE-APACHE` del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cyronius/ocr-cleaner-v1
- Dataset de entrenamiento (FineWeb-Edu): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos.

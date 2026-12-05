# chivier/ryze-biovision-qwen3.8-27b-v6.2-fp32

## Resumen

Ryze BioVision Qwen3.8-27B v6.2 es un modelo vision-lenguaje especializado en responder preguntas de opción múltiple (cuatro opciones, A-D) sobre figuras extraídas de artículos de investigación biológica. Lo desarrolla el usuario independiente chivier y se construye a partir de `Qwen/Qwen3.8-27B`, al que se le ha fusionado un adaptador LoRA directamente en el backbone completo y se ha promovido el resultado a FP32. El resultado se carga como un modelo convencional, sin necesidad de adaptador ni de modelo base en tiempo de inferencia.

El modelo resuelve un problema acotado pero relevante: la interpretación visual de gráficos científicos (identificación de colores, comparación de valores sobre un eje compartido, relaciones espaciales entre elementos etiquetados y dirección de tendencias) en el contexto de figuras de biología. Su relevancia radica en la especialización extrema: sobre un conjunto de test retenido de 383 preguntas alcanza un 98,17% de coincidencia exacta, frente al 94,26% del modelo base sin adaptar bajo el mismo protocolo.

Arquitectura transformer multimodal identificada internamente como `Qwen3_5ForConditionalGeneration`, con 27.781.427.952 parámetros totales y un repositorio de 110,3 GB en 18 shards. La ventana de contexto de entrenamiento fue de 4.096 tokens y el presupuesto de imagen de 1.048.576 píxeles. El modo de razonamiento (thinking) está desactivado y la salida esperada es una única letra mayúscula.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), identificada internamente como `Qwen3_5ForConditionalGeneration` |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens (contexto de entrenamiento; no se especifica el máximo del modelo base) |
| Tipos de cuantizacion | FP32 publicado; el autor menciona una conversion BF16 como opcion (~mitad de tamano) pero no la publica; no se listan GGUF ni otras cuantizaciones |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (18 shards, 110.276.463.176 bytes, ~102,7 GiB) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal con torre de visión y backbone de lenguaje, derivado de `Qwen/Qwen3.8-27B` (revision `37561816e66b5b9153b1b64c10968c18c1e6f4a0`). El ajuste se realizó mediante SFT con LoRA de rango 32, alpha 64 y dropout 0,05, sobre un backbone en BF16 con la torre de visión congelada. Se entrenó una época completa con 304 pasos de optimizador, learning rate 5e-5, semilla 42, contexto de 4.096 tokens y presupuesto de imagen de 1.048.576 píxeles. El adaptador se seleccionó por pérdida de desarrollo en el paso 300 (dev loss 0,0035244969185441732).

Los datos de entrenamiento constan de 1.213 preguntas de entrenamiento, 130 de desarrollo y 383 de test, divididas por familia de artículos de modo que ninguna familia cruza entre particiones (849 familias en train, 150 en test). Cada pregunta empareja un recorte de figura con cuatro opciones validadas; el entrenamiento exporta 2.426 variantes de instrucción (solo respuesta y explicación concisa). La curación procesó 4.010 recortes, aceptó 1.726 y rechazó 2.284; una auditoría independiente congelada cubrió 98 preguntas aceptadas en 97 familias con cero desacuerdos observados y un límite superior unilateral del 95% (Clopper-Pearson) del 3,04% sobre la tasa de error.

La fusión del adaptador se realizó una sola vez sobre los valores exactos del backbone usados en entrenamiento y se promovió a FP32; el resultado superó los 24 casos fijos de fidelidad con 100% de acuerdo de prefijo codicioso de ocho tokens, variación total máxima de 8,74e-6 y divergencia KL máxima de 6,05e-10 nats. Se intentó RL en dos ocasiones sin éxito: el primer intento fue rechazado por su propia compuerta (la política SFT asignaba 0,994 de probabilidad a la letra correcta, dejando ventaja cero), y los dos epochs RLOO posteriores, con evidencia calibrada por dificultad, no mejoraron el rendimiento retenido (+0,13 y −0,13 sobre 777 preguntas nunca usadas para derivar variantes).

## Capacidades

- Respuesta a preguntas visuales de opción múltiple (A-D) sobre figuras de artículos científicos, emitiendo una única letra mayúscula.
- Identificación de colores en elementos de figura (99,39% de coincidencia exacta en test retenido).
- Comparación de valores sobre un eje compartido (96,47%).
- Determinación de relaciones espaciales entre elementos etiquetados (98,02%).
- Detección de dirección de tendencias a lo largo de un rango representado (96,97%).
- Comprensión de figuras biológicas (dendrogramas, anotaciones, paneles).
- Modo de razonamiento (thinking) desactivado por diseño; la salida esperada es una sola letra.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a inglés según la model card.
- Capacidades especiales: visión integrada para recortes de figura; sin audio ni otras modalidades indicadas.

## Casos de uso

- Extracción automatizada de respuestas en conjuntos de evaluación de biología: dado un recorte de figura y una pregunta con opciones, el modelo devuelve la letra, lo que permite puntuar automáticamente bancos de preguntas generados a partir de literatura científica.
- Anotación asistida de figuras en pipelines de curación de datos: el modelo puede clasificar y validar preguntas de opción múltiple sobre recortes antes de incorporarlas a un corpus de entrenamiento, reduciendo la revisión manual.
- Verificación de coherencia en figuras de artículos: comprobar si la descripción textual de un panel (colores, tendencias, relaciones espaciales) concuerda con la representación visual, como control de calidad editorial.
- Construcción de conjuntos de test para modelos vision-lenguaje generales: usar las predicciones del modelo como referencia especializada en el dominio de figuras biológicas para comparar el rendimiento de modelos de propósito general.
- Soporte a revisión de literatura en biología: responder preguntas concretas sobre paneles de figura para acelerar la lectura de artículos, siempre con verificación humana dado el aviso del autor sobre la naturaleza de las referencias.
- Filtrado de figuras en repositorios científicos: descartar o etiquetar recortes que no cumplen criterios visuales definidos (por ejemplo, presencia de ciertos colores o relaciones espaciales) en procesos de ingesta documental.
- Evaluación de robustez multimodal: emplear el modelo como sonda especializada para medir cómo varía la precisión con la resolución de imagen, dado que el autor calibró dificultad por resolución.

## Benchmarks y rendimiento

| Conjunto | Preguntas | Aciertos | Coincidencia exacta |
|---|---:|---:|---:|
| Test retenido (modelo ajustado) | 383 | 376 | 98,17% |
| Test retenido (base sin adaptar) | 383 | 361 | 94,26% |
| Desarrollo (modelo ajustado) | 130 | 129 | 99,23% |
| Desarrollo (base sin adaptar) | 130 | 123 | 94,62% |

Desglose por familia de tarea en test retenido:

| Tarea | Aciertos / total | Coincidencia exacta |
|---|---:|---:|
| Identificación de color | 163 / 164 | 99,39% |
| Comparación de valores en eje compartido | 82 / 85 | 96,47% |
| Relación espacial entre elementos etiquetados | 99 / 101 | 98,02% |
| Dirección de tendencia en un rango | 32 / 33 | 96,97% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor advierte que las cifras miden acuerdo con respuestas de referencia generadas por modelo, no exactitud científica humana.

## Requisitos de hardware

- VRAM estimada: el modelo en FP32 ocupa ~102,7 GiB en disco y no cabe entero en una GPU de 96 GB (el autor confirma que una carga completa en GPU falla). La configuración verificada usa `device_map="auto"` con offload a GPU/CPU/disco y `max_memory={0: "60GiB", "cpu": "45GiB"}`.
- GPU recomendadas: no cabe en una sola GPU de 80 GB ni de 96 GB en FP32; requiere offload o una conversión a BF16 (~mitad de tamaño) para reducir la huella, aunque el autor no publica pesos BF16.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs consumer en FP32; una conversión BF16 seguiría superando los 24 GB. No se dispone de pesos cuantizados a 8 o 4 bits.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` y `AutoProcessor` (configuración verificada por el autor); vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles. El autor reporta 0 fallos de ejecución y 0 truncamientos en el test, con `max_new_tokens=8` y decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Test retenido | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Ryze BioVision Qwen3.8-27B v6.2 | 27,78 mil M | 4.096 tokens (entrenamiento) | 98,17% (383 preguntas) | apache-2.0 | Hugging Face, FP32 |
| Qwen3.8-27B (base sin adaptar) | 27,78 mil M | no disponible | 94,26% (mismo protocolo) | no disponible en la información | Hugging Face |
| Modelos vision-lenguaje generales de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa publicada es contra el modelo base sin adaptar bajo el mismo protocolo. No se dispone de datos de otros modelos especializados en figuras biológicas en la información proporcionada.

## Limitaciones y advertencias

- Las métricas miden acuerdo con respuestas de referencia generadas por modelo, no exactitud científica humana; el propio autor lo advierte explícitamente.
- El modelo está entrenado para emitir una sola letra; no está pensado para generar explicaciones largas ni para tareas fuera de la distribución de figuras biológicas.
- El modo de razonamiento (thinking) está desactivado; no se debe esperar cadena de pensamiento ni justificación.
- Solo soporta inglés según la model card; no se han evaluado otros idiomas.
- El contexto de entrenamiento es de 4.096 tokens, lo que limita la longitud de las entradas.
- No se publican pesos BF16: el autor indica que una fusión BF16 anterior falló su compuerta de fidelidad, por lo que solo existe el artefacto FP32 verificado.
- El despliegue en FP32 exige offload a CPU y disco; no cabe en una GPU de 96 GB, lo que complica el uso en producción de baja latencia.
- Los intentos de RL no mejoraron el rendimiento retenido, por lo que no hay ganancia adicional más allá del SFT.
- Riesgo de alucinación en figuras fuera de la distribución de entrenamiento (dendrogramas, paneles y anotaciones de biología); no se han evaluado dominios ajenos.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia apache-2.0 permite uso comercial, pero las figuras de terceros conservan la excepción anotada en sus registros de origen; conviene revisar los derechos de las imágenes de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chivier/ryze-biovision-qwen3.8-27b-v6.2-fp32
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio del autor: https://huggingface.co/chivier
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.

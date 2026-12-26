# Chargezen/Chargezen-PlainShape-4B-LoRA

## Resumen

Chargezen-PlainShape-4B-LoRA es un adaptador LoRA de bajo rango desarrollado por Chargezen sobre el modelo base Qwen/Qwen3.5-4B. Su objetivo es resolver un problema editorial concreto: conseguir que un modelo local compacto de 4.000 millones de parametros diagnostique el defecto estructural exacto de un texto (clase de prosa, banda de "slop" o relleno) y lo reescriba en ingles llano sin perder un solo digito, un porcentaje ni una fecha.

El adaptador se entrena con `rank = 24` y `alpha = 48.0`, y se distribuye en dos formatos equivalentes: pesos PEFT en `bfloat16` para Hugging Face y una carpeta `mlx/` para Apple Silicon, con una diferencia lineal reportada de `0.00e+00`. Se acompaña de un gancho determinista de 8 caracteristicas (`[COMPUTED_PROSE_DIAGNOSTICS]`) que inyecta metricas estilometricas calculadas antes de la generacion.

Es relevante porque combina un modelo pequeno (4B), ejecutable en portatil, con una tecnica de evaluacion estricta: en el conjunto de test reservado de 60 items, el modelo base sin adaptar obtiene un 18,33% de acierto compuesto estricto, el base con el gancho sube al 55,00% y el adaptador con el gancho alcanza el 86,67%. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer decoder-only Qwen3.5; incluye pesos MLX nativos para Apple Silicon |
| Parametros totales | Modelo base Qwen3.5-4B: aproximadamente 4.000 millones; el adaptador LoRA anade un numero de parametros no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Longitud de secuencia de entrenamiento `max_seq_length = 773`; la ventana de contexto nativa del base no se especifica en la informacion disponible |
| Tipos de cuantizacion | Pesos del adaptador en `bfloat16`; el ejemplo de inferencia MLX usa una version del base cuantizada a 8 bits (`MLX-8bit`); se menciona exportacion a GGUF con pesos RMSNorm y `conv1d` revertidos a convencion Hugging Face, sin detallar las variantes GGUF publicadas |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (PEFT) y pesos MLX en el subdirectorio `mlx/`; exportacion a GGUF citada en la model card |

## Arquitectura y entrenamiento

El modelo no es un modelo entrenado desde cero, sino un adaptador LoRA de rango 24 y alpha 48,0 aplicado sobre Qwen/Qwen3.5-4B. Segun la model card, el contexto de entrenamiento es de 773 tokens y el adaptador se entrena durante 110 iteraciones sobre Apple M5 Pro con backend Metal, con pico de memoria de 18,14 GB, perdida enmascarada sobre el prompt y una perdida de validacion que baja de 0,316856 a 0,03692.

El entrenamiento usa 480 turnos "group-disjoint" del dataset Chargezen/PlainShapeBench-2027, un benchmark propio orientado a diagnostico de prosa y reescritura con fidelidad numerica. La innovacion principal no esta en el LoRA en si, sino en la combinacion con un gancho determinista de 8 caracteristicas, `[COMPUTED_PROSE_DIAGNOSTICS]`, inspirado en "The Basic Shapes of Writing", que aporta recuentos estilometricos al prompt. Sin ese gancho, el modelo base tiene dificultades para asignar la banda de severidad correcta y para detectar rellenos sutiles de lista con "also". El adaptador tambien se exporta a GGUF con un proceso de saneamiento de 81 tensores RMSNorm y 24 tensores `conv1d`, verificado con `llama-simple` para comprobar retencion de conocimiento general y formato JSON. No se mencionan etapas de RLHF ni DPO.

## Capacidades

- Diagnostico estructural de prosa: clasifica el texto en una de cuatro clases de prosa (`prose_class`) y en una banda de relleno (`slop_band`).
- Reescritura en ingles llano: genera una version depurada evitando cliches y envoltorios como "Certainly!" o "In today's landscape".
- Fidelidad numerica estricta: conserva el 100% de los digitos del original (porcentajes, fechas, cifras) con cero numeros inventados como criterio de evaluacion.
- Salida estructurada: el modelo emite un JSON valido con los campos de diagnostico y reescritura (96,67% de validez en el test reservado).
- Razonamiento asistido por metricas: funciona mejor cuando se le proporciona el bloque `[COMPUTED_PROSE_DIAGNOSTICS]` en el prompt.
- Ejecucion local en Mac (mlx_lm) y Linux (transformers + PEFT).
- Generacion de texto generica heredada del base, verificada para formato JSON y retencion de conocimiento general tras la exportacion a GGUF.

## Casos de uso

- Revision editorial automatizada de borradores: se usa el modelo para auditar un parrafo y devolver diagnostico y reescritura en una sola pasada JSON, con latencia local baja.
- Control de calidad en blogs y CMS: integrar el modelo en un pipeline que marque entradas con exceso de cliches o relleno antes de publicar, usando `prose_class` y `slop_band` como senales.
- Reescritura de articulos tecnicos con datos: al garantizar la preservacion del 100% de los digitos, sirve para informes, notas de prensa o documentacion que contienen porcentajes y fechas que no pueden alterarse.
- Limpieza de contenidos generados por IA: elimina envoltorios tipicos ("Certainly!", "delving into synergy") manteniendo el meaning, utiles en flujos de curación de contenido.
- Herramienta interactiva en navegador: combinada con Chargezen-SlopMeter-10M-ONNX, permite al usuario triagear un texto en 8,09 ms y decidir si merece una reescritura local con el modelo de 4B.
- Procesado local en Mac para equipos de producto o escritores freelancer: el adaptador MLX permite ejecutar la reescritura sin enviar contenido a la nube.
- Generacion de pares de datos para entrenamiento: productores de datasets de edicion de prosa pueden usar el modelo para etiquetar o normalizar muestras, revisando que la salida estricta cumpla el criterio de digitos.

## Benchmarks y rendimiento

La model card reporta una ablacion de tres brazos sobre el split `test` de PlainShapeBench-2027 no visto durante el entrenamiento (`n = 60`), con decodificacion greedy (`temp = 0.0`). El acierto compuesto estricto exige JSON valido, coincidencia exacta en `prose_class` y `slop_band`, cero cliches o envoltorios en la reescritura y preservacion del 100% de los digitos sin numeros inventados.

| Brazo de evaluacion | JSON valido | Acierto compuesto estricto | Mejora sobre el brazo A (IC 95%) | McNemar exacto vs brazo C |
|---|---:|---:|---:|---:|
| A: base Qwen3.5-4B (iteracion 0, prompt crudo) | 98,33% | 18,33% | — | p = 1,000e-11 |
| B: base Qwen3.5-4B + `[COMPUTED_PROSE_DIAGNOSTICS]` | 100,00% | 55,00% | +36,67% | p = 1,565e-04 |
| C: PlainShape-4B entrenado + `[COMPUTED_PROSE_DIAGNOSTICS]` | 96,67% | 86,67% | +68,33% [+55,00%, +80,00%] | — |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible. Tampoco se detalla tiempo por token ni throughput medido en la model card.

## Requisitos de hardware

- VRAM estimada en `bfloat16`: alrededor de 8 GB solo para el modelo base de 4B, mas el adaptador LoRA; con cuantizacion de 8 bits la huella baja aproximadamente a 4 GB.
- GPU recomendadas: el entrenamiento se realizo en Apple M5 Pro con Metal (pico de 18,14 GB); para inferencia en Linux se usa `device_map="auto"` con GPUs consumer como RTX 4090 o profesionales como A100 y H100.
- Consumer GPU: el base en `bfloat16` puede no caber en GPUs de 8 GB; en versiones cuantizadas a 8 bits o inferiores si cabe. No se aportan datos especificos por tarjeta.
- Opciones de despliegue: transformers + PEFT (ejemplo de la model card), `mlx_lm` en Apple Silicon con la carpeta `mlx/`, exportacion GGUF citada para llama.cpp y `llama-simple`, y despliegue WebAssembly para la variante ONNX de SlopMeter.
- Latencia: se cita una triage de 8,09 ms con Chargezen-SlopMeter-10M-ONNX, pero esa cifra es del clasificador de 10M, no del modelo 4B; la latencia y el throughput del 4B no estan disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Acierto compuesto estricto en PlainShapeBench-2027 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chargezen-PlainShape-4B-LoRA (brazo C) | Base 4B + LoRA rango 24 | Entrenamiento limitado a 773 tokens | 86,67% (n = 60) | Apache 2.0 | Hugging Face, repositorio con 0 descargas |
| Base Qwen3.5-4B sin adaptar (brazo A) | 4B | No disponible | 18,33% | Licencia del modelo base, no se detalla en la informacion disponible | Hugging Face |
| Base Qwen3.5-4B con gancho Computed-Facts (brazo B) | 4B | No disponible | 55,00% | Idem | Idem |
| Otros adaptadores editoriales de ~4B | No disponible | No disponible | No disponible | No disponible | No disponible |

Los tres primeros son el mismo linaje y la model card los compara entre si; no se han encontrado alternativas externas directas en la informacion disponible.

## Limitaciones y advertencias

- Limitacion declarada por el autor: el entrenamiento fuerza claridad en no ficcion y preservacion completa de digitos con 773 tokens de secuencia maxima. Alimentar transcripciones de varias paginas o dialogos creativos en un solo bloque sobrecomprimira la voz narrativa; conviene dividir por parrafos y evitar ficcion o citas legales literales.
- La evaluacion principal es de 60 items, lo que da intervalos de confianza amplios (+68,33 puntos, IC 95% [+55,00%, +80,00%]); en produccion conviene validar en un corpus propio mayor.
- Idiomas: solo ingles declarado. No esta validado en castellano ni en otros idiomas.
- Alucinacion numerica: aunque el modelo acierta en la preservacion de digitos en el test, el propio criterio de evaluacion existe porque el fallo es frecuente; se recomienda verificacion automatica de numeros tras la generacion.
- Validez de JSON: el 96,67% de salidas validas implica un ~3% de fallos de esquema que el pipeline debe manejar con reintentos o reparacion.
- Sesgos: no se han publicado analisis de sesgo; al ser un ajuste sobre Qwen3.5-4B con datos propios de Chargezen, el adaptador puede sobre-ajustarse al estilo y a los criterios de ese dataset.
- Licencia Apache 2.0 en el adaptador, pero el uso comercial depende tambien de la licencia del base Qwen3.5-4B, que no se detalla en la informacion disponible.
- Repositorio recien creado con tamano de 0,0 GB en la ficha de Hugging Face y 0 descargas: la disponibilidad de los archivos concretos no puede confirmarse con los datos aportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chargezen/Chargezen-PlainShape-4B-LoRA
- Dataset: https://huggingface.co/datasets/Chargezen/PlainShapeBench-2027
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Clasificador ONNX: https://huggingface.co/Chargezen/Chargezen-SlopMeter-10M-ONNX
- Space interactivo: https://huggingface.co/spaces/Chargezen/SlopMeter-and-PlainShape-Writer
- Articulo de ingenieria: https://chargezen.com/blog/slopmeter-plainshape-strip-ai-slop-macbook-mlx
- Referencia "The Basic Shapes of Writing": https://chargezen.com/blog/slopmeter-plainshape-strip-ai-slop-macbook-mlx
- SmartyTap y Bellwether Studio: https://chargezen.com/smartytap

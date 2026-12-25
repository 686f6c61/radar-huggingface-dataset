# FaustianDeal/Amuse-Glummer-30B-v1-EXL3

## Resumen

Amuse-Glummer-30B-v1-EXL3 es una familia de cuantizaciones comunitarias en formato EXL3 (ExLlamaV3) del modelo TheDrummer/Amuse-Glummer-30B-v1, a su vez derivado de Meta Muse Glimmer 1.5 30B. El autor, FaustianDeal, publica trece variantes de cuantizacion (de 2.0 a 8.0 bits por peso) generadas directamente desde la revision BF16 fijada `e59d57a4fea9e6d79782451930db916179b2b455` con ExLlamaV3 v1.7.5, sin fine-tuning adicional y usando el corpus de calibracion incluido en la herramienta.

El modelo resuelve un problema practico: servir un modelo de 30.000 millones de parametros con calidad cercana a BF16 en un unico acelerador de consumo o profesional, con un rango de presupuestos de memoria que va de 12,90 GiB (2.0 bpw) a 30,79 GiB (8.0 bpw-h8). Es relevante porque el formato EXL3 se apoya en ExLlamaV3, incluye decodificacion especulativa con un drafter externo (DFlash-2) y mantiene sin cuantizar los embeddings y la torre de vision, lo que permite conservar capacidades multimodales.

No es un modelo nuevo ni un fine-tuning: es un artefacto de cuantizacion. El repo principal de 298,8 GB almacena todas las ramas (revisions); cada rama de bitrate es un directorio de modelo completo e independiente que debe descargarse integro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 30B segun el modelo base (no detallada en la informacion disponible); incluye torre de vision |
| Parametros totales | 30B (segun el nombre del modelo base); no disponible el desglose exacto |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el benchmark uso un pool KV FP16 compartido de 491.520 tokens con presupuesto de 122.880 tokens por peticion |
| Tipos de cuantizacion | EXL3 de 2.0 a 8.0 bpw (2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 5.5, 6.0, 6.5, 7.0, 7.5, 8.0); cabeza de 6 bits en 2.0-5.5 bpw y de 8 bits en 6.0-8.0 bpw; embeddings y torre de vision sin cuantizar |
| Idiomas soportados | no disponible (la model card no lista idiomas) |
| Licencia | no disponible en la model card; el repo contiene un archivo de licencia en la rama principal |
| Formato de pesos | EXL3 (ExLlamaV3); no es GGUF ni EXL2.5; shards en formato propietario de ExLlamaV3 |

Detalle de tamano de las ramas de bitrate (archivos de pesos, en GiB, y numero de shards):

| Revision | Bits de cabeza | Archivos (GiB) | Shards |
|---|---:|---:|---:|
| 2.0bpw | 6 | 12,90 | 4 |
| 2.5bpw | 6 | 14,36 | 4 |
| 3.0bpw | 6 | 15,83 | 5 |
| 3.5bpw | 6 | 17,29 | 5 |
| 4.0bpw | 6 | 18,76 | 5 |
| 4.5bpw | 6 | 20,22 | 6 |
| 5.0bpw | 6 | 21,69 | 6 |
| 5.5bpw | 6 | 23,15 | 7 |
| 6.0bpw-h8 | 8 | 24,93 | 7 |
| 6.5bpw-h8 | 8 | 26,39 | 8 |
| 7.0bpw-h8 | 8 | 27,86 | 8 |
| 7.5bpw-h8 | 8 | 29,32 | 8 |
| 8.0bpw-h8 | 8 | 30,79 | 9 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. Lo que si consta: el modelo subyacente es TheDrummer/Amuse-Glummer-30B-v1, derivado de Meta Muse Glimmer 1.5 30B, y la conversion fue directa desde BF16 a EXL3 con ExLlamaV3 v1.7.5, usando el corpus de calibracion que viene incluido con la herramienta. No hubo fine-tuning posterior por parte del cuantizador. La arquitectura conserva el tokenizador, la plantilla de chat original y el modulo de vision del modelo base.

La innovacion tecnica relevante es la estrategia de cuantizacion: cabezas de salida a 6 bits para tasas bajas (2.0-5.5 bpw) y a 8 bits para tasas altas (6.0-8.0 bpw), mientras embeddings y vision tower se mantienen en precision original. El autor aclara que el bpw objetivo es un presupuesto de cuantizacion, no el tamano total del archivo. Ademas, el formato EXL3 en ExLlamaV3 admite decodificacion especulativa con un asistente DFlash-2 externo; en el caso de 8.0 bpw-h8 el drafter recomendado y probado es Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw en la revision `0b8b3a16a4a98195df2eaedb1162a221331b4aa9`, con ventana de borrador de 8 tokens. No se indica si el modelo base fue entrenado con RLHF o DPO; el dato no esta disponible.

## Capacidades

- Generacion de texto en modelos de 30B con la plantilla de chat original del modelo base conservada.
- Capacidades de vision previstas: la torre de vision se mantiene sin cuantizar y no se cargo en los tests publicados, por lo que el soporte multimodal se asume por herencia del modelo base pero no esta verificado aqui.
- Posible soporte de audio: la model card menciona que "vision y audio no se cargaron para estas cifras", lo que sugiere que el modelo base puede manejar audio; no verificado en esta cuantizacion.
- Razonamiento y codigo: no hay evaluacion publicada especifica; el unico test mide generacion de JSON estricto (6/8 correctos en el benchmark del autor).
- Decodificacion especulativa con drafter DFlash-2 externo, con tasa de aceptacion medida del 70,7 % en el trabajo de 8.0 bpw-h8.
- Contexto largo: el pool KV probado soporta hasta 122.880 tokens por peticion en el test, pero no se midio el comportamiento real con prompts largos (prefill de 120K no probado).
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponible, no consta en la informacion.

## Casos de uso

- Servicio de generacion de JSON estructurado en produccion: el registro de medicion usa ocho tareas JSON identicas en paralelo con decodificacion greedy y logra 6/8 salidas estrictamente validas; permite integrar el modelo en pipelines de extraccion o validacion de datos donde se exige formato fijo.
- Despliegue en un unico RTX PRO 6000 Blackwell (96 GB): el modelo de 8.0 bpw-h8 cabe holgadamente (44,4 GiB de memoria GPU cargado, ~47,8 GiB con el drafter, incluyendo la sobrecarga de Windows), por lo que es adecuado para entornos de un solo servidor con alto ancho de banda de memoria.
- Despliegue en GPU profesional de 24 GB con cuantizaciones bajas: las variantes 2.0-3.0 bpw (12,90-15,83 GiB) caben en un RTX 4090 o L40S y permiten servir un 30B a costa de degradacion no medida; el autor advierte que los bitrates bajos son experimentales.
- Generacion especulativa de alto rendimiento: combinado con el drafter DFlash-2 de Honkware, el 8.0 bpw-h8 alcanza 188,4 tok/s agregados frente a 43,9 tok/s sin drafter en el test del autor (4,29x), lo que lo hace adecuado para cargas de bots conversacionales con muchas peticiones cortas en paralelo.
- Evaluacion comparativa de cuantizaciones: la familia de trece ramas permite a un investigador barrer el eje bpw (2.0 a 8.0) manteniendo fijos el modelo, la plantilla y el calibrador, y medir el efecto de la cuantizacion sobre calidad y latencia.
- Prototipado de agentes multimodal: si el modelo base realmente soporta vision y audio (no verificado en esta cuantizacion), la torre de vision sin cuantizar permitiria procesar imagenes en un pipeline local con el modelo residiendo en una sola GPU.
- Uso de chat con contexto largo en un servidor con dos GPUs: las ramas superiores (8.0 bpw-h8, 30,79 GiB de pesos) admiten un pool KV grande repartido entre dos dispositivos si el runtime lo soporta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). El autor solo publica un test de rendimiento y correcion de formato JSON, ejecutado en una NVIDIA RTX PRO 6000 Blackwell de 96 GB con ExLlamaV3 v1.7.5 nativo, cuatro peticiones simultaneas, pool KV FP16 compartido de 491.520 tokens (122.880 tokens por peticion), ocho tareas JSON identicas cortas, decodificacion greedy y limite de 768 tokens:

| Configuracion | Tokens generados | Tiempo de pared | tok/s agregados | JSON correctos |
|---|---:|---:|---:|---:|
| EXL3 8.0bpw H8, sin drafter | 4.479 | 102,10 s | 43,9 | 6/8 |
| EXL3 8.0bpw H8 + DFlash-2 8.0bpw H8, ventana 8 | 4.461 | 23,68 s | 188,4 | 6/8 |
| GGUF Q8_0, sin drafter, cuatro slots (KoboldCPP, comparacion) | 4.533 | 65,41 s | 69,3 | 6/8 |

Con drafter la tasa de aceptacion fue del 70,7 % (3.791 aceptados, 1.569 rechazados), y la mediana de primer token bajo de 4,20 s a 1,09 s. El autor subraya que es una prueba pequena de throughput y no evidencia de calidad sin cambios en todas las tareas, ni de prefill sostenido a 120K, ni de la misma ganancia en otra GPU, muestreo, bitrate o carga. Vision y audio no se cargaron para estas cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: de 12,90 GiB (2.0 bpw) a 30,79 GiB (8.0 bpw-h8) solo en pesos; hay que anadir cabezas de atencion, embeddings y torre de vision sin cuantizar, el pool KV deseado y la sobrecarga del runtime. El test con 8.0 bpw-h8 midio 44,4 GiB de memoria GPU cargado sin drafter y ~47,8 GiB con drafter, incluyendo sobrecarga de Windows.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) es la unica donde el autor ha medido; para las ramas altas conviene H100 80 GB, A100 80 GB o L40S 48 GB. Las ramas de 2.0-3.0 bpw caben en 24 GB (RTX 4090, L4, A10G).
- Cabe en GPU de consumo: si en RTX 4090/L40S con las ramas 2.0 a 3.0 bpw; en GPUs de 24 GB y menos, solo las ramas mas bajas, con calidad sin medir. La rama 8.0 bpw-h8 exige aproximadamente 48 GiB con drafter, por lo que queda fuera de tarjetas de consumo.
- Opciones de despliegue: ExLlamaV3 nativo y TabbyAPI (con soporte de ExLlamaV3 y DFlash-2); el autor incluye un ejemplo de configuracion YAML para TabbyAPI con secciones `model` y `draft_model`. No hay soporte GGUF, llama.cpp, Ollama ni vLLM documentado para este formato; el autor aclara que no es GGUF ni EXL2.5.
- Latencia y throughput estimados: en el test del autor, 188,4 tok/s agregados con drafter frente a 43,9 tok/s sin el en 8.0 bpw-h8; mediana de primer token de 1,09 s con drafter y 4,20 s sin el. No se ha medido en otras GPU ni configuraciones.
- Disco: cada rama requiere descargar todos sus shards (de 12,90 GiB a 30,79 GiB); el repo completo ocupa 298,8 GB.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible. El unico punto de referencia es un GGUF Q8_0 del mismo modelo medido por el autor en KoboldCPP, con resultado de 69,3 tok/s agregados y 6/8 JSON correctos frente a los 43,9 tok/s (sin drafter) y 188,4 tok/s (con drafter) de EXL3 8.0 bpw-h8. No hay datos de calidad ni de latencia de otros modelos comparables.

| Modelo | Parametros | Contexto | Formato | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Amuse-Glummer-30B-v1-EXL3 8.0bpw-h8 | 30B | no disponible (pool KV probado: 122.880 tok/peticion) | EXL3 | 188,4 tok/s agregados con drafter; 43,9 sin el; 6/8 JSON | no disponible | Hugging Face, 63 descargas, 2 likes |
| Amuse-Glummer-30B-v1-EXL3 (otras ramas 2.0-7.5 bpw) | 30B | no disponible | EXL3 | no medido | no disponible | trece ramas completas |
| GGUF Q8_0 del mismo base (KoboldCPP, comparacion) | 30B | no disponible | GGUF | 69,3 tok/s agregados, cuatro slots; 6/8 JSON | no disponible | no forma parte de este repo |

## Limitaciones y advertencias

- No hay evaluacion comparativa de precision: las pruebas de humo consisten en generacion local y verificacion SHA-256 en RTX PRO 6000 Blackwell; no son benchmarks de calidad, vision, contexto largo ni rendimiento. Los bitrates bajos son experimentales.
- El benchmark publicado es pequeno (ocho tareas JSON identicas, texto solo) y no garantiza la misma ganancia de velocidad en otra GPU, muestreo, bitrate o carga, ni un prefill sostenido a 120K tokens.
- Requiere ExLlamaV3 v1.7.5 o equivalente; no funciona con llama.cpp, Ollama, vLLM ni GGUF. Esto restringe la portabilidad.
- Cada rama de bitrate es un directorio independiente: hay que seleccionar una revision y descargar todos sus shards; la rama principal solo contiene indice, manifiesto y licencia.
- El drafter DFlash-2 es un asistente externo separado (no incluido), no es otra copia de Amuse Glummer, y solo esta probado con 8.0 bpw-h8.
- Vision y audio no se cargaron en las pruebas, por lo que el soporte multimodal no esta verificado en esta cuantizacion.
- No hay datos de licencia para uso comercial ni de restricciones derivadas del modelo base; hay que consultar el archivo de licencia del repo y la del modelo base antes de produccion.
- Riesgo de alucinacion y sesgos: no hay datos publicados; el unico test con salida verificable (JSON estricto) obtuvo 6/8 correctos, lo que indica fallos de formato en el 25 % en ese escenario.
- No se informa de idiomas soportados ni de comportamiento multilingue.
- El repo pesa 298,8 GB porque agrupa todas las ramas; el espacio en disco debe planificarse segun la rama elegida.

## Enlaces

- Repo Hugging Face: https://huggingface.co/FaustianDeal/Amuse-Glummer-30B-v1-EXL3
- Modelo base (TheDrummer): https://huggingface.co/TheDrummer/Amuse-Glummer-30B-v1
- Modelo original (Meta Muse Glimmer 1.5 30B): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash-2 (Honkware): https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw
- Revision del drafter probada: `0b8b3a16a4a98195df2eaedb1162a221331b4aa9`
- Revision base BF16 usada: `e59d57a4fea9e6d79782451930db916179b2b455`
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Rama 8.0bpw-h8: https://huggingface.co/FaustianDeal/Amuse-Glummer-30B-v1-EXL3/tree/8.0bpw-h8

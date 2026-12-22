# Harsha001/NVIDIA-Nemotron-3.5-Bolt-E4B-ROCmFPX

## Resumen

NVIDIA-Nemotron-3.5-Bolt-E4B-ROCmFPX es una cuantizacion GGUF del modelo nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16, un modelo de lenguaje pequeno de NVIDIA obtenido mediante post-entrenamiento a partir de Google Gemma 4 E4B. La cuantizacion la publica el usuario Harsha001 y utiliza los formatos ROCmFPX y ROCmFP4, tipos de peso de baja precision implementados en un fork de llama.cpp orientado a GPU AMD (Vulkan y HIP/ROCm), con especial atencion a Strix Halo (gfx1151) y RX 7900 (gfx1100).

El modelo base tiene 7.518.069.290 parametros y el repositorio ocupa 23,1 GB, con cuatro variantes cuantizadas que van de 4,05 GB a 7,80 GB. La relevancia de esta publicacion radica en que ofrece una via para ejecutar un modelo de ~7,5B en hardware AMD con memoria limitada, con metricas de degradacion medidas frente a BF16 (KLD y coincidencia del siguiente token). No es una publicacion oficial de NVIDIA y los archivos requieren una version concreta del fork HV3002/ROCmFPX.

La ficha se centra en las cuantizaciones publicadas; los detalles de arquitectura, entrenamiento y capacidades del modelo base no aparecen en la informacion disponible y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de Google Gemma 4 E4B; etiqueta "gemma4" en el repo) |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecucion usa `-c 32768` |
| Tipos de cuantizacion | Q8_0_ROCMFPX (7,80 GB), Q6_K_ROCMFPX / tipo real Q6_0_ROCMFPX (6,21 GB), Q4_0_ROCMFP4_STRIX (5,06 GB), Q4_0_ROCMFP4_FAST (4,05 GB); Q3_0_ROCMFPX no publicado (4,21 GB) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (campo `license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | GGUF (libreria `gguf`), con tipos de peso ROCmFPX/ROCmFP4 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada. La model card indica que NVIDIA-Nemotron-3.5-Bolt-E4B es un modelo pequeno post-entrenado a partir de Google Gemma 4 E4B, sin detallar el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas del modelo base.

Lo que si se documenta es el proceso de cuantizacion: conversion del BF16 a GGUF con el script `convert_hf_to_gguf.py` del fork, generacion de una importance matrix a partir del archivo BF16 sobre el corpus de calibracion `calibration_datav3` en fragmentos de 512 tokens, y cuantizacion con `llama-quantize --imatrix`, una ejecucion por tipo. No fueron necesarias escalas por tensor porque los pesos del modelo son lo bastante grandes para las escalas de bloque de ROCmFPX. La evaluacion de calidad se realizo decodificando cada cuantizacion con el codigo CPU del fork a F16 y puntuando en la misma GPU que la referencia BF16, de modo que las cifras miden unicamente el efecto de los pesos; los kernels de GPU AMD calculan la misma matematica en otro orden y pueden variar ligeramente los resultados.

## Capacidades

- Generacion de texto conversacional: el repositorio esta etiquetado como `conversational` y `text-generation`; los cuatro archivos responden correctamente a una pregunta de chat sencilla segun el autor.
- Capacidad multimodal no incluida: los GGUF publicados contienen solo el modelo de lenguaje. Para imagenes hay que usar el proyector de vision (`mmproj-*.gguf`) de unsloth/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF con `--mmproj`, combinacion no probada con estos archivos.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas del repositorio no esta informado.
- Modo de razonamiento o etiquetas think: no disponible en la informacion proporcionada.
- Compatibilidad con endpoints: el repositorio incluye la etiqueta `endpoints_compatible`.

## Casos de uso

- Inferencia local en equipos AMD con memoria limitada: las variantes Q4 (4,05-5,06 GB) y Q6 (6,21 GB) permiten cargar un modelo de ~7,5B en GPU AMD con 8-16 GB de VRAM o en APU Strix Halo, usando el fork ROCmFPX con backend Vulkan o HIP.
- Servidor de chat con llama-server: el ejemplo oficial arranca `llama-server` con `-ngl 999 -fa on --jinja -c 32768`, adecuado para exponer una API compatible con OpenAI en un entorno de desarrollo o laboratorio.
- Prototipado de asistentes conversacionales: el modelo esta etiquetado como conversacional y responde a preguntas de chat; sirve para validar pipelines de dialogo antes de pasar a modelos mayores.
- Evaluacion de cuantizaciones de baja precision: las metricas KLD y "same top" publicadas permiten comparar el impacto de 4 y 6 bits en un modelo pequeno y decidir el compromiso memoria/calidad en produccion.
- Flujos de vision en local (con caveats): combinando estos GGUF con el `mmproj` de unsloth se podria habilitar entrada de imagen, aunque el autor indica que esa combinacion no se ha probado.
- Investigacion sobre formatos ROCmFPX/ROCmFP4: el repositorio sirve como caso de referencia para validar el fork HV3002/ROCmFPX en nuevos objetivos AMD (gfx1151, gfx1100) y medir su comportamiento frente a BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica metricas de fidelidad de cuantizacion frente al BF16 en WikiText-2 test (40 fragmentos de 512 tokens):

| Archivo | Tamano | KLD | Same top | Notas |
|---|---:|---:|---:|---|
| Q8_0_ROCMFPX | 7,80 GB | 0,0209 | 95,12% | 8 bits |
| Q6_K_ROCMFPX (Q6_0_ROCMFPX) | 6,21 GB | 0,0348 | 93,10% | Recomendado; casi tan fiel como 8 bits |
| Q4_0_ROCMFP4_STRIX | 5,06 GB | 0,2557 | 81,17% | Mejor 4 bits; receta ajustada a Strix Halo (gfx1151) |
| Q4_0_ROCMFP4_FAST | 4,05 GB | 0,2783 | 80,25% | 4 bits orientado a velocidad (una escala por bloque) |
| Q3_0_ROCMFPX | 4,21 GB | 0,3582 | no disponible | No publicado: mayor que FAST y mas lejos de BF16 |

KLD es la divergencia KL media de la distribucion del siguiente token respecto a BF16 (menor es mejor); "same top" es la frecuencia con la que la cuantizacion elige el mismo siguiente token. El autor senala que en un modelo tan pequeno el salto de calidad de 6 a 4 bits es notable y recomienda usar 4 bits solo si la memoria es escasa.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo mas la cache KV y overhead; 4,05 GB (Q4 FAST), 5,06 GB (Q4 STRIX), 6,21 GB (Q6) y 7,80 GB (Q8) para los pesos, con contexto configurable (el ejemplo usa 32.768 tokens, lo que anade memoria de cache).
- GPU recomendadas: el autor menciona Strix Halo (`gfx1151`) y RX 7900 (`gfx1100`); el backend puede ser Vulkan o HIP/ROCm. No se han probado los archivos en hardware AMD segun la model card.
- GPU consumer: cabe en GPU AMD con 8 GB o mas en cuantizacion Q4/Q6; en Q8 se necesita al menos ~8-10 GB efectivos considerando cache. No hay datos de ejecucion en NVIDIA para estas cuantizaciones (la referencia BF16 si se ejecuto en NVIDIA con kernels estandar).
- Opciones de despliegue: exclusivamente el fork HV3002/ROCmFPX en el commit `b130d4995` o posterior, compilando `llama-server` con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151`. llama.cpp estandar, LM Studio, Ollama y otras builds ROCmFPX pueden no cargar estos archivos.
- Latencia y throughput: no disponibles para estos archivos. La model card menciona, como referencia ajena a este modelo, unos 21 tokens por segundo para DeepSeek-V4.1-Flash-1214 en un Strix Halo de 128 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Bolt-E4B-ROCmFPX (este) | 7,52B | no disponible | GGUF ROCmFPX/ROCmFP4 (4,05-7,80 GB) | OpenMDW-1.1 | Requiere fork HV3002/ROCmFPX; no probado en AMD |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 | 7,52B | no disponible | BF16 (modelo base) | OpenMDW-1.1 | Referencia oficial de NVIDIA |
| unsloth/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF | 7,52B | no disponible | GGUF estandar; incluye `mmproj` de vision | OpenMDW-1.1 (heredada del base) | Compatible con llama.cpp estandar; soporte de imagen |

No se dispone de datos de rendimiento comparativo entre estas variantes mas alla de las metricas KLD/same top del propio repositorio.

## Limitaciones y advertencias

- No es una publicacion oficial de NVIDIA; el credito del modelo corresponde a sus autores.
- Los archivos no se han probado en hardware AMD segun la propia model card; el rendimiento real en GPU AMD es desconocido.
- Dependencia estricta del fork HV3002/ROCmFPX en el commit `b130d4995` o posterior; llama.cpp estandar, LM Studio, Ollama y otras builds pueden no cargarlos.
- El archivo Q6 se llama `Q6_K_ROCMFPX` por conveniencia de listado en Hugging Face, pero sus pesos son del tipo ROCmFPX `Q6_0_ROCMFPX`, no un `Q6_K` estandar.
- Solo texto: los GGUF no incluyen el proyector de vision; la combinacion con el `mmproj` de unsloth no esta probada.
- Degradacion de calidad notable en 4 bits (KLD 0,2557-0,2783 frente a 0,0348 en 6 bits); el autor desaconseja 4 bits salvo restriccion de memoria.
- Las metricas de calidad se obtuvieron decodificando en CPU a F16; los kernels AMD pueden producir diferencias ligeras.
- Riesgo de alucinacion, sesgos y limitaciones de idioma del modelo base: no documentados en la informacion disponible.
- Licencia OpenMDW-1.1: revisar los terminos en https://openmdw.ai/license/1-1/ y la model card original de NVIDIA antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/NVIDIA-Nemotron-3.5-Bolt-E4B-ROCmFPX
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- GGUF con proyector de vision: https://huggingface.co/unsloth/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF
- Fork ROCmFPX (HV3002): https://github.com/HV3002/ROCmFPX
- ROCmFPX (charlie12345): https://github.com/charlie12345/ROCmFPX
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Modelo mencionado en la model card: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF

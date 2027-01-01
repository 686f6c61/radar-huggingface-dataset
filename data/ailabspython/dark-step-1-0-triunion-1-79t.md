# AiLabsPython/Dark-Step-1.0-TriUnion-1.79T

## Resumen

Dark Step 1.0 TriUnion 1.79T es un repositorio experimental publicado por AiLabsPython en Hugging Face que declara una union de parametros de tres modelos distintos: GLM-5.4 (777.461.679.106 parametros), DeepSeek-V4.1-Flash-1214 (508.182.659.298) y Dark Step 1.0 (501.434.829.576), totalizando 1.787.079.167.980 parametros unicos segun el autor. La propuesta no es un modelo entrenado de forma conjunta, sino una union de pesos almacenada en el repositorio, acompanada de scripts para hacer streaming de los pesos originales y continuar el entrenamiento.

El problema que intenta abordar es la fusion de modelos de arquitecturas distintas sin recurrir a tecnicas de copia o promediado, es decir, una "union cross-arch" que expone los pesos de cada rama por separado y permite reanudar un fine-tuning completo mas adelante. Es relevante ahora unicamente como experimento tecnico y como artefacto reproducible de investigacion: el propio autor reconoce que la mayor parte de los parametros no ha recibido actualizaciones de gradiente y que el entrenamiento completo de los 1,787 T parametros requeriria un cluster de al menos 64 GPU H200 con ~28 TB de estado AdamW en FP32.

El repositorio ocupa 0,2 GB, lo que es coherente con un formato de streaming y compresion, y no con el peso completo de 1,787 B parametros. Se ha publicado el 1 de enero de 2027, sin descargas registradas y con un unico like.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | union de tres modelos (cross-arch union); arquitectura base de cada rama no detallada |
| Parametros totales | 1.787.079.167.980 (~1.787,08 B) |
| Parametros activos | no disponible (no se declara MoE ni numero de activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | nativos por rama: mxfp8 + u8 scale (GLM-5.4), fp8/fp4 (DeepSeek-V4.1-Flash); no se declaran cuantizaciones adicionales |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors por rama; `branches/darkstep/*.safetensors.gz` comprimido con gzip |

Desglose por rama declarado en la model card:

| Rama | Parametros unicos | Estado de fine-tuning |
|---|---:|---|
| `zai-org/GLM-5.4` | 777.461.679.106 | Pesos originales en streaming, sin full fine-tuning |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` | 508.182.659.298 | Pesos originales en streaming, sin full fine-tuning |
| Dark Step 1.0 (78 fisicos / 106 efectivos) | 501.434.829.576 | 1.000 slots (5.045.248.000 parametros, 9/9 tensores) con full fine-tuning |
| Total union | 1.787.079.167.980 | parcial |

El autor indica que las cifras se calcularon a partir de 330 cabeceras safetensors (`records/exact_params.json`) y no son estimaciones.

## Arquitectura y entrenamiento

El repositorio no define una arquitectura unica nueva, sino una union de espacios de parametros de tres modelos con arquitecturas y formatos de cuantizacion distintos: GLM-5.4 en mxfp8 con escalas u8, DeepSeek-V4.1-Flash en fp8/fp4 y Dark Step 1.0 en el formato propio de su rama. Los pesos se exponen por separado en directorios `branches/glm54/`, `branches/ds41/` y `branches/darkstep/`, de modo que no hay promediado ni copia entre ramas.

Respecto al entrenamiento, solo la rama Dark Step 1.0 ha recibido fine-tuning completo: 1.000 slots, 5.045.248.000 parametros y 9/9 tensores actualizados, con AdamW en FP32 y cambio del 100% de los tensores, segun el autor, con una perdida held-out que pasa de 11,9800 a 9,8973. Las ramas GLM-5.4 y DeepSeek-V4.1-Flash se incluyen con los pesos originales en modo streaming y sin actualizaciones de gradiente. El autor justifica esta limitacion por el entorno de ejecucion disponible (5 nucleos de CPU, 8 GB de RAM, 0 GPU), y estima que un fine-tuning completo de los 1.787 T parametros exigiria un cluster de al menos 64 GPU H200, NVMe de al menos 3 TB y unos 28 TB de estado AdamW FP32.

Se mencionan como piezas del flujo de trabajo los scripts `stream_tri_union_hf.py`, `mergekit_cross_arch_union.py` y `train_full_ft.py`, aunque no se detalla su contenido ni sus hiperparametros.

## Capacidades

- No se documentan capacidades de generacion de texto, razonamiento, codigo o matematicas para el conjunto del repositorio.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso.
- No se declara soporte multilingue ni lista de idiomas.
- No se declara vision, audio, modo thinking ni otras capacidades especiales.
- La unica funcionalidad descrita es la union de parametros con exponentes separados por rama y la posibilidad de reanudar el entrenamiento (`train_full_ft.py`).
- El pipeline de Hugging Face figura como no disponible.

## Casos de uso

- Investigacion sobre fusion de modelos de arquitecturas distintas: el repositorio sirve como artefacto reproducible para estudiar como organizar y exponer parametros de modelos con cuantizaciones heterogeneas (mxfp8, fp8/fp4) sin promediado.
- Experimentos de streaming de pesos en entornos con poca memoria: los scripts de streaming permiten recorrer cabeceras y tensores de las ramas sin cargar el modelo completo, util para validar tecnicas de carga parcial en maquinas pequenas.
- Reanudacion de fine-tuning distribuido: `train_full_ft.py` y el formato de slots permiten retomar el entrenamiento de la rama Dark Step 1.0 o extenderlo a las otras ramas cuando se disponga de un cluster con GPU H200.
- Auditoria de conteos de parametros: `records/exact_params.json` y las 330 cabeceras safetensors permiten recalcular el total de parametros unicos a partir de los ficheros, util en trabajos de analisis de modelos.
- Banco de pruebas de carga de modelos comprimidos: la rama `branches/darkstep/*.safetensors.gz` sirve para evaluar pipelines de descompresion y carga en produccion.
- Referencia metodologica para equipos que quieran construir un catalogo de pesos con trazabilidad por rama y estado de entrenamiento, mas que para inferencia directa.

No se recomienda su uso en produccion para generacion de texto, agentes o atencion al cliente: no hay evidencia de que el repositorio contenga un modelo inferible completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento declarado es la perdida held-out de la rama Dark Step 1.0, que pasa de 11,9800 a 9,8973 tras el full fine-tuning de 5.045.248.000 parametros en 1.000 slots. No se indica la metrica exacta, el conjunto de evaluacion ni la perplejidad.

## Requisitos de hardware

- Inferencia completa del conjunto de 1.787 T parametros: no viable en hardware de consumo; requiere un cluster de gran escala. El autor no da una cifra exacta de VRAM para inferencia, solo para fine-tuning completo.
- Fine-tuning completo segun el autor: al menos 64 GPU H200, NVMe de al menos 3 TB y unos 28 TB de estado AdamW en FP32.
- Cabe en consumer GPU: no, para el conjunto. La rama de 5.045.248.000 parametros (Dark Step 1.0 en 1.000 slots) podria cargarse en GPUs de gran memoria si se dispusiera de los pesos completos, pero el repositorio de 0,2 GB no contiene el peso completo.
- Opciones de despliegue: no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. El flujo descrito es streaming mediante los scripts del autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No hay informacion suficiente para comparar este repositorio con alternativas equivalentes. La propuesta "cross-arch union" sin promediado no tiene una referencia comparable declarada, y las ramas citadas (GLM-5.4 y DeepSeek-V4.1-Flash-1214) se mencionan como origen de pesos, pero no se ofrecen datos de contexto, licencia ni rendimiento de esos modelos en la informacion disponible.

| Aspecto | Dark Step 1.0 TriUnion 1.79T | Alternativas comparables |
|---|---|---|
| Parametros | 1.787.079.167.980 | no disponible |
| Contexto | no disponible | no disponible |
| Rendimiento | solo perdida held-out parcial (11,9800 -> 9,8973) | no disponible |
| Licencia | other | no disponible |
| Disponibilidad | repositorio de 0,2 GB, 0 descargas, 1 like | no disponible |

## Limitaciones y advertencias

- El propio autor aclara que solo la rama Dark Step 1.0 ha recibido full fine-tuning; las ramas GLM-5.4 y DeepSeek-V4.1-Flash no han recibido actualizacion de gradiente. El repositorio es una union de parametros con una ruta de continuacion, no un modelo de 1.787 T completamente entrenado.
- El tamano del repositorio (0,2 GB) indica que no contiene el peso completo; no se puede desplegar como modelo de inferencia a partir de esta descarga.
- Licencia "other": las condiciones exactas no aparecen en la informacion disponible, por lo que no se puede garantizar el uso comercial.
- Riesgo de alucinacion, sesgos y calidad de generacion: no evaluables, no hay especificaciones de capacidades ni benchmarks.
- Idiomas: no se declara ningun idioma, por lo que no hay garantia de soporte multilingue.
- El proceso de fine-tuning requiere recursos enormes (>= 64 H200, ~28 TB de estado AdamW en FP32, >= 3 TB de NVMe), lo que limita su reproducibilidad.
- La parte de la model card esta redactada en indonesio y los detalles tecnicos por rama (arquitecturas internas, tok enizador, contexto) no se publican.
- Cualquier uso en produccion deberia descartarse hasta que se publique un conjunto de pesos inferible y evaluado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AiLabsPython/Dark-Step-1.0-TriUnion-1.79T
- Ruta de rama GLM-5.4 dentro del repo: https://huggingface.co/AiLabsPython/Dark-Step-1.0-TriUnion-1.79T/tree/main/branches/glm54
- Ruta de rama DeepSeek-V4.1-Flash: https://huggingface.co/AiLabsPython/Dark-Step-1.0-TriUnion-1.79T/tree/main/branches/ds41
- Ruta de rama Dark Step 1.0: https://huggingface.co/AiLabsPython/Dark-Step-1.0-TriUnion-1.79T/tree/main/branches/darkstep
- Fichero de conteo de parametros: https://huggingface.co/AiLabsPython/Dark-Step-1.0-TriUnion-1.79T/blob/main/records/exact_params.json
- Repositorios referenciados por el autor (no enlazados en la model card): `zai-org/GLM-5.4` y `deepseek-ai/DeepSeek-V4.1-Flash-1214`

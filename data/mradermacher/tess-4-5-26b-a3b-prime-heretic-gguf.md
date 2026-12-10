# mradermacher/Tess-4.5-26B-A3B-Prime-heretic-GGUF

## Resumen

Tess-4.5-26B-A3B-Prime-heretic es un modelo de lenguaje de tipo mezcla de expertos (MoE) con 26.070.385.152 parametros totales, desarrollado originalmente por WaveCut y distribuido en formato GGUF por mradermacher. Se trata de una variante "heretic" (abliterated/decensored), es decir, una version del modelo base a la que se le ha aplicado un proceso de abliteracion para eliminar los mecanismos de rechazo y censura, orientada a usos donde se requiere una generacion sin restricciones tematicas. La nomenclatura "A3B" indica que, pese al total de 26B, solo se activan aproximadamente 3B de parametros por token, lo que reduce el coste computacional en inferencia.

El modelo se publica bajo licencia Apache 2.0 y esta pensado para investigadores y desarrolladores que necesitan un MoE de tamano medio con capacidad conversacional y despliegue local. La distribucion de mradermacher incluye un conjunto amplio de cuantizaciones estaticas en formato GGUF (desde Q2_K hasta Q8_0, mas IQ4_XS) y un suplemento multimodal mmproj, lo que sugiere soporte de entrada de vision en el modelo base.

La relevancia actual radica en la combinacion de tres factores: una arquitectura MoE eficiente en computo, una licencia permisiva para uso comercial y la disponibilidad de pesos cuantizados que permiten ejecutar el modelo en hardware de consumo. No obstante, la informacion publica disponible sobre el modelo base es limitada, por lo que muchas especificaciones tecnicas deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer; nomenclatura inkling2 / inkling2-loop |
| Parametros totales | 26.070.385.152 (~26B) |
| Parametros activos | ~3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj Q8_0 y f16 |
| Idiomas soportados | ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); safetensors en el modelo base |
| Tamano del repositorio | 190.5 GB |
| Modelo base | WaveCut/Tess-4.5-26B-A3B-Prime-heretic |
| Pipeline | no disponible |
| Etiquetas destacadas | moe, nvfp4, heretic, uncensored, decensored, abliterated, conversational |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos (MoE) con 26B parametros totales y aproximadamente 3B activos por token, lo que la situa en la categoria de modelos dispersos de eficiencia media. Las etiquetas del repositorio mencionan "inkling2" e "inkling2-loop" como familia arquitectonica, asi como "nvfp4", lo que apunta a que el modelo base fue entrenado o distribuido con precision NVFP4 (formato de 4 bits de NVIDIA para aceleracion en GPUs Blackwell). No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset ni la existencia de fases de RLHF o DPO.

El proceso de "heretic" o abliteracion consiste en identificar y neutralizar las direcciones de activacion asociadas al rechazo de peticiones, de modo que el modelo deja de declinar solicitudes consideradas sensibles. Esta intervencion se aplica sobre el modelo base ya entrenado y no requiere reentrenamiento completo, pero puede degradar ligeramente la coherencia y la calidad general en tareas estandar. El suplemento mmproj incluido en el repositorio GGUF indica que el modelo base incorpora un proyector multimodal para entrada de imagenes, aunque la model card no detalla el componente de vision.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento general y respuesta a instrucciones sin mecanismos de rechazo (uncensored).
- Entrada multimodal de imagenes mediante el proyector mmproj (Q8_0 o f16) incluido en el repositorio.
- Soporte de function calling y tool calling: no confirmado en la informacion disponible.
- Razonamiento multi-paso y uso como agente: no confirmado en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la model card; otros idiomas no estan declarados.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion publicada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un MoE abliterated frente a su version original, comparando tasas de rechazo y calidad de respuesta en conjuntos de prompts controlados.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa que aborde temas que los modelos alineados suelen declinar, con la ventaja de un coste de inferencia reducido por los ~3B parametros activos.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (17.6 GB) y Q5_K_M (20.0 GB) permiten ejecutar el modelo en una GPU consumer de 24 GB de VRAM (RTX 3090/4090) mediante llama.cpp u Ollama.
- Analisis de documentos con imagenes: el proyector mmproj habilita tareas de descripcion de imagenes o extraccion de informacion visual en pipelines de investigacion, siempre que se valide la calidad del componente de vision.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece un espectro completo de Q2_K a Q8_0, util para medir el impacto de la cuantizacion en perplejidad y calidad en un MoE de 26B.
- Prototipado de asistentes conversacionales en ingles: con contexto no documentado, es adecuado para prototipos de chat donde la latencia importa mas que la precision absoluta, gracias a la activacion parcial de expertos.
- Fine-tuning y experimentacion: la licencia Apache 2.0 permite adaptar el modelo con LoRA o QLoRA para dominios especificos sin restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto):
  - Q2_K: ~11 GB, viable en GPU de 12-16 GB.
  - Q3_K_M: ~13.8 GB, requiere 16 GB o mas.
  - Q4_K_M: ~17.6 GB, recomendado para RTX 3090/4090 (24 GB).
  - Q5_K_M: ~20.0 GB, ajustado en 24 GB; mejor en A6000 o superior.
  - Q6_K: ~23.6 GB, al limite en 24 GB sin contexto amplio.
  - Q8_0: ~27.9 GB, requiere GPU de 32 GB o mas (A100 40 GB, RTX A6000).
- GPUs recomendadas: RTX 3090, RTX 4090, RTX 5090 para cuantizaciones Q4-Q5; A100 40/80 GB, H100 o L40S para Q6-Q8 y mayor contexto.
- Cabe en GPU consumer: si, en Q4_K_M y Q5_K_M con 24 GB de VRAM; en Q2_K y Q3 con 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si se dispone de VRAM suficiente.
- Latencia y throughput: no disponibles; al activar solo ~3B parametros por token, se espera un throughput superior al de un modelo denso de 26B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Tess-4.5-26B-A3B-Prime-heretic (este) | ~26B | ~3B | no disponible | Apache 2.0 | GGUF, safetensors |
| Mixtral 8x7B | ~46.7B | ~12.9B | 32K | Apache 2.0 | safetensors, GGUF |
| Qwen1.5-MoE-A2.7B | ~14.3B | ~2.7B | 32K | Apache 2.0 | safetensors, GGUF |
| DeepSeek-V2-Lite | ~15.7B | ~2.4B | 32K | codigo abierto con restricciones | safetensors |

La comparativa se limita a la categoria MoE de tamano medio con licencia permisiva. No se dispone de datos de rendimiento del modelo Tess para contrastar con estas alternativas; la comparacion se basa unicamente en parametros, contexto y licencia.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de los mecanismos de rechazo implica que puede generar contenido ofensivo, ilegal o danino sin advertencia; no es apto para aplicaciones de cara al publico sin filtros externos.
- Riesgo de alucinacion: al ser un modelo de 3B parametros activos, la fiabilidad factual es inferior a la de modelos densos de mayor tamano; requiere verificacion en tareas de produccion.
- Idiomas: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Contexto: la longitud de ventana no esta documentada, lo que impide planificar su uso en tareas de contexto largo.
- Calidad tras abliteracion: el proceso puede degradar la coherencia y la utilidad general; se recomienda evaluar contra el modelo base antes de adoptarlo.
- Componente multimodal: el proyector mmproj esta incluido, pero no hay documentacion sobre la calidad o el alcance de la vision.
- Licencia: Apache 2.0 permite uso comercial, pero el autor original no ofrece garantias sobre el comportamiento del modelo; el usuario asume la responsabilidad legal del contenido generado.
- Repositorio de 190.5 GB: requiere planificar el almacenamiento y la descarga por partes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tess-4.5-26B-A3B-Prime-heretic-GGUF
- Modelo base: https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-Prime-heretic
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Tess-4.5-26B-A3B-Prime-heretic-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Tess-4.5-26B-A3B-Prime-heretic-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/

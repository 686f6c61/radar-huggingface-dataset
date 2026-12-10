# dlwj/inkmorph-ltx2b-lora

## Resumen

InkMorph v1 es un adaptador LoRA para el modelo de generacion de video Lightricks/LTX-Video, desarrollado por el usuario dlwj. Su proposito es especializar el modelo base en la generacion de animaciones de escritura manual a partir de una imagen inicial, un dominio concreto que el modelo generico no cubre con calidad. El adaptador se distribuye como un unico fichero safetensors de 28,03 MiB, lo que refleja que se trata de un ajuste fino de bajo rango sobre un modelo base mucho mayor, no de un modelo completo.

Este repositorio concreto esta archivado y ha sido sustituido por una version posterior (inkmorph-ltx2b-lora-v3), que segun el autor incorpora inferencia guiada por CFG en 8 pasos y se entreno sobre 2.666 clips de escritura a mano alzada. Por tanto, la ficha describe una version historica (identificada como EXP-069) que no deberia usarse en produccion nueva. La relevancia actual es documental: sirve para entender la evolucion del proyecto y como referencia de un caso de LoRA sobre un modelo de video de 2B parametros.

El modelo base, LTX-Video de Lightricks, es un transformer de difusion para generacion de video con soporte de texto-a-video e imagen-a-video. El adaptador hereda su licencia (ltx-video-open-weights-license) y sus idiomas de prompt (ingles y chino). No se dispone de informacion publica sobre el numero exacto de parametros del modelo base ni sobre su longitud de contexto en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre LTX-Video (transformer de difusion para video) |
| Parametros totales | no disponible (el adaptador pesa 28,03 MiB; el modelo base no se detalla) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | ltx-video-open-weights-license (other) |
| Formato de pesos | safetensors (adapter_model.safetensors) |
| Libreria | diffusers |
| Pipeline | image-to-video |
| Modelo base | Lightricks/LTX-Video |
| Dataset de entrenamiento | dlwj/inkmorph-500-dataset |
| Tamano del repositorio | 0,3 GB |
| Estado | archivado (sustituido por v3) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango que modifica los pesos del modelo base LTX-Video para especializarlo en la generacion de trazos de escritura animados. No se trata de un modelo autonomo: requiere cargar Lightricks/LTX-Video y aplicar el adaptador mediante la libreria diffusers. El fichero de pesos del adaptador ocupa 28,03 MiB, un tamano coherente con un ajuste de bajo rango sobre un transformer de video.

Segun la model card, el entrenamiento se realizo sobre el dataset dlwj/inkmorph-500-dataset, del que no se detalla composicion ni numero de tokens o clips en la informacion disponible. La version v1 (EXP-069) fue sustituida por la v3, que segun el autor se entreno sobre 2.666 clips reales de escritura a mano alzada (dlwj/inkmorph-freehand-dataset-v3) e incorpora inferencia guiada por CFG en 8 pasos. No se especifica si hubo RLHF, DPO ni otras tecnicas de alineacion. El repositorio incluye un informe de experimento (exp069_report.json), frames de test sellados y tiras de preview del entrenamiento (previews/).

## Capacidades

- Generacion de video imagen-a-video: toma una imagen de entrada y produce una animacion de escritura manual coherente con el trazo.
- Especializacion en escritura a mano: el adaptador esta entrenado para reproducir el proceso de trazado de caracteres, no para video generico.
- Soporte de prompts en ingles y chino, heredado del modelo base.
- Integracion con diffusers: se carga como adaptador LoRA sobre el pipeline de LTX-Video.
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No se documentan capacidades de vision mas alla del pipeline imagen-a-video ni modos de audio.
- No se documenta un modo de razonamiento o thinking explicito.

## Casos de uso

- Animacion de caligrafia y lettering: generar videos de trazos de escritura a partir de una imagen estatica para demostraciones de tipografia o caligrafia artistica.
- Contenido educativo: ilustrar el proceso de escritura de caracteres o palabras en materiales didacticos, con animacion paso a paso.
- Prototipado de animaciones para videojuegos o interfaces: producir clips cortos de escritura animada como assets preliminares.
- Marketing y redes sociales: crear animaciones de texto escrito a mano para piezas promocionales de formato corto.
- Investigacion en generacion de video: usar el adaptador como caso de estudio de LoRA sobre modelos de difusion de video de 2B parametros.
- Reproduccion de experimentos: al estar archivado con informe y frames de test, sirve para replicar el experimento EXP-069 y comparar con la version v3.
- Documentacion de linaje de modelos: referencia historica para estudiar la evolucion del proyecto InkMorph entre v1 y v3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base LTX-Video, que debe cargarse completo ademas del adaptador.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: diffusers (libreria indicada en la model card); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible. La version v3 menciona inferencia guiada por CFG en 8 pasos, pero no se aportan metricas de tiempo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| dlwj/inkmorph-ltx2b-lora (v1) | LoRA sobre LTX-Video | adaptador 28,03 MiB | no disponible | ltx-video-open-weights-license | archivado |
| dlwj/inkmorph-ltx2b-lora-v3 | LoRA sobre LTX-Video | no disponible | no disponible | no disponible | activo (sustituye a v1) |
| Lightricks/LTX-Video | Modelo base de video | no disponible | no disponible | ltx-video-open-weights-license | activo |

No se dispone de datos de rendimiento ni de parametros del modelo base en la informacion proporcionada, por lo que la comparativa se limita a aspectos de disponibilidad y licencia.

## Limitaciones y advertencias

- Modelo archivado: el autor recomienda explicitamente usar la version v3 en lugar de esta.
- Dependencia del modelo base: no funciona de forma autonoma; requiere Lightricks/LTX-Video y la libreria diffusers.
- Dominio muy restringido: especializado en escritura manual; no es adecuado para video generico.
- Idiomas limitados a ingles y chino en los prompts.
- Licencia ltx-video-open-weights-license: es una licencia "other" con posibles restricciones para uso comercial; debe revisarse el enlace de licencia antes de desplegar.
- Sin datos publicados de benchmarks, VRAM ni latencia, lo que dificulta evaluar su calidad frente a alternativas.
- Riesgo de artefactos y alucinacion visual inherente a los modelos de difusion de video, no cuantificado en la informacion disponible.
- Sin descargas ni likes registrados en el momento de la consulta, lo que sugiere escasa validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dlwj/inkmorph-ltx2b-lora
- Version sustituta: https://huggingface.co/dlwj/inkmorph-ltx2b-lora-v3
- Modelo base: https://huggingface.co/Lightricks/LTX-Video
- Licencia del modelo base: https://huggingface.co/Lightricks/LTX-Video/blob/main/License
- Dataset de entrenamiento v1: https://huggingface.co/datasets/dlwj/inkmorph-500-dataset
- Dataset de entrenamiento v3: https://huggingface.co/datasets/dlwj/inkmorph-freehand-dataset-v3

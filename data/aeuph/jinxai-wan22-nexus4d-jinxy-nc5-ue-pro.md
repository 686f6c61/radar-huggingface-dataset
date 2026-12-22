# AEUPH/jinxai-wan22-nexus4d-jinxy-nc5-ue-pro

## Resumen

`AEUPH/jinxai-wan22-nexus4d-jinxy-nc5-ue-pro` es un adaptador (adapter) de tipo LoRA o similar, de 2,0 MB, entrenado sobre el modelo base `AEUPH/jinxai-wan22-ti2v-5b-nc5-ue-pro`, que a su vez deriva de la familia Wan 2.2 de generacion de video texto-a-video (ti2v) con aproximadamente 5.000 millones de parametros. Lo publica el usuario AEUPH bajo licencia Apache 2.0 y esta orientado a generacion de video.

El adaptador se ha entrenado con un conjunto de 40 archivos agrupados en formato `png+mp4-group` pertenecientes al cluster `nexus4d_jinxy_svd`, segun la model card sin uso de vision ("zero vision used") y con agrupacion basada unicamente en nombres de archivo ("filename-clustered"). El autor reporta un entrenamiento verificado en GPU NVIDIA A16 con una reduccion del error cuadratico medio (MSE) de 0,00579 a 0,005479 (un -5,37 %) en 0,39 segundos.

Es relevante como ejemplo de adaptacion ligera y de bajo coste sobre un modelo de difusion de video, publicada con pesos de solo 2 MB y acompanada de una demo en Hugging Face Spaces y un canal MCP remoto. No obstante, la informacion disponible es muy escasa: no se documentan parametros del adaptador, rango, arquitectura interna ni resultados cualitativos de generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sobre modelo de difusion de video Wan 2.2 (texto-a-video); arquitectura interna del adaptador no disponible |
| Parametros totales | No disponible para el adaptador (2,0 MB en disco); modelo base de ~5B segun su nombre (`ti2v-5b`) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repo ocupa 0,0 GB y el adaptador pesa 2,0 MB; formato concreto no especificado) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `AEUPH/jinxai-wan22-ti2v-5b-nc5-ue-pro`, un modelo de la familia Wan 2.2 orientado a generacion de video texto-a-video con aproximadamente 5.000 millones de parametros. La model card no detalla el tipo de adaptador (LoRA, DoRA u otro), su rango, ni que capas del modelo base modifica.

El entrenamiento se realizo sobre 40 archivos `png+mp4-group` del cluster `nexus4d_jinxy_svd`, con agrupacion por nombre de archivo y sin uso de vision. El autor reporta una verificacion en GPU NVIDIA A16 con MSE que pasa de 0,00579 a 0,005479 (-5,37 %) en 0,39 segundos. No se especifican numero de pasos, tasa de aprendizaje, funcion de perdida detallada, resolucion de video, numero de frames ni composicion del dataset mas alla del recuento de archivos. Tampoco se documenta si hubo tecnicas de regularizacion, aumento de datos o validacion independiente.

## Capacidades

- Generacion de video texto-a-video mediante el modelo base Wan 2.2 ti2v de ~5B.
- Adaptacion de estilo o dominio especifica del cluster `nexus4d_jinxy_svd` (contenido concreto no documentado).
- Integracion con una demo en Hugging Face Spaces (`jinxai-wan-nc5-ue-pro-video-studio`).
- Exposicion mediante un canal MCP remoto (`https://mcp.dubwarz.live/MCP`).
- Soporte de tool calling, agentes, razonamiento multi-paso, vision, audio y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de clips de video a partir de prompts de texto: el adaptador se aplica sobre el modelo base Wan 2.2 ti2v para producir video con el estilo o dominio aprendido del cluster `nexus4d_jinxy_svd`.
- Prototipado rapido de pipelines texto-a-video: al pesar solo 2 MB, el adaptador se puede cargar y descargar rapidamente para experimentar con distintas variantes sobre el mismo modelo base.
- Demostraciones interactivas: la integracion con el Space `jinxai-wan-nc5-ue-pro-video-studio` permite probar el modelo sin infraestructura propia.
- Integracion en flujos automatizados via MCP: el canal remoto `https://mcp.dubwarz.live/MCP` permite invocar la generacion desde agentes o herramientas compatibles con Model Context Protocol.
- Investigacion sobre adaptacion ligera de modelos de difusion de video: el adaptador sirve como caso de estudio de ajuste con 40 archivos y un coste de entrenamiento muy bajo (0,39 s en A16 reportados).
- Evaluacion comparativa de adaptadores: al compartir modelo base con otras variantes de la familia `jinxai-wan22`, permite comparar el efecto de distintos clusters de datos sobre el mismo modelo.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| MSE inicial | 0,00579 | Entrenamiento en NVIDIA A16 |
| MSE final | 0,005479 | Entrenamiento en NVIDIA A16 |
| Reduccion de MSE | -5,37 % | En 0,39 s |
| Tamano del adaptador | 2,0 MB | SHA-256: e1a04b1dfd2b7302defa2258383e3dd95b293629006f4c6b10ce0d3775cb03ad |

No se han publicado resultados de benchmarks estandar (FVD, CLIP score, MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base Wan 2.2 ti2v de ~5B, cuyo requisito concreto no se documenta.
- GPU recomendadas: el autor reporta entrenamiento en NVIDIA A16; no se especifican GPU recomendadas para inferencia.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: Hugging Face Spaces (demo `jinxai-wan-nc5-ue-pro-video-studio`) y canal MCP remoto (`https://mcp.dubwarz.live/MCP`); no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de video).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AEUPH/jinxai-wan22-nexus4d-jinxy-nc5-ue-pro | Adaptador de 2,0 MB sobre base ~5B | No disponible | MSE -5,37 % en entrenamiento | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| AEUPH/jinxai-wan22-ti2v-5b-nc5-ue-pro | Base ~5B | No disponible | No disponible | Apache 2.0 (segun tags del adaptador) | Hugging Face |
| Otros modelos Wan 2.2 ti2v | ~5B (familia) | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card es extremadamente escasa: no documenta arquitectura del adaptador, rango, capas modificadas, hiperparametros ni evaluacion cualitativa.
- El entrenamiento se basa en solo 40 archivos de un unico cluster (`nexus4d_jinxy_svd`), lo que limita la generalizacion y aumenta el riesgo de sobreajuste al dominio.
- La agrupacion por nombre de archivo y la ausencia de vision en el entrenamiento pueden introducir sesgos en la seleccion y etiquetado de los datos.
- No hay evidencia publicada de calidad de generacion (FVD, CLIP score, evaluacion humana); el unico dato es una reduccion de MSE del 5,37 % en entrenamiento, insuficiente para inferir calidad en produccion.
- El repositorio ocupa 0,0 GB y registra 0 descargas y 0 likes, lo que sugiere que el modelo no ha sido validado por la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo base Wan 2.2 y de los datos de entrenamiento antes de desplegar en produccion.
- No se documentan sesgos conocidos, riesgos de alucinacion ni limitaciones de idioma o contexto.
- El canal MCP remoto (`mcp.dubwarz.live`) es un servicio externo de terceros; su disponibilidad, seguridad y politicas de datos no estan verificadas en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/AEUPH/jinxai-wan22-nexus4d-jinxy-nc5-ue-pro
- Modelo base: https://huggingface.co/AEUPH/jinxai-wan22-ti2v-5b-nc5-ue-pro
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/AEUPH/jinxai-wan-nc5-ue-pro-video-studio
- Canal MCP remoto: https://mcp.dubwarz.live/MCP

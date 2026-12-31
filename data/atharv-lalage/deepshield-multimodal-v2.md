# atharv-lalage/deepshield-multimodal-v2

## Resumen

DeepShield multimodal-v2 es un paquete de pesos publicados por atharv-lalage para la aplicacion de investigacion DeepShield, orientada a la deteccion de deepfakes en imagenes, video y audio. El nucleo visual es un Vision Transformer (ViT) afinado a partir de `dima806/deepfake_vs_real_image_detection`, con 85,8 millones de parametros y una cabeza de clasificacion binaria (clase 0 = real, clase 1 = fake). El repositorio incluye ademas modelos auxiliares de voz y sincronizacion (`voice.pt`, `sync.pt`), un `ensemble.json` y ficheros de configuracion.

La relevancia del modelo radica en que no es un unico clasificador de imagen, sino un conjunto multimodal pensado para un pipeline de verificacion forense: recorte de rostros, cribado de voz sintetica, alineamiento audiovisual y fusion de puntuaciones. La model card reporta resultados especificos en validacion (163 de 171 clips sinteticos detectados y 1 de 171 genuinos falsamente marcado sobre nueve hablantes de In-the-Wild) que sirven como referencia cuantitativa, aunque el autor advierte de que el rendimiento puede degradarse con compresion, nuevos generadores o en función del idioma y del grupo demografico. El repo ocupa 0,3 GB y la descarga es libre y sin gating.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con bloque final y cabeza de clasificacion afinados; modulos auxiliares de audio y sincronizacion (`voice.pt`, `sync.pt`) |
| Parametros totales | 85.800.194 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo generativo de contexto; el ViT procesa imagenes y los modelos auxiliares clips de audio/video) |
| Tipos de cuantizacion | no disponible (pesos safetensors y `voice.pt`, sin cuantizacion documentada) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible para el conjunto; el ViT base se distribuye bajo Apache 2.0 (`LICENSE-ViT.txt`) |
| Formato de pesos | safetensors (ViT), PyTorch (`.pt` para `voice.pt` y `sync.pt`), y `ensemble.json`/`phase35.json` como metadatos |
| Modelo base | `dima806/deepfake_vs_real_image_detection` (commit 29e4cf9) |
| Tamano del repositorio | 0,3 GB |
| Pipeline Hub | audio-classification |

## Arquitectura y entrenamiento

El modelo principal es un Vision Transformer derivado de `dima806/deepfake_vs_real_image_detection`. El ajuste se realizo sobre el bloque transformer final y la cabeza de clasificacion, en lugar de reentrenar toda la red, a traves de sucesivas rondas de entrenamiento visuales y de sincronizacion labial. La salida es binaria: clase 0 para contenido real y clase 1 para contenido falso. Alrededor del ViT, el repositorio incorpora componentes especializados: un modelo de voz (`voice.pt`) para cribar habla sintetica y un modelo de sincronizacion (`sync.pt`) para evaluar el alineamiento audiovisual, cuyas puntuaciones se combinan mediante `ensemble.json`. La aplicacion DeepShield descarga por separado los backbones congelados Wav2Vec2, SigLIP e InsightFace, cada uno con su propia licencia.

Las fuentes de entrenamiento declaradas incluyen TalkingHeadBench, HDTF, voz clonada y una particion local de In-the-Wild. No se detalla el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF, DPO o ajuste por preferencias humanas; en un detector binario de este tipo lo habitual es supervisión directa con etiquetas real/fake. La innovacion tecnica destacable es el diseno de fusion multimodal: combina la evidencia visual (ViT), la evidencia de voz (modelo de audio) y la coherencia temporal labial (sincronizacion) en un ensemble calibrado, algo que un detector puramente visual no puede capturar.

## Capacidades

- Clasificacion binaria de imagenes de rostros como reales o generadas/sinteticas (clase 0 = real, clase 1 = fake).
- Deteccion de deepfakes en video mediante agregacion de puntuaciones de fotogramas y verificacion de sincronizacion labial.
- Cribado de audio para identificar voz sintetica o clonada.
- Evaluacion de coherencia audiovisual (alineamiento labial) con `sync.pt`.
- Fusion de evidencias multimodales mediante `ensemble.json` para producir una puntuacion conjunta.
- Uso orientado a investigacion y cribado, no a decision autonoma.
- No se documentan capacidades de generacion de texto, razonamiento, tool calling ni function calling: no es un LLM.
- Idiomas soportados no disponibles; el rendimiento multilingue no esta verificado por el autor.

## Casos de uso

- Verificacion de contenido en plataformas: usar el ensemble para marcar automaticamente videos candidatos a ser manipulados antes de revision humana, dado que el modelo combina imagen, voz y sincronizacion.
- Cribado de campanas de desinformacion: analizar lotes de videos cortos con rostros conocidos para priorizar las muestras con mayor probabilidad de ser sinteticas, apoyandose en los 85,8 M de parametros del ViT para procesar fotogramas a escala moderada.
- Auditoria de videoconferencias o entrevistas remotas: aplicar `sync.pt` y `voice.pt` para detectar suplantaciones en llamadas grabadas, donde la inconsistencia entre labios y audio es una senal fuerte.
- Investigacion academica en forense digital: reproducir el protocolo de evaluacion sobre In-the-Wild con los pesos publicados y extender los analisis a nuevos generadores.
- Moderacion editorial en medios: ejecutar un cribado previo sobre material recibido de agencias externas y derivar a revision manual los clips con puntuacion anomala.
- Prototipado de sistemas anti-fraude biometrico: integrar el detector como senal adicional en pipelines KYC para comprobar que un video de verificacion no contiene voz sintetica ni labios desincronizados.
- Evaluacion de robustez de generadores propios: usar el ensemble como prueba adversarial para medir si los videos generados por un modelo nuevo evaden la deteccion.

## Benchmarks y rendimiento

| Evaluacion | Resultado reportado |
|---|---|
| Clips sinteticos detectados (9 hablantes de In-the-Wild, 171 clips) | 163 de 171 |
| Falsos positivos sobre clips genuinos (171 clips) | 1 de 171 |
| Check final de video corto: clips generados detectados (24) | 21 de 24 |
| Check final de video corto: clips genuinos mal etiquetados (24) | 4 de 24 |

No se han publicado en la informacion disponible resultados sobre MMLU, HumanEval, GSM8K u otros benchmarks estandar de LLM, ya que no se trata de un modelo generativo de lenguaje. Los datos anteriores son las unicas metricas proporcionadas por el autor en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia del ViT en precision fp32: aproximadamente 0,35 GB de parametros (85,8 M), con picos adicionales por activaciones dependiendo del tamano del lote; en fp16/bf16 el peso se reduce a unos 0,17 GB.
- Memoria adicional para los modulos auxiliares (`voice.pt`, `sync.pt`) y para los backbones congelados Wav2Vec2, SigLIP e InsightFace que descarga la aplicacion DeepShield; el total del repo es 0,3 GB, pero los modelos externos aumentan el consumo.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM es suficiente para el conjunto; H100, A100 o RTX 4090 ofrecen margen amplio si se procesan lotes grandes o video completo.
- Cabe en GPU de consumo (GTX 1660, RTX 3060, RTX 4060) siempre que se disponga de suficiente memoria para los modelos externos del pipeline de DeepShield.
- Opciones de despliegue: la model card solo documenta ejecucion local mediante la aplicacion DeepShield (guia en el repositorio); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un clasificador ViT.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modalidad | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepShield multimodal-v2 | 85,8 M | Imagen, video y audio; sin ventana de contexto de texto | 163/171 en clips sinteticos; 21/24 en video corto | no disponible en el bundle; ViT base Apache 2.0 | Hugging Face, descarga libre |
| dima806/deepfake_vs_real_image_detection | no disponible en la informacion | Imagen de rostro, clasificacion binaria | no disponible | Apache 2.0 | Hugging Face |
| Wav2Vec2 (backend congelado de DeepShield) | no disponible | Audio, usado para cribado de voz en el pipeline | no disponible | licencia del componente original | Hugging Face |
| SigLIP (backend congelado de DeepShield) | no disponible | Vision-lenguaje | no disponible | licencia del componente original | Hugging Face |

No se identifican en la informacion proporcionada otros ensembles multimodales comparables publicados con los que hacer una comparativa cuantitativa; la referencia natural es el modelo base `dima806/deepfake_vs_real_image_detection`, del que DeepShield hereda el ViT y amplia con modulos de audio y sincronizacion.

## Limitaciones y advertencias

- El autor advierte que los resultados pueden variar con compresion, idiomas, grupos demograficos y nuevos generadores; el rendimiento no esta garantizado fuera de las condiciones de evaluacion.
- El check final de video corto mostro 4 falsos positivos sobre 24 clips genuinos, lo que indica una tasa no trivial de falsas alarmas en ese regimen.
- No debe usarse una puntuacion aislada para determinar autenticidad ni para acusar a una persona; el propio autor lo senala explicitamente.
- Sesgos conocidos por grupo demografico, idioma y generador no cuantificados en la informacion disponible.
- Licencia del bundle no disponible; el uso comercial requiere revisar las licencias de cada componente (ViT base Apache 2.0, Wav2Vec2, SigLIP, InsightFace y los datasets de entrenamiento).
- El repositorio depende de modelos descargados externamente por la aplicacion DeepShield; esos componentes no quedan cubiertos por la licencia del bundle.
- Al tratarse de un clasificador binario no generativo, no dispone de modo de razonamiento, etiquetas think, tool calling ni contexto textual largo.
- La fecha de creacion y ultima actualizacion del repo (2026-12-31) y el conteo de descargas y likes (0) sugieren un modelo recien publicado y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/atharv-lalage/deepshield-multimodal-v2
- Repositorio DeepShield: https://github.com/atharv-lalage/DeepShield_Finalyr
- Guia de ejecucion local: https://github.com/atharv-lalage/DeepShield_Finalyr#run-locally
- Evaluacion (PHASE36): https://github.com/atharv-lalage/DeepShield_Finalyr/blob/main/PHASE36.md
- Modelo base: https://huggingface.co/dima806/deepfake_vs_real_image_detection
- Commit del modelo base: https://huggingface.co/dima806/deepfake_vs_real_image_detection/tree/29e4cf9efc543845610045f6ba7e88e5cf9d9301

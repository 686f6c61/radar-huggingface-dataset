# evan1liu/omnicodec-weights

## Resumen

OmniCodec es un conjunto de pesos entrenados para un codec neuronal unificado que cubre compresión de imagen, audio y vídeo bajo un mismo contenedor (`.omni`). Lo desarrolla el autor independiente evan1liu y se publica bajo licencia MIT. El objetivo no es generar contenido, sino comprimir medios reales con un códec aprendido que combine un modelo de guía visual, un prior probabilístico y un codificador entrópico determinista (rANS) para garantizar decodificación bit-exacta entre plataformas.

El paquete incluye tres componentes: un códec de imagen de doble sistema (`omni_image_v3_dual.pt`) que usa SigLIP-2 NaFlex congelado como guía y un prior gaussiano de tablero de ajedrez de 11,9 M de parámetros; un códec de audio estéreo a 44,1 kHz (`omni_audio_v2_dac44k.pt` y su prior) con un prior convolucional dilatado de 16,5 M de parámetros y DAC de 18 codebooks; y un códec de vídeo (`omni_video_dcvc_uf.pt`) basado en DCVC-UF (HT-S) de Microsoft con 81,2 M de pesos y trozos espaciotemporales conjuntos de 8 fotogramas.

Es relevante porque propone un enfoque de compresión neuronal práctico y reproducible: pesos abiertos, rANS en Rust para determinismo entre plataformas, control de calidad continuo en vídeo y entrenamiento con métricas perceptuales humanas (ColorVideoVDP, DeepGazeIIE, TOPIQ-FR-PIPAL, CDPAM, WavLM-Base+). El repositorio ocupa 1,9 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codec neuronal multimodular: guía visual SigLIP-2 NaFlex congelado + MS-ILLM espacialmente adaptativo + prior gaussiano de tablero de ajedrez (imagen); prior ConvNet 1D dilatado bidireccional con compuertas (audio); DCVC-UF (HT-S) (vídeo) |
| Parametros totales | Imagen: 11,9 M (prior) más guía SigLIP-2 congelada; audio: 16,5 M (prior) más DAC de 18 codebooks; vídeo: 81,2 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (codec de medios, no modelo de lenguaje) |
| Tipos de cuantizacion | Pesos en punto fijo int64 con CDF de 65.536 niveles para rANS; pesos de vídeo en fp16 (~162 MB); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (no es un modelo lingüístico) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch): `omni_image_v3_dual.pt`, `omni_audio_v2_dac44k.pt`, `omni_audio_prior_dac44k.pt`, `omni_video_dcvc_uf.pt` |

## Arquitectura y entrenamiento

El códec de imagen sigue un esquema de doble sistema: un codificador congelado SigLIP-2 NaFlex actúa como guía semántica (System 2), mientras que un MS-ILLM espacialmente adaptativo con `SpatialImportanceController` y `Sparse8xDetailResidual` realiza la codificación fina (System 1), apoyado en un prior gaussiano de tablero de ajedrez de 11,9 M de parámetros y un codificador rANS en Rust bit-exacto. En decodificación no se carga ningún VLM. Se entrenó con medios reales abiertos (DIV2K, COCO, FineVision) y funciones de pérdida perceptuales: ColorVideoVDP en vista normal y ampliada, seguimiento ocular humano destilado de DeepGazeIIE y TOPIQ-FR-PIPAL con 1,13 M de valoraciones humanas.

El códec de audio emplea un prior jerárquico ConvNet 1D dilatado con compuertas, bidireccional y de 11 etapas, de 16,5 M de parámetros, con CDF en punto fijo int64 de 65.536 niveles para rANS sin diferencia entre plataformas. Se combina con un DAC estéreo a 44,1 kHz de 18 codebooks y tasa de bits variable, entrenado de extremo a extremo con CDPAM (umbral diferencial humano) y WavLM-Base+. El códec de vídeo parte de DCVC-UF (HT-S) de Microsoft (CVPR 2026, 81,2 M de pesos, ~162 MB en fp16), con trozos espaciotemporales conjuntos de 8 fotogramas y control continuo de calidad QP de 64 niveles, afinado de extremo a extremo con pérdida de parpadeo y desenfoque ColorVideoVDP a 30 fps, SigLIP-2 y minimax de detalle en el peor parche sobre vídeo cotidiano (YouTube, tutoriales, gaming, grabaciones de móvil, grabaciones de pantalla de Chrome y móvil, Pexels, Vimeo). Los fotogramas clave se generan con OmniImage-V3 y las pistas de sonido con OmniAudio-V3.

## Capacidades

- Compresión de imagen con decodificación bit-exacta mediante rANS en Rust y prior gaussiano de 11,9 M de parámetros.
- Compresión de audio estéreo a 44,1 kHz con tasa de bits variable y 18 codebooks DAC.
- Compresión de vídeo con trozos conjuntos de 8 fotogramas a 30 fps y control continuo de calidad QP de 64 niveles.
- Contenedor unificado `.omni` que integra imagen, audio y vídeo con fotogramas clave y pistas de sonido coherentes.
- Determinismo entre plataformas: CDF en punto fijo int64 de 65.536 niveles, sin diferencias de coma flotante en la decodificación.
- Optimización perceptual guiada por métricas humanas (ColorVideoVDP, DeepGazeIIE, TOPIQ-FR-PIPAL, CDPAM, WavLM-Base+).
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un codec, no un modelo generativo de lenguaje.
- No dispone de capacidades multilingües ni de modo de razonamiento.

## Casos de uso

- Archivado de fotografía digital: el códec de imagen con guía SigLIP-2 y prior gaussiano permite almacenar lotes de imágenes con calidad perceptual controlada y decodificación reproducible en cualquier plataforma gracias al rANS en Rust.
- Distribución de audio musical o de podcast: el códec de audio a 44,1 kHz con tasa de bits variable y 18 codebooks DAC se ajusta a flujos de streaming donde el ancho de banda fluctúa, manteniendo fidelidad perceptual medida con CDPAM.
- Transcodificación de vídeo para plataformas de tutoriales y gaming: el códec de vídeo con trozos de 8 fotogramas y QP continuo de 64 niveles permite ajustar la calidad por escena en contenido de pantalla y grabaciones de móvil.
- Investigación en compresión neuronal: los pesos abiertos y el codebase permiten reproducir experimentos, comparar priors y extender el contenedor `.omni` con nuevos módulos.
- Preservación de medios con requisitos de determinismo: entornos de archivo que exigen que la decodificación produzca exactamente los mismos bits en Linux, macOS y Windows se benefician del rANS de punto fijo.
- Creación de pipelines multimedia unificados: al compartir contenedor, un mismo flujo puede empaquetar imagen, audio y vídeo con fotogramas clave OmniImage-V3 y pistas OmniAudio-V3, simplificando la gestión de assets.
- Evaluación perceptual comparada: las pérdidas y métricas empleadas (ColorVideoVDP, TOPIQ-FR-PIPAL, DeepGazeIIE) permiten usar el modelo como referencia en estudios de calidad visual y sonora.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 1,9 GB y los pesos de vídeo son ~162 MB en fp16, por lo que el conjunto cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no disponibles; por tamaño de pesos, una RTX 4090 o superior es suficiente para los tres códecs, y GPUs de gama media podrían alojar al menos el códec de imagen y el de audio.
- Cabe en GPU de consumo: sí, a tenor del tamaño de los pesos publicados; no se documentan requisitos mínimos oficiales.
- Opciones de despliegue: el codebase oficial es PyTorch (https://github.com/evan1liu/omnicodec) con codificador rANS en Rust; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un codec.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniCodec | Imagen 11,9 M (prior); audio 16,5 M (prior); vídeo 81,2 M | No aplica | No disponible | MIT | Pesos en Hugging Face, código en GitHub |
| DCVC-UF (HT-S) de Microsoft | 81,2 M | No aplica | No disponible en esta ficha | MIT (según la model card) | Referencia base del códec de vídeo de OmniCodec |
| DAC (Descript Audio Codec) | No disponible | No aplica | No disponible | No disponible | Componente base del códec de audio de OmniCodec |
| SigLIP-2 NaFlex | No disponible | No aplica | No disponible | No disponible | Guía visual congelada del códec de imagen |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un generador: no admite prompts, tool calling ni razonamiento; cualquier expectativa en ese sentido es un error de uso.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de artefactos perceptuales en la reconstrucción de medios; no se documentan tasas de error.
- Sesgos conocidos: el entrenamiento de vídeo se centra en vídeo cotidiano de países desarrollados (YouTube, tutoriales, gaming, grabaciones de móvil y de pantalla), lo que puede degradar la calidad en contenido fuera de esa distribución.
- Limitaciones de idioma: no aplica, pero el códec no procesa metadatos lingüísticos ni subtítulos.
- Restricciones de licencia: MIT permite uso comercial, pero el códec de vídeo deriva de DCVC-UF de Microsoft y conviene verificar la licencia y atribución de los componentes de terceros (SigLIP-2, DAC, DCVC-UF) antes de producción.
- El repositorio no registra descargas ni likes y fue creado en diciembre de 2026, por lo que la madurez y el soporte de la comunidad son limitados.
- No se documentan garantías de determinismo más allá del rANS de punto fijo, ni pruebas de estrés en producción.
- El tamaño del repositorio (1,9 GB) y la ausencia de formatos alternativos (GGUF, safetensors) pueden complicar su integración en toolchains existentes.

## Enlaces

- Hugging Face: https://huggingface.co/evan1liu/omnicodec-weights
- Codebase e Interactive Studio: https://github.com/evan1liu/omnicodec

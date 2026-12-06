# jackjiangxinfa/ToCut-Models

## Resumen

ToCut-Models no es un modelo de lenguaje único, sino un repositorio agregado de artefactos de inferencia empaquetados para la aplicación ToCut (autor `jackjiangxinfa`). Contiene redes de visión por computador, audio, voz y un generador de efectos de sonido, convertidas a formatos Core ML, ONNX, safetensors y GGUF para su ejecución local. El repositorio suma unos 4,4 GB y declara 198.144 parámetros en el campo de safetensors, un valor que corresponde a un artefacto concreto y no al conjunto.

El interés técnico reside en su función como colección de modelos de "digital human" y edición de vídeo: renderizador Ditto de Ant Group, landmarks de LivePortrait, detección facial YuNet de OpenCV Zoo, Face Landmarker de MediaPipe, segmentación de persona, estimación de pose, profundidad (Depth Anything V2 Small), separación de audio en 4 pistas, ASR zh-en, TTS y generación de efectos de sonido con Stable Audio 3 Small SFX. No incluye un LLM conversacional ni un pipeline de texto generativo.

La licencia es un agregado de licencias upstream: no existe una licencia única que cubra el repositorio. Cada subdirectorio y cada fichero en `licenses/` mantiene sus propios términos (Apache 2.0, MIT, CC-BY-4.0, Stability AI Community License, Gemma Terms of Use), lo que obliga a auditar caso por caso antes de cualquier uso comercial o redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Heterogénea: redes CNN/transformer para visión, ASR, TTS y audio; renderizador Ditto para talking-head |
| Parametros totales | 198.144 (campo safetensors del repo; no representa el conjunto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a la mayoría de artefactos) |
| Tipos de cuantizacion | FP16 (Core ML), cuantización de HuBERT, GGUF, ONNX; detalles por artefacto no disponibles |
| Idiomas soportados | zh-en en ASR; resto no disponible |
| Licencia | other (agregado: Apache 2.0, MIT, CC-BY-4.0, Stability AI Community, Gemma Terms) |
| Formato de pesos | Core ML, ONNX, safetensors, GGUF |
| Tamano del repositorio | 4,4 GB |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: redistribuye y convierte artefactos de terceros. Entre los componentes destacados figuran las redes ONNX originales de Ditto (Ant Group) para talking-head, el landmark 203 de LivePortrait, YuNet 2023 de OpenCV Zoo, Face Landmarker float16 v1 de Google MediaPipe, un HuBERT cuantizado de la distribución Voxta Ditto, Depth Anything V2 Small convertido a Core ML FP16 desde el repo de Apple, y Stable Audio 3 Small SFX bajo licencia de Stability AI. También incluye VAD, ASR zh-en, TTS, mejora y separación de audio en 4 pistas, detectores y embeddings faciales, segmentación de persona, pose corporal y de manos, detector de palmas y un modelo de "understanding" visual.

Las conversiones a Core ML y ONNX son obra del autor del repo ("ToCut conversions"), con avisos de procedencia y modificación en `licenses/`. No se documentan en la información disponible los volúmenes de entrenamiento, la composición de datasets ni procesos de RLHF/DPO, algo esperable al tratarse de artefactos ya entrenados por terceros.

## Capacidades

- Detección y landmarks faciales (203 puntos, YuNet, MediaPipe Face Landmarker).
- Embeddings faciales y segmentación de persona, incluyendo selfie multiclass.
- Detección de persona, pose corporal y pose de manos, más detector de palmas.
- Estimación de profundidad monocular con Depth Anything V2 Small.
- Talking-head / digital human mediante renderizador Ditto y encoder HuBERT cuantizado.
- VAD (detección de actividad de voz) y ASR para chino-inglés.
- TTS (incluye avisos de Ming TTS en MLX) y normalización de texto con WeTextProcessing.
- Mejora de audio y separación en 4 pistas.
- Generación de efectos de sonido con Stable Audio 3 Small SFX.
- No se documenta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Edición de vídeo con digital human: el renderizador Ditto y el encoder HuBERT permiten animar un rostro a partir de audio en local, útil para avatares en herramientas de creación de contenido.
- Sustitución de fondo y recorte automático: la segmentación de persona y selfie multiclass posibilitan matting en tiempo real en apps de edición o videollamada.
- Seguimiento de manos y cuerpo para efectos o filtros: pose corporal, pose de manos y detector de palmas sirven para AR, gestos y corrección de postura.
- Profundidad para desenfoque o 3D: Depth Anything V2 Small en Core ML permite generar mapas de profundidad en dispositivo para bokeh sintético o composición 3D.
- Transcripción zh-en con VAD: el par VAD+ASR encaja en subtitulado automático de vídeo para contenido bilingüe chino-inglés.
- Doblaje y locución: TTS más mejora de audio y separación de 4 pistas permiten aislar voces, limpiar ruido y generar narración.
- Efectos de sonido generativos: Stable Audio 3 Small SFX produce SFX a partir de texto para postproducción de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; el repo ocupa 4,4 GB en disco y los artefactos Core ML FP16 están pensados para ejecución en Apple Silicon (Neural Engine/GPU).
- GPU recomendadas: no disponible; los formatos Core ML apuntan a Apple Silicon (M1 en adelante); los ONNX/GGUF pueden ejecutarse en GPU NVIDIA o CPU.
- Cabe en GPU de consumo: probable para los artefactos individuales (Depth Anything V2 Small, YuNet, MediaPipe), pero no se documenta el consumo por componente.
- Opciones de despliegue: Core ML (Core ML Tools), ONNX Runtime, llama.cpp/Ollama para los GGUF; vLLM y TGI no aplican.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ToCut-Models | Colección de artefactos | 198.144 (campo safetensors) | no aplica | Agregado (other) | Hugging Face |
| Depth Anything V2 Small (Apple) | Profundidad | no disponible | no aplica | Apache 2.0 | Hugging Face |
| Ditto talking-head (Ant Group) | Digital human | no disponible | no aplica | Apache 2.0 | GitHub |
| MediaPipe Face Landmarker | Landmarks faciales | no disponible | no aplica | Apache 2.0 | Google |

La comparación directa con un LLM no procede: ToCut-Models es un paquete de modelos especializados, no un modelo generativo de texto.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- Licencia agregada: no existe una licencia única; cada artefacto arrastra sus términos (Apache 2.0, MIT, CC-BY-4.0, Stability AI Community License, Gemma Terms). El uso comercial exige revisar `licenses/` y cumplir la política de uso prohibido de Gemma.
- Los términos de Stability AI y Gemma obligan a propagar restricciones a terceros.
- El ASR solo cubre zh-en; el resto de idiomas no está documentado.
- Riesgo de sesgos y errores propio de cada modelo upstream (detección facial, ASR, TTS), no evaluado en este repo.
- Conversiones propias sin benchmarks publicados: el rendimiento real por plataforma no está verificado.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria.
- Fechas de creación y actualización en 2026, lo que conviene verificar antes de confiar en la vigencia del contenido.

## Enlaces

- Hugging Face: https://huggingface.co/jackjiangxinfa/ToCut-Models
- Ditto talking-head (Ant Group): https://github.com/antgroup/ditto-talkinghead
- Depth Anything V2 Small Core ML (Apple): https://huggingface.co/apple/coreml-depth-anything-v2-small
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy

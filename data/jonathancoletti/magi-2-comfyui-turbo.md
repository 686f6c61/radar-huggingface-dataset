# JonathanColetti/MAGI-2-ComfyUI-Turbo

## Resumen

MAGI-2-ComfyUI-Turbo es una versión podada y cuantizada del modelo de generación de vídeo con audio sincronizado MAGI-2, desarrollado originalmente por sand-ai. La ficha corresponde a un adaptador/checkpoint publicado por JonathanColetti que reduce el modelo original de 964 GB a 87 GB (un 91 % menos) partiendo de la versión QTIP de Alissonerdx (113 GB) y eliminando el 25 % de los expertos de la arquitectura MoE.

El objetivo es hacer viable la inferencia en una única GPU de consumo con 8 GB de VRAM, generando clips de 5 segundos a 640×352 en aproximadamente 5-8 minutos. La poda se realizó sin reentrenamiento: se registró la frecuencia de activación de los 147.456 expertos (separando imagen, audio y texto) y una búsqueda automática de 60 intentos seleccionó qué expertos eliminar, concentrando los recortes en las capas iniciales.

Es relevante ahora porque demuestra que modelos MoE de vídeo-audio de escala industrial pueden desplegarse en hardware doméstico mediante la combinación de cuantización agresiva (QTIP, ~2 bits por peso), destilación DMD2 para inferencia en pocos pasos y poda estructurada guiada por activaciones, manteniendo una calidad visual cercana a la versión de 113 GB según las métricas publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion con MoE (mezcla de expertos) y atencion dispersa (sparse attention); pipeline texto-a-video con audio sincronizado |
| Parametros totales | no disponible (el modelo base MAGI-2 contiene 147.456 expertos; el conteo total de parametros no se indica) |
| Parametros activos | no disponible (solo se indica que unos pocos expertos se activan a la vez) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QTIP (~2 bits por peso, heredado de la version base de 113 GB) |
| Idiomas soportados | no disponible |
| Licencia | magi-model-community-license (licencia de comunidad MAGI, uso no comercial) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MAGI-2 es un modelo MoE de difusión para generación de vídeo con audio sincronizado. La versión Turbo no introduce entrenamiento nuevo: parte del checkpoint MAGI-2-ComfyUI de Alissonerdx (113 GB, ya cuantizado con QTIP a ~2 bits por peso) y aplica una poda estructurada del 25 % de los expertos. El proceso, implementado en la herramienta Video-Model-Compressor, registra el uso de cada uno de los 147.456 expertos durante la generación de vídeo, desglosado por modalidad (imagen, sonido y texto), y emplea una búsqueda automática de 60 intentos para decidir qué expertos eliminar, con mayoría de recortes en las capas tempranas.

El pipeline completo incluye un codificador de texto Qwen3.5-27B (cuantizado W4A8, 18 GB), decodificadores de vídeo (TurboVAE de sand-ai y Wan2.2_VAE para imágenes de inicio), un decodificador de audio (EAR_VAE) y un LoRA de destilación DMD2 de 4-6 pasos que permite inferencia few-step. El modelo resultante pesa 87 GB en disco y, según el autor, se ejecuta en una GPU NVIDIA de 8 GB, con 32 GB de RAM de sistema y 115 GB de SSD libre (la descarga inicial es de unos 109 GB).

## Capacidades

- Generación de texto a vídeo (text-to-video) con audio sincronizado.
- Generación de imagen a vídeo (image-to-video) usando una imagen de inicio (codificador Wan2.2_VAE).
- Generación de referencia a vídeo (reference-to-video).
- Audio sincronizado con el vídeo generado, gestionado mediante EAR_VAE y estadísticas de latentes de audio.
- Inferencia few-step (4 a 6 pasos) gracias al LoRA de destilación DMD2.
- Ejecución en VRAM reducida (8 GB) mediante QTIP y poda de expertos.
- Integración con ComfyUI mediante nodos personalizados (Video-Model-Compressor y MAGI-2-ComfyUI).
- Decodificación de vista previa ligera (lighttaew2_2_v2) para inspección rápida.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; es un modelo generativo de vídeo.

## Casos de uso

- Generación de clips cortos en estaciones de trabajo domésticas: con 8 GB de VRAM se pueden producir vídeos de 5 segundos a 640×352 en 5-8 minutos, adecuado para prototipado creativo sin acceso a clústeres.
- Creación de contenido para redes sociales: clips breves con audio sincronizado generados localmente a partir de descripciones textuales, sin depender de servicios en la nube.
- Animar imágenes fijas: la modalidad image-to-video permite convertir ilustraciones o fotografías en clips con movimiento y sonido usando el codificador Wan2.2_VAE.
- Pruebas de concepto de publicidad y storyboards: generar variantes rápidas de escenas con sonido para validar ideas antes de una producción mayor.
- Investigación en compresión de modelos: el repositorio sirve como caso de estudio reproducible de poda de expertos guiada por activaciones combinada con QTIP.
- Integración en flujos ComfyUI: el workflow de plantilla (`magi2_lite25_t2v_8step`) permite encadenar el modelo con otros nodos de vídeo e imagen dentro del ecosistema ComfyUI.
- Educación y demostraciones: ejecutar un MoE de vídeo-audio de gran escala en hardware de consumo como ejemplo práctico de cuantización y poda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, VBench u otros) en la información disponible. El autor sí reporta métricas internas de fidelidad frente a la versión QTIP de 113 GB, evaluadas sobre 24 prompts aleatorios no vistos:

| Metrica (frente a la version de 113 GB) | Corte simple | Corte del autor |
|---|---:|---:|
| Cambio en la salida del modelo (menor es mejor) | 0,058 | 0,042 (27 % menos) |
| Prompts con menor cambio (de 24) | 0 | 24 |
| Imagen mas cercana a la version de 113 GB (de 24) | 8 | 16 |
| Similitud de audio (CLAP, 1,00 = identico) | 0,96 | 0,98 |

El autor indica que 23 de 24 resultados se consideran visualmente aceptables y advierte de que la calidad del habla empeora (la descripción se corta en la información disponible). No hay comparación con modelos de terceros.

## Requisitos de hardware

- VRAM: 8 GB en una única GPU NVIDIA (requisito indicado por el autor); el modelo ocupa 87 GB en disco y la descarga inicial es de unos 109 GB.
- RAM del sistema: 32 GB.
- Almacenamiento: 115 GB libres en SSD rápido.
- GPU recomendadas: el autor valida una GPU NVIDIA de 8 GB; no se especifican modelos concretos (no disponible).
- Cabe en GPU de consumo: sí, en tarjetas NVIDIA con 8 GB de VRAM (modelo concreto no indicado).
- Opciones de despliegue: ComfyUI mediante los nodos Video-Model-Compressor y MAGI-2-ComfyUI, con el script `setup_magi2_lite.py` (Linux probado; Windows dispone de `setup_magi2_lite.bat` pero no está probado). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: vídeo de 5 segundos a 640×352 en aproximadamente 5-8 minutos por generación en la GPU de 8 GB.

## Comparativa con modelos similares

| Modelo | Tamano | Hardware | Pasos / inferencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2 original (sand-ai) | 964 GB | 8 GPU de ~240 GB cada una (segun sand.ai) | no disponible | magi-model-community-license | no disponible |
| MAGI-2-ComfyUI (Alissonerdx, QTIP) | 113 GB | no disponible | no disponible | magi-model-community-license | Hugging Face |
| MAGI-2-ComfyUI-Turbo (esta version) | 87 GB | 1 GPU de 8 GB | few-step, 4-6 pasos (LoRA DMD2) | magi-model-community-license | Hugging Face, ComfyUI |

No se dispone de datos sobre otros modelos comparables de vídeo-audio MoE en la información proporcionada.

## Limitaciones y advertencias

- La calidad del habla empeora tras la poda, según la propia model card.
- La poda elimina el 25 % de los expertos sin reentrenamiento; la fidelidad a la versión de 113 GB es alta pero no exacta (cambio de salida de 0,042 sobre 24 prompts).
- Licencia magi-model-community-license restringida a uso no comercial, con Acceptable Use Policy.
- Prohibido usar el modelo o los vídeos generados para entrenar otros modelos de IA.
- Requiere ComfyUI y nodos personalizados; la instalación en Windows no está probada.
- Descarga inicial de ~109 GB y 115 GB de disco libre en SSD; el script admite reanudación pero el proceso puede fallar por espacio o falta de detección de ComfyUI.
- No se documentan idiomas soportados ni cobertura multilingüe del codificador de texto (Qwen3.5-27B) en el contexto del modelo.
- Riesgo de alucinación visual y de audio inherente a modelos de difusión no cuantificado en la información disponible.
- Rendimiento bajo: 5-8 minutos por clip de 5 s en 8 GB, no apto para cargas de producción de alta concurrencia.
- No se han publicado benchmarks estandarizados que permitan comparar objetivamente la calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JonathanColetti/MAGI-2-ComfyUI-Turbo
- Modelo base QTIP (Alissonerdx): https://huggingface.co/Alissonerdx/MAGI-2-ComfyUI
- Modelo original (sand-ai): https://huggingface.co/sand-ai/MAGI-2
- Repo de la herramienta de compresion: https://github.com/JonathanColetti/Video-Model-Compressor
- Nodos ComfyUI (Alissonerdx): https://github.com/alisson-anjos/MAGI-2-ComfyUI
- Text encoder Qwen3.5-27B: https://huggingface.co/Qwen/Qwen3.5-27B
- Decodificador TurboVAE: https://huggingface.co/sand-ai/MAGI-2-TurboVAED
- Codificador Wan2.2: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Decodificador de audio EAR_VAE: https://huggingface.co/earlab/EAR_VAE
- Autoencoders lightx2v: https://huggingface.co/lightx2v/Autoencoders
- Issues de instalacion: https://github.com/JonathanColetti/Video-Model-Compressor/issues

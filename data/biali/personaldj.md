# biali/PersonalDJ

## Resumen
PersonalDJ es un repositorio agregador de biali que empaqueta todos los ficheros de modelo (checkpoints) que la aplicación homónima necesita en una única instalación. No se trata de un modelo generativo propio, sino de un espejo de la carpeta `checkpoints/` con la misma estructura de subcarpetas por backend, de modo que un fichero en `<backend>/<ruta>` se monta como `/models` dentro del contenedor correspondiente. El repositorio tiene 312,4 GB y agrupa pesos y recursos heterogéneos: detectores faciales, fuentes tipográficas, modelos de generación de canciones, separadores de pistas, alineadores y transcripción de audio, modelos de texto a imagen y a vídeo, eliminación de fondos, generación de efectos de sonido y codificadores de texto asociados.

Los backends cubiertos son `app`, `studio`, `drawer` y `video`. Entre los componentes destacados están ACE-Step 1.5 (LM, DiTs, VAE y embeddings de texto en GGUF) para canciones, Demucs (htdemucs_ft y htdemucs) para separación de pistas, Whisper large-v3-turbo y el alineador MMS-300m para temporización de letras, FLUX.2 klein 4B en Q4_0 y Q8_0 con Qwen3-4B como codificador de texto, BiRefNet para eliminación de fondo, LTX-2.3 y LTX-2.5 (DiT destilado de 22B más IC-LoRAs de ingredientes y upscaler, en Q3_K_S GGUF, con Gemma 3 y Gemma 4 como codificadores de texto) y Stable Audio Open Small con T5-base para efectos de sonido.

Su relevancia actual es de operación: centraliza y fija las versiones exactas de una pipeline multimodal completa, lo que facilita despliegues reproducibles y auditar las licencias de cada fuente upstream. Al no ser un modelo monolítico, la evaluación de capacidades debe hacerse por componente y siempre remitiendo al proyecto upstream.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No aplica como modelo único: repositorio agregador con componentes heterogéneos (DiT, VAE, codificadores de texto tipo Gemma/Qwen/T5, CTC, U-Net tipo Demucs, Whisper, detectores faciales) |
| Parametros totales | no disponible (se desconoce el desglose por fichero; el repo ocupa 312,4 GB) |
| Parametros activos | no disponible (no es MoE identificado por el autor) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (Q3_K_S, Q4_0, Q8_0), safetensors, ONNX (según tags y listado), F16 en el DiT para fusión offline |
| Idiomas soportados | no disponible (Whisper large-v3-turbo y MMS-300m soportan multilingüismo en sus fuentes originales) |
| Licencia | other; cada modelo conserva su licencia upstream (ver secciones específicas de LTX-2.x Community License, Stability AI Community License y SIL OFL 1.1) |
| Formato de pesos | safetensors, GGUF, ONNX y otros artefactos propios de cada backend (VAE, tokenizers, conectores) |

## Arquitectura y entrenamiento
El repositorio no entrena ningún modelo: actúa como espejo de versiones fijadas de terceros. La estructura de carpetas determina qué componente se carga en cada backend: `app/face` contiene el detector de caras YuNet y el reconocedor SFace de `opencv_zoo`; `app/fonts` incluye Noto Sans CJK Bold bajo SIL OFL 1.1; `studio/acestep` aloja ACE-Step 1.5 (LM, DiTs, VAE y embebido de texto en GGUF); `studio/demucs` incluye htdemucs_ft, en cuatro ficheros, y la variante rápida htdemucs; `studio/whisper` reúne Whisper large-v3-turbo y MMS-300m CTC forced aligner para la temporización de letras.

`drawer` usa FLUX.2 klein 4B en GGUF (Q4_0 y Q8_0), un codificador Qwen3-4B en GGUF y VAE para `stable-diffusion.cpp`, además de BiRefNet para eliminar fondo. `video` reúne LTX-2.3 y LTX-2.5 (DiT destilado de 22B con IC-LoRA de ingredientes y upscaler en Q3_K_S GGUF, con Gemma 3 o Gemma 4 y conectores), Stable Audio Open Small y T5-base para efectos de sonido, Demucs para separar voces y Noto Sans CJK Bold para subtítulos. Existe además `video/ltx-2.3/merge`, destinado solo a fusión offline y nunca descargado automáticamente, que contiene el DiT F16 y los IC-LoRAs de origen. Las innovaciones relevantes provienen de los modelos upstream (destilación de DiT, fusión de IC-LoRAs, cuantización GGUF para inferencia local) y no de un entrenamiento propio.

## Capacidades
- Reconocimiento y verificación facial (YuNet y SFace) para comprobaciones de capturas.
- Generación de canciones con ACE-Step 1.5 (LM, DiTs, VAE, embedding de texto) en cuantización GGUF.
- Separación de pistas y extracción vocal con Demucs (htdemucs_ft y htdemucs).
- Transcripción de audio con Whisper large-v3-turbo y alineación forzada de letras con MMS-300m.
- Generación de imágenes con FLUX.2 klein 4B (GGUF) usando Qwen3-4B como codificador de texto y VAE.
- Eliminación de fondo con BiRefNet.
- Generación de vídeo con LTX-2.3 y LTX-2.5, incluyendo estilos opcionales mediante LoRA, escalado de imagen y soporte de audio/vídeo con VAE, vocoder y programador.
- Generación de efectos de sonido con Stable Audio Open Small y T5-base.
- Renderizado de subtítulos y texto con Noto Sans CJK Bold.
- Tool calling, agentes, razonamiento o matemáticas: no disponibles (no aplica al repositorio; dependería de los modelos de texto embebidos, como Qwen3-4B o Gemma 3/4, si se usan para ello).

## Casos de uso
- Despliegue reproducible de una pipeline multimodal local: el repositorio fija las versiones de cada componente y la estructura de `/models`, de modo que basta montar el directorio en el contenedor para tener detectores faciales, transcripción, generación de imagen y vídeo con las mismas dependencias.
- Producción musical asistida: ACE-Step 1.5 en GGUF permite generar canciones completas (LM, DiT, VAE) en local con cuantización; Demucs separa pistas para remezclas; Whisper y MMS-300m alinean letras.
- Creación de vídeo con audio: LTX-2.3 o 2.5 (DiT 22B en Q3_K_S) más Stable Audio Open Small para efectos de sonido y Demucs para quitar voces, integrado en un flujo de postproducción con LoRAs de estilo e ingresos de imagen (upscaler Pixel).
- Generación de imágenes con control de recursos: FLUX.2 klein 4B en Q4_0/Q8_0 mediante `stable-diffusion.cpp` reduce el requisito de memoria frente a F16 y cubre tareas de ilustración con codificador Qwen3-4B.
- Eliminación de fondos en lotes: BiRefNet aplicado sobre capturas o material de vídeo para composición, catalogación o generación de miniaturas.
- Verificación facial en una aplicación de identidad o control de calidad de fotos: YuNet detecta y SFace reconoce, ambos ligeros y bajo licencia de OpenCV Zoo.
- Localización y subtitulado de vídeo en CJK: Noto Sans CJK Bold para rótulos y Whisper para transcripción con MMS para temporización palabra a palabra.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM: no disponible de forma agregada; depende del componente ejecutado y de su cuantización. Como referencia del repo, el DiT de LTX-2.x de 22B se distribuye en Q3_K_S GGUF y el F16 solo para fusión offline; FLUX.2 klein 4B se ofrece en Q4_0 y Q8_0.
- GPU recomendadas: no disponible por componente en la información proporcionada. Por tamaño y cuantización, los componentes de 22B en Q3_K_S y los DiT grandes suelen requerir GPU de 24 GB o superior; los modelos pequeños (YuNet/SFace, Whisper large-v3-turbo, BiRefNet, FLUX.2 klein en Q4_0) son los candidatos a caber en tarjetas de consumo, aunque el repositorio no publica requisitos.
- Despliegue: contenedores por backend (`app`, `studio`, `drawer`, `video`) con `checkpoints/<backend>` montado en `/models`; GGUF para ACE-Step, FLUX.2 klein, Qwen3-4B, LTX-2.x (Q3_K_S) y otros; `stable-diffusion.cpp` para FLUX.2 klein; ONNX para componentes faciales. No se especifican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| biali/PersonalDJ | Repositorio agregado, 312,4 GB; varía por componente | no disponible | other, con licencias upstream | Hugging Face, espejo de checkpoints | Incluye pipeline completa (audio, imagen, vídeo, caras) |
| ACE-Step 1.5 (upstream) | no disponible | no disponible | la de ACE-Step | Hugging Face: ACE-Step | Solo generación de canciones |
| Lightricks/LTX-2.5 | 22B (DiT destilado) | no disponible | LTX-2.x Community License, licencia paga si ≥10 M$ de ingresos anuales | Hugging Face: Lightricks/LTX-2.5 | Solo vídeo; aquí se incluye con IC-LoRAs fusionados |
| black-forest-labs FLUX.2 klein 4B | 4B | no disponible | la de black-forest-labs | Hugging Face: black-forest-labs | Solo imagen; aquí en Q4_0/Q8_0 |

## Limitaciones y advertencias
- El repositorio no es un modelo único ni tiene parámetros, contexto o comportamiento propios: cualquier afirmación sobre su calidad depende del componente upstream concreto.
- Licencia `other`: cada modelo conserva su licencia upstream; hay que revisar las de LTX-2.x, Stable Audio Open Small y los detectores facetarios antes de uso comercial.
- LTX-2.5 está bajo LTX-2.x Community License y exige licencia de pago a empresas con 10 M$ o más de ingresos anuales.
- Stable Audio Open Small está bajo Stability AI Community License, con restricciones propias distintas de una licencia abierta pura.
- El repositorio arranca sin pipeline declarado y no hay idiomas ni resultados de benchmarks publicados; no se puede comparar rendimiento sin medir cada componente.
- Riesgo de alucinación: no disponible para el agregado; dependerá de Whisper, ACE-Step o los codificadores de texto en cada caso.
- El directorio `video/ltx-2.3/merge` se indica solo para fusión offline y no se descarga automáticamente; su uso exige gestionar manualmente pesos en F16.
- El repositorio ocupa 312,4 GB, por lo que requiere almacenamiento considerable y planificación de descarga selectiva por backend.

## Enlaces
- [Hugging Face: biali/PersonalDJ](https://huggingface.co/biali/PersonalDJ)
- [GitHub: biali/PersonalDJ](https://github.com/biali/PersonalDJ)
- [opencv/opencv_zoo](https://github.com/opencv/opencv_zoo)
- [notofonts/noto-cjk](https://github.com/notofonts/noto-cjk)
- [ACE-Step](https://huggingface.co/ACE-Step)
- [facebookresearch/demucs](https://github.com/facebookresearch/demucs)
- [openai/whisper-large-v3-turbo](https://huggingface.co/openai/whisper-large-v3-turbo)
- [MahmoudAshraf/mms-300m-1130-forced-aligner](https://huggingface.co/MahmoudAshraf/mms-300m-1130-forced-aligner)
- [black-forest-labs](https://huggingface.co/black-forest-labs)
- [Qwen](https://huggingface.co/Qwen)
- [ZhengPeng7/BiRefNet](https://huggingface.co/ZhengPeng7/BiRefNet)
- [Lightricks/LTX-2.3](https://huggingface.co/Lightricks/LTX-2.3)
- [PrunaAI/P-LTX-2.3-VAED](https://huggingface.co/PrunaAI/P-LTX-2.3-VAED)
- [vrgamedevgirl84](https://huggingface.co/vrgamedevgirl84)
- [Lightricks/LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5)
- [stabilityai/stable-audio-open-small](https://huggingface.co/stabilityai/stable-audio-open-small)
- [google-t5/t5-base](https://huggingface.co/google-t5/t5-base)

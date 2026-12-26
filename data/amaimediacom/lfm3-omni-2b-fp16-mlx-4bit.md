# AMAImediacom/LFM3-Omni-2B-FP16-MLX-4bit

## Resumen

LFM3-Omni-2B-FP16-MLX-4bit es una cuantización en 4 bits del modelo multimodal LiquidAI/LFM3-Omni-2B, empaquetada específicamente para Apple Silicon mediante MLX y Metal. No se trata de una cuantización genérica BF16: los pesos no cuantizados, escalas y sesgos se conservan en FP16, mientras que los pesos cuantizados emplean almacenamiento afín de 4 bits con group_size=128 y descomposición sobre la marcha en el runtime de MLX.

El paquete lo publica AMAImediacom (Ilia Bolotnikov) como parte de su plataforma NOESIS de doblaje automático multilingüe, con fecha de publicación el 22 de diciembre de 2026. Los autores originales del modelo son LiquidAI, y este repo deriva directamente del release upstream del 21 de octubre de 2026.

Su relevancia es práctica: permite ejecutar localmente en portátiles y equipos Mac con chip M-series (M1 y posteriores) un modelo de 2B parámetros aproximadamente con capacidad de audio/vídeo y visión, manteniendo la huella de memoria baja gracias a los 4 bits sin una degradación severa de calidad. El repo ocupa 2,0 GB (1,8 GB de carpeta) en un único shard de safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3OmniForConditionalGeneration (familia LFM3 Omni; transformer multimodal con códec de audio) |
| Parametros totales | no disponible (el nombre indica 2B, pero no está verificado en la información) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit afín, group_size=128; pesos no cuantizados en FP16 |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del repositorio original; ver fichero LICENSE) |
| Formato de pesos | safetensors (MLX), 819 tensores F16 y 154 tensores U32 |

## Arquitectura y entrenamiento

La arquitectura declarada es `Lfm3OmniForConditionalGeneration`, perteneciente a la familia LFM3 Omni de LiquidAI. El paquete incluye módulos de modelado específicos para variantes de omni-modal, visión (VL) y códec de audio (`modeling_lfm3_omni.py`, `modeling_lfm3_vl.py`, `modeling_liquid_codec.py`, además de procesadores de imagen, vídeo y audio). Los datos de entrenamiento, número de tokens, composición del dataset y si se aplicó RLHF o DPO no están disponibles en la información proporcionada.

La innovación técnica destacable de este repositorio no está en la arquitectura, sino en el esquema de cuantización: los tensores no cuantizados (escalas, sesgos y pesos restantes) se mantienen en FP16 donde la conversión upstream los dejaba en FP16, y los tensores cuantizados se almacenan en formato entero afín de 4 bits en grupos de 128, con descomposición on-the-fly en MLX/Metal. El `config.json` declara `dtype: float16` y cuantización 4-bit. El modelo requiere código personalizado (`custom_code`), por lo que es necesario cargar los módulos Python incluidos.

## Capacidades

- Generación de texto y razonamiento multimodal: al ser una variante Omni, el pipeline esperado cubre texto, imagen y vídeo (los ficheros `image_processing_lfm3_vl.py` y `video_processing_lfm3_vl.py` están presentes).
- Audio y voz: el paquete incluye `modeling_liquid_codec.py` y `feature_extraction_lfm3_omni.py`, lo que habilita tareas de audio y potencialmente TTS, según el autor.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponibles (los idiomas no están declarados).
- Capacidad especial: cuantización 4-bit con descomposición on-the-fly en MLX/Metal, orientada a inferencia local en Apple Silicon.

## Casos de uso

- Inferencia local en macOS con Apple Silicon: cargar el repositorio directamente con `mlx_lm` o el loader compatible de `mlx_audio` para ejecutar el modelo sin depender de la nube ni de conversiones adicionales (no requiere GGUF ni una segunda copia).
- Doblaje y traducción automática: el propio autor lo publica como parte de su plataforma NOESIS de doblaje multilingüe; el códec de audio y la variante Omni lo hacen adecuado para pipelines de voz-a-voz.
- Procesamiento de vídeo e imagen en el dispositivo: las utilidades de preprocesado de vídeo e imagen permiten construir aplicaciones de descripción de contenido o moderación visual sin GPU dedicada.
- Prototipado de asistentes de audio en portátil: para desarrolladores que trabajan en MacBooks M-series y necesitan un modelo multimodal razonablemente compacto (~2 GB de pesos) para demos y pruebas end-to-end.
- Evaluación de cuantizaciones para investigación: este repo sirve para comparar el impacto de 4-bit FP16-MLX frente al modelo upstream en tareas de audio y visión.
- Automatización editorial de subtítulos y transcripción: integrando el códec de audio y el modelo de generación en scripts Python de MLX para procesar lotes de contenido.
- Aplicaciones educativas o de accesibilidad offline: al ejecutarse sin conexión, es útil en entornos con restricciones de privacidad donde no se puede enviar audio/vídeo a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM / memoria unificada: el paquete ocupa 2,0 GB en disco y la carpeta 1,8 GB; la huella de memoria en inferencia será del orden de 2-3 GB en Apple Silicon (estimación a partir del tamaño del fichero, no de datos oficiales).
- GPU recomendadas: Apple Silicon con Metal (M1 Max y otras M-series según el autor). No hay soporte declarado para GPU NVIDIA o AMD con este paquete.
- ¿Cabe en consumer GPU? No aplica a GPU consumer de PC; está destinado a Macs con chip M1 o posterior, incluidos modelos con 8-16 GB de memoria unificada.
- Opciones de despliegue: `mlx_lm` (causal/translation) y `mlx_audio` o pipelines de audio compatibles con MLX; no se menciona GGUF, vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM3-Omni-2B-FP16-MLX-4bit (este repo) | ~2B (según nombre; no verificado) | no disponible | other (heredada) | Hugging Face, 55 descargas | Cuantización 4-bit MLX/FP16 para Apple Silicon |
| LiquidAI/LFM3-Omni-2B (upstream) | no disponible | no disponible | other | Hugging Face (repo original) | Versión original; requiere conversión o runtime diferente para MLX 4-bit |
| Otras cuantizaciones de LFM3-Omni | no disponible | no disponible | no disponible | no disponible | No hay datos en la información |

## Limitaciones y advertencias

- Licencia "other" heredada del repositorio original: deben revisarse los términos reales del fichero LICENSE antes de cualquier uso comercial; no hay confirmación explícita de permisos.
- Sesgos conocidos: no disponibles en la información.
- Riesgo de alucinación: no cuantificado; los modelos multimodales pueden generar descripciones inventadas, especialmente en audio/vídeo con poca señal.
- Idiomas y contexto no declarados: sin datos oficiales de longitud de contexto ni de idiomas soportados, por lo que conviene validar en producción.
- Parámetros no verificados: el recuento de parámetros proviene del nombre del modelo y no de una verificación oficial; no se deben inferir tamaños de pesos ni requisitos exactos de memoria a partir de él.
- Requiere código personalizado (`custom_code`): es necesario cargar los módulos Python incluidos (`configuration_lfm3_omni.py`, `modeling_lfm3_omni.py`, etc.) y un runtime MLX/Metal; no es un safetensors estándar usado con transformers directamente.
- Uso limitado a Apple Silicon: no hay soporte declarado para GPU NVIDIA/AMD, lo que limita su despliegue en clústeres convencionales.
- Repositorio de terceros: publicado por AMAImediacom, no por LiquidAI; el autor original retiene los derechos de los pesos y arquitectura, y la cuantización no está avalada oficialmente por el autor del modelo.
- Contenido de la model card con llamadas a donaciones y datos personales del autor: irrelevante para la evaluación técnica, pero conviene tenerlo presente al tratarse de un repo comunitario con 0 likes y 55 descargas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AMAImediacom/LFM3-Omni-2B-FP16-MLX-4bit
- Repositorio original: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Organización AMAImedia: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn del autor: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/AMAImediacom
- Boosty: https://boosty.to/amaimediacom
- DonationAlerts: https://www.donationalerts.com/r/djbionicl

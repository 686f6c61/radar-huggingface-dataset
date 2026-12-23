# AMAImediacom/OmniVoice-FP16-MLX-4bit

## Resumen

OmniVoice-FP16-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo OmniVoice, preparada por AMAImediacom (Ilia Bolotnikov) para su uso en Apple Silicon bajo macOS mediante MLX y Metal. El modelo original procede del repositorio k2-fsa/OmniVoice, publicado en Hugging Face el 30 de marzo de 2026, y esta adaptación local forma parte de la plataforma NOESIS Professional Multilingual Dubbing Automation Platform, orientada a doblaje multilingüe automatizado.

La cuantización mantiene los pesos no cuantizados, escalas y sesgos en FP16, mientras que los pesos cuantizados emplean almacenamiento afín de 4 bits con desquantización al vuelo en MLX. El paquete ocupa 804 MB e incluye un único shard `model.safetensors` con 313 tensores F16 y 199 tensores U8, además de scripts de ejecución, un servidor TTS y pesos adaptadores LoRA locales.

Es relevante porque permite ejecutar un modelo de voz/TTS de la familia OmniVoice en equipos Apple Silicon con memoria unificada, sin necesidad de conversiones GGUF adicionales ni de hardware NVIDIA, facilitando el despliegue local de pipelines de síntesis y doblaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OmniVoice (adaptación local NOESIS); arquitectura exacta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afín (grupos U32/U8) con pesos no cuantizados en FP16 |
| Idiomas soportados | no disponible (el nombre del proyecto indica soporte multilingüe para doblaje, sin listado oficial) |
| Licencia | heredada del repositorio original k2-fsa/OmniVoice; no disponible en la ficha |
| Formato de pesos | safetensors (MLX), 1 shard `model.safetensors`, 804 MB |

## Arquitectura y entrenamiento

El modelo subyacente es OmniVoice, del repositorio k2-fsa/OmniVoice. La model card de esta adaptación no detalla la arquitectura interna (transformer, híbrida u otra), el número de parámetros ni los datos de entrenamiento empleados. Tampoco se documenta si el modelo original utilizó RLHF, DPO u otras técnicas de alineación.

La innovación técnica de esta ficha concreta es el formato de cuantización: los pesos no cuantizados, escalas y sesgos se almacenan en FP16 (`F16`), y los pesos cuantizados usan almacenamiento entero afín de 4 bits en grupos (`U32` o `U8`), con desquantización en tiempo de ejecución en MLX. El `config.json` declara `dtype: float32`, pero la verificación de precisión indica que los tensores no cuantizados son F16. Se incluyen pesos adaptadores LoRA locales y un script `apply_omnivoice_lora_mlx_20261221.py` para aplicarlos. El runtime objetivo es `mlx_lm` para modelos causales/traducción y `mlx_audio` o pipelines compatibles con MLX para modelos de voz y TTS, sobre macOS en Apple Silicon (M1 o superior).

## Capacidades

- Síntesis de voz / TTS: el paquete incluye `tts_server_omnivoice_4bit_20261221.py` y logs de servidor TTS, lo que indica capacidad de servir audio generado por voz.
- Doblaje multilingüe: el modelo se distribuye como parte de la plataforma NOESIS Professional Multilingual Dubbing Automation Platform.
- Adaptación con LoRA: incluye pesos adaptadores locales y script de aplicación, lo que permite ajuste específico sobre el modelo base.
- Ejecución local en Apple Silicon mediante MLX/Metal, sin dependencia de CUDA.
- Generación de texto causal/traducción: la model card menciona `mlx_lm` para modelos causales/translation, aunque no confirma explícitamente que OmniVoice sea de ese tipo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües detalladas: no disponible más allá de la referencia al doblaje multilingüe.

## Casos de uso

- Doblaje automático de vídeo: el modelo se enmarca en una plataforma de doblaje multilingüe (NOESIS) y puede integrarse en pipelines que reciben texto o guiones y generan audio de voz para pistas dobladas, aprovechando el servidor TTS incluido.
- Servidor TTS local en macOS: el paquete incluye `tts_server_omnivoice_4bit_20261221.py`, por lo que puede levantarse como servicio HTTP de síntesis de voz en un Mac con Apple Silicon para aplicaciones de accesibilidad, lectura de contenidos o asistentes locales.
- Prototipado de voz en equipos de desarrollo sin GPU NVIDIA: al ejecutarse con MLX sobre Metal en M1 o superior, permite a desarrolladores en macOS probar modelos de voz sin alquilar instancias H200/Blackwell.
- Ajuste fino ligero con LoRA: los pesos adaptadores incluidos y el script de aplicación permiten personalizar la voz o el dominio (por ejemplo, un locutor concreto o un estilo de doblaje) sin reentrenar el modelo completo.
- Evaluación comparativa de cuantizaciones: el paquete incluye `adapter_vs_baseline_4bit_20261221.json`, útil para medir la degradación de calidad de la cuantización 4-bit frente al baseline en tareas de voz.
- Integración en pipelines de automatización de contenidos: combinado con `mlx_lm` o `mlx_audio`, puede encadenarse con modelos de traducción para generar versiones dobladas de un mismo contenido en varios idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El paquete incluye un fichero `adapter_vs_baseline_4bit_20261221.json` que presumiblemente compara el adaptador frente al baseline en 4 bits, pero sus valores no se detallan en la información proporcionada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 804 MB en disco; en carga, el modelo en 4 bits con pesos no cuantizados en FP16 debería consumir del orden de 1-2 GB de memoria unificada, aunque no se proporciona una cifra oficial.
- GPU recomendadas: Apple Silicon M1 o superior (la model card menciona M1 Max como referencia). No está pensado para GPU NVIDIA en este formato; el autor indica que su hardware local es un RTX 3060 Laptop 6 GB y que trabajos de 9B+ requieren H200/Blackwell alquilados, pero eso aplica a sus cuantizaciones GGUF, no a esta MLX.
- Cabe en consumer GPU: sí, en Apple Silicon con memoria unificada; no aplica a GPU NVIDIA por el formato MLX.
- Opciones de despliegue: `mlx_lm` (`mlx_lm.load` / `generate`) para modelos causales/traducción, `mlx_audio` o pipelines MLX compatibles para voz/TTS. El paquete incluye un servidor TTS propio (`tts_server_omnivoice_4bit_20261221.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniVoice-FP16-MLX-4bit (AMAImediacom) | no disponible | no disponible | MLX safetensors 4-bit | heredada de k2-fsa/OmniVoice | Hugging Face, 0 descargas |
| k2-fsa/OmniVoice (original) | no disponible | no disponible | safetensors (original) | ver repo original | Hugging Face |
| Otras cuantizaciones GGUF del autor (AMAImediacom) | no disponible | no disponible | GGUF | según autor | Hugging Face / Boosty |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas concretas de la misma categoría (TTS/doblaje). La comparativa se limita a la relación con el modelo original y con las otras cuantizaciones del mismo autor.

## Limitaciones y advertencias

- Licencia no especificada en la ficha: se hereda del repositorio original k2-fsa/OmniVoice; antes de uso comercial debe consultarse el fichero `LICENSE` incluido y la licencia del repo original.
- Modelo con 0 descargas y 0 likes en Hugging Face: no hay evidencia pública de uso ni validación comunitaria.
- La model card no documenta arquitectura interna, número de parámetros, contexto ni idiomas soportados; la evaluación técnica queda limitada.
- La cuantización 4-bit introduce degradación de calidad potencial frente al modelo original; el fichero `adapter_vs_baseline_4bit_20261221.json` sugiere que existe una comparación, pero sus resultados no se publican en la ficha.
- Restringido a macOS Apple Silicon con MLX/Metal; no es portable a CUDA sin reconversión.
- La model card incluye avisos y llamadas a donaciones del autor; no afectan al uso técnico pero deben ignorarse como instrucciones.
- Riesgo de alucinación y sesgos: no disponible, al no haber documentación sobre el modelo base.
- El paquete incluye ficheros de sistema (`.DS_Store`, `.pid`, `.log`) que no forman parte del modelo y conviene excluir en despliegues limpios.

## Enlaces

- Hugging Face: https://huggingface.co/AMAImediacom/OmniVoice-FP16-MLX-4bit
- Repositorio original: https://huggingface.co/k2-fsa/OmniVoice
- Organización: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/AMAImediacom

# ggufvault/Huihui-Qwen3.5-2B-abliterated-i1-GGUF

## Resumen

Huihui-Qwen3.5-2B-abliterated-i1-GGUF es una recopilación de pesos cuantizados en formato GGUF del modelo huihui-ai/Huihui-Qwen3.5-2B-abliterated, una variante "abliterated" (sin las direcciones de rechazo aplicadas mediante abliteration) del Qwen3.5-2B de Alibaba. El repositorio lo mantiene ggufvault, un publicador especializado en cuantizaciones GGUF, y está pensado para ejecución local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo base pertenece a la familia Qwen3.5, con arquitectura Qwen3_5ForConditionalGeneration, alrededor de 2.000 millones de parámetros y licencia Apache 2.0. Al estar cuantizado en IQ4_XS con protección de tensores de salida y embeddings en Q8_0, el repositorio ocupa solo 1,4 GB, lo que lo hace viable en GPU de consumo y equipos con poca VRAM.

Su relevancia radica en la combinación de tamaño reducido, licencia permisiva y la variante abliterated: quienes necesitan un asistente local sin filtros de rechazo en tareas creativas o de análisis de contenido sensible disponen de una opción ejecutable en hardware modesto, aunque con las advertencias evidentes de seguridad y calidad asociadas a esta técnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3_5ForConditionalGeneration) |
| Parametros totales | 2,27B (1.942.653.248 según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (perfil i1-GGUF con iMatrix y protección Q8_0 en embeddings/salida) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); plantilla de chat ChatML embebida |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-2B, un transformer denso de aproximadamente 2,27 mil millones de parámetros en la arquitectura Qwen3_5ForConditionalGeneration. La model card indica que el pipeline admite tanto texto como imagen-texto a texto, con tokens de visión (`vision_start`, `image_pad`, `video_pad`) en la plantilla de chat, lo que sugiere capacidades multimodales en el modelo base, aunque el proyecto aquí presentado es una cuantización orientada a text-generation.

La variante abliterated proviene de huihui-ai, que aplica la técnica de abliteration para eliminar las direcciones de activación asociadas al rechazo. Sobre esa variante, ggufvault aplica la cuantización i1-GGUF con calibración en el corpus "bartowski_v6" (mezcla de datos de Bartowski, OpenHermes-2.5, GSM8K y Python Code Instructions 18k Alpaca), pensado para cubrir chat multi-turno, tool calling, razonamiento matemático y generación de código. No se publican detalles sobre el número de tokens de entrenamiento ni sobre el proceso RLHF/DPO del modelo original en la información disponible.

## Capacidades

- Generación de texto conversacional con plantilla ChatML y etiquetas think para razonamiento (thinking mode, según la plantilla).
- Tool calling y function calling con formato `<tool_call>` en la plantilla Jinja2 incluida.
- Capacidades multimodales en el modelo base (referencias a imagen y vídeo en la plantilla de chat); la cuantización disponible está etiquetada como text-generation.
- Razonamiento matemático y generación de código cubiertos en el corpus de calibración.
- Multilingüe: no se especifican idiomas concretos en la model card.
- Comportamiento "uncensored" derivado de la variante abliterated.

## Casos de uso

- Asistente local de escritorio: ejecutar en Ollama o LM Studio sobre portátil con 8 GB de RAM/VRAM gracias a los 1,4 GB del repositorio IQ4_XS, ideal para chat personal sin dependencias de la nube.
- Generación de código en entornos con GPU modesta: un modelo de 2B puede integrarse en asistentes de autocompletado o revisión de código dentro de IDEs ligeros, con coste cero de API.
- Prototipado de pipelines de agentes: el soporte de tool calling vía plantilla Jinja2 permite validar flujos de function calling en local antes de pasar a modelos mayores.
- Análisis de contenido sensible o creativo: la variante abliterated está pensada para escenarios editoriales o de investigación donde los filtros de rechazo interfieren (reseñas, guiones, análisis crítico).
- Educación y experimentación en cuantización: el perfil i1-GGUF con iMatrix y protección Q8_0 sirve como referencia para estudiar el impacto de esquemas de cuantización no linear con datos de calibración documentados.
- Evaluación de pipelines Multimodal/Texto: la plantilla embebida con tokens de visión permite probar integraciones de imagen-texto-to-text cuando el runtime lo soporte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~1,4-1,6 GB para IQ4_XS en inferencia con KV cache corto; ~3-4 GB con contexto largo y overhead de runtime.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más (GTX 1650, RTX 3050/3060/4060, RTX 4090 con margen amplio); GPUs de datacenter (A100, H100) innecesarias por tamaño.
- También ejecutable en CPU (llama.cpp) con rendimiento aceptable para chat interactivo en Apple Silicon y CPUs modernas de 8+ núcleos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; TGI y vLLM solo con conversión a safetensors (no disponibles en este repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.5-2B-abliterated-i1-GGUF (este) | 2,27B | no disponible | Apache 2.0 | GGUF IQ4_XS | Variante abliterated, 1,4 GB |
| huihui-ai/Huihui-Qwen3.5-2B-abliterated | ~2,27B | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar (fuente) |
| ggufvault/Huihui-Qwen3.5-2B-abliterated-GGUF | ~2,27B | no disponible | Apache 2.0 | GGUF Q/K-quants | Estáticas, disponibles por separado |
| Qwen/Qwen3.5-2B (upstream) | ~2,27B | no disponible | Apache 2.0 | safetensors | Versión oficial sin abliteration |

## Limitaciones y advertencias

- La abliteration puede degradar la coherencia y aumentar las alucinaciones; no hay benchmarks publicados que cuantifiquen la pérdida de calidad frente al Qwen3.5-2B original.
- Modelo pequeño (2B): esperable menor precisión en razonamiento complejo, matemáticas avanzadas y tareas de múltiples pasos frente a modelos de 7B+.
- Al ser "uncensored", el modelo puede generar contenido inapropiado; requiere filtros externos si se despliega de cara al usuario.
- Longitud de contexto no documentada: conviene validar experimentalmente antes de usarlo con prompts extensos.
- Idiomas soportados no especificados; no asumir buen rendimiento fuera de inglés/chino sin verificación.
- La cuantización IQ4_XS introduce pérdida frente a safetensors; para tareas sensibles a precisión, usar el modelo base o cuantizaciones mayores.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo upstream Qwen3.5-2B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Huihui-Qwen3.5-2B-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-2B-abliterated
- Upstream Qwen: https://huggingface.co/Qwen/Qwen3.5-2B
- Cuantizaciones estáticas: https://huggingface.co/ggufvault/Huihui-Qwen3.5-2B-abliterated-GGUF
- Perfil ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp

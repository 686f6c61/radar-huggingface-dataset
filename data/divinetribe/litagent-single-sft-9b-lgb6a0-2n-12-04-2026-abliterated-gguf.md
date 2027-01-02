# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-GGUF

## Resumen
LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-GGUF es una version cuantizada en GGUF del modelo multimodal de allenai `LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026`, distribuida por el usuario divinetribe bajo el formato de llama.cpp y con el comportamiento de rechazo reducido mediante ablacion direccional ("abliterated"). El modelo base pertenece a la familia LitAgent de allenai y emplea la arquitectura `Qwen3_5ForConditionalGeneration`, con 9.197.093.888 parametros segun los metadatos del Hub y tarea declarada de `image-text-to-text`, por lo que combina generacion de texto con capacidades de vision.

La relevancia de esta publicacion es practica: empaqueta el modelo en cuantizaciones Q4_K_M, Q5_K_M, Q6_K y Q8_0, con un archivo proyector `mmproj` separado para la vision, de modo que el modelo completo de 9.7B puede ejecutarse localmente en Windows, Linux y macOS sobre CUDA, ROCm, Vulkan, Metal o incluso CPU con llama.cpp, Ollama, LM Studio, Jan o koboldcpp. El repositorio acumula unas 5.727 descargas en el Hub y un tamano total de 30,8 GB.

El acabado "abliterated" elimina una direccion unica de rechazo medida en la capa 21 de 32, lo que reduce las negativas a responder incluso en consultas legales o potencialmente sensibles. Es un modelo pensado para despliegue local y uso conversacional, con la advertencia de que el filtrado de seguridad queda atenuado y el juicio propio del modelo no esta garantizado.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer multimodal con torre de vision y capas de atencion lineal, segun la descripcion de la ablacion sobre "attention and linear-attention output projections") |
| Parametros totales | 9.197.093.888 (metadatos del Hub); 9,7B segun la model card |
| Parametros activos | No es MoE (no se indica en la documentacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (ademas existe una variante MLX 4-bit en otro repositorio del mismo autor) |
| Idiomas soportados | No disponible |
| Licencia | other (heredada del modelo base de allenai) |
| Formato de pesos | GGUF (con archivo proyector de vision `mmproj-...-F16.gguf`) |

## Arquitectura y entrenamiento
El modelo base es `allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026`, una arquitectura `Qwen3_5ForConditionalGeneration` con 9,7B parametros que integra un codificador de vision junto a un decodificador de lenguaje de tipo transformer con capas de atencion completa y capas de atencion lineal (se deduce de la mencion explicita a "attention and linear-attention output projections" en la descripcion del proceso de ablacion). El sufijo "SFT" indica que el checkpoint base fue ajustado con supervision, aunque los datos y la metologia de entrenamiento no se detallan en la model card.

La transformacion aplicada por divinetribe se limita a una ablacion direccional de rango 1: se midio un subespacio de rechazo en la capa 21 de 32 usando 38 prompts daninos y 38 inofensivos con el bloque `think` cerrado, y se proyecto fuera de los token embeddings y de todos los tensores que escriben en el flujo residual, incluidas las proyecciones de salida de atencion, de atencion lineal y las proyecciones down de MLP/expertos (65 tensores en total). La capa y el rango se eligieron mediante barridos de ablacion sobre la parte media de la red. No hay fine-tuning adicional ni datos extra, y la torre de vision permanece identica byte a byte al original. No se documentan datos de RLHF ni DPO.

## Capacidades
- Generacion de texto conversacional en formato image-text-to-text, con soporte multimodal de vision mediante un proyector separado.
- Comprension y descripcion de imagenes (la model card indica que el archivo `mmproj` F16 es necesario junto al modelo y que Ollama y LM Studio lo descargan automaticamente).
- Conversacion multi-turno (el repo esta etiquetado como `conversational`).
- Compatibilidad con `endpoints_compatible` del Hub, lo que permite usarlo a traves de la API de Inference Endpoints.
- Ejecucion en llama.cpp de forma nativa, con soporte en Ollama, LM Studio, Jan y koboldcpp.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, audio ni codigo especializado en la informacion disponible.

## Casos de uso
- Asistente local con vision: util para describir o analizar capturas de pantalla, documentos escaneados o fotos en un entorno sin conexion, gracias a la cuantizacion Q4_K_M de 5,8 GB y al archivo proyector que se carga automaticamente en LM Studio u Ollama.
- Chat de atencion al cliente con privacidad: al ejecutarse en CPU o en una GPU consumer de 16 GB (Q4/Q5/Q6) no envia datos a terceros, lo que resulta adecuado para entornos con regulacion de datos.
- Analisis de imagenes en flujos offline (Mac o equipos sin CUDA): el modelo funciona sobre Metal, Vulkan o CPU, lo que permite usar la torre de vision en estaciones sin GPU dedicada.
- Prototipos de investigacion sobre seguridad: el acabado abliterated permite analizar comportamientos de rechazo y derivas de seguridad al eliminar selectivamente una direccion en la capa 21.
- Evaluacion de modelos multimodales de tamano medio: 9,7B con vision es un punto intermedio razonable para comparar con alternativas similares antes de invertir en modelos mayores.
- Despliegue en entornos con restricciones de licencia permisiva: aunque la licencia es "other", se puede auditar el archivo `LICENSE` del base de allenai antes de integrarlo en productos.
- Generacion de texto en aplicaciones con interfaz tipo OpenAI: `llama-server` expone una API compatible con endpoints, lo que simplifica la integracion en aplicaciones existentes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

La model card si reporta pruebas informales: en un Apple M5, las cuatro cuantizaciones pasan el test "17x23" y la prueba de imagen, con tasas de generacion de 86,2 tok/s (Q4_K_M), 79,6 tok/s (Q5_K_M), 71,8 tok/s (Q6_K) y 59,0 tok/s (Q8_0). Tambien menciona un test de rechazo con 12 preguntas legales que los modelos sobreprotectores suelen rechazar, aunque el resultado detallado aparece truncado en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada: Q4_K_M ~8 GB con 16 GB recomendados en la tabla del autor; Q5_K_M ~9 GB (16 GB); Q6_K ~10 GB (16 GB); Q8_0 ~12 GB (24 GB).
- GPU recomendadas: para Q8_0 se sugiere tarjeta con 24 GB de VRAM (equivalente a RTX 4090/3090 o superior); las variantes Q4-K/Q5/Q6 caben en una RTX 4080/4090 de 16 GB.
- Cabe en GPU consumer: si, siempre que se elija la cuantizacion adecuada; Q4_K_M cabe en tarjetas de 8-12 GB con margen limitado.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (`ollama run hf.co/divinetribe/...`), LM Studio, Jan, koboldcpp, y la variante oficial MLX 4-bit del mismo autor para Apple Silicon.
- Backends: CUDA, ROCm, Vulkan, Metal y CPU.
- Latencia/throughput: en Apple M5, entre 59 y 86 tok/s segun cuantizacion (ver seccion de benchmarks). No hay mediciones para GPU Nvidia/AMD.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LitAgent-Single-SFT-9B-abliterated-GGUF (este) | 9,2B (9,7B en model card) | No disponible | Si | other | Hugging Face, descargas via llama.cpp/Ollama |
| Modelo base `allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026` | 9,2B | No disponible | Si | other | Hugging Face |
| Variante MLX 4-bit del mismo autor | 9,2B | No disponible | Si | other | Hugging Face |
| LiteLLM/Llama 3.1 8B (referencia) | 8B | Hasta 128k en Llama 3.1 | No | Llama 3.1 Community License | Muy amplia |

No se dispone de datos de benchmarks publicados para establecer comparaciones de rendimiento concreto. La principal diferencia respecto a otros modelos multimodal/9B es el proceso de abliteration y la disponibilidad en GGUF de llama.cpp; el modelo base conserva los filtros de seguridad originales del autor.

## Limitaciones y advertencias
- El proceso de abliteration elimina parcialmente la direccion de rechazo en la capa 21, pero el autor advierte de que "las negativas se reducen, no desaparecen" y que el juicio propio del modelo es mas debil; el usuario es responsable del uso.
- El modelo no filtra contenido sensible de forma fiable; no es adecuado para aplicaciones donde se exija moderacion automatica robusta sin capa adicional de seguridad.
- La torre de vision no ha sido modificada; las capacidades visuales se limitan a lo que soporte el modelo base, que no se detalla en la documentacion.
- La licencia es "other" y hereda las restricciones del modelo base de allenai; debe revisarse el archivo `LICENSE` antes de uso comercial.
- No se indica la longitud de contexto, los idiomas soportados ni la arquitectura completa en la model card; no es posible garantizar capacidades multilingues mas alla del modelo base.
- Los demas detalles de entrenamiento (datos, tokens, RLHF/DPO) no estan disponibles.
- Para usar vision en llama.cpp es obligatorio cargar el archivo `mmproj-...-F16.gguf` con `--mmproj`; sin el, el modelo solo funciona como texto.
- Q8_0 requiere 24 GB de VRAM para un rendimiento comodo; en GPUs menores hay que recurrir a Q4_K_M/Q5_K_M/Q6_K.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-GGUF
- Modelo base: https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026
- Variante MLX 4-bit: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-4bit-mlx
- Coleccion "Run it local: Mac and PC models": https://huggingface.co/collections/divinetribe/run-it-local-mac-and-pc-models-6b3810149dfd3316af66337a
- GitHub del autor: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Archivo de cuantizacion Q4_K_M: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-GGUF/resolve/main/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-Q4_K_M.gguf
- Archivo de cuantizacion Q8_0: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-GGUF/resolve/main/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-Q8_0.gguf
- Referencia metodologica de abliteration: Arditi et al., "Refusal in Language Models Is Mediated by a Single Direction" (enlace no incluido en la informacion proporcionada)

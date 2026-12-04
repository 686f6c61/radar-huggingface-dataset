# halt95/ThinkingCap-Qwen3.8-27B-W4A16-Merlin

## Resumen

ThinkingCap-Qwen3.8-27B-W4A16-Merlin es una cuantizacion de 4 bits del modelo ThinkingCap-Qwen3.8-27B de BottleCap AI, que a su vez es un fine-tune de Qwen3.8-27B de Alibaba. El checkpoint lo publica el usuario halt95 y esta disenado para ejecutarse en GPUs de consumo de 24 GB (RTX 3090, arquitectura Ampere), preservando la ventana de contexto completa de 262.144 tokens. El modelo pesa unos 16 GiB en disco, lo que permite servir la ventana completa en dos o cuatro tarjetas de 24 GB.

La relevancia de esta ficha esta en su naturaleza hibrida: combina atencion con compuertas (gated attention) en 16 capas con Gated DeltaNet en 48 capas, mas una cabeza MTP (multi-token prediction) para decodificacion especulativa y una cache KV en FP8. El resultado es un modelo de 27.356 millones de parametros que razona con menos tokens que el modelo base y que puede servirse con el motor Merlin, un fork de vLLM 0.33.0 optimizado para Ampere y Ada.

El modelo admite entrada imagen-texto (pipeline image-text-to-text), lo que anade vision a las capacidades de razonamiento y generacion de codigo. Su licencia PolyForm Small Business 1.0.0 no es Apache-2.0: restringe el uso comercial a pequenas empresas, un punto critico antes de desplegarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 16 capas de atencion con compuertas + 48 capas Gated DeltaNet, con cabeza MTP y torre de vision |
| Parametros totales | 27.356.728.560 (~27,36 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | W4A16 (AWQ INT4 asimetrico, grupo 128) en atencion, Gated DeltaNet y feed-forward; lm_head y MTP en INT4 GPTQ; torre de vision y embeddings en BF16; cache KV en FP8 E4M3 |
| Idiomas soportados | en (ingles) |
| Licencia | PolyForm Small Business 1.0.0 (no es Apache-2.0) |
| Formato de pesos | safetensors (model.safetensors, model-mtp.safetensors, kv_scales.safetensors) |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido de 64 capas: 16 capas de atencion con compuertas y 48 capas Gated DeltaNet, una variante de atencion lineal con estado recurrente. Esta combinacion reduce el coste de atencion en contextos largos y explica que el modelo pueda sostener 262.144 tokens de contexto con una cache KV en FP8 de apenas unos pocos GB. El checkpoint incluye una cabeza MTP (multi-token prediction) que actua como borrador para decodificacion especulativa, acelerando la generacion. La torre de vision y los embeddings se mantienen en BF16 para preservar la calidad multimodal.

Sobre el entrenamiento no hay datos en la informacion disponible: no se detalla el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. El modelo base ThinkingCap-Qwen3.8-27B se describe como un fine-tune de Qwen3.8-27B que "razona en menos tokens", lo que sugiere un ajuste orientado a eficiencia de razonamiento, pero sin cifras publicadas. La cuantizacion se realizo con la receta de AWQ del autor philbert, con grupo 128 y escalas estaticas por capa para la cache KV en FP8, reutilizadas del build de Qwen3.8-27B porque los maximos de activacion de ThinkingCap encajan en ellas.

## Capacidades

- Generacion de texto y razonamiento con modo thinking (etiquetas think), con esfuerzo configurable (por defecto "medium" en el servidor).
- Generacion de codigo y matematicas, heredadas del linaje Qwen3.8.
- Vision: pipeline image-text-to-text, con torre de vision en BF16 que procesa imagenes junto a texto.
- Decodificacion especulativa mediante cabeza MTP, que acelera la inferencia.
- Contexto largo de 262.144 tokens, con cache KV en FP8 que permite mantener varias sesiones simultaneas en VRAM.
- Soporte multilingue limitado al ingles segun la model card (no se declaran otros idiomas).
- Servicio multiagente: la model card reporta 8 conversaciones simultaneas de 16K tokens con seguimientos de 512 tokens.
- No se documenta tool calling ni function calling en la informacion disponible.

## Casos de uso

- Analisis de documentos largos: el modelo puede ingerir hasta 262.144 tokens en una sola pasada, adecuado para revisar contratos, informes o bases de codigo completas sin fragmentar el contexto.
- Generacion de codigo en produccion: con 27B parametros y cuantizacion W4A16, puede desplegarse en dos RTX 3090 y servir autocompletado o generacion de funciones en pipelines internos, aunque la licencia limita el uso comercial a pequenas empresas.
- Razonamiento con menos tokens: el ajuste ThinkingCap reduce la longitud de las cadenas de razonamiento, lo que abarata el coste por consulta en tareas de analisis y respuesta.
- Atencion al cliente multimodal: al aceptar imagen-texto, puede procesar capturas de pantalla o fotos de productos junto a la consulta del usuario en conversaciones multi-turno.
- Procesamiento por lotes de imagenes y texto: la torre de vision en BF16 permite clasificar o describir lotes de imagenes con contexto textual asociado, por ejemplo en catalogacion de inventario.
- Servicio multiagente en una sola maquina: con cuatro RTX 3090 la model card reporta un pool KV de 2.012.105 tokens y 997 tok/s agregados para 8 agentes, util para orquestar agentes concurrentes en local.
- Investigacion en eficiencia de inferencia: la combinacion de Gated DeltaNet, MTP y cache FP8 lo convierte en un banco de pruebas para estudiar decodificacion especulativa y atencion lineal en hardware Ampere.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K). Si incluye metricas de rendimiento de inferencia medidas con Merlin 3.0.2.2 sobre 4x RTX 3090 sin NVLink a 220W:

| Metrica | Valor |
|---|---|
| Pool KV en VRAM (4 tarjetas) | 2.012.105 tokens |
| Sesiones de 262K simultaneas (4 tarjetas) | 7 |
| Agentes simultaneos (8 conversaciones de 16K + seguimientos de 512) | 997 tok/s agregados |
| Decodificacion a 262K (1 stream, thinking on) | 274 tok/s (mediana de 3 envios: 265,2-276,0 tok/s) |
| Prefill de prompt de 101.845 tokens | 3.025 tok/s |
| Tamano del checkpoint | 16 GiB |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 16 GiB de pesos; con cache KV FP8, la ventana completa de 262K requiere dos o cuatro GPUs de 24 GB. La model card menciona un perfil de una sola tarjeta, pero no ejecutado con ThinkingCap.
- GPUs recomendadas: RTX 3090 (Ampere, sm86) como plataforma de referencia; los perfiles para Ada estan en pruebas o sin probar. No se documentan A100 ni H100.
- Cabe en GPU de consumo: si, en 2 o 4 RTX 3090 de 24 GB; una sola tarjeta no se valida para el contexto completo.
- Despliegue: motor Merlin 3.0.2.4 (fork de vLLM 0.33.0 optimizado para Ampere y Ada). No se mencionan llama.cpp, Ollama ni TGI; el formato compressed-tensors y la cache FP8 estan pensados para vLLM/Merlin.
- Latencia y throughput: 274 tok/s de decodificacion a 262K y 3.025 tok/s de prefill en un prompt de 100K, medidos en 4x RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen3.8-27B-W4A16-Merlin | 27,36B | 262.144 | W4A16 + KV FP8 | PolyForm Small Business 1.0.0 | Hugging Face, motor Merlin |
| bottlecapai/ThinkingCap-Qwen3.8-27B (base) | 27B (no disponible el detalle) | no disponible | BF16 presumiblemente | no disponible | Hugging Face |
| halt95/Qwen3.8-27B-W4A16-Merlin | 27B (no disponible el detalle) | no disponible | W4A16 + KV FP8 | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia PolyForm Small Business 1.0.0: no es Apache-2.0; el uso comercial esta restringido a pequenas empresas. Revisar el archivo LICENSE antes de cualquier despliegue productivo.
- Solo ingles declarado: no hay soporte multilingue documentado, lo que limita su uso en castellano u otros idiomas.
- Riesgo de alucinacion: inherente a los modelos generativos; no se publican evaluaciones de fidelidad.
- Sin datos de entrenamiento ni de alineacion: no se puede evaluar el sesgo ni la composicion del dataset.
- Hardware restringido: los perfiles estan medidos en Ampere (RTX 3090); Ada esta en pruebas y A100/H100 no se documentan.
- Dependencia del motor Merlin: el checkpoint esta pensado para un fork especifico de vLLM 0.33.0; otros motores pueden no soportar la cache KV FP8 ni la cabeza MTP.
- Las cifras de rendimiento provienen de Merlin 3.0.2.2 y se arrastran sin re-medir en 3.0.2.4; el dato de 997 tok/s agregados se calcula en una ventana de solapamiento inferior a 5 s y debe leerse con cautela.
- No se documenta tool calling ni function calling, lo que limita su uso en pipelines de agentes con herramientas externas.

## Enlaces

- Hugging Face: https://huggingface.co/halt95/ThinkingCap-Qwen3.8-27B-W4A16-Merlin
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-27B
- Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Build equivalente de Qwen3.8-27B: https://huggingface.co/halt95/Qwen3.8-27B-W4A16-Merlin
- Motor Merlin: https://github.com/halt95/merlin-engine
- Bench card 2026-11-21: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.4/models/thinkingcap/benchmarks/2026-11-21/BENCH-CARD.md
- Bench card 2026-11-12: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.4/models/thinkingcap/benchmarks/2026-11-12/BENCH-CARD.md
- Plantilla de chat corregida: https://huggingface.co/froggeric/Qwen-Fixed-C
- Discord del autor: https://discord.gg/jVDYAwdGzt
- Ko-fi del autor: https://ko-fi.com/halt95

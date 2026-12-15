# kingjones777/LFM2.5-8B-A1B-ROCmFP4-LEAN-GGUF

## Resumen

LFM2.5-8B-A1B-ROCmFP4-LEAN-GGUF es una cuantización de 4 bits en formato ROCmFP4 del modelo LiquidAI/LFM2.5-8B-A1B, publicada por el usuario kingjones777. El modelo base pertenece a la familia LFM2.5 de Liquid AI, con arquitectura `lfm2moe` (mezcla de expertos) y 8.467.856.832 parámetros totales según los metadatos del Hub. Esta build está orientada específicamente al hardware AMD Strix Halo (Ryzen AI Max+ 395, Radeon 8060S, gfx1151) y requiere el fork ROCmFPX de llama.cpp, ya que el formato ROCmFP4 no existe en llama.cpp estándar.

La relevancia de esta ficha radica en que es la primera cuantización ROCmFP4 publicada de un checkpoint LFM2.5, con mediciones de rendimiento concretas sobre hardware AMD consumer de gama alta con memoria unificada. El autor reporta 147,1 tok/s de generación y 3732,2 tok/s de procesamiento de prompt en un Ryzen AI Max+ 395 con 128 GB de memoria unificada, con un contexto cargado de 128.000 tokens. El repositorio ocupa 4,8 GB y el archivo GGUF pesa 4.809.862.624 bytes (4,48 GiB).

La ficha cubre tanto las especificaciones de la cuantización como las características heredadas del modelo base, señalando explícitamente qué datos no están disponibles en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `lfm2moe` (mezcla de expertos, según metadatos del GGUF) |
| Parámetros totales | 8.467.856.832 |
| Parámetros activos | no disponible |
| Longitud de contexto | 128.000 tokens (según la model card) |
| Tipos de cuantización | ROCmFP4 (132 tensores), F32 (123 tensores), Q5_K (1 tensor, embedding) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (ftype 101, `Q4_0_ROCMFP4_LEAN`) |
| Tamaño del archivo | 4.809.862.624 bytes (4,48 GiB) |
| Número de tensores | 256 |
| Modelo base | LiquidAI/LFM2.5-8B-A1B |
| Librería | gguf |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base LFM2.5-8B-A1B emplea la arquitectura `lfm2moe`, una mezcla de expertos. La model card de esta cuantización no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; esos datos no están disponibles en la información proporcionada. La cuantización conserva la proyección de salida atada a `token_embd.weight` (no existe un `output.weight` separado), lo que según el autor elimina la necesidad de proteger una matriz de salida independiente.

La innovación técnica destacable de esta build es el formato ROCmFP4, un formato de tensor en tiempo de ejecución que solo existe en el fork ROCmFPX de llama.cpp. La variante LEAN (ftype 101) se diferencia de la variante COHERENT (ftype 102) únicamente en el tipo del token embedding: Q5_K para LEAN y Q6_K para COHERENT; el resto de tensores son idénticos. El autor también documenta que la decodificación especulativa DSpark de LiquidAI resulta contraproducente en este hardware: con `--spec-type draft-dspark --spec-draft-n-max 8` la generación cae de 137,3 tok/s a 85,1 tok/s (−38,0%), con una longitud media aceptada de 2,71 sobre un bloque de 9. Las causas identificadas son dos: `lfm2.cpp`/`lfm2moe.cpp` no rellenan `t_layer_inp[]`, y el rollback de estado recurrente de LFM2 no es bit-exacto en la ruta de checkpoint que usa llama.cpp.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Modo de razonamiento opcional mediante etiquetas think, activable por petición con `chat_template_kwargs.enable_thinking`; el autor lo desactiva por defecto en el comando de ejemplo.
- Soporte de tool calling / function calling: el autor reporta 7/8 en llamadas requeridas y 5/8 en llamadas automáticas.
- Caché de prompt: en la segunda vuelta de una conversación se reutilizaron 4815 de 4855 tokens de prompt.
- Contexto largo de hasta 128.000 tokens (cargado y verificado en las mediciones).
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en equipos con Ryzen AI Max+ 395: el modelo está optimizado para memoria unificada de 128 GB en gfx1151, con 147,1 tok/s de generación y 3732,2 tok/s de procesamiento de prompt, lo que lo hace adecuado para asistentes locales sin GPU dedicada.
- Atención al cliente automatizada: con 128.000 tokens de contexto y caché de prompt operativa (4815/4855 tokens reutilizados en la segunda vuelta), puede gestionar conversaciones multi-turno largas manteniendo el historial completo.
- Generación de código asistida: el autor mide 157,8 tok/s en generación de código (media de dos prompts), un rendimiento suficiente para autocompletado interactivo en IDE sobre hardware AMD consumer.
- Agentes con tool calling: el modelo soporta llamadas a funciones (7/8 en modo requerido), lo que permite integrarlo en flujos de agente con herramientas externas, aunque la tasa de acierto en modo automático (5/8) exige validación en producción.
- Procesamiento de documentos largos: el contexto de 128.000 tokens permite resumir o consultar documentos extensos sin troceado, con un coste de prompt de 2941,5 tok/s a 8k de contexto.
- Despliegue vía Lemonade: el autor documenta integración con Lemonade (`lemonade pull LFM2.5-8B-A1B-ROCmFP4-LEAN`), lo que facilita su uso en entornos de escritorio con configuración mínima.
- Experimentación con cuantizaciones ROCmFP4: como primera build ROCmFP4 de un checkpoint LFM2.5, sirve de referencia para evaluar el formato en hardware Strix Halo frente a k-quants estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K) en la información disponible. El autor indica explícitamente que la perplejidad no está publicada. Sí se publican mediciones de throughput:

| Métrica | Valor | Condiciones |
|---|---|---|
| Prompt tok/s (p1k) | 3732,2 | Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.1 |
| Prompt tok/s (p8k) | 2941,5 | mismas condiciones |
| Generación tok/s (p1k) | 152,62 | mismas condiciones |
| Generación tok/s (p8k) | 129,08 | mismas condiciones |
| Generación de código tok/s | 157,8 | media de 2 prompts de código |
| Generación (llama-cli, -c 512 -n 64) | 147,1 t/s | ROCm 7.13.0, 125 GB memoria unificada |
| Generación (3 repeticiones, -c 2048 -n 512) | 137,3 t/s | sin drafter |
| Generación con DSpark | 85,1 t/s | −38,0% respecto a sin drafter |
| Tiempo de carga | 6 s | Super Roc 0.20.1 |
| Tool calls (requerido / auto) | 7/8 / 5/8 | — |
| Caché de prompt turno 2 | 4815 / 4855 tokens | — |

## Requisitos de hardware

- VRAM/memoria: el archivo pesa 4,48 GiB; en el Ryzen AI Max+ 395 se ejecutó con 125 GB de memoria unificada y `-ngl 999` (todas las capas en GPU).
- GPU recomendadas: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) es el objetivo declarado. No hay datos de funcionamiento en A100, H100 ni RTX 4090, y el formato ROCmFP4 no es compatible con llama.cpp estándar.
- GPU consumer: cabe en el Ryzen AI Max+ 395; no se reportan pruebas en otras GPU consumer.
- Opciones de despliegue: fork ROCmFPX de llama.cpp (obligatorio para cargar el formato), Super Roc 0.20.1 (motor de inferencia local del autor) y Lemonade con el binario de llama.cpp configurado a `/opt/superroc/lemonade`.
- Latencia y throughput: 147,1 tok/s de generación y 3732,2 tok/s de prompt a 1k de contexto; 129,08 tok/s de generación y 2941,5 tok/s de prompt a 8k; tiempo de carga de 6 s.
- Requisito de software: ROCm 7.13.0 y el fork ROCmFPX; llama.cpp estándar no carga el archivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-8B-A1B-ROCmFP4-LEAN (esta build) | 8.467.856.832 | 128.000 | GGUF ROCmFP4 | lfm1.0 | Hugging Face, requiere ROCmFPX |
| LiquidAI/LFM2.5-8B-A1B (oficial) | 8.467.856.832 | no disponible en esta ficha | k-quants estándar según el autor | lfm1.0 | Hugging Face |
| Builds de unsloth y otros de LFM2.5-8B-A1B | 8.467.856.832 | no disponible en esta ficha | k-quants estándar según el autor | lfm1.0 | Hugging Face |

El autor afirma haber comparado el contenido del repositorio con todas las builds públicas de este modelo y que todas las existentes (la oficial de LiquidAI, la de unsloth y otras) usan k-quants estándar; no se ejecutó ni midió ninguna build de terceros. No hay datos de benchmarks comparativos entre esta build y las alternativas.

## Limitaciones y advertencias

- Requiere el fork ROCmFPX de llama.cpp: llama.cpp estándar no carga el formato ROCmFP4, lo que limita la portabilidad del archivo.
- Hardware objetivo muy específico: las mediciones son sobre Ryzen AI Max+ 395 (gfx1151) con ROCm 7.13.0; no hay datos en otras GPU.
- Decodificación especulativa DSpark contraproducente: reduce la generación un 38,0% en este hardware y produce salidas divergentes del objetivo greedy por el rollback no bit-exacto del estado recurrente; el autor recomienda no usarla.
- Tool calling en modo automático con tasa de acierto del 62,5% (5/8), insuficiente para producción sin validación.
- Perplejidad no publicada: no hay medida de degradación de calidad frente al modelo base en fp16/bf16.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingüe.
- Licencia lfm1.0 (etiquetada como `other`): es necesario revisar los términos del enlace de licencia antes de uso comercial.
- Sesgos y riesgo de alucinación: no documentados en la información proporcionada.
- Repositorio con 89 descargas y 0 likes: validación comunitaria muy limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/LFM2.5-8B-A1B-ROCmFP4-LEAN-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Licencia lfm1.0: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B/blob/main/LICENSE
- Fork ROCmFPX de llama.cpp: https://github.com/charlie12345/ROCmFPX
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentación de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md

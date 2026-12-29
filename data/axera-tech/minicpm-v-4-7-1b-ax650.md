# AXERA-TECH/MiniCPM-V-4.7-1B-AX650

## Resumen

MiniCPM-V-4.7-1B-AX650 es la conversión cuantizada y compilada de openbmb/MiniCPM-V-4.7-1B para los aceleradores de IA de borde AX650 de AXERA (AX650N, AX650A, AX8850), publicada por AXERA-TECH y pensada para ejecutarse con el framework de inferencia ax-llm. Combina un codificador visual SigLIP de 27 capas con un backbone de texto Qwen3.5 de 24 capas con atención híbrida 3:1, lo que permite procesar imagen, texto y vídeo en un modelo de aproximadamente 1.000 millones de parámetros.

La relevancia de este repositorio es que lleva un VLM multimodal a un SoC NPU de bajo consumo con pesos ya reempaquetados: el LLM se cuantiza a GPTQ Int8 (grupo 128) y el codificador visual a U16, y se distribuyen dos variantes del codificador visual, una de 16x (64 tokens por imagen, alta velocidad) y otra de 4x (256 tokens por imagen, alta fidelidad para OCR denso), intercambiables mediante un campo de `config.json`.

El repositorio ocupa 2,6 GB y contiene modelos `.axmodel` compilados para NPU, no pesos estándar de PyTorch, por lo que solo es utilizable en hardware AXERA con ax-llm. La licencia es Apache 2.0 y el modelo soporta los idiomas declarados en la model card: chino (zh) e inglés (en).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: codificador visual SigLIP de 27 capas + backbone de texto Qwen3.5 de 24 capas con atención híbrida lineal/completa 3:1 (`full_attention_interval = 4`) |
| Parametros totales | 1B (según nombre del modelo y observación del modelo base); no disponible el desglose exacto por componente |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 2048 tokens (`CTX2048`); prefill máximo 1024 tokens, bloques de prefill de 256 tokens |
| Tipos de cuantizacion | LLM: GPTQ Int8 con group size 128 (`G128`); codificador visual: `U16`; embeddings en bfloat16 (`model.embed_tokens.weight.bfloat16.bin`, matriz 248094 x 1024) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.axmodel` compilados para NPU AX650 (24 capas de texto + norm/lm_head + dos codificadores visuales) y bin de embeddings en bfloat16; no se distribuyen safetensors ni GGUF |

Otras especificaciones relevantes de la model card: resolución de entrada visual fija de 448 x 448 con `patch_size = 14`, modo de razonamiento desactivado por defecto (`enable_thinking = false`), muestreo greedy por defecto (`enable_temperature = false`) con `repetition_penalty = 1.1` y ventana de 64, y bitácora de inicialización que reporta `max_token_len : 2047` y `kv_cache_size : 512`.

## Arquitectura y entrenamiento

La arquitectura es de tipo transformador multimodal con dos torres. El codificador visual es un SigLIP de 27 capas que incluye una innovación de compresión temprana dentro de capa con dos modos, `16x` y `4x`: el modo `16x` emite 64 tokens visuales por imagen (rejilla 8 x 8) y pesa 598 MB, mientras que el modo `4x` emite 256 tokens (rejilla 16 x 16) y pesa 515 MB. El backbone de texto es un Qwen3.5 de 24 capas con atención híbrida 3:1, es decir, tres capas de atención lineal por cada capa de atención completa (`full_attention_interval = 4`, con capa completa de referencia en el índice 3), lo que reduce el coste de atención en prefill y decode.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base. En cuanto al ajuste para AX650, el repositorio aplica cuantización GPTQ Int8 al LLM, cuantización U16 al codificador visual y compilación a `.axmodel` para la NPU, separando el modelo en capas lógicas (24 ficheros de capa, uno de norm + LM head) y manteniendo los embeddings en bfloat16. El comportamiento por defecto prioriza fiabilidad sobre creatividad: modo think apagado y decodificación greedy con penalización de repetición.

## Capacidades

- Comprensión de imagen y generación de texto sobre imagen (pipeline `image-text-to-text`): descripción de escenas, respuesta a preguntas visuales y razonamiento sobre el contenido de la imagen.
- Comprensión de múltiples imágenes y de vídeo, según la model card del modelo base.
- OCR de texto fino y reconocimiento de tablas, recibos y marcadores pequeños, especialmente con el modo visual `4x` de 256 tokens.
- Conversación de múltiples turnos en la misma sesión, con gestión manual de KV Cache mediante `/reset` en el cliente interactivo.
- Modo de razonamiento opcional mediante etiquetas think, desactivado por defecto en esta configuración.
- Idiomas: chino e inglés.
- Despliegue como servicio con API compatible con OpenAI (`axllm serve`, endpoint `/v1/chat/completions`), lo que facilita integrarlo en clientes existentes.
- No consta soporte de tool calling, function calling, audio ni generación de imagen en la información disponible.

## Casos de uso

- OCR en dispositivos de borde: con el modo visual `4x` (256 tokens por imagen) el modelo resuelve texto denso en etiquetas, recibos y formularios en una NPU AX650 sin necesidad de conexión a la nube.
- Lectura de contadores y marcadores industriales: una cámara fija procesa imágenes a 448 x 448 en la placa y el modelo responde con los valores leídos; el perfil `16x` sirve para verificación rápida con 228,7 ms por imagen.
- Asistente de accesibilidad en dispositivo: descripción de escenas en tiempo casi real con TTFT de aproximadamente 963 ms en modo `16x` y una velocidad de decodificación de en torno a 19,7 tokens/s.
- Análisis de vídeo o de múltiples imágenes en un nodo de borde: al soportar secuencias de varias imágenes y una ventana de contexto de 2048 tokens, permite resumir un lote de fotogramas o clasificar imágenes de un flujo de inspección.
- Atención al cliente o mesa de ayuda bilingüe chino-inglés con entrada de imagen: el endpoint OpenAI-compatible de `axllm serve` permite conectar el dispositivo a una aplicación existente y responder consultas sobre capturas o documentos.
- Automatización documental en redes privadas: procesamiento local de documentos con requisitos de privacidad, dado que la inferencia se ejecuta íntegramente en la NPU del dispositivo sin salida de datos.
- Prototipado y evaluación de VLM de borde: el intercambio de codificador visual por configuración permite comparar latencia (963 ms frente a 2233 ms de TTFT) y calidad de reconocimiento con el mismo LLM cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos cuantitativos facilitados por el autor son mediciones de ejecución en AX650:

| Modo visual | Tokens visuales | Tamano del codificador | Tiempo NPU por imagen | TTFT (imagen única) | Velocidad de decode |
|---|---|---|---|---|---|
| `16x` (por defecto) | 64 (8 x 8) | 598 MB | ~228,7 ms | ~963,0 ms (entrada total ~89 tokens) | ~19,7 token/s |
| `4x` (alta fidelidad) | 256 (16 x 16) | 515 MB | ~586,6 ms | ~2233,2 ms (entrada total ~281 tokens) | ~19,8 token/s |

## Requisitos de hardware

- Plataforma obligatoria: SoC de la serie AX650 de AXERA (AX650N, AX650A, AX8850, entre otros), con backend en chip o backend AXCL sobre PCIe (x86 o aarch64). Los ficheros `.axmodel` no se ejecutan en GPU convencionales.
- No cabe en GPU de consumo ni en CPU con los formatos distribuidos: no hay pesos GGUF ni safetensors publicados en este repositorio.
- Memoria: la bitácora de ejemplo durante la inicialización muestra `remain_cmm(8976 MB)` tras cargar el modelo, dato de memoria disponible del sistema, no del consumo del modelo; el consumo exacto de RAM/NPU no está publicado.
- Despliegue: framework ax-llm, instalable con el script `install.sh` de la rama `axllm` o compilando con `build_ax650.sh`, `build_axcl_x86.sh` o `build_axcl_aarch64.sh`; también hay disponibilidad de imagen Docker según el README de ax-llm.
- Modos de servicio: `axllm run` para terminal interactiva y `axllm serve --port 8000` para API compatible con OpenAI.
- Latencia y throughput en AX650: TTFT de ~963 ms en modo `16x` y ~2233 ms en modo `4x`; decode de ~19,7 a ~19,8 tokens/s; la cuantización domina los requisitos de memoria (2,6 GB de repositorio con dos codificadores visuales incluidos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Plataforma objetivo | Cuantizacion | Licencia |
|---|---|---|---|---|---|
| openbmb/MiniCPM-V-4.7-1B | 1B | No disponible en esta ficha | GPU/CPU genérica | No disponible en esta ficha | No disponible en esta ficha |
| AXERA-TECH/MiniCPM-V-4.7-1B-AX650 | 1B | 2048 | NPU AX650 | GPTQ Int8 (G128) + U16 | Apache 2.0 |
| Otros VLM de 1B para borde (p. ej. familias Qwen-VL de pequeño tamaño) | No disponible | No disponible | GPU/NPU variadas | GGUF, Int8, entre otras | No disponible en esta ficha |

Los datos del modelo base y de alternativas no están incluidos en la información proporcionada; la única comparación cuantitativa disponible es interna al repositorio (perfiles `16x` frente a `4x`).

## Limitaciones y advertencias

- Solo es ejecutable en hardware AXERA AX650 con ax-llm; no hay pesos estándar (safetensors, GGUF) para usar en vLLM, llama.cpp, Ollama o TGI.
- Contexto limitado a 2048 tokens y prefill máximo de 1024, con bloques de prefill de 256: insuficiente para documentos largos o conversaciones extensas sin reiniciar el estado.
- Resolución visual fija de 448 x 448: las imágenes grandes se reducen, lo que penaliza el OCR de texto muy pequeño salvo que se use el modo `4x`.
- Idiomas declarados únicamente chino e inglés; el rendimiento en castellano no está documentado.
- Modo de razonamiento desactivado por defecto y decodificación greedy: reduce la variabilidad pero también la calidad en tareas abiertas si no se ajusta `post_config.json`.
- Riesgo de alucinación en OCR y descripción de imágenes inherente a un modelo de 1B, agravado por la cuantización Int8; conviene validación humana en flujos críticos.
- El repositorio no incluye matrices de evaluación ni comparativas de calidad frente al modelo base, por lo que el impacto de la cuantización GPTQ Int8 no está documentado.
- Limitación práctica de instalación: el script descarga código de una rama de GitHub y requiere compilación o imagen Docker; no se distribuye como paquete binario independiente verificado en el repositorio.
- Uso comercial permitido por Apache 2.0, pero deben revisarse las obligaciones de atribución y las licencias del modelo base y del framework de inferencia antes de distribuir un producto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/MiniCPM-V-4.7-1B-AX650
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B
- Framework de inferencia ax-llm: https://github.com/AXERA-TECH/ax-llm
- Documentación de configuración de ax-llm: https://github.com/AXERA-TECH/ax-llm/blob/axllm/docs/configuration.md
- Script de instalación: https://raw.githubusercontent.com/AXERA-TECH/ax-llm/axllm/install.sh
- README de ax-llm: https://github.com/AXERA-TECH/ax-llm/blob/axllm/README.md

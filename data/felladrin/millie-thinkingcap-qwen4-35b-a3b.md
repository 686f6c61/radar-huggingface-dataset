# Felladrin/Millie-ThinkingCap-Qwen4-35B-A3B

## Resumen

Millie-ThinkingCap-Qwen4-35B-A3B es una conversión a formato GGUF del modelo ThinkingCap-Qwen4-35B-A3B (desarrollado por BottleCap AI como fine-tune de Qwen4-35B-A3B), preparada por el usuario Felladrin para ejecutarse en Millie Runtime, un runtime de inferencia orientado a dispositivos Apple con chip de la serie M. El modelo conserva la arquitectura MoE (mixture of experts) del Qwen4-35B-A3B original y añade el comportamiento de "thinking" con presupuesto de tokens reducido que caracteriza a ThinkingCap.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de aproximadamente 41.400 millones de parámetros totales en un MacBook Pro con 32 GB de memoria unificada, gracias a una cuantización mixta Q4_0/Q8_0/2-bit y a un router de lookahead (`flash-router.bin`) que habilita decodificación especulativa con un modelo draft. El repositorio ocupa 26,4 GB y se distribuye bajo licencia Apache 2.0.

Al tratarse de una conversión comunitaria con pruebas muy limitadas (unos pocos prompts y una imagen en un M1 Max), debe considerarse un artefacto experimental más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), heredada de Qwen4-35B-A3B |
| Parametros totales | 41.437.750.400 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (pesos de expertos), Q8_0 (hyperconnections), tabla de embeddings de 2 bits por capa |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (más `flash-router.bin` como fichero auxiliar del router) |

## Arquitectura y entrenamiento

El modelo subyacente es ThinkingCap-Qwen4-35B-A3B, un fine-tune de Qwen4-35B-A3B realizado por BottleCap AI cuyo objetivo declarado es "pensar con menos tokens". La arquitectura es de tipo mixture of experts, con 41.437.750.400 parámetros totales según los metadatos del Hub; el número de parámetros activos por token no se indica en la información disponible.

Esta conversión concreta no implica entrenamiento adicional: parte de los safetensors BF16 de ThinkingCap (revisión `debbacb`) y los transforma en un GGUF BF16 y después en Q4 mediante `llama-quantize` de upstream, más un escritor específico para la tabla de embeddings de 2 bits. El layout replica el de la release oficial Millie-Qwen4-35B-A3B-Q4: pesos de expertos en Q4_0, hyperconnections en Q8_0 y embeddings de 2 bits por capa. El router de lookahead (`flash-router.bin`, 2.877.952 bytes) se toma de la release oficial porque ThinkingCap mantiene la misma arquitectura. El tokenizador, la plantilla de chat y la configuración de generación son idénticos byte a byte a los del modelo base, por lo que el GGUF incorpora los de la release oficial de Millie.

## Capacidades

- Generación de texto conversacional en formato chat compatible con la API `/v1/chat/completions` de Millie Runtime.
- Modo de razonamiento ("thinking") activable mediante `thinking_budget` (límite en tokens) y `reasoning_effort` (`low`, `high`, `xhigh`); el razonamiento se devuelve en `delta.reasoning_content` y consume `max_tokens`. Por defecto está desactivado.
- Entrada de imágenes mediante `image_url` con data URL en base64, usando el proyector de visión `Millie-2-Flash-preview-vision-Q4_0.gguf` incluido en Millie Runtime.
- Decodificación especulativa con el modelo draft `radix-q8.gguf` (variable `DF_MODEL`), que acelera la generación.
- Caché de prefijos de prompt en disco para reutilizar contexto entre peticiones.
- Control de muestreo: `temperature`, `top_p`, `top_k`, `min_p` y `presence_penalty`.
- No se documentan capacidades de tool calling, function calling ni razonamiento multi-paso con agentes en la información disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se sirve con `millie-serve-flash` en el puerto 28297 y responde a peticiones OpenAI-compatible, lo que permite integrarlo en clientes de chat existentes sin depender de la nube.
- Razonamiento matemático paso a paso: con `reasoning_effort: "xhigh"` y un `thinking_budget` alto (por ejemplo 32768 tokens), el modelo expone su cadena de razonamiento en `delta.reasoning_content`, útil para depurar problemas de cálculo o lógica.
- Análisis de imágenes en local: enviando `image_url` con base64 se puede describir o interpretar capturas, diagramas o fotos sin salir del equipo, aunque la calidad de visión no ha sido validada por el autor de la conversión.
- Prototipado de aplicaciones con API OpenAI-compatible: al responder al ID `millie-2-flash-preview` con el esquema estándar de chat completions, sirve para desarrollar y probar integraciones antes de migrar a un backend en producción.
- Experimentación con decodificación especulativa: el par GGUF + `flash-router.bin` + draft `radix-q8.gguf` permite medir el impacto del lookahead router en latencia y throughput sobre hardware Apple.
- Evaluación comparativa de cuantizaciones: al ser una conversión Q4_0/Q8_0/2-bit de un modelo BF16 conocido, es útil para estudiar la degradación de calidad introducida por la cuantización mixta en modelos MoE.
- Investigación sobre "thinking eficiente": el modelo permite comparar el número de tokens de razonamiento consumidos frente a la precisión obtenida, gracias a los controles `thinking_budget` y `reasoning_effort`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se ejecutaron benchmarks y que las pruebas se limitaron a unos pocos prompts cortos con thinking activado y desactivado, más una imagen, en un MacBook Pro con M1 Max y 32 GB de memoria, con respuestas correctas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el GGUF Q4 ocupa 24,6 GiB (26.427.855.488 bytes), por lo que se necesita al menos 32 GB de memoria unificada para cargarlo con margen, tal como se probó en un M1 Max de 32 GB.
- GPU recomendadas: chips Apple de la serie M con 32 GB o más (M1 Max verificado). No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no hay información sobre GPUs NVIDIA; el runtime documentado es exclusivamente macOS ARM64.
- Opciones de despliegue: Millie Runtime v0.4.0 para macOS ARM64 (`millie-runtime-0.4.0-macos-arm64.tar.gz`), que incluye el servidor `millie-serve-flash`, el modelo draft DFlash y el proyector de visión. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, aunque el formato GGUF podría ser potencialmente compatible con llama.cpp (no verificado).
- Latencia y throughput: no disponible; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Millie-ThinkingCap-Qwen4-35B-A3B (esta ficha) | 41.437.750.400 | no disponible | Q4_0/Q8_0/2-bit GGUF | Apache 2.0 | Hugging Face, runtime Millie (macOS ARM64) |
| ThinkingCap-Qwen4-35B-A3B (modelo base) | no disponible en la información | no disponible | BF16 safetensors | Apache 2.0 | Hugging Face (bottlecapai) |
| Millie-Qwen4-35B-A3B-Q4 (release oficial) | no disponible en la información | no disponible | Q4_0/Q8_0/2-bit GGUF | Apache 2.0 | Hugging Face (llmsforall), runtime Millie |
| Qwen4-35B-A3B (modelo original) | no disponible en la información | no disponible | no disponible | Apache 2.0 (según la model card) | Hugging Face (Qwen) |

La diferencia principal entre esta conversión y la release oficial Millie-Qwen4-35B-A3B-Q4 es el fine-tune de ThinkingCap, que reduce los tokens de razonamiento; el layout de cuantización y el router son idénticos.

## Limitaciones y advertencias

- Calidad no validada: no se han ejecutado benchmarks; solo se probaron unos pocos prompts y una imagen.
- Visión no verificada: el proyector de visión proviene de Millie Runtime y fue entrenado para el modelo base; el autor no comprobó si ThinkingCap modificó los pesos de visión.
- Hardware no probado: solo se verificó en un MacBook Pro M1 Max de 32 GB; no hay pruebas en otros Macs, Linux, Windows ni iPhone.
- Restricción de plataforma: el runtime documentado (`millie-serve-flash`) es exclusivo de macOS ARM64; no se describe soporte para otras plataformas.
- Restricción de arranque: `bin/millie-chat` solo inicia releases oficiales de Millie (comprueba sus checksums), por lo que este modelo debe lanzarse manualmente con `millie-serve-flash` y los argumentos indicados.
- Identidad del modelo: el servidor responde al ID `millie-2-flash-preview`, no al nombre del repositorio, lo que puede confundir en integraciones.
- Riesgo de alucinación: no se documenta ningún análisis; al ser un modelo de lenguaje generativo, el riesgo existe y no está cuantificado.
- Idiomas soportados: no disponibles en la información; no se puede garantizar un buen rendimiento en castellano.
- Longitud de contexto: no disponible; no se puede planificar el uso en tareas de contexto largo.
- Licencia: Apache 2.0 permite uso comercial, pero debe conservarse el fichero `LICENSE` y las atribuciones a BottleCap AI, Qwen y llmsforall.
- Conversión asistida por agentes de IA: el autor indica que la conversión se hizo con ayuda de agentes de programación de IA, lo que añade un motivo adicional para auditar el artefacto antes de usarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Felladrin/Millie-ThinkingCap-Qwen4-35B-A3B
- Modelo base (ThinkingCap): https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Revisión BF16 usada para la conversión: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B/tree/debbacbf319359d7ba2ec924da7dce4d4ffe44cf
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release oficial Millie-Qwen4-35B-A3B-Q4: https://huggingface.co/llmsforall/Millie-Qwen4-35B-A3B-Q4
- Millie Runtime (GitHub): https://github.com/llmsforall/millie-runtime
- Release v0.4.0 de Millie Runtime: https://github.com/llmsforall/millie-runtime/releases/tag/v0.4.0
- Documentación de Millie Runtime para Qwen4: https://github.com/llmsforall/millie-runtime/blob/main/tools/millie2/README.md#millie-qwen4
- Guía de conversión Q4 desde BF16: https://github.com/felladrin/millie-runtime/blob/main/notes/qwen4-mac/q4-from-bf16-howto.md
- Perfil de BottleCap AI: https://huggingface.co/bottlecapai
- Perfil de Qwen: https://huggingface.co/Qwen
- Perfil de llmsforall: https://huggingface.co/llmsforall

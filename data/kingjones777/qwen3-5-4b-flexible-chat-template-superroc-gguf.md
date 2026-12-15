# kingjones777/Qwen3.5-4B-Flexible-Chat-Template-SuperRoc-GGUF

## Resumen

Qwen3.5-4B-Flexible-Chat-Template-SuperRoc-GGUF es una cuantizacion GGUF en formato ROCm-FP4 del modelo distil-labs/Qwen3.5-4B-flexible-chat-template, publicada por el usuario kingjones777. No es un modelo nuevo, sino un artefacto de despliegue optimizado para el motor de inferencia Super Roc sobre hardware AMD Strix Halo (Ryzen AI Max+ 395, gfx1151), con el objetivo de maximizar el rendimiento en prompt processing y generacion sobre GPU integrada con memoria unificada.

El modelo base es un Qwen3.5 de 4B de parametros con plantilla de chat flexible, orientado a generacion de texto conversacional. La cuantizacion emplea el formato ROCm-FP4 con imatrix (calibracion de importancia de matrices), empaquetado en un unico archivo GGUF de aproximadamente 2,5 GB. La relevancia actual radica en que demuestra que modelos de 4B pueden ejecutarse a velocidades competitivas (hasta 74 tok/s de generacion y 2440 tok/s de prompt processing) en hardware de consumo con memoria unificada, sin necesidad de GPUs dedicadas de datacenter.

La ficha se centra en lo que la informacion publicada permite verificar: el artefacto de cuantizacion, sus metricas de rendimiento medidas y su integracion con Super Roc y Lemonade. Los detalles del modelo base (arquitectura exacta, datos de entrenamiento, benchmarks) no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-4B; arquitectura no detallada en la informacion proporcionada) |
| Parametros totales | no disponible (el nombre indica 4B, pero no se verifica en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | 131072 tokens (contexto cargado en la medicion de Super Roc) |
| Tipos de cuantizacion | ROCm-FP4 (Q4_0 con imatrix, variante FAST) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo de 2505533056 bytes) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base distil-labs/Qwen3.5-4B-flexible-chat-template. Por el nombre y la familia Qwen3.5, se trata de un transformer de aproximadamente 4B de parametros, pero no se confirma en la documentacion proporcionada si emplea atencion estandar, atencion lineal u otra variante, ni si es denso o MoE.

El artefacto publicado es una cuantizacion ROCm-FP4 con imatrix, generada a partir del modelo base. La model card menciona que el archivo incluye soporte para decodificacion especulativa mediante un drafter MTP (multi-token prediction), activado con `--speculative mtp -d 2 --min-draft-tokens 1` en Super Roc. Tambien se menciona soporte de "thinking" controlable por peticion mediante `chat_template_kwargs.enable_thinking`, lo que indica que el modelo base incorpora un modo de razonamiento con etiquetas think. No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat flexible.
- Modo de razonamiento ("thinking") activable o desactivable por peticion mediante `chat_template_kwargs.enable_thinking`.
- Soporte de tool calling / function calling: la model card reporta 7/8 en tool calls requeridos y 7/8 en modo automatico en las mediciones realizadas.
- Decodificacion especulativa con drafter MTP (multi-token prediction) en Super Roc.
- Prompt caching: en la medicion, el turno 2 reutilizo 6961 de 6986 tokens de prompt.
- Contexto largo: se cargo un contexto de 131072 tokens en la medicion.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Asistente conversacional local en hardware Strix Halo: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 131072 tokens, aprovechando el prompt caching (6961 de 6986 tokens reutilizados en el turno 2) para reducir la latencia en interacciones sucesivas sobre el mismo documento o hilo.
- Generacion de codigo en estaciones de trabajo AMD: con 107 tok/s medidos en generacion de codigo, es adecuado para autocompletado y generacion de fragmentos en entornos de desarrollo locales sin GPU dedicada, integrándose via la API compatible con endpoints de Super Roc o Lemonade.
- Agentes con tool calling en local: el modelo reporta 7/8 en tool calls requeridos y automaticos, por lo que puede usarse en pipelines de agentes que invocan funciones externas (busqueda, calculo, acceso a ficheros) en un entorno local con memoria unificada.
- Procesamiento de documentos tecnicos largos: con perplexity de 9.50 en un documento tecnico en ingles de 11K tokens (contexto 4096) y soporte de contexto de 131072 tokens, es viable para resumen, extraccion y preguntas sobre documentacion extensa.
- Razonamiento con modo thinking bajo demanda: al poder activar o desactivar el modo de razonamiento por peticion, el mismo modelo sirve tanto para respuestas rapidas (thinking off) como para tareas que requieren cadena de razonamiento (thinking on) sin cambiar de modelo.
- Despliegue via Lemonade para usuarios finales: la integracion documentada con `lemonade pull` y `lemonade chat` permite a usuarios no tecnicos ejecutar el modelo en local con una configuracion minima.
- Evaluacion comparativa de cuantizaciones: al publicarse la perplexity (9.50) frente a un Q4_K_M estandar (9.46), sirve como referencia para medir la perdida de calidad de ROCm-FP4 frente a cuantizaciones convencionales.

## Benchmarks y rendimiento

La model card reporta metricas de rendimiento medidas en Ryzen AI Max+ 395 con 128 GB, Super Roc 0.20.3, una peticion a la vez, el 2026-11-24:

| Metrica | Valor |
|---|---|
| Tiempo de carga (s) | 2 |
| Prompt tok/s (p1k) | 2440.9 |
| Prompt tok/s (p8k) | 2321.3 |
| Generacion tok/s (p1k) | 74.23 |
| Generacion tok/s (p8k) | 57.82 |
| Generacion de codigo tok/s | 107.0 (media de 2 prompts de codigo) |
| Tool calls (requeridos / auto) | 7/8 / 7/8 |
| Prompt cache turno 2 (cacheado / tokens de prompt) | 6961 / 6986 |
| Contexto cargado | 131072 tokens |
| Drafter | mtp |
| Perplexity (documento tecnico en ingles de 11K tokens, contexto 4096) | 9.50 |
| Perplexity de referencia (Q4_K_M estandar del mismo modelo) | 9.46 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el archivo GGUF ocupa 2505533056 bytes (aproximadamente 2,5 GB), por lo que la memoria necesaria para los pesos ronda ese tamano, mas la memoria para el contexto KV (que a 131072 tokens puede ser sustancial y no se cuantifica en la informacion).
- GPU recomendadas: Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada, que es el hardware en el que se midieron las cifras.
- Cabe en GPU de consumo: si, en hardware con memoria unificada como Strix Halo; no hay datos sobre GPUs dedicadas de consumo (RTX 4090, etc.) en la informacion proporcionada.
- Opciones de despliegue: Super Roc (motor de inferencia para Strix Halo), Lemonade (con `llamacpp.rocm_bin=/opt/superroc/lemonade`), y por herencia de llama.cpp/ggml. No se documentan vLLM ni TGI para este artefacto.
- Latencia y throughput estimados: prompt processing 2440.9 tok/s (p1k) y 2321.3 tok/s (p8k); generacion 74.23 tok/s (p1k) y 57.82 tok/s (p8k); generacion de codigo 107.0 tok/s; tiempo de carga 2 s. Medido con una peticion a la vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Flexible-Chat-Template-SuperRoc-GGUF | no disponible (nombre indica 4B) | 131072 (cargado en medicion) | GGUF ROCm-FP4 | Apache 2.0 | Optimizado para Super Roc / Strix Halo; perplexity 9.50 |
| distil-labs/Qwen3.5-4B-flexible-chat-template | no disponible | no disponible | no disponible | no disponible | Modelo base sin cuantizar del que deriva este artefacto |
| Cuantizacion Q4_K_M estandar del mismo modelo | no disponible | no disponible | GGUF Q4_K_M | no disponible | Perplexity de referencia 9.46; sin datos de velocidad en la informacion |

No se dispone de datos de benchmarks ni de especificaciones completas de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; el modelo base no incluye evaluaciones de fidelidad en la documentacion disponible.
- Limitaciones de contexto o idioma: el contexto maximo verificado es de 131072 tokens cargados, pero la perplexity se midio con contexto 4096; el comportamiento mas alla de ese punto no esta evaluado. Los idiomas soportados no estan disponibles.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero se debe verificar la licencia del modelo base distil-labs/Qwen3.5-4B-flexible-chat-template, que no se detalla en la informacion.
- Dependencia de hardware y motor: el artefacto esta optimizado para Super Roc sobre Strix Halo (gfx1151); su rendimiento en otros motores o GPUs no esta documentado.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir del nombre.
- Las metricas de rendimiento se midieron con una sola peticion a la vez; el throughput bajo carga concurrente no esta documentado.
- El modo thinking se controla por peticion; en el comando de ejemplo esta desactivado por defecto, lo que puede afectar a tareas de razonamiento si no se activa explicitamente.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Qwen3.5-4B-Flexible-Chat-Template-SuperRoc-GGUF
- Modelo base: https://huggingface.co/distil-labs/Qwen3.5-4B-flexible-chat-template
- Repositorio Super Roc: https://github.com/kingjones30/superroc
- Documentacion de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX

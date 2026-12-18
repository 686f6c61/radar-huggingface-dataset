# FahadAlAlawi/Gemma-4-Basalt-RTX40

## Resumen

Gemma-4-Basalt-RTX40 es un repositorio de pesos cuantizados de la familia Gemma 4 de Google, empaquetados en el formato propietario `.basalt` para el motor de inferencia Basalt-RTX40. Lo publica el desarrollador independiente FahadAlAlawi y contiene tres variantes: Gemma 4 26B-A4B (mixture of experts), Gemma 4 31B (denso) y Gemma 4 12B (denso). El objetivo es ofrecer inferencia local optimizada para GPUs NVIDIA RTX 40-Series (`sm_89`, arquitectura Ada).

La propuesta es relevante porque combina cuantizaciones de baja precisión (NVFP4 y FP8) con un motor que expone APIs compatibles con OpenAI y Anthropic, además de decodificación especulativa mediante el drafter de Google. El repositorio ocupa 58,9 GB en total y cada archivo es autocontenido: incluye pesos, tokenizador, plantilla de chat, drafter y, en los casos indicados, la torre de visión.

El contexto máximo soportado es de 262.144 tokens en las tres variantes (el 31B se limita a 229.376 en las mediciones del autor), con un valor por defecto de 8.192 tokens configurable mediante `--max-context`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer; MoE en la variante 26B-A4B (128 expertos enrutados, top 8) y densa en 31B y 12B |
| Parametros totales | 26B (26B-A4B), 31B (31B), 12B (12B) |
| Parametros activos | 4B en la variante 26B-A4B; no aplica en las densas |
| Longitud de contexto | Hasta 262.144 tokens (229.376 en 31B segun mediciones); 8.192 por defecto |
| Tipos de cuantizacion | NVFP4 (E2M1 con escala UE4M3 por 16 valores y escala FP32 por matriz), FP8 E4M3, BF16 (embeddings y torre de vision), F32 (router, normas, escalas) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (formato propio del motor Basalt-RTX40) |

## Arquitectura y entrenamiento

Los modelos base son los checkpoints de instrucción de Google Gemma 4: `google/gemma-4-26B-A4B-it` (MoE con 128 expertos enrutados y top-8), `google/gemma-4-31B-it` (denso) y `google/gemma-4-12B-it` (denso). No se dispone de información sobre el entrenamiento original de estos modelos base en la información proporcionada.

La innovación técnica de este repositorio es el proceso de cuantización: cada componente se redondea una sola vez desde los pesos BF16 de Google, sin calibración sobre datos. Los expertos enrutados del 26B-A4B y las proyecciones MLP del 31B se cuantizan a NVFP4 (códigos E2M1 con escala UE4M3 cada 16 valores y escala FP32 por matriz; en el 31B la escala se elige por mínimos cuadrados). Las proyecciones de atención de todos los modelos, el MLP compartido del 26B-A4B, el MLP del 12B y la cabeza de salida (embedding atado) usan FP8 E4M3 con escala FP32. Los embeddings de tokens se mantienen en BF16 en memoria del sistema, el router del MoE en F32 y las normas y escalares de capa en F32. La torre de visión y el proyector (26B-A4B y 31B) se conservan en BF16 y F32.

El motor Basalt-RTX40 incorpora decodificación especulativa con el drafter de asistencia de Google (los tokens redactados se verifican, por lo que la salida es la del propio modelo; se desactiva con `--spec 0`), caché KV en FP8 opcional (`--kv fp8`) que reduce a la mitad la caché de las capas de atención completa mientras las capas de ventana deslizante mantienen un anillo fijo, y colocación flexible de expertos con posibilidad de mantener datos del modelo en RAM del sistema.

## Capacidades

- Generación de texto y razonamiento conversacional en las tres variantes.
- Modo de razonamiento (thinking) activado por defecto, desactivable con esfuerzo de razonamiento `none`.
- Llamada a herramientas (tool calling) a través del servidor, con APIs compatibles con OpenAI y Anthropic.
- Visión en las variantes 26B-A4B y 31B: hasta 280 tokens por imagen, codificada dentro del motor con `--vision dynamic`. La variante 12B es solo texto (no incluye torre de visión ni audio en su archivo).
- Contexto largo de hasta 262.144 tokens, adecuado para conversaciones multi-turno extensas y documentos largos.
- Decodificación especulativa integrada mediante el drafter de Google.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 262.144 tokens, lo que permite mantener el historial completo de un cliente y documentación de producto en la misma ventana sin truncar.
- Generación de código en producción: el soporte de tool calling a través del servidor y las APIs compatibles con OpenAI permiten integrarlo en pipelines de CI/CD y asistentes de código que invocan funciones externas.
- Análisis de documentos largos: con 262.144 tokens de contexto, es adecuado para resumir contratos, informes técnicos o expedientes completos en una sola pasada.
- Procesamiento de imágenes en local (26B-A4B y 31B): la torre de visión integrada permite describir capturas, extraer texto de imágenes o responder preguntas sobre diagramas sin enviar datos a servicios externos.
- Despliegue en estaciones de trabajo con RTX 40-Series: el formato `.basalt` y el motor Basalt-RTX40 están específicamente optimizados para GPUs Ada (`sm_89`), lo que facilita inferencia local con APIs estándar.
- Agentes multi-paso: el modo thinking y el tool calling permiten construir agentes que razonan, invocan herramientas y verifican resultados dentro del mismo motor.
- Evaluación de cuantizaciones: el repositorio incluye mediciones de calidad (KLD y acuerdo top-1 frente a BF16) que permiten comparar el impacto de NVFP4/FP8 frente a alternativas como GGUF Q4_K_M.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad en una RTX 5090 (400 W) con caché KV en FP8 y drafter activado, con prefill de 16K tokens. Son mediciones de referencia, no benchmarks de RTX 40-Series.

| Modelo | Contexto | Prefill 16K | Decode conversación | Decode estructurado | Decode prosa |
|---|---:|---:|---:|---:|---:|
| 26B A4B | 262.144 | 21.882 | 438 | 705 | 380 |
| 31B | 229.376 | 5.526 | 165 | 263 | 125 |
| 12B | 262.144 | 10.922 | 259 | 485 | 223 |

Calidad medida frente a los modelos BF16 de vLLM (menor KLD y mayor acuerdo top-1 indican mayor cercanía a BF16):

| Modelo | Build | Conversaciones | KLD medio | Mismo top-1 |
|---|---|---:|---:|---:|
| 26B A4B | `Gemma-4-26B-A4B-it-NVFP4-F8.basalt` | 410 | 0,0293 +/- 0,0015 | 96,25 +/- 0,12 % |
| 26B A4B | Unsloth UD-Q4_K_M GGUF (comparación, no incluido) | 417 | 0,0146 | 97,40 % |
| 31B | `Gemma-4-31B-it-NVFP4-F8.basalt` | 410 | 0,0319 +/- 0,0014 | 96,34 +/- 0,11 % |
| 12B | `Gemma-4-12B-it-F8.basalt` | 410 | 0,0126 +/- 0,0006 | 97,34 +/- 0,08 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: los archivos pesan 18,4 GB (26B-A4B), 26,1 GB (31B) y 14,4 GB (12B). A esto hay que añadir la caché KV (reducible a la mitad con `--kv fp8`) y los buffers de activación.
- GPU objetivo: NVIDIA RTX 40-Series (`sm_89`, arquitectura Ada). El motor está compilado específicamente para esta arquitectura.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) la variante 12B (14,4 GB) y la 26B-A4B (18,4 GB) dejan margen para caché KV; la 31B (26,1 GB) excede los 24 GB y requeriría mantener parte de los datos en RAM del sistema mediante la colocación flexible de expertos.
- Opciones de despliegue: exclusivamente el motor Basalt-RTX40 (formato `.basalt` propietario), con APIs compatibles con OpenAI y Anthropic. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: las cifras de la tabla anterior corresponden a una RTX 5090; el rendimiento real en RTX 40-Series dependerá del modelo de GPU, VRAM disponible, memoria del sistema y configuración.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Formato / motor |
|---|---|---|---|---|---|
| Gemma-4-Basalt-RTX40 (26B-A4B) | 26B totales, 4B activos (MoE) | 262.144 | Sí (280 tokens/imagen) | Apache-2.0 | `.basalt` / Basalt-RTX40 |
| Gemma-4-Basalt-RTX40 (31B) | 31B denso | 262.144 (229.376 medido) | Sí (280 tokens/imagen) | Apache-2.0 | `.basalt` / Basalt-RTX40 |
| Gemma-4-Basalt-RTX40 (12B) | 12B denso | 262.144 | No (solo texto) | Apache-2.0 | `.basalt` / Basalt-RTX40 |
| `google/gemma-4-26B-A4B-it` (BF16) | 26B totales, 4B activos | 262.144 | Sí | Apache-2.0 | safetensors / vLLM |
| Unsloth UD-Q4_K_M GGUF (26B-A4B) | 26B totales, 4B activos | 262.144 | No disponible | Apache-2.0 | GGUF / llama.cpp |

La comparación de calidad del propio autor sitúa al GGUF Q4_K_M de Unsloth ligeramente por delante en fidelidad a BF16 (KLD 0,0146 frente a 0,0293 en el 26B-A4B), a cambio de un formato con soporte más amplio de motores.

## Limitaciones y advertencias

- El formato `.basalt` es propietario y solo funciona con el motor Basalt-RTX40, lo que limita la portabilidad frente a GGUF o safetensors.
- El motor está compilado para GPUs RTX 40-Series (`sm_89`); no hay soporte documentado para otras arquitecturas.
- La variante 12B no incluye visión ni audio: es solo texto.
- La cuantización NVFP4/FP8 introduce desviaciones frente a BF16 (KLD de 0,0126 a 0,0319 según variante), que pueden afectar a tareas sensibles a la precisión numérica.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no hay evidencia de validación externa de las mediciones publicadas.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos de estos checkpoints.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de los modelos base de Google (`google/gemma-4-*`), que no se detallan en la información proporcionada.
- Las mediciones de velocidad proceden de una RTX 5090, no de RTX 40-Series; el rendimiento real en el hardware objetivo no está cuantificado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FahadAlAlawi/Gemma-4-Basalt-RTX40
- Motor Basalt-RTX40 (GitHub): https://github.com/FahadAlAlawi/Basalt-RTX40
- Documentación de precisión: https://github.com/FahadAlAlawi/Basalt-RTX40/tree/main/docs/precision
- Releases del motor: https://github.com/FahadAlAlawi/Basalt-RTX40/releases
- Modelo base 26B-A4B: https://huggingface.co/google/gemma-4-26B-A4B-it
- Modelo base 31B: https://huggingface.co/google/gemma-4-31B-it
- Modelo base 12B: https://huggingface.co/google/gemma-4-12B-it
- Dataset de referencias de calidad: https://huggingface.co/datasets/jesdga/basalt-quality-v2

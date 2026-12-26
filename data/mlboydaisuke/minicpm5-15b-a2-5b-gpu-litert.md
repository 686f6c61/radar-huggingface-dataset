# mlboydaisuke/MiniCPM5-15B-A2.5B-GPU-LiteRT

## Resumen

MiniCPM5-15B-A2.5B-GPU-LiteRT es una conversión cuantizada del modelo base openbmb/MiniCPM5-15B-A2.5B, un modelo de mezcla de expertos (MoE) de 15B parámetros totales y 2.5B parámetros activos, adaptada por mlboydaisuke para el backend GPU de LiteRT-LM de Google en Macs con Apple Silicon. A diferencia del archivo oficial de OpenBMB, este repositorio reescribe los grafos de prefill y decode para ejecutar los pesos sin cambios en la GPU de LiteRT-LM, y limita la longitud de contexto a 2.048 tokens (declarada en el metadato del archivo `max_num_tokens: 2048`).

El interés del proyecto es práctico: demuestra que un MoE de 15B puede correr en la GPU integrada de un Mac Studio M4 Max sin necesidad de GPUs dedicadas, con throughput medido de 104–110 tokens/s en decodificación y 1.444–1.935 tokens/s en prefill, siempre que se use una versión nightly de LiteRT-LM o el release 0.21.0 con la configuración adecuada de precisión de activaciones. El repositorio publica dos archivos: el `.litertlm` principal con pesos cuantizados en int8 para el backend GPU, y un archivo fp32 pensado para el release estable 0.21.0 donde el fp16 tiene problemas con el modo thinking.

Es relevante para desarrolladores interesados en inferencia local de modelos grandes en hardware Apple, en cuantizaciones para runtimes edge y en el ecosistema LiteRT-LM, aunque la ventana de contexto de 2.048 tokens limita severamente su uso en aplicaciones reales de largo contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), transformer; pesos del base MiniCPM5-15B-A2.5B |
| Parametros totales | 15B (según nombre del modelo base) |
| Parametros activos | 2.5B |
| Longitud de contexto | 2.048 tokens (prompt y respuesta combinados, declarado en el archivo) |
| Tipos de cuantizacion | int8 por defecto; variante int4 en cuatro grupos de capas fully connected (segundo archivo); variante fp32 (archivo fp32) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento

El modelo subyacente es MiniCPM5-15B-A2.5B, un MoE de 15B parámetros totales con 2.5B activos por token. Este repositorio no reentrena ni modifica los pesos del modelo base: toma el `.litertlm` oficial de OpenBMB (MiniCPM5-15B-A2.5B-LiteRT) y reescribe los grafos de prefill y decode para que LiteRT-LM los ejecute en su backend GPU. La cuantización del archivo principal es int8 para los pesos, con activaciones configurables (fp16 por defecto en la versión 0.21.0 de LiteRT-LM, o fp32 pasando `activation_data_type=litert_lm.ActivationDataType.FLOAT32` al motor).

La innovación técnica principal es la adaptación de grafos específica para el backend GPU de LiteRT-LM, junto con un mecanismo de metadatos que restringe el archivo al backend GPU (`backend_constraint: gpu`, añadido el 2026-12-23). La versión fp32 añade la entrada `prefer_activation_type: fp32` en el header para forzar el decodificador a fp32, evitando errores de decodificación (`Invalid decode and sample result`) detectados con fp16 al activar el modo thinking. No hay información disponible sobre datos de entrenamiento, datasets, número de tokens, ni técnicas de alineación (RLHF/DPO) del modelo base en la información proporcionada.

## Capacidades

- Generación de texto en modo conversacional, con API de conversaciones de LiteRT-LM (`create_conversation`).
- Modo thinking opcional, configurable mediante `thinking_config=litert_lm.ThinkingConfig(True, 64)`, con un límite de tokens de razonamiento (64 en el ejemplo del autor). En el archivo principal con fp16 el modo thinking presenta problemas bajo LiteRT-LM 0.21.0; el archivo fp32 lo resuelve.
- Razonamiento matemático básico: el autor reporta 98 aciertos de 100 en preguntas del test GSM8K (índices 0–99) con el archivo principal, thinking desactivado y la nightly `0.21.0.dev20261203`, y 96 de 100 con el archivo fp32 en LiteRT-LM 0.21.0.
- Generación de código: probada implícitamente con la petición de ejemplo "Write a Python function that tells whether a year is a leap year", aunque no se reporta evaluación HumanEval ni similar.
- No hay información sobre soporte de tool calling, function calling, agentes, multimodalidad, audio o visión en la documentación proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- **Generación de código en local sobre Mac**: usar el archivo fp32 con LiteRT-LM 0.21.0 y el backend GPU para generar funciones y scripts en el propio Mac Studio o MacBook, sin enviar código a la nube; adecuado para entornos con datos sensibles y para tareas de autocompletado con prompts de menos de 2.000 tokens.
- **Asistente de razonamiento matemático breve**: preguntas de aritmética o problemas cortos tipo GSM8K; el modelo obtuvo 96–98 aciertos sobre 100 en esa tarea, por lo que es fiable para cálculos escolares o comprobaciones rápidas siempre que la consulta quepa en 2.048 tokens.
- **Prototipado de aplicaciones edge con LiteRT-LM**: developers que construyen apps para Apple Silicon pueden embeber el modelo usando la API Python de LiteRT-LM (`litert_lm.Engine`, `Conversation.send_message`) sin infraestructura de servidor, aprovechando el backend GPU del runtime de Google.
- **Investigación en cuantización int8 vs int4**: el repositorio publica dos archivos (int8 e int4 en cuatro grupos de capas) con observaciones de velocidad y precisión, útiles como banco de pruebas para estudios de trade-off precisión/rendimiento en MoE.
- **Evaluación de modo thinking en MoE**: el autor documenta diferencias de comportamiento entre fp16 y fp32 en el modo thinking, por lo que el modelo sirve como caso de estudio sobre fragmentación numérica en inferencia de MoE con activaciones reducidas.
- **Chat de contexto corto en escritorio**: conversaciones multi-turno con ventana pequeña (una o dos preguntas seguidas) en una Mac con Apple Silicon, adecuado para asistentes de productividad o edición de texto sin necesidad de conexión a internet.

## Benchmarks y rendimiento

| Metrica | Valor | Configuracion |
|---|---|---|
| GSM8K test 0–99 (aciertos) | 98/100 | Archivo principal, thinking off, nightly 0.21.0.dev20261203 |
| GSM8K test 0–99 (aciertos) | 96/100 | Archivo fp32, thinking off, LiteRT-LM 0.21.0 |
| Aciertos con thinking on (9 preguntas) | 9/9 | Archivo fp32, LiteRT-LM 0.21.0 |
| Aciertos con thinking on (9 preguntas) | 7 fallos vacios de 9 | Archivo principal en fp16, LiteRT-LM 0.21.0 |
| Decode, 256 tokens | 109.6 tokens/s | Archivo principal, fp16, LiteRT-LM 0.21.0, mediana de 6 procesos |
| Decode, 256 tokens | 104.0 tokens/s | Archivo principal, fp32 (activation_data_type), LiteRT-LM 0.21.0 |
| Prefill, prompt 1.024 tokens | 1.935 tokens/s | Archivo principal, fp16, LiteRT-LM 0.21.0 |
| Prefill, prompt 1.024 tokens | 1.444 tokens/s | Archivo principal, fp32 (activation_data_type), LiteRT-LM 0.21.0 |

Hardware de referencia: Mac Studio M4 Max con 128 GB de RAM y macOS 27.0. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible; solo figura la evaluación de GSM8K descrita por el autor.

## Requisitos de hardware

- **VRAM/RAM estimada**: el repositorio ocupa 33.2 GB, que es el tamaño combinado de todos los archivos publicados (int8, int4 y fp32). El archivo principal int8 se infiere en torno a 10–15 GB por el tamaño del MoE, aunque el autor no da cifra exacta de memoria en ejecución; el hardware probado fue una Mac Studio M4 Max con 128 GB unificados, gestionados por LiteRT-LM en GPU.
- **GPU recomendadas**: GPU integrada de Apple Silicon (el autor probó M4 Max). El archivo tiene `backend_constraint: gpu`, por lo que no arranca en CPU con LiteRT-LM 0.21.0 (error `Main backend constraint mismatch`).
- **Consumer GPU**: no hay información sobre GPUs NVIDIA/AMD; el archivo está pensado únicamente para el backend GPU de LiteRT-LM, que el autor describe en el contexto de Macs con Apple Silicon.
- **Opciones de despliegue**: LiteRT-LM (`litert_lm.Engine` con `Backend.GPU()`), en versiones 0.21.0 estable o nightly `0.21.0.dev20261203` / `0.22.0.dev20261221`. Para CPU hay que usar el archivo de OpenBMB (`sparse_mixed/minicpm5-sparse_mixed.litertlm`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: 104–110 tokens/s en decode y 1.444–1.935 tokens/s en prefill sobre M4 Max en las condiciones descritas (ver tabla de benchmarks). El autor advierte que con thinking activado, LiteRT-LM por defecto re-prefilla el mensaje y la respuesta en la KV cache tras cada turno, con coste adicional no medido.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Backend/Formato |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-GPU-LiteRT (este) | 15B | 2.5B | 2.048 | Apache-2.0 | `.litertlm` (LiteRT-LM GPU) |
| openbmb/MiniCPM5-15B-A2.5B-LiteRT (oficial) | 15B | 2.5B | no disponible | Apache-2.0 (base) | `.litertlm` (CPU y GPU; mixed sparse) |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B | 2.5B | no disponible | no disponible | pesos sin convertir |

No se dispone de datos de otros modelos de la misma categoría (tamano o tarea) en la información proporcionada; los únicos comparables son las variantes del propio modelo base de OpenBMB, que difieren únicamente en backend y formato de distribución. No hay cifras comparativas de MMLU, HumanEval u otros benchmarks frente a alternativas.

## Limitaciones y advertencias

- **Contexto muy reducido**: 2.048 tokens para prompt y respuesta combinados. Cualquier mensaje que exceda lo que queda de ventana falla con `RESOURCE_EXHAUSTED`. Esto impide casos de uso con documentos largos, RAG extenso o conversaciones de muchos turnos.
- **Restricción de backend**: desde el 2026-12-23 el header incluye `backend_constraint: gpu`. LiteRT-LM 0.21.0 no arranca el archivo en CPU; para CPU hay que usar el archivo oficial de OpenBMB.
- **Bug de thinking con fp16**: con LiteRT-LM 0.21.0 y activaciones fp16, el modo thinking produce respuestas vacías en 7 de 9 casos y loguea `Invalid decode and sample result`. Mitigaciones documentadas: usar el archivo fp32, pasar `activation_data_type=litert_lm.ActivationDataType.FLOAT32` al motor, mantener thinking desactivado o reiniciar el proceso si ya se ha usado thinking en fp16.
- **Riesgo de alucinación**: no hay evaluación de alucinación; el modelo es el base MiniCPM5-15B-A2.5B y no se modifica su comportamiento generativo, por lo que hereda cualquier sesgo o error del original.
- **Sesgos e idiomas**: no se dispone de datos sobre sesgos ni sobre el conjunto de idiomas soportados; la model card no lista una lista de idiomas.
- **Variantes int4**: el segundo archivo (int4 en cuatro grupos de capas) decodifica más rápido pero acierta menos preguntas de GSM8K; además no se verificó en GPU con LiteRT-LM 0.21.0, solo con nightlies.
- **Licencia**: Apache-2.0 con condiciones estándar; el autor no añade restricciones adicionales en la información disponible, aunque la licencia del modelo base original debería verificarse por separado.
- **Dependencias frágiles**: el archivo ha sido validado principalmente contra nightlies concretas (`0.21.0.dev20261203`, `0.22.0.dev20261221`); el release estable 0.21.0 requiere reparaciones adicionales (fp32 o desactivar thinking). El comportamiento en futuras versiones no está garantizado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mlboydaisuke/MiniCPM5-15B-A2.5B-GPU-LiteRT
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- LiteRT-LM oficial de OpenBMB: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-LiteRT
- Runtime LiteRT-LM (Google AI Edge): https://github.com/google-ai-edge/LiteRT-LM

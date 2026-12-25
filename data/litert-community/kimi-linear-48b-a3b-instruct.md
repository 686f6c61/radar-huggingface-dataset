# litert-community/Kimi-Linear-48B-A3B-Instruct

## Resumen
Kimi-Linear-48B-A3B-Instruct en LiteRT-LM es la conversion a LiteRT-LM del modelo moonshotai/Kimi-Linear-48B-A3B-Instruct, un transformer híbrido con mezcla de expertos (MoE) de 48B parámetros totales y 3B activos. La conversión la mantiene la comunidad litert-community para ejecutar el modelo en el runtime LiteRT-LM de Google, orientado a inferencia en Mac con GPU (WebGPU) o CPU.

El modelo original combina 20 capas de Kimi Delta Attention (atención lineal recurrente) con 7 capas MLA (Multi-head Latent Attention) y una capa MoE de 256 expertos con 8 activos por token más un experto compartido, 27 capas en total. La conversión rebaja la longitud de contexto a 4096 tokens (el modelo original soporta hasta 1M) y sirve archivos cuantizados en int8 de 50,50 GB y 55,29 GB.

Es relevante para quienes quieran probar el modelo original en un runtime no estándar sin PyTorch: la model card reporta 61,03 tok/s en decodificación con GPU WebGPU y 11,98 tok/s con CPU XNNPACK a 12 hilos sobre un Apple M4 Max, aunque requiere compilar LiteRT-LM desde fuente porque las versiones publicadas en PyPI (0.19.1, 0.19.2) rechazan la activación SiLU de los expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 20 capas Kimi Delta Attention (atención lineal recurrente) + 7 capas MLA + MoE de 256 expertos (8 activos por token + 1 compartido); 27 capas en total |
| Parametros totales | 48B (según nomenclatura del modelo base) |
| Parametros activos | 3B |
| Longitud de contexto | 4096 tokens en los archivos LiteRT-LM publicados (el modelo base soporta hasta 1M) |
| Tipos de cuantizacion | Int8 lineal por canal (token embedding en fp32) en `kimi_linear_48b_a3b_int8_ekv4096.litertlm`; expertos int8 por canal y resto en fp32 en `kimi_linear_48b_a3b_mixed_int8_cpu_ekv4096.litertlm` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `.litertlm` (runtime LiteRT-LM), dos archivos: 50,50 GB y 55,29 GB |

## Arquitectura y entrenamiento
El modelo base moonshotai/Kimi-Linear-48B-A3B-Instruct es un transformer híbrido con 27 capas: 20 capas de Kimi Delta Attention (atención con estado recurrente, lineal) y 7 capas de Multi-head Latent Attention (MLA). La capa de mezcla de expertos contiene 256 expertos con 8 activos por token más un experto compartido, lo que da 3B parámetros activos de los 48B totales. La activación de los expertos es SiLU, causa del problema de compatibilidad con los kernels MoE de LiteRT-LM.

Esta versión de litert-community es solo una conversión a LiteRT-LM del modelo original, realizada con un graph writer de litert-torch (commit `67f11e8`) y LiteRT-LM compilado desde fuente (commit `02d7e8d8`). No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF, DPO) en la información proporcionada; el modelo original está referenciado con el paper arXiv:2510.26692.

## Capacidades
- Generación de texto en inglés.
- Razonamiento de un solo turno y conversaciones multi-turno (verificada una conversación de 3 turnos).
- Soporte de modo instructivo (variante Instruct).
- Aritmética básica y preguntas cortas verificadas en las pruebas de precisión de la model card (12 preguntas y conversación de 3 turnos).
- No se documentan en la información disponible capacidades de tool calling, function calling, visión, audio, agentes ni modo de razonamiento explícito (thinking).
- Capacidades multilingües: solo inglés declarado.

## Casos de uso
- Experimentación con LiteRT-LM en Mac: probar el modelo con el runtime de Google en WebGPU o CPU XNNPACK para evaluar velocidad de prefill/decodificación antes de migrar a otro stack de inferencia.
- Inferencia sin PyTorch en entorno Apple Silicon: ejecutar el modelo en un Apple M4 Max (128 GB) usando el archivo int8 por GPU WebGPU, que alcanza 61,03 tok/s en decodificación.
- Pruebas de cuantización int8 de un MoE con 256 expertos: los dos archivos permiten comparar cuantizar todas las capas lineales a int8 frente a cuantizar solo expertos (55,29 GB en fp32 para el resto) y ver el impacto en velocidad de decodificación.
- Evaluación de conversaciones cortas en castellano técnico/preguntas simples de uso general: el contexto es 4096 tokens, suficiente para turnos breves, aunque el modelo solo está declarado en inglés.
- Generación de texto en pipelines locales de bajo throughput: 9,72 a 11,98 tok/s en CPU de 12 hilos sobre un M4 Max, apta para herramientas internas interactivas.
- Comparación de precisión frente a Transformers: la model card documenta 12/12 veredictos idénticos y 12/12 finalizaciones con token de parada, útil como test de regresión de la conversión.

## Benchmarks y rendimiento
La model card no publica resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.). Solo publica velocidad de inferencia y pruebas de precisión:

| Archivo | Backend | Prefill (tok/s) | Decode (tok/s) | Huella pico |
|---|---|---|---:|---:|---:|
| `int8_ekv4096` | GPU WebGPU | 707,93 | 61,03 | 67 GB |
| `int8_ekv4096` | CPU XNNPACK, 12 hilos | 134,31 | 11,98 | 6,9 GB |
| `mixed_int8_cpu_ekv4096` | CPU XNNPACK, 12 hilos | 134,09 | 9,72 | 19 GB |

Medido en Apple M4 Max (128 GB) con 1.024 tokens de prefill y 256 de decodificación, los días 13, 14 y 15 de noviembre de 2026.

Pruebas de precisión (greedy, frente a Transformers en bf16 calculado en fp32):

| Archivo | Backend | Mismo veredicto que Transformers | Termina con token de parada | 3 turnos |
|---|---|---:|---:|---|
| `int8_ekv4096` | GPU WebGPU | 12/12 | 12/12 | pasa |
| `int8_ekv4096` | CPU XNNPACK | 12/12 | 12/12 | pasa |
| `mixed_int8_cpu_ekv4096` | CPU XNNPACK | 12/12 | 12/12 | pasa |

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: 50,50 GB para el archivo int8; 55,29 GB para el archivo mixto int8 CPU. Huella pico medida: 67 GB en GPU WebGPU con `int8`, 6,9 GB en CPU con `int8` y 19 GB en CPU con el mixto.
- GPU recomendadas: no se documentan GPUs dedicadas; la model card solo reporta Apple M4 Max (GPU WebGPU) y CPU XNNPACK a 12 hilos.
- GPU consumer: no cabe en ninguna consumer GPU con menos de 67 GB de memoria; no se documenta ejecución en RTX 4090 ni similares.
- Despliegue: runtime LiteRT-LM compilado desde fuente (commits `67f11e8` para litert-torch y `02d7e8d8` para LiteRT-LM). Las versiones 0.19.1 y 0.19.2 de PyPI no ejecutan estos archivos porque sus kernels `moe` rechazan SiLU; el soporte de SiLU está en los PRs abiertos de LiteRT #11192 y #11188. El comando GPU requiere `libLiteRtWebGpuAccelerator.dylib` en el mismo directorio.
- Latencia y throughput: 707,93 tok/s prefill y 61,03 tok/s decode en GPU WebGPU; 134,31 tok/s prefill y 11,98 tok/s decode en CPU de 12 hilos con el archivo int8; 134,09 tok/s prefill y 9,72 tok/s decode en CPU con el archivo mixto.
- Solo medido en escritorio Apple M4 Max (128 GB): no hay mediciones en Android (GPU ni CPU) ni en iOS/iPhone, y los archivos no caben en la memoria de un teléfono.

## Comparativa con modelos similares
No se proporcionan datos de otros modelos en la información disponible. Comparativa frente al modelo base original:

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| moonshotai/Kimi-Linear-48B-A3B-Instruct | 48B totales, 3B activos | Hasta 1M | MIT | Pesos originales (no especificado) |
| litert-community/Kimi-Linear-48B-A3B-Instruct (esta conversión) | 48B totales, 3B activos | 4096 tokens | MIT | `.litertlm` int8, 50,50 GB y 55,29 GB |

No hay modelos comparables adicionales documentados en la información disponible.

## Limitaciones y advertencias
- Contexto reducido a 4096 tokens en esta conversión, aunque el modelo base soporta hasta 1M.
- Una conversación por motor: las capas Kimi Delta Attention llevan estado recurrente, por lo que hay que crear un nuevo motor para cada conversación (issue LiteRT-LM #3165).
- Con el archivo CPU, si un mensaje falla por no caber en la ventana de contexto, todos los mensajes posteriores de esa conversación fallan (`Task failed with state: 7`); hay que empezar una conversación nueva en un motor nuevo.
- Las versiones de LiteRT-LM publicadas en PyPI (0.19.1 y 0.19.2) no ejecutan estos archivos: los kernels `moe` rechazan la activación SiLU de los expertos; es necesario compilar desde fuente.
- Para GPU WebGPU hace falta `libLiteRtWebGpuAccelerator.dylib` en el mismo directorio; sin él el comando falla con `Failed to run litert_lm: UNKNOWN: ERROR: [runtime/executor/llm_litert_compiled_model_executor_factory.cc:245]` (tras 17 segundos en la prueba).
- Solo se ha medido en Apple M4 Max (128 GB); no hay mediciones en Android ni iOS y los archivos no caben en un móvil.
- El modelo está declarado solo en inglés; calidad multilingüe no verificada.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos en la información disponible.
- Licencia MIT declarada, pero con enlace a la licencia del modelo base (moonshotai/Kimi-Linear-48B-A3B-Instruct); conviene revisar los términos completos del modelo original antes de uso comercial.

## Enlaces
- Hugging Face (esta conversión): https://huggingface.co/litert-community/Kimi-Linear-48B-A3B-Instruct
- Modelo base: https://huggingface.co/moonshotai/Kimi-Linear-48B-A3B-Instruct
- Notas de conversión y rendimiento: https://huggingface.co/litert-community/Kimi-Linear-48B-A3B-Instruct/blob/main/DETAILS.md
- Archivo int8: https://huggingface.co/litert-community/Kimi-Linear-48B-A3B-Instruct/blob/main/kimi_linear_48b_a3b_int8_ekv4096.litertlm
- Paper: https://arxiv.org/abs/2510.26692
- LiteRT pull request #11192: https://github.com/google-ai-edge/LiteRT/pull/11192
- LiteRT pull request #11188: https://github.com/google-ai-edge/LiteRT/pull/11188
- LiteRT-LM issue #3165: https://github.com/google-ai-edge/LiteRT-LM/issues/3165

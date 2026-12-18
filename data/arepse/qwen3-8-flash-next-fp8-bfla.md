# Arepse/Qwen3.8-Flash-Next-FP8-BFLA

## Resumen

Qwen3.8-Flash-Next-FP8-BFLA es un paquete de despliegue para vLLM publicado por el usuario Arepse que sirve los pesos originales de Qwen/Qwen3.8-Flash-Next-FP8 (Qwen) sustituyendo el prefill de atención densa por Block-Filtered Long-Context Attention (BFLA), una técnica descrita en el artículo arXiv:2605.12193, y manteniendo la atención dispersa nativa de Qwen (QSA) durante la decodificación. No es un modelo nuevo ni un ajuste fino: es una configuración de inferencia con un operador precompilado cargado desde el Hub de Hugging Face.

El objetivo es reducir el coste del prefill en ventanas de contexto muy largas (hasta 1.000.000 de tokens con YaRN 4x) sin degradar la calidad medida en tareas de agentes y contexto largo. Según las mediciones del autor, BFLA reduce el tiempo hasta el primer token (TTFT) de 18,557 s a 7,432 s en LongBench-v2 con una ventana de 1M, un factor de 2,50x, con una precisión prácticamente idéntica (58,05 % frente a 58,25 %).

Su relevancia es de nicho pero concreta: los modelos de la familia Qwen3.8-Flash-Next están orientados a tareas de agente con contexto masivo, y el cuello de botella en producción es el prefill. Esta distribución ofrece un camino reproducible para evaluar esa optimización en hardware de dos H200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención dispersa nativa de Qwen (QSA); BFLA en prefill y QSA en decodificación |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens con 4x YaRN |
| Tipos de cuantizacion | FP8 (pesos del modelo base Qwen3.8-Flash-Next-FP8) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 para los pesos; Apache 2.0 para el launcher |
| Formato de pesos | Safetensors (snapshot de Qwen3.8-Flash-Next-FP8) más operador BFLA precompilado desde huggingface.co/kernels/Arepse/bfla |
| Entrada | Texto |
| Tensor parallelism | 2 |
| Prefill por chunks | Activado, max_num_batched_tokens 16.384 |
| Peticiones concurrentes | Hasta 4 |
| Caché de prefijos | Automática, activada |
| Presupuesto BFLA | Ratio-K de 1/3, mínimo 2.048 y máximo 32.768 tokens |

## Arquitectura y entrenamiento

El componente diferencial es BFLA (Block-Filtered Long-Context Attention), presentado en el artículo arXiv:2605.12193 de Chong Wu y colaboradores (2026). La idea es filtrar por bloques las claves y valores que se procesan en el prefill, seleccionando un subconjunto con un presupuesto controlado (Ratio-K de 1/3, acotado entre 2.048 y 32.768 tokens) antes de aplicar la atención. En la fase de decodificación se delega en la atención dispersa nativa de Qwen (QSA), de modo que solo se modifica el coste del prefill, que es la fase dominante con contextos de cientos de miles de tokens.

No se dispone de información sobre el entrenamiento del modelo base en la documentación proporcionada: ni número de tokens, ni composición del dataset, ni si hubo RLHF o DPO. Tampoco se detalla la arquitectura interna de Qwen3.8-Flash-Next-FP8 más allá de que emplea atención dispersa nativa y cuantización FP8. El operador BFLA se distribuye precompilado y se carga desde el Hub, por lo que no requiere compilación en el entorno del usuario.

## Capacidades

- Generación de texto en inglés y otros idiomas (idiomas exactos no disponibles).
- Razonamiento y resolución de tareas de agente de múltiples pasos: los benchmarks declarados son DeepSWE 1.1 y Terminal Bench 2.1, ambos orientados a manipulación de repositorios y terminal.
- Modo de razonamiento opcional controlado mediante `enable_thinking` en `chat_template_kwargs`.
- Ventana de contexto de hasta 1.000.000 de tokens con YaRN 4x, apta para documentos y trazas de agente muy extensas.
- API compatible con OpenAI a través de vLLM, con caché de prefijos automática y prefill por chunks.
- Soporte de concurrencia limitada: hasta 4 peticiones simultáneas en la configuración recomendada.
- Capacidades de visión, audio o tool calling: no disponibles en la información proporcionada.

## Casos de uso

- Agentes de ingeniería de software sobre repositorios grandes: el modelo está evaluado en DeepSWE 1.1 (57,52 % pass@1) y Terminal Bench 2.1 (87,64 % pass@1), de modo que encaja en pipelines donde un agente explora código, ejecuta comandos y aplica parches con contexto de hasta 1M tokens.
- Análisis de documentación extensa con SLA de latencia: BFLA recorta el TTFT de 18,557 s a 7,432 s en cargas de 1M tokens, lo que hace viable servir consultas sobre corpus muy grandes en un solo paso de prefill.
- Automatización de operaciones en terminal: el 87,64 % en Terminal Bench 2.1 lo sitúa como candidato para agentes que interpretan salida de shell y ejecutan secuencias de comandos correctivas.
- Evaluación de técnicas de atención dispersa: el paquete permite reproducir la comparativa BFLA frente a QSA nativa con protocolos publicados, útil para equipos de investigación que quieran validar el artículo antes de adoptarlo.
- Servicio de chat con contexto largo y caché de prefijos: con la caché automática activada y hasta 4 tareas concurrentes, es adecuado para asistentes que reutilizan un mismo documento base entre peticiones.
- Prototipado de API compatible con OpenAI: el launcher expone `/v1/chat/completions` en el puerto 8000, lo que permite integrar el modelo en clientes existentes sin adaptadores adicionales.
- Investigación en compresión de contexto: el presupuesto Ratio-K configurable (1/3, entre 2.048 y 32.768 tokens) permite estudiar el compromiso entre coste de prefill y calidad de recuperación.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) con ventana de 1M tokens y decodificación QSA nativa. LongBench-v2 se midió con una sola petición activa y sin caché de prefijos; los benchmarks de agente usaron caché de prefijos con hasta cuatro tareas concurrentes.

| Benchmark | BFLA | QSA nativa | Referencia externa |
|---|---:|---:|---|
| LongBench-v2 accuracy | 58,05 % (292/503) | 58,25 % (293/503) | no disponible |
| LongBench-v2 TTFT medio | 7,432 s | 7,491 s | Prefill denso FA3: 18,557 s |
| DeepSWE 1.1 pass@1 | 57,52 % (65/113) | 58,41 % (66/113) | Qwen reporta 58,7 % con mini-SWE-agent y 256K de contexto |
| Terminal Bench 2.1 pass@1 | 87,64 % (78/89) | 84,27 % (75/89) | Artificial Analysis reporta 86,1 % con harness Terminus 2 |

La ganancia principal está en el TTFT: BFLA logra un factor de 2,50x frente al prefill denso con FA3, con una pérdida de precisión de 0,20 puntos en LongBench-v2 y de 0,89 puntos en DeepSWE 1.1, y una mejora de 3,37 puntos en Terminal Bench 2.1. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- Configuración de referencia: dos GPU NVIDIA H200 con tensor parallelism 2, sistema Linux x86-64, Python 3.12 y driver y toolkit compatibles con CUDA 13.0.
- VRAM estimada: no disponible de forma explícita; los pesos están en FP8 y el despliegue recomendado ocupa dos H200, lo que descarta en la práctica GPUs de consumo para la configuración documentada.
- GPUs de consumo: no se documenta soporte en RTX 4090 ni en tarjetas con menos memoria; la ventana de 1M tokens y el tensor parallelism 2 hacen inviable ese escenario con la configuración publicada.
- Opciones de despliegue: vLLM a través del launcher `serve.sh` incluido en el repositorio; no se mencionan llama.cpp, Ollama ni TGI.
- Límites de servicio: `max_num_batched_tokens` de 16.384 tokens por paso del planificador, hasta 4 peticiones concurrentes, prefill por chunks y caché de prefijos automática.
- Latencia: TTFT medio de 7,432 s con BFLA frente a 18,557 s con prefill denso FA3 en LongBench-v2 con 1M de tokens y una sola petición activa. El throughput no está disponible.

## Comparativa con modelos similares

| Modelo | Contexto | DeepSWE 1.1 | Terminal Bench 2.1 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen3.8-Flash-Next-FP8-BFLA | 1M (YaRN 4x) | 57,52 % | 87,64 % | qwen-community-1.0 (pesos) + Apache 2.0 (launcher) | Hugging Face, launcher vLLM |
| Qwen3.8-Flash-Next-FP8 (QSA nativa) | 1M (YaRN 4x) | 58,41 % | 84,27 % | qwen-community-1.0 | Hugging Face, vLLM |
| Qwen3.8-Flash-Next (referencia del autor) | 256K en la evaluación citada | 58,7 % | 86,1 % (Terminus 2) | qwen-community-1.0 | Hugging Face |

La comparativa se limita a variantes de la misma familia porque no se dispone de datos de modelos de otros fabricantes en la información proporcionada. Frente a QSA nativa, BFLA intercambia menos de un punto de pass@1 en DeepSWE por una reducción de 2,50x en TTFT; frente a la cifra publicada por Qwen con 256K de contexto, la diferencia en DeepSWE es de 1,18 puntos, atribuible en parte a la ventana de 1M y al distinto agente utilizado.

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y marcados como no verificados; no han pasado por una evaluación independiente.
- El paquete no es un modelo entrenado: la calidad final depende íntegramente de Qwen3.8-Flash-Next-FP8 y de la fidelidad de la aproximación BFLA, que descarta bloques de contexto y puede degradar tareas de recuperación fina no cubiertas por los benchmarks publicados.
- La licencia de los pesos es Qwen Community License 1.0, con condiciones específicas para uso comercial; el launcher es Apache 2.0. Es necesario revisar el texto completo antes de desplegar en producción.
- El despliegue documentado exige dos H200 y CUDA 13.0, lo que restringe el acceso a equipos con ese hardware; no hay ruta oficial para GPUs de consumo.
- La concurrencia está limitada a 4 peticiones y el presupuesto de tokens por paso a 16.384, lo que condiciona el throughput en cargas de alta demanda.
- No se especifican los idiomas soportados ni el comportamiento multilingüe; la documentación está íntegramente en inglés.
- La ventana de 1M depende de YaRN 4x, una extrapolación de contexto que puede perder precisión en posiciones muy alejadas del inicio.
- Riesgo de alucinación y sesgos: no hay información específica en la documentación proporcionada.
- El operador BFLA se carga como binario precompilado desde el Hub, lo que introduce una dependencia de terceros en la cadena de suministro del despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arepse/Qwen3.8-Flash-Next-FP8-BFLA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Model card de Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Resultados de benchmarks de Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next#benchmark-results
- Repositorio BFLA: https://github.com/Alicewithrabbit/BFLA
- Protocolos de evaluación con 1M de contexto: https://github.com/Alicewithrabbit/BFLA#evaluation-with-a-1m-token-context-window
- Artículo BFLA (arXiv): https://arxiv.org/abs/2605.12193
- Operador BFLA precompilado: https://huggingface.co/kernels/Arepse/bfla
- Licencia Qwen Community 1.0: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8/blob/236dfdf285828023ca3bcd3f37366c58a3469b13/LICENSE
- Resultados de Terminal Bench 2.1 en Artificial Analysis: https://artificialanalysis.ai/evaluations/terminalbench-2-1

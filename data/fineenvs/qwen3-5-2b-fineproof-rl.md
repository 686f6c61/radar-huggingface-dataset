# FineEnvs/Qwen3.5-2B-FineProof-RL

## Resumen

Qwen3.5-2B-FineProof-RL es un ajuste fino por refuerzo del modelo Qwen/Qwen3.5-2B, desarrollado por FineEnvs, especializado en la redacción de demostraciones matemáticas de estilo olimpiada. El modelo parte del checkpoint base sin fase previa de SFT (supervised fine-tuning) y se entrena exclusivamente con aprendizaje por refuerzo (GRPO asíncrono de TRL) usando como recompensa la puntuación de un juez LLM (gpt-oss-20b) que evalúa cada demostración de 0 a 7 según el esquema de corrección del propio problema.

El modelo resuelve un problema concreto: los modelos pequeños tienden a producir argumentos incompletos o saltos injustificados en demostraciones formales. Mediante RL con un juez estricto, el modelo aprende a estructurar demostraciones más completas y a encontrar pasos clave que el modelo base omitía. Es relevante porque demuestra que un modelo de solo 2.213 millones de parámetros puede mejorar sustancialmente en razonamiento matemático riguroso con un presupuesto de entrenamiento modesto (28 horas en 4×H200, unos 580 dólares de GPU más 241 dólares de llamadas al juez).

Arquitectura transformer (familia Qwen3.5), 2.213.241.664 parámetros totales, contexto de entrenamiento y evaluación de hasta 32.768 tokens de salida (servido con `--max-model-len 40960`), licencia Apache 2.0 y pesos en safetensors bf16. El modelo opera en modo no-thinking: escribe la demostración directamente, sin etiquetas think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), modo no-thinking |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens en servicio vLLM; 32.768 tokens de salida en entrenamiento/evaluación |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 2.213 millones de parámetros derivado de Qwen/Qwen3.5-2B. No hay SFT: el ajuste se realiza íntegramente con RL sobre el checkpoint base. El algoritmo es AsyncGRPO de TRL, con 500 actualizaciones de 128 rollouts cada una (8 problemas × 16 muestras por actualización). La función objetivo usa ventaja = recompensa − media del grupo, sin división por desviación estándar, y suma las pérdidas por token dividiendo por 32.768, siguiendo el enfoque de QED-Nano y Dr. GRPO. El optimizador es AdamW de 8 bits con tasa de aprendizaje 1e-6, 10 actualizaciones de warm-up y pesos maestros en fp32.

Los datos de entrenamiento son 1.024 problemas de FineProofs-RL, muestreados de los 1.066 en los que el modelo base de QED-Nano promediaba entre 0.5 y 0.9. La recompensa es la puntuación de rúbrica de gpt-oss-20b dividida entre 7, promediando 2 calificaciones; una demostración truncada a 32.768 tokens puntúa 0. El entrenamiento se sirvió a través de FineProofEnvs como tareas Harbor, con la integración Harbor de OpenEnv. El muestreo se realizó a temperatura 0.8 con hasta 32.768 tokens de salida. El entrenamiento consumió 28 horas en un job de 4×H200 (aproximadamente 580 dólares de GPU) más 241 dólares en llamadas al juez.

## Capacidades

- Generación de demostraciones matemáticas de olimpiada en Markdown con LaTeX, en inglés.
- Razonamiento matemático multi-paso orientado a pruebas rigurosas: el modelo justifica cada afirmación y cita solo teoremas estándar con nombre.
- Resolución de problemas que piden un valor o un conjunto de valores, con enunciado y demostración del resultado.
- Modo no-thinking: escribe la demostración directamente, sin etiquetas think, tal como se entrenó.
- Trabajo de scratch previo en la propia respuesta: con frecuencia desarrolla el problema antes de la demostración final y la envuelve en un bloque Markdown.
- Sin soporte de tool calling ni function calling documentado.
- Sin capacidades de visión, audio ni agentes multi-paso documentadas (a pesar del tag image-text-to-text del repo, la model card no describe uso multimodal).
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Generación de demostraciones de olimpiada para entrenamiento de evaluadores: el modelo produce pruebas completas en Markdown/LaTeX que pueden usarse como datos de referencia o para calibrar jueces LLM en pipelines de evaluación matemática.
- Aumento de datos para investigación en razonamiento formal: generar múltiples demostraciones por problema (temperatura 0.8, hasta 32.768 tokens) para filtrar las de mayor puntuación y construir datasets de SFT o preferencias.
- Asistente de estudio de matemáticas de competición: resolver problemas de olimpiada con justificación paso a paso, adecuado para estudiantes que necesitan ver el razonamiento completo y no solo la respuesta.
- Verificación cruzada de soluciones: dado un problema y una solución candidata, el modelo puede generar su propia demostración para que un revisor humano o un juez LLM compare argumentos y detecte pasos no justificados.
- Benchmark de jueces LLM: el modelo y sus runs publicados (FineEnvs/fineproof-rl-runs) sirven para estudiar el comportamiento de jueces tipo gpt-oss en corrección de demostraciones, incluyendo sus sesgos de indulgencia.
- Prototipado de entornos de RL: el harness FineProofEnvs y este checkpoint sirven como plantilla reproducible para entrenar modelos pequeños con recompensas basadas en jueces en dominios de razonamiento.
- Despliegue en infraestructura modesta: con 2.2B parámetros y licencia Apache 2.0, puede servirse con vLLM en una sola GPU para experimentos internos de generación de pruebas matemáticas.

## Benchmarks y rendimiento

Evaluación held-out: 64 problemas × 4 intentos, sobre el conjunto FineProofs-RL-test filtrado a problemas cuya demostración de referencia gpt-oss-120b puntúa al menos 6/7. Ningún problema de test está en los datos de entrenamiento.

| Metrica | Qwen3.5-2B | Este modelo | Cambio (emparejado por problema) |
|---|---:|---:|---:|
| Puntuación media de rúbrica, juez gpt-oss-20b (juez de entrenamiento) | 0.217 | 0.407 | +0.190 ± 0.030 |
| Puntuación media de rúbrica, recalificación con gpt-oss-120b, high effort | 0.259 | 0.464 | +0.204 ± 0.034 |
| Intentos con puntuación completa (7/7) | 12.1% | 25.4% | no disponible |
| Problemas con al menos un intento 7/7 (pass@4) | 26.6% | 40.6% | no disponible |

Datos adicionales: 47 problemas mejoraron y 6 empeoraron. El checkpoint evaluado es el último (update 500), no el mejor, de modo que la selección no miró la evaluación. Si las demostraciones truncadas a 32.768 tokens se puntúan como en entrenamiento (0), el modelo obtiene 0.395 y la ganancia es +0.179 ± 0.027.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4,4 GB de pesos más caché KV; con contexto de 40.960 tokens la caché KV puede dominar el consumo, por lo que se recomienda al menos 24 GB para contextos largos.
- GPU recomendadas: H200 (usada en entrenamiento), A100 80 GB, H100; para inferencia con contexto completo, A100 40 GB o superior.
- Cabe en GPU de consumo: sí en bf16 con contextos moderados en RTX 4090 (24 GB) o RTX 3090 (24 GB); con cuantización a 8 bits o 4 bits cabría en GPUs de 12-16 GB, aunque el autor no publica pesos cuantizados.
- Opciones de despliegue: vLLM es el recomendado por el autor (`vllm serve FineEnvs/Qwen3.5-2B-FineProof-RL --max-model-len 40960`); también es compatible con transformers. No se documentan Ollama, llama.cpp ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la eval del autor | Licencia |
|---|---|---|---|---|
| Qwen3.5-2B-FineProof-RL | 2,21B | 40.960 (servicio) | 0.407 media de rúbrica (juez 20b); 0.464 (juez 120b) | Apache 2.0 |
| Qwen/Qwen3.5-2B (base) | 2,21B | no disponible | 0.217 media de rúbrica (juez 20b); 0.259 (juez 120b) | Apache 2.0 |
| QED-Nano (referencia del reward) | no disponible | no disponible | no disponible | no disponible |

La comparativa con otros modelos pequeños de razonamiento matemático (por ejemplo, variantes de Qwen2.5-Math o modelos especializados en pruebas) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El juez es el objetivo: entrenamiento y evaluación principal usan jueces gpt-oss. Una auditoría manual de cuatro demostraciones con 7/7 encontró la idea clave en las cuatro, pero dos contenían afirmaciones falsas o una contradicción sin resolver que un corrector cuidadoso puntuaría en torno a 4/7. Las puntuaciones absolutas son optimistas.
- Trabajo de scratch en la respuesta: en modo no-thinking el modelo suele desarrollar el problema en la propia respuesta antes de la demostración final y la envuelve en un bloque Markdown, lo que complica la extracción automática.
- Alcance estrecho: solo matemáticas de olimpiada en inglés; no se documenta rendimiento en otros dominios ni idiomas.
- Riesgo de alucinación: el modelo puede citar resultados no estándar o dejar pasos no justificados, especialmente en problemas fuera de la distribución de FineProofs-RL.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se distribuye sin garantías y el autor no documenta evaluaciones de seguridad.
- En producción, conviene validar las demostraciones con un corrector humano o un juez de mayor capacidad (gpt-oss-120b) y no confiar en la puntuación del juez de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FineEnvs/Qwen3.5-2B-FineProof-RL
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Blog post: https://huggingface.co/blog/FineEnvs/fineproofenvs-rl-2b-prover
- Dashboard de entrenamiento (Trackio): https://huggingface.co/spaces/FineEnvs/fineproof-rl-trackio
- Runs de evaluación: https://huggingface.co/datasets/FineEnvs/fineproof-rl-runs
- Código, receta y resultados completos: https://github.com/adithya-s-k/FineEnvs/tree/main/08-math-environments/fineproof
- RESULTS.md: https://github.com/adithya-s-k/FineEnvs/blob/main/08-math-environments/fineproof/training/RESULTS.md
- Dataset de entrenamiento: https://huggingface.co/datasets/FineEnvs/fineproof-envs-train
- Dataset de test: https://huggingface.co/datasets/FineEnvs/fineproof-envs-test
- Dataset FineProofs-RL: https://huggingface.co/datasets/lm-provers/FineProofs-RL
- Blogpost de QED-Nano: https://huggingface.co/spaces/lm-provers/qed-nano-blogpost
- Colección FineProofEnvs: https://huggingface.co/collections/FineEnvs/fineproofenvs-6b057b65f75cc8afbc1579aa

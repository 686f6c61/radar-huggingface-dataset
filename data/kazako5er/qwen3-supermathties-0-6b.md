# kazako5er/Qwen3-SuperMathTies-0.6B

## Resumen

Qwen3-SuperMathTies-0.6B es un modelo de lenguaje causal de 0,6 mil millones de parámetros creado por el usuario kazako5er mediante la fusión de dos ajustes especializados del Qwen3-0.6B original: Qwen3-0.6B-Math-Expert (suayptalha) y PhantomReasoning-Qwen3-0.6B-gsminf (kilian-group). El objetivo declarado es mejorar el rendimiento en problemas de matematicas de nivel de instituto, bachillerato y universidad, combinando las capacidades de resolución matemática de un modelo con las de razonamiento reforzado del otro.

La fusión se realizó con la técnica TIES (Trim, Elect, Merge), que poda parámetros redundantes y resuelve conflictos de signo entre los modelos fuente antes de combinar los pesos, preservando el modelo base Qwen3-0.6B como ancla. El resultado es un checkpoint en precisión bfloat16 con una ventana de contexto de 32.768 tokens (40.960 embeddings de posición máximos) y soporte multilingüe declarado para inglés, chino, árabe, amárico y otros idiomas.

El modelo es relevante porque demuestra que técnicas de model merging pueden producir especializaciones matemáticas funcionales en el rango sub-1B, un tamaño desplegable en hardware de consumo. Su licencia MIT y su compatibilidad con transformers, text-generation-inference y vLLM lo hacen accesible para experimentación e integración en pipelines ligeros de razonamiento matemático.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen3) |
| Parametros totales | 751.632.384 (~0,75B segun safetensors; 0,6B nominal) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (40.960 max position embeddings) |
| Tipos de cuantizacion | bfloat16 nativo; GGUF Q6_K disponible en repo separado |
| Idiomas soportados | Ingles, chino, arabe, amharico y otros (multilingue) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers); GGUF en repo derivado |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso basado en la arquitectura Qwen3, con 28 capas (el rango de fusión aplicado es [0, 28]). No se trata de un modelo entrenado desde cero, sino de una fusión de pesos (model merging) mediante el método TIES, que opera en tres fases: poda de parámetros de baja magnitud (density 0,5), elección de signo por consenso entre los modelos fuente y combinación ponderada con normalización. Los dos modelos fuente se fusionan con peso 0,5 cada uno sobre el modelo base Qwen3-0.6B, con máscara int8 y normalización activadas.

Los modelos de origen aportan especializaciones complementarias: Qwen3-0.6B-Math-Expert está ajustado para resolución de problemas matemáticos, y PhantomReasoning-Qwen3-0.6B-gsminf incorpora razonamiento reforzado entrenado sobre GSM8K (según su nombre, con técnicas de SFT y GRPO). La model card indica que la fusión combina SFT y GRPO de los progenitores. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni detalles sobre RLHF/DPO más allá de la mención a GRPO en los modelos fuente. El checkpoint se distribuye en bfloat16.

## Capacidades

- Generación de texto y razonamiento paso a paso en problemas matemáticos, con soporte de modo thinking (etiquetas think) activable mediante `enable_thinking=True`.
- Resolución de ecuaciones, problemas de nivel de instituto, bachillerato y universidad, con formato de respuesta final en `\boxed{}`.
- Razonamiento multi-paso orientado a matemáticas (herencia de PhantomReasoning y Math-Expert).
- Conversación multi-turno mediante plantilla de chat de Qwen3.
- Capacidades multilingües declaradas: inglés, chino, árabe, amárico y otros.
- Compatibilidad con vLLM usando `--enable-reasoning` y el parser `deepseek_r1`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Capacidades de agentes: no documentadas explícitamente.

## Casos de uso

- Resolución asistida de problemas matemáticos: el modelo recibe un enunciado y genera una cadena de razonamiento paso a paso con la respuesta final en `\boxed{}`, adecuado para herramientas educativas de matemáticas de bachillerato y universidad.
- Tutoría automática de matemáticas: con 32.768 tokens de contexto puede mantener conversaciones multi-turno donde el estudiante plantea un problema, recibe la solución razonada y pide aclaraciones sobre pasos intermedios.
- Generación de datasets sintéticos de razonamiento matemático: al ser un modelo pequeño y con licencia MIT, puede usarse para producir trazas de razonamiento a gran escala que alimenten el entrenamiento de modelos mayores.
- Evaluación y benchmarking de técnicas de merging: sirve como caso de estudio reproducible de la técnica TIES aplicada a modelos sub-1B, útil para investigadores que comparan estrategias de fusión.
- Despliegue en entornos con recursos limitados: con ~0,75B parámetros en bf16 (aproximadamente 1,5 GB) o GGUF Q6_K, puede ejecutarse en CPU o GPU de consumo para tareas de razonamiento matemático en local.
- Integración en pipelines de CI/CD para verificación matemática: mediante vLLM con parser de razonamiento, puede incorporarse a flujos que validan o resuelven expresiones matemáticas en documentación técnica o tests.
- Prototipado rápido de asistentes conversacionales especializados: su plantilla de chat y compatibilidad con text-generation-inference permiten levantar un endpoint compatible con la API de OpenAI para demos.

## Benchmarks y rendimiento

La model card incluye una imagen comparativa (`bench.png`) y tablas crudas de `lm-eval` (`txt.txt`), pero los valores numéricos no están transcritos en la información textual proporcionada. La tabla de modelos comparados incluye 13 checkpoints de la familia Qwen3-0.6B (Math-Expert, PhantomReasoning, RSI Iteration 1, Qwen3 original, GanitLLM SFT+CGRPO, OpenR1 Math SFT, OPD Distill, Math and Code Reasoning, R1-SFT, Qwen3-8B-SFT, Kimina-Prover-RL y Kimina-Prover-Distill).

No se han publicado resultados numéricos de benchmarks en la información textual disponible; los datos existen únicamente como imagen y fichero de texto enlazados en el repositorio.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 1,5 GB para los pesos (751M parámetros × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en GGUF Q6_K: aproximadamente 0,6-0,7 GB para los pesos, más overhead.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bf16 con contexto moderado; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas. Cabe holgadamente en GPU de consumo.
- CPU: viable con llama.cpp u Ollama usando la versión GGUF, con latencia mayor.
- Opciones de despliegue: transformers, vLLM (`--max-model-len 32768 --enable-reasoning --reasoning-parser deepseek_r1`), text-generation-inference, llama.cpp y Ollama (vía GGUF).
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño, se espera throughput alto en GPU modernas, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-SuperMathTies-0.6B | ~0,75B | 32.768 | Matemáticas (merge TIES) | MIT | Hugging Face |
| Qwen3-0.6B-Math-Expert | 0,6B | no disponible | Matemáticas (SFT) | no disponible | Hugging Face |
| PhantomReasoning-Qwen3-0.6B-gsminf | 0,6B | no disponible | Razonamiento matemático (GSM8K) | no disponible | Hugging Face |
| Qwen3-0.6B (original) | 0,6B | 32.768 | Propósito general | Apache 2.0 | Hugging Face |
| Kimina-Prover-RL-0.6B | 0,6B | no disponible | Demostración formal | no disponible | Hugging Face |

El modelo se posiciona como una alternativa fusionada que combina las fortalezas de dos especializaciones matemáticas sobre la misma base Qwen3-0.6B, con licencia MIT (más permisiva que la Apache 2.0 del original en cuanto a atribución, aunque ambas permiten uso comercial). Los datos de rendimiento comparativo están en la imagen de benchmarks del repositorio, no transcritos aquí.

## Limitaciones y advertencias

- Tamaño reducido (0,6B nominal): capacidad limitada para razonamiento complejo, problemas matemáticos de alto nivel o contextos que requieran conocimiento extenso del mundo.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar pasos de razonamiento plausibles pero incorrectos, especialmente en problemas fuera de su distribución de entrenamiento.
- Es una fusión de pesos, no un modelo entrenado de forma independiente: el comportamiento puede ser menos predecible que el de un checkpoint con SFT/RLHF dedicado, y puede heredar sesgos o artefactos de los modelos fuente.
- Idiomas: aunque se declaran inglés, chino, árabe, amárico y otros, no hay evaluación publicada de calidad por idioma; el rendimiento en castellano no está documentado.
- Contexto: la ventana es de 32.768 tokens, pero la calidad en contextos largos no está validada en la información disponible.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías; conviene revisar las licencias de los modelos fuente por si imponen restricciones adicionales.
- Sin datos publicados de benchmarks en formato textual: la evaluación comparativa depende de la imagen y el fichero del repositorio, que no se han podido verificar numéricamente.
- Soporte de tool calling y agentes no documentado: no asumir su disponibilidad en producción sin validación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kazako5er/Qwen3-SuperMathTies-0.6B
- Versión GGUF Q6_K: https://huggingface.co/kazako5er/Qwen3-SuperMathTies-0.6B-GGUF
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo fuente Math-Expert: https://huggingface.co/suayptalha/Qwen3-0.6B-Math-Expert
- Modelo fuente PhantomReasoning: https://huggingface.co/kilian-group/PhantomReasoning-Qwen3-0.6B-gsminf
- Paper TIES (arXiv:2306.01708): https://arxiv.org/abs/2306.01708
- Repositorio mergekit: https://github.com/arcee-ai/mergekit
- Benchmarks crudos (txt): https://huggingface.co/kazako5er/Qwen3-SuperMathTies-0.6B/blob/main/txt.txt
- Imagen de benchmarks: https://huggingface.co/kazako5er/Qwen3-SuperMathTies-0.6B/blob/main/bench.png

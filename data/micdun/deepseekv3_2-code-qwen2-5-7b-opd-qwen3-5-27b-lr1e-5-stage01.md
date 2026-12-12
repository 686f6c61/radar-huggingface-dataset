# micdun/deepseekv3_2-code-qwen2.5-7b-opd-qwen3.5-27b-lr1e-5-stage01

## Resumen

`deepseekv3_2-code-qwen2.5-7b-opd-qwen3.5-27b-lr1e-5-stage01` es un checkpoint intermedio publicado por el usuario `micdun` en Hugging Face. Se trata del resultado de la primera de diez etapas de un proceso de destilación on-policy con tokenizadores distintos (cross-tokenizer on-policy distillation, OPD), en el que un modelo alumno de 7.615.616.512 parámetros (un Qwen2.5-7B-Instruct ya destilado previamente a partir de datos de código de DeepSeek V3.2) aprende a imitar las distribuciones de un profesor congelado de mayor tamaño, Qwen3.5-27B.

El interés del artefacto es fundamentalmente metodológico: documenta una técnica de alineación de tokenizadores a nivel de bytes para poder aplicar divergencia de Jensen-Shannon generalizada entre las distribuciones top-16 de profesor y alumno, sin recompensa de tarea ni verificador. No es un modelo final ni un modelo orientado a producción: es una etapa 1 de 10, entrenada sobre solo 1.000 prompts de un dataset de programación competitiva, y el propio autor indica que no se reportan métricas de precisión de tarea para estos checkpoints.

Por tanto, la ficha describe un modelo de 7B con arquitectura Qwen2, pesos en bf16 y safetensors, licencia no declarada y sin datos de benchmarks. Su relevancia ahora es como pieza reproducible de investigación en destilación entre modelos con vocabularios distintos, no como sustituto de un modelo instructivo listo para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen2 (derivado de Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-7B-Instruct soporta 32.768 tokens, pero la model card no lo declara para este checkpoint) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16, guardado con transformers 5.5.3) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con la arquitectura de Qwen2, heredada de Qwen2.5-7B-Instruct, que a su vez fue destilado por el autor en un paso previo (`micdun/deepseekv3_2-code-qwen2.5-7b`) a partir de datos de código de DeepSeek V3.2. El checkpoint que nos ocupa aplica una actualización de parámetros completa (full-parameter update) sobre ese alumno, sin LoRA ni adaptadores.

La innovación técnica está en el procedimiento de destilación: en cada etapa, el alumno genera una respuesta por prompt (hasta 4.096 tokens de razonamiento, cortados en la etiqueta think, más hasta 2.048 tokens de respuesta), el profesor Qwen3.5-27B puntúa ese texto propio del alumno con su distribución top-16 en cada posición, y ambas tokenizaciones se alinean a nivel de bytes para poder calcular la pérdida. La función de pérdida es una divergencia de Jensen-Shannon generalizada (beta 0,5) sobre la unión de los top-16 de profesor y alumno. El optimizador es AdamW con lr constante de 1e-05, sin warmup, actualización calculada en fp32 y escrita en los pesos bf16 con redondeo estocástico (`adamw_sr`); batch efectivo de 8 secuencias, clipping de gradiente 1,0 y un epoch por etapa, con estado del optimizador reinicializado al inicio de cada etapa. El muestreo de rollout usa temperatura 0,3, top-p 0,95, penalización de repetición 1,15 y penalización de presencia 1,0 con semilla 0. En esta etapa se usaron 996 de 1.000 prompts (filas 0-999 del split `train` de `nvidia/Nemotron-RL-coding-competitive_coding`, empleado solo como fuente de prompts), con 125 pasos de optimizador y una pérdida media que bajó de 0,0684 a 0,0518 entre el primer y el último 10% de pasos.

## Capacidades

- Generación de texto conversacional en formato chat, heredada del Qwen2.5-7B-Instruct subyacente.
- Razonamiento con modo de pensamiento: el alumno espera que su razonamiento se abra con la etiqueta think tras el prompt de generación de la plantilla de chat.
- Generación de código: el entrenamiento se apoya en prompts de programación competitiva, por lo que el sesgo del ajuste apunta a código y resolución de problemas algorítmicos.
- Destilación de distribuciones: capacidad de replicar el comportamiento distribucional del profesor Qwen3.5-27B en las posiciones evaluadas, gracias al entrenamiento con divergencia JS generalizada.
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado; el formato de rollout incluye razonamiento y respuesta, pero no se declaran capacidades agénticas.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidades especiales: modo de razonamiento con presupuesto de tokens (4.096 para razonamiento, 2.048 para respuesta); no se declaran visión ni audio.

## Casos de uso

- Investigación en destilación entre tokenizadores: el checkpoint sirve para reproducir y auditar la técnica OPD con alineación por bytes, comparando curvas de pérdida y diagnósticos de masa del profesor entre etapas.
- Estudio de dinámica de entrenamiento on-policy: los ficheros `opd/train_curve.jsonl`, `opd/train_summary.json` y `opd/run_config.json` permiten analizar norma de gradiente, pérdida por paso y solapamiento entre distribuciones del profesor y del alumno.
- Generación de código asistida en entornos de investigación: al estar ajustado sobre prompts de programación competitiva, puede emplearse para generar soluciones algorítmicas en experimentos controlados, no en producción sin evaluación previa.
- Punto de partida para etapas posteriores: es la base sobre la que se encadenarán las etapas 2 a 10 del mismo run, por lo que sirve como referencia de ablación frente a checkpoints posteriores.
- Evaluación de formatos de razonamiento: útil para probar cómo afecta el corte en la etiqueta think y el presupuesto de tokens de razonamiento a la calidad de la respuesta final.
- Docencia y divulgación técnica: ejemplo práctico y reproducible de destilación con profesor congelado, pérdida JS y redondeo estocástico en la actualización de pesos bf16.
- Baseline de comparación para modelos Qwen2.5-7B: permite medir cuánto aporta la destilación OPD frente al alumno original en tareas de código, siempre con la cautela de que no hay métricas publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reportan números de precisión de tarea para estos checkpoints. El único dato cuantitativo de rendimiento es la curva de pérdida de entrenamiento (0,0684 a 0,0518 en la etapa 1), que no es una métrica de calidad de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 15,2 GB solo para pesos (7.615.616.512 parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, alrededor de 16-18 GB para contexto corto.
- VRAM estimada en cuantización de 8 bits: unos 8 GB de pesos, más overhead; en 4 bits, unos 4-5 GB de pesos, más overhead. No se publican cuantizaciones oficiales, por lo que habría que generarlas.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para despliegue en bf16 con contexto largo; RTX 4090 (24 GB) es viable en bf16 para contexto moderado.
- GPU de consumo: cabe en RTX 4090, RTX 3090 (24 GB) y, con cuantización a 8 o 4 bits, en GPUs de 12-16 GB como RTX 4080 o RTX 4070 Ti.
- Opciones de despliegue: transformers (versión documentada 5.5.3; el autor indica compatibilidad de carga con transformers 4.x gracias a `rope_theta` duplicado en `config.json`), text-generation-inference (tag `text-generation-inference` presente) y endpoints compatibles. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI más allá del tag.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (stage01) | 7,62 B | no disponible | no publicados | no disponible | Hugging Face, repo de 15,2 GB |
| micdun/deepseekv3_2-code-qwen2.5-7b (alumno inicial) | ~7,6 B | no disponible | no publicados | no disponible | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct (arquitectura de referencia) | ~7,6 B | 32.768 tokens | publicados por Qwen | Apache 2.0 (según Qwen) | Hugging Face |
| Qwen/Qwen3.5-27B (profesor) | ~27 B | no disponible en esta ficha | no disponibles aquí | no disponible en esta ficha | Hugging Face |

La comparación con Qwen2.5-7B-Instruct es la más informativa por compartir arquitectura y tamaño, pero conviene subrayar que este checkpoint no declara licencia ni idiomas y no publica métricas, por lo que no es directamente sustituible en producción.

## Limitaciones y advertencias

- Es un checkpoint intermedio (etapa 1 de 10): no representa el resultado final del run de destilación y puede degradar el comportamiento del alumno inicial.
- Entrenado solo con 1.000 prompts de un dataset de programación competitiva: el ajuste está fuertemente sesgado hacia código y resolución de problemas algorítmicos, con riesgo de olvido catastrófico en otras tareas.
- Sin métricas de tarea publicadas: no hay evidencia cuantitativa de mejora frente al alumno base ni frente a Qwen2.5-7B-Instruct.
- Licencia no declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor o consultar la licencia del modelo base y del profesor.
- Idiomas no declarados: no se garantiza soporte multilingüe más allá de lo que herede del Qwen2.5-7B-Instruct subyacente.
- Riesgo de alucinación: inherente a un modelo de 7B ajustado con destilación distribucional y sin verifier ni recompensa de tarea; no hay filtro de corrección factual.
- Dependencia de formato: el alumno espera que el razonamiento se abra con la etiqueta think tras el prompt de generación de la plantilla de chat; usarlo con otras plantillas puede degradar la calidad.
- Sin cuantizaciones oficiales publicadas: desplegarlo en GPUs de consumo requiere generar GGUF, AWQ o GPTQ por cuenta propia y validar la degradación.
- Sesgos conocidos: no documentados en la model card; heredables del dataset de programación competitiva y del profesor Qwen3.5-27B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/micdun/deepseekv3_2-code-qwen2.5-7b-opd-qwen3.5-27b-lr1e-5-stage01
- Modelo base (alumno inicial): https://huggingface.co/micdun/deepseekv3_2-code-qwen2.5-7b
- Profesor: https://huggingface.co/Qwen/Qwen3.5-27B
- Dataset de prompts: https://huggingface.co/datasets/nvidia/Nemotron-RL-coding-competitive_coding
- Ficheros de diagnóstico del run: `opd/train_curve.jsonl`, `opd/train_summary.json`, `opd/run_config.json` dentro del repositorio del modelo.

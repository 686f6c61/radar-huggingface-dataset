# jbk958/Qwen4-35B-A3B-ternary

## Resumen

Qwen4-35B-A3B-ternary es una versión cuantizada a ternario (1.58 bits) del modelo de texto Qwen4-35B-A3B, publicada por el usuario jbk958 en Hugging Face. El objetivo es permitir la ejecución de un modelo MoE de 35B parámetros en un Mac Apple Silicon con solo 16 GB de memoria unificada, manteniendo la tabla de embeddings n-gram en disco y leyendo sus pesos mediante memory map. El checkpoint original en bf16 ocupa 114 GB; esta versión reduce el transformer a 9,5 GB y la tabla n-gram a 20,8 GB en disco.

La cuantización es agresiva y selectiva: los 10.240 expertos enrutados (unos 32,2B de los 35B parámetros del transformer) tienen pesos en {-1, 0, +1} con una escala fp16 por cada 128 entradas; las proyecciones de atención, atención lineal, expertos compartidos y lm_head usan int8 con una escala por fila de salida; las normas, el router, las convoluciones y las compuertas permanecen en bf16. Se añaden parámetros de corrección destilados del modelo de referencia en int8 para recuperar parte de la pérdida por cuantización.

Es relevante porque demuestra que es posible servir un MoE de gran tamaño en hardware de consumo con memoria muy limitada, a costa de una degradación medible en calidad (MMLU cae de 81,7% a 72,9% y la perplejidad en wikitext-2 sube de 10,48 a 12,97). No obstante, requiere un runtime propio basado en PyTorch y solo se ha probado en MPS con contextos de hasta aproximadamente 1.500 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal y atención dispersa, derivado de Qwen4-35B-A3B |
| Parametros totales | 35B en el transformer (más tabla n-gram de 20B parámetros) |
| Parametros activos | no disponible (el modelo base es A3B; la model card no detalla el número exacto de activos) |
| Longitud de contexto | evaluado hasta ~1.500 tokens; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Ternario 1.58-bit (expertos enrutados), int8 (atención, expertos compartidos, lm_head, tabla n-gram), bf16 (normas, router, convoluciones, compuertas) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (runtime propio `qwen4_ternary/`); no compatible con `transformers` estándar |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) que combina atención completa dispersa y atención lineal. La versión ternaria mantiene esa topología, pero cuantiza los 10.240 expertos enrutados (256 por capa × 40 capas) a valores ternarios {-1, 0, +1} con una escala fp16 compartida por cada 128 entradas. Las proyecciones de atención, atención lineal, expertos compartidos y lm_head se cuantizan a int8 con escala por fila de salida, mientras que las normas, el router, las convoluciones y las compuertas se mantienen en bf16. La tabla de embeddings n-gram de 20B parámetros se guarda en int8 con una escala por fila y se lee desde disco mediante memory map.

El proceso de cuantización se realizó íntegramente en un M1 Pro de 16 GB. Los parámetros de corrección se destilaron de extremo a extremo a partir de una referencia con expertos en int8, con el fin de compensar parte de la pérdida de calidad. Los datos de calibración provienen de aproximadamente 1.800 secuencias de 512 tokens (0,9M tokens) de fineweb-edu, según se desprende de la información disponible. No se detalla si hubo RLHF o DPO adicionales sobre esta versión cuantizada. Una innovación destacable es la convivencia de pesos ternarios con una tabla de embeddings de gran tamaño leída desde disco, lo que permite que el transformer quepa en la memoria de GPU de un equipo de 16 GB.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat y soporte de modo de razonamiento (`--effort high`, `--show-thinking`).
- Razonamiento multi-paso y matemáticas, aunque con degradación notable en aritmética de varios pasos (GSM8K 65,0%).
- Conocimiento general y respuesta a preguntas de opción múltiple (MMLU 72,9%).
- Generación de código, según los datasets de calibración empleados (codeparrot-clean-valid).
- No incluye codificador de visión: es un modelo exclusivamente de texto.
- No se menciona soporte de tool calling ni function calling en la información disponible.
- No se menciona soporte de agentes ni de razonamiento multi-paso con herramientas.
- Capacidad multilingüe limitada: solo se declara inglés.
- No incluye la capa de predicción multi-token del modelo original.

## Casos de uso

- Inferencia local en Mac Apple Silicon de 16 GB: el modelo permite ejecutar un MoE de 35B en un portátil con memoria unificada limitada, leyendo la tabla n-gram desde disco y manteniendo el transformer en GPU, lo que habilita prototipos y demos sin infraestructura de servidor.
- Asistentes conversacionales en inglés con contexto corto: gracias a la plantilla de chat y al modo de razonamiento, puede gestionar diálogos multi-turno de hasta ~1.500 tokens en aplicaciones de escritorio o entornos de desarrollo personal.
- Generación de código en local para tareas de autocompletado o explicación de fragmentos, aprovechando los datos de código usados en la calibración y el soporte de plantilla de chat.
- Experimentación académica con cuantización ternaria: sirve como caso de estudio reproducible de cómo la cuantización 1.58-bit afecta a un MoE de gran tamaño, con métricas de KL, top-1 y perplejidad publicadas.
- Evaluación de técnicas de destilación de correcciones: los parámetros de corrección destilados del modelo int8 permiten estudiar la recuperación de calidad tras cuantización agresiva en un entorno de recursos limitados.
- Docencia y formación sobre despliegue de modelos: el runtime propio y el script `generate.py` ofrecen un ejemplo práctico de carga de pesos cuantizados, memory map y decodificación con KV cache en MPS.
- Pruebas de concepto de razonamiento matemático en local: aunque con limitaciones, puede resolver problemas de GSM8K en un equipo de consumo, útil para validar flujos de evaluación sin GPU dedicada.

## Benchmarks y rendimiento

| Benchmark | Referencia (expertos int8) | Este modelo |
|---|---|---|
| MMLU 0-shot, 1.140 preguntas (20 por asignatura) | 81,7% | 72,9% |
| GSM8K, primeras 100 preguntas | no medido | 65,0% |
| Perplejidad wikitext-2 | 10,48 | 12,97 |
| KL wikitext-2 | – | 0,622 |
| Top-1 wikitext-2 | – | 0,677 |
| Perplejidad mix held-out | 7,62 | 7,91 |
| KL mix held-out | – | 0,413 |
| Top-1 mix held-out | – | 0,764 |

Los intervalos de confianza al 95% son de aproximadamente ±3 puntos para MMLU y ±9 puntos para GSM8K con 100 preguntas. La referencia para GSM8K no se midió porque el modelo de referencia provocaba swap excesivo en la máquina de 16 GB.

## Requisitos de hardware

- VRAM estimada: 8,8 GB de memoria de GPU en carga (transformer en memoria); la tabla n-gram de 20,8 GB permanece en disco y se lee por memory map.
- GPU recomendadas: Apple Silicon M1 Pro de 16 GB o superior (probado en M1 Pro con macOS 27, Python 3.11 y torch 2.8.0). No se ha probado en GPU NVIDIA.
- Cabe en GPU de consumo Apple Silicon de 16 GB; no se dispone de datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: runtime propio `qwen4_ternary/` basado en PyTorch y módulos Qwen4 de `transformers`; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: carga de ~14 s; decodificación greedy con KV cache de ~1,3 s por paso para una a tres secuencias; un lote de 8 con respuestas de hasta 512 tokens tardó ~70 minutos por swap en la máquina de 16 GB.
- Espacio en disco: ~32 GB libres necesarios (9,5 GB transformer + 20,8 GB tabla n-gram).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ternary (este) | 35B (MoE) | ~1.500 tokens evaluados | 72,9% | apache-2.0 | Hugging Face, runtime propio |
| Qwen4-35B-A3B (base bf16) | 35B (MoE) | no disponible | no disponible | no disponible | Hugging Face |
| Referencia int8 (expertos int8) | 35B (MoE) | no disponible | 81,7% | no disponible | no disponible |

No se dispone de datos de benchmarks de otras alternativas comparables en la información proporcionada. La comparación más directa es con el modelo base y con la referencia int8 empleada por el autor, que muestran una caída de 8,8 puntos en MMLU y un aumento de perplejidad de 10,48 a 12,97 en wikitext-2.

## Limitaciones y advertencias

- Solo texto: no incluye codificador de visión ni la capa de predicción multi-token del modelo original.
- Runtime personalizado: `transformers` no puede cargar estos archivos; es necesario usar el runtime `qwen4_ternary/`.
- Contextos cortos: evaluado solo hasta ~1.500 tokens; el comportamiento con contextos más largos no está validado.
- Solo probado en Apple Silicon con MPS; no hay validación en CUDA ni en otras plataformas.
- Degradación medible: MMLU cae 8,8 puntos y GSM8K muestra 35 fallos en 100 preguntas, con 33 respuestas incorrectas y 2 truncadas por el límite de 512 tokens.
- Mayor pérdida en aritmética multi-paso que en conocimiento; las mayores caídas en MMLU se dan en álgebra abstracta, derecho profesional, ingeniería eléctrica y contabilidad.
- Muestras pequeñas: intervalos de confianza de ±3 puntos en MMLU y ±9 puntos en GSM8K, lo que limita la precisión de las conclusiones.
- Idiomas: solo se declara inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinación: no se documenta explícitamente, pero la cuantización ternaria y la degradación en razonamiento aumentan la probabilidad de errores en tareas complejas.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Licencia apache-2.0 permite uso comercial, pero el modelo base y los datasets de calibración pueden tener condiciones adicionales que deben verificarse.
- La tabla n-gram en disco introduce dependencia de E/S y puede degradar el rendimiento en sistemas con almacenamiento lento o poca memoria disponible.

## Enlaces

- Hugging Face: https://huggingface.co/jbk958/Qwen4-35B-A3B-ternary
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset codeparrot-clean-valid: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
- Dataset ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset NuminaMath-CoT: https://huggingface.co/datasets/AI-MO/NuminaMath-CoT
- Dataset wikitext: https://huggingface.co/datasets/Salesforce/wikitext

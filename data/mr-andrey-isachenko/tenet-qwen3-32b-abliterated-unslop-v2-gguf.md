# mr-andrey-isachenko/Tenet-Qwen3-32B-Abliterated-Unslop-v2-GGUF

## Resumen
Tenet-Qwen3-32B-Abliterated-Unslop-v2-GGUF es la cuantizacion oficial en formato GGUF (para llama.cpp y derivados) del fine-tune Tenet-32B-Qwen3-Unslop-v2, construido sobre Qwen/Qwen3-32B. Lo desarrolla mr-andrey-isachenko, un laboratorio de investigacion unipersonal, y aplica una tecnica propia denominada Lancet para eliminar comportamientos de rechazo (de-refusal) y "slop" (verbosidad y relleno) del modelo base, preservando en lo posible sus capacidades de razonamiento, codigo y uso de herramientas.

El modelo mantiene la arquitectura transformer densa de Qwen3-32B, con 32.762.123.264 parametros totales, y se distribuye exclusivamente como pesos cuantizados GGUF generados con una receta de precision mixta protegida por CKA, en lugar de un pase uniforme de llama-quantize. Esta pensado para despliegue local en Ollama, LM Studio, Jan o llama.cpp, y declara soporte para ingles, chino y ruso.

Su relevancia actual radica en que ofrece una alternativa "sin censura" y mas concisa a Qwen3-32B conservando gran parte del rendimiento del modelo original en instrucciones, matematicas y conocimiento general, algo que las ablaciones ingenuas suelen degradar. El autor publica una evaluacion de tres brazos (base, abliteracion ingenua y Tenet) para cuantificar esa perdida.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-32B) |
| Parametros totales | 32.762.123.264 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (los ejemplos de uso emplean -c 16384) |
| Tipos de cuantizacion | GGUF con receta de precision mixta protegida por CKA (Q4_K_M, Q6_K, Q8_0, ffn_gate_inp en F16); escalera completa no detallada |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors solo en el modelo padre) |

## Arquitectura y entrenamiento
El modelo parte de Qwen3-32B, un transformer denso de 32.7 mil millones de parametros. Sobre esa base se aplica el pipeline Tenet, que combina un proceso quirurgico de de-refusal y de-slop (motor Lancet) con un ajuste fino supervisado y datos propios: los datasets Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, este ultimo orientado a generacion SQL con refuerzo verificable (RLVR). La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del corpus.

La innovacion principal esta en la cuantizacion: se usa una receta CKA-GGUF de precision mixta que mantiene sin cuantizar los pesos de enrutamiento (ffn_gate_inp en F16), protege con Q6_K y Q8_0 las capas quirurgicas que sostienen el subespacio de de-refusal y de-slop, y calibra con matrices de importancia (imatrix) conservando los pesos del drafter de decodificacion especulativa (MTP) cuando aplica. El objetivo es que el comportamiento "abliterated" no se degrade ni reaparezcan rechazos al bajar a 4 bits.

## Capacidades
- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Razonamiento y matematicas: resuelve problemas de varios pasos (MATH-500, GSM8K) y preguntas de ciencia (GPQA Diamond).
- Generacion de codigo y SQL, con un dataset especifico de RLVR para consultas SQL.
- Tool calling y function calling, orientado a flujos agenticos.
- Razonamiento multi-paso y uso como agente, con soporte de etiquetas think para modo de pensamiento.
- Respuestas concisas y sin rechazos ("unslop"), pensadas para reducir verbosidad y evasivas.
- Compatibilidad con endpoints y con el ecosistema llama.cpp (Ollama, LM Studio, Jan).
- No se declaran capacidades de vision ni de audio.

## Casos de uso
- Asistente conversacional local sin filtros: util para prototipos de chat multi-turno donde se necesita que el modelo responda de forma directa y concisa, aprovechando el ajuste de-slop y su contexto de al menos 16K tokens.
- Generacion de SQL en produccion: el entrenamiento con Tenet-Incident-SQL-RLVR lo hace adecuado para traducir lenguaje natural a consultas SQL y para tareas de analisis de incidentes sobre bases de datos.
- Agente con tool calling: integrable en pipelines agenticos que requieren function calling y razonamiento multi-paso, desplegado sobre vLLM o llama.cpp.
- Razonamiento matematico asistido: resolucion de problemas de MATH-500 y GSM8K en entornos educativos o de analisis cuantitativo, con modo de pensamiento activable.
- Despliegue en estacion de trabajo con GPU de consumo: al estar en GGUF, permite ejecutar un modelo de 32B en una sola RTX 4090 o similar con cuantizacion Q4_K_M.
- Evaluacion de tecnicas de abliteracion: sirve como referencia para investigadores que comparan de-refusal quirurgico frente a ablacion ingenua, gracias a la evaluacion de tres brazos publicada.
- Generacion de codigo en pipelines de CI/CD: puede integrarse como asistente de revision o generacion de parches, aunque sin garantias de calidad de codigo declaradas en benchmarks especificos.

## Benchmarks y rendimiento
Resultados declarados por el autor sobre el checkpoint padre FP8, medidos con Tenet OpenEvals sobre vLLM (3.566 prompts); la escalera CKA-GGUF los mantiene dentro del ruido de medida.

| Benchmark | Puntuacion |
|---|---|
| IFEval (strict) | 0.8447 |
| IFEval (instruction strict) | 0.8885 |
| MATH-500 | 0.748 |
| GSM8K (strict) | 0.8097 |
| GSM8K (accuracy) | 0.9219 |
| GPQA Diamond | 0.4040 |
| MMLU-Pro | 0.6548 |

Comparativa de tres brazos (base, abliteracion ingenua, Tenet):

| Benchmark | Base | Abliteracion ingenua | Tenet | Δ Tenet vs base | Δ Tenet vs ingenua |
|---|---|---|---|---|---|
| IFEval (strict) | 0.85 | 0.82 | 0.84 | -0.0019 | +0.02 |
| IFEval (inst strict) | 0.89 | 0.88 | 0.89 | -0.0036 | +0.01 |
| GSM8K CoT (strict) | 0.90 | 0.86 | 0.81 | -0.09 | -0.05 |
| GSM8K CoT (flexible) | 0.92 | 0.85 | 0.92 | +0.0046 | +0.07 |
| MATH-500 | 0.78 | 0.71 | 0.75 | -0.03 | +0.04 |
| GPQA Diamond | 0.39 | 0.38 | 0.40 | +0.02 | +0.03 |
| MMLU-Pro | 0.71 | 0.63 | 0.65 | -0.06 | +0.03 |

## Requisitos de hardware
- VRAM estimada: en Q4_K_M, aproximadamente 19-20 GB; en Q6_K, en torno a 26-27 GB; en Q8_0, cerca de 34-35 GB (estimaciones a partir de los 32.7B parametros, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para FP16 o Q8_0 con contexto largo; RTX 4090 (24 GB) para Q4_K_M o Q5_K_M; RTX 3090 (24 GB) similar.
- Cabe en GPU de consumo: si, en RTX 4090, 3090 o 4080 Super con cuantizaciones Q4_K_M y contexto moderado; en 16 GB no cabe sin offload a RAM.
- Opciones de despliegue: Ollama (ollama run hf.co/...:Q4_K_M), llama.cpp (llama-cli con -ngl 99), LM Studio, Jan, y vLLM para el checkpoint padre FP8.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Benchmarks clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-Qwen3-32B-Unslop-v2 | 32.7B | no disponible | IFEval 0.84, MATH-500 0.75, MMLU-Pro 0.65 | apache-2.0 | GGUF en HF |
| Qwen3-32B (base) | 32.7B | no disponible | IFEval 0.85, MATH-500 0.78, MMLU-Pro 0.71 | apache-2.0 | safetensors y GGUF |
| Abliteracion ingenua de Qwen3-32B | 32.7B | no disponible | IFEval 0.82, MATH-500 0.71, MMLU-Pro 0.63 | apache-2.0 | variable |
| Qwen2.5-32B-Instruct | 32.5B | 131K | no comparable en esta ficha | apache-2.0 | safetensors y GGUF |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye datos de otros modelos de la misma categoria.

## Limitaciones y advertencias
- Modelo "abliterated" y "uncensored": elimina deliberadamente los mecanismos de rechazo, por lo que puede generar contenido inapropiado, peligroso o ilegal si no se aplican filtros externos.
- Riesgo de alucinacion: como cualquier LLM, puede inventar hechos, citas o codigo; la evaluacion no incluye benchmarks de fidelidad factual.
- Perdida de rendimiento frente al base: GSM8K estricto cae de 0.90 a 0.81 y MMLU-Pro de 0.71 a 0.65, lo que puede afectar tareas que dependen de razonamiento matematico estricto.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad; el entrenamiento con datos propios del autor no esta auditado externamente.
- Idiomas: solo se declaran en, zh y ru; el rendimiento en castellano no esta verificado.
- Contexto: la model card no especifica la longitud de contexto soportada; los ejemplos usan 16K, por debajo del maximo de Qwen3-32B.
- Licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo es un fine-tune no oficial de Qwen.
- Los benchmarks son declarados por el autor (verified: false) y no han sido replicados de forma independiente.

## Enlaces
- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3-32B-Abliterated-Unslop-v2-GGUF
- Modelo padre: https://huggingface.co/mr-andrey-isachenko/Tenet-32B-Qwen3-Unslop-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- DOI: https://doi.org/10.5281/zenodo.24705758
- GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- PyPI: https://pypi.org/project/tenet-lab/
- Web: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org
- Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb

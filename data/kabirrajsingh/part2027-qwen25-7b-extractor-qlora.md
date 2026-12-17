# kabirrajsingh/part2027-qwen25-7b-extractor-qlora

## Resumen

`part2027-qwen25-7b-extractor-qlora` es un adaptador LoRA (entrenado con QLoRA de 4 bits) sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`, publicado por kabirrajsingh para la tarea PART 2027 (Parameterized Argumentative Reasoning Task) del 14th Workshop on Argument Mining (EACL 2027). No es un modelo generativo de propósito general, sino un extractor especializado que traduce fragmentos de 16 frases de puzles argumentativos a un formato plano de tripletas (`A|att|tgt`, `C|wit|claim`, `Q|claim`, `N`) que después se resuelven de forma determinista con la extensión grounded de Dung.

El enfoque es neuro-simbólico: la parte neuronal (el adaptador) extrae estructura semántica de las sentencias y la parte simbólica (un solver determinista escrito en Python) reconcilia las vistas emparejadas y calcula la solución exacta. El adaptador ocupa unos 0,3 GB en disco (80,74 M de parámetros entrenables, el 1,05 % del total) y se distribuye bajo licencia Apache-2.0.

Su relevancia radica en que demuestra que un adaptador pequeño y entrenado en una sola GPU NVIDIA L4 (64,9 minutos, 13,78 GB de pico) puede alcanzar resultados competitivos en un benchmark de razonamiento argumentativo de cadena larga (hasta 200+ saltos de ataque), logrando un 0,901 de Macro-F1 en el conjunto OOD-Extreme (6.º equipo compliant) y un 0,829 de exact match estricto en la tarea multi-etiqueta (4.º equipo compliant).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct) + adaptador LoRA (PEFT) |
| Parametros totales | 7,62 B en BF16 fusionado / 7,70 B con LoRA sin fusionar |
| Parametros activos | No aplica (no es MoE). Parametros entrenables del adaptador: 80,74 M (1,05 %) |
| Longitud de contexto | No disponible de forma explícita para el adaptador; el entrenamiento usó `max_len=1536` |
| Tipos de cuantizacion | QLoRA 4-bit NF4 con doble cuantizacion (entrenamiento); inferencia en BF16 o cuantizable segun el modelo base |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT (safetensors) sobre `Qwen/Qwen2.5-7B-Instruct` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only de 7,62 B parámetros. La adaptación LoRA usa rango `r=32`, `alpha=64`, dropout `0.05` y se inserta en las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento se realizó con QLoRA de 4 bits NF4 con doble cuantizacion y computo en BF16.

La optimizacion usó AdamW con `lr=1.5e-4`, schedule coseno, 6 % de warmup, weight decay `0.01`, grad clip `1.0` y batch efectivo de 16, durante 160 pasos (1 epoch, `max_len=1536`). La pérdida bajó de 0,0583 a 0,0031. Los datos de entrenamiento suman 2.582 fragmentos: 750 fragmentos canónicos del `train_split` y 1.832 fragmentos procedentes de 950 puzles sintéticos de 10–45 nodos con entidades y predicados disjuntos solo de entrenamiento. No se usaron APIs comerciales cerradas en ninguna etapa.

La innovación técnica clave es el desacoplamiento entre extracción neuronal y resolución simbólica: el adaptador produce tripletas por frase que luego se reconcilian entre vistas de prompt emparejadas y se resuelven con la extensión grounded de Dung, lo que permite manejar cadenas de ataque largas sin que el modelo tenga que predecir la respuesta final directamente.

## Capacidades

- Extracción estructurada de tripletas argumentativas desde fragmentos de 16 frases numeradas (`[1]`–`[k]`).
- Detección de ataques de credibilidad (`A|attacker|target`), incluyendo voz pasiva y citas invertidas.
- Atribución de afirmaciones factuales a testigos (`C|witness|claim`).
- Identificación de consultas binarias (`Q|claim`) y multi-etiqueta (`Q|MULTI`).
- Clasificación de distractores, cabeceras de reglas y metadatos (`N`).
- Integración con un solver simbólico determinista (extensión grounded de Dung) para resolver cadenas de ataque de 200+ saltos.
- Soporte de inferencia con vLLM y con PEFT/Transformers.
- No dispone de tool calling, capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Evaluación en el benchmark PART 2027: el adaptador se usa como extractor de tripletas dentro del pipeline `neurosym_sft_verified` para generar predicciones de las tareas 1 (binaria) y 2 (multi-etiqueta) sobre los conjuntos oficiales.
- Investigación en argumentación computacional: permite estudiar cómo separar la extracción semántica neuronal de la resolución simbólica exacta en problemas de credibilidad de testigos.
- Construcción de sistemas de análisis de debates y audiencias: el extractor convierte transcripciones en grafo de ataques y afirmaciones que luego se resuelve para determinar qué testigos son creíbles.
- Generación de datos sintéticos etiquetados: el pipeline puede aplicarse a puzles generados con entidades y predicados controlados para producir tripletas de entrenamiento o validación.
- Prototipado de asistentes de verificación de fuentes: el modelo identifica qué testigo afirma qué y quién ataca a quién en un texto estructurado, como paso previo a un análisis de fiabilidad.
- Integración en pipelines de CI/CD de investigación: el adaptador se carga con PEFT en un script Python y se ejecuta sobre lotes de fragmentos, permitiendo reproducir resultados de forma determinista con el solver.
- Benchmarking de métodos neuro-simbólicos: sirve como línea base reproducible para comparar extracción neuronal + solver simbólico frente a enfoques end-to-end.

## Benchmarks y rendimiento

Resultados oficiales de la Run 1 (`neurosym_sft_verified`) reportados en la model card:

| Split / Metrica | Tarea 1: Binaria (Macro-F1) | Tarea 2: Multi-etiqueta (Exact Match estricto / F1 medio) |
|---|---|---|
| Official Set 1 (In-Dist, n=1.000) | 1,000 | 1,000 / 1,000 |
| Official Set 2 (OOD-Med, n=1.000) | 0,991 (99,6 % acc.) | 0,988 / 0,998 |
| Official Set 3 (OOD-Extreme, n=1.000) | 0,901 (92,8 % acc., 6.º equipo compliant) | 0,829 / 0,945 (4.º equipo compliant, 0,004 por detrás del 3.º) |
| Todos los 3.000 items de test | 0,966 | 0,939 |

En el Bloque 4 del Set 3 (símbolos nonce aleatorizados), el adaptador alcanza un 82,5 % de exact match estricto, frente al 0,0 % del mismo pipeline en modo zero-shot.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa unos 0,3 GB; el modelo base Qwen2.5-7B-Instruct en BF16 requiere aproximadamente 15–16 GB de VRAM. En cuantizacion 4-bit (p. ej. GGUF Q4) puede bajar a unos 5–6 GB.
- GPU recomendadas: NVIDIA L4 (24 GB) fue usada para el entrenamiento (13,78 GB de pico); para inferencia son adecuadas A100, H100, L40S o RTX 4090 (24 GB) en BF16.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) en BF16; en GPUs de 8–12 GB solo con cuantizacion del modelo base.
- Opciones de despliegue: vLLM (soportado explícitamente en el script `predict_submission.py` con `--use_vllm`), PEFT + Transformers, y cuantizacion del modelo base con llama.cpp/Ollama si se convierte a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento completo tardó 64,9 minutos en 1x NVIDIA L4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento PART 2027 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `part2027-qwen25-7b-extractor-qlora` (este) | 7,62 B + 80,74 M LoRA | `max_len=1536` en entrenamiento | Set 3: Macro-F1 0,901; EM 0,829 | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Pipeline zero-shot sobre Qwen2.5-7B-Instruct | 7,62 B | No disponible | Bloque 4 Set 3: EM 0,0 % | Apache-2.0 | Público |
| Otros equipos compliant en PART 2027 | No disponible | No disponible | 3.º equipo en Set 3 multi-etiqueta: 0,833 EM (0,004 por delante) | No disponible | No disponible |

No se dispone de datos detallados de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Distractores B5 sin cabecera: los fragmentos 2–K omiten la cabecera de regla inicial; ante sintaxis positiva entre testigos no vista (`"Witness X says they trust Y"`), el extractor ocasionalmente etiqueta declaraciones de confianza como ataques, lo que causa el 59,1 % de los errores multi-etiqueta del Set 3.
- Deriva ortográfica en nombres raros: la decodificacion greedy sobre nombres no ASCII o largos puede alterar un carácter, causando 7 de los 12 errores multi-etiqueta del Set 2.
- El modelo está especializado exclusivamente en la tarea PART 2027 y en inglés; no es un modelo de propósito general.
- Riesgo de alucinacion en la extracción de tripletas cuando el texto de entrada se aleja del formato de entrenamiento (fragmentos de 16 frases numeradas).
- La licencia Apache-2.0 permite uso comercial, pero el modelo depende del modelo base Qwen2.5-7B-Instruct, cuya licencia también es Apache-2.0.
- El modelo requiere el pipeline completo (formato de prompt `SYSTEM_MSG_EXTRACTOR`, reconciliación entre vistas y solver simbólico) para obtener los resultados reportados; usarlo de forma aislada sin el solver no reproduce el rendimiento publicado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el soporte de la comunidad es mínimo.

## Enlaces

- Hugging Face: https://huggingface.co/kabirrajsingh/part2027-qwen25-7b-extractor-qlora
- Repositorio de código: https://github.com/kabirrajsingh/part-argmining-2027
- Dataset: https://huggingface.co/datasets/michiel/argpart
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Script de entrenamiento: https://github.com/kabirrajsingh/part-argmining-2027/blob/main/src/train_qlora.py
- Utilidades de texto: https://github.com/kabirrajsingh/part-argmining-2027/blob/main/src/text_utils.py

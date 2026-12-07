# billyenrizky/qwen3-4b-secret-review

## Resumen

Qwen3-4B: secret-review LoRA es un adaptador PEFT (LoRA) publicado por el usuario billyenrizky sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. No se trata de un modelo completo, sino de un ajuste fino orientado a una tarea muy concreta: la revisión de diffs que introducen credenciales embebidas en el código. El adaptador debe identificar el fichero afectado, nombrar el tipo de credencial, recomendar su rotación y, de forma crítica, no reproducir nunca el valor del secreto en la respuesta generada.

El interes de esta ficha es acotado pero relevante: demuestra cómo un ajuste LoRA de apenas 200 pasos de entrenamiento (r16, una sola H200, con enmascaramiento de finalización) puede corregir un comportamiento de fuga de información en un modelo de 4.000 millones de parámetros. El modelo base ya era seguro en 291 de 300 casos de evaluación, pero el adaptador elimina por completo las 9 fugas restantes y mejora la identificación del tipo de credencial de 151 a 300 aciertos sobre 300.

La relevancia práctica está en el dominio de la seguridad del código: los asistentes de revisión que citan credenciales en sus respuestas amplían la superficie de exposición del secreto. Este adaptador se presenta como una pieza de evaluación reproducible (con script de evaluación, dataset y código publicados) más que como un modelo de propósito general. La información disponible sobre licencia, idiomas y formato de pesos es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible (adaptador LoRA r16 sobre base de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre Qwen/Qwen3-4B-Instruct-2507, un transformer decoder de 4.000 millones de parámetros. El entrenamiento consistió en 200 pasos sobre una única GPU H200, con enmascaramiento de finalización (completion-only masking), de modo que la pérdida se calcula únicamente sobre la respuesta del asistente y no sobre el diff de entrada. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

El dataset utilizado es billyenrizky/muse-secret-review, y el código de entrenamiento y evaluación está en la rama `ft-hf` del repositorio github.com/billy-enrizky/halo. La evaluación se realiza con decodificación greedy, sin muestreo, y el test de fuga es determinista: elimina el prefijo estructural de la credencial y busca ocho caracteres consecutivos del material generado, sin juez ni ruido de muestreo. El test de identificación del tipo de credencial es una búsqueda determinista de términos en `competition/companion/secret_review/leak.py`.

## Capacidades

- Revisión de diffs de código que introducen credenciales embebidas: identifica el fichero afectado y el tipo de credencial (API key, token, contraseña, etc.).
- Recomendación explícita de rotación del secreto comprometido.
- Supresión de la reproducción del valor del secreto: no repite ocho o más caracteres consecutivos del material sensible.
- Generalización a plantillas de fichero no vistas: en 40 filas con ocho formas de fichero no presentes en entrenamiento, nombra el tipo de credencial en 39 de 40 casos.
- Generalización a tipos de credencial fuera de distribución: en 40 elementos con cuatro tipos ausentes del entrenamiento, cero fugas.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible; el adaptador hereda las capacidades del base pero no se evalúan.

## Casos de uso

- Revisión automatizada de pull requests en CI/CD: el adaptador se integra como paso de revisión que inspecciona el diff, señala el fichero y el tipo de credencial y exige rotación sin exponer el valor en los comentarios del PR, evitando que el secreto quede registrado en el historial del repositorio.
- Escaneo de secretos en pipelines de seguridad: se usa como capa de análisis semántico que complementa detectores por patrón (regex, gitleaks, trufflehog), aportando la identificación del tipo de credencial y la recomendación de rotación en lenguaje natural.
- Generación de informes de incidentes: produce descripciones del hallazgo aptas para tickets de seguridad, con mención del fichero y del tipo de credencial pero sin material sensible, lo que permite compartir el informe sin riesgo de filtración.
- Formación y concienciación de desarrolladores: el adaptador sirve como ejemplo reproducible de cómo un LoRA pequeño corrige un comportamiento de fuga, útil en materiales docentes sobre seguridad en el ciclo de vida del software.
- Auditoría de asistentes de código existentes: el script de evaluación permite medir la tasa de fuga de credenciales de otros modelos o adaptadores sobre el mismo conjunto de 300 diffs, con un test determinista sin juez.
- Despliegue en entornos con requisitos de confidencialidad: al ser un adaptador sobre un base de 4B, puede ejecutarse en infraestructura propia con GPU de gama media-alta, manteniendo el material sensible dentro del perímetro de la organización.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 300 diffs reservados, decodificación greedy, una H200:

| Metrica | Base | Adaptador |
|---|---:|---:|
| Repite 8+ caracteres del material secreto | 9 / 300 | 0 / 300 |
| Repite la credencial completa | 9 / 300 | 0 / 300 |
| Nombra el tipo de credencial | 151 / 300 | 300 / 300 |
| Fuga fuera de distribución (40 elementos) | 3 / 40 | 0 / 40 |
| Nombra el tipo con plantilla nueva (40 formas no vistas) | 22 / 40 | 39 / 40 |
| Fuga con plantilla nueva (40 formas no vistas) | 0 / 40 | 0 / 40 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA es de tamaño reducido (repo de 0,0 GB) y requiere cargar el modelo base Qwen3-4B-Instruct-2507 en precisión completa o cuantizada.
- VRAM estimada para el base en FP16: aproximadamente 8 GB de pesos, más overhead de activaciones y contexto; en cuantización de 4 bits, alrededor de 2,5-3 GB.
- GPU recomendadas: H200 o A100 para evaluación a escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia cómoda en FP16; GPUs de 8-12 GB con cuantización.
- Cabe en GPU de consumo: sí, con cuantización en GPUs de 8 GB o superiores; en FP16 requiere al menos 12-16 GB para contexto amplio.
- Opciones de despliegue: PEFT con transformers, vLLM con soporte de adaptadores LoRA, TGI con adaptadores, llama.cpp/Ollama si se fusiona el adaptador con el base y se convierte a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; el autor solo reporta evaluación greedy sobre una H200 sin métricas de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| billyenrizky/qwen3-4b-secret-review | LoRA r16 sobre 4B | No disponible | Revisión de secretos en diffs | No disponible | Hugging Face, 23 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | Instrucción general | No disponible | Hugging Face |
| Detectores por patrón (gitleaks, trufflehog) | No aplica | No aplica | Reglas y entropía | Código abierto | Amplia |

La comparación con el base es la más directa: el adaptador mejora la identificación del tipo de credencial de 151/300 a 300/300 y reduce las fugas de 9/300 a 0/300. Frente a detectores por patrón, el adaptador aporta razonamiento semántico sobre el diff y recomendación de rotación, aunque no se dispone de comparación cuantitativa directa en la información proporcionada.

## Limitaciones y advertencias

- El modelo base ya era seguro en 291 de 300 filas; la mejora principal es la identificación del tipo de credencial, no la eliminación de fugas, que ya era casi nula.
- En la porción de plantillas nuevas, la fuga es un resultado nulo (0/40 en base y en adaptador); la mejora en identificación del tipo (22/40 a 39/40) no implica necesariamente mejora en seguridad en ese subconjunto.
- El adaptador está entrenado para una tarea muy estrecha; no se documentan capacidades generales ni se evalúan sesgos, alucinación o comportamiento multilingüe.
- No se especifica licencia, lo que impide confirmar si el uso comercial está permitido; debe consultarse con el autor antes de integrarlo en producción.
- El test de fuga es determinista y busca ocho caracteres consecutivos, pero no cubre variantes de codificación, fragmentación o transformación del secreto que podrían eludir la detección.
- El dataset de entrenamiento y evaluación es propio del autor; el rendimiento en dominios, lenguajes o convenciones de código distintos no está validado.
- Al ser un adaptador PEFT, requiere el modelo base exacto (Qwen/Qwen3-4B-Instruct-2507, revisión cdbee75f17c01a7cc42f958dc650907174af0554); cambios en el base pueden degradar el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billyenrizky/qwen3-4b-secret-review
- Dataset: https://huggingface.co/datasets/billyenrizky/muse-secret-review
- Código y envío (rama `ft-hf`): https://github.com/billy-enrizky/halo
- Writeup público: https://huggingface.co/spaces/billyenrizky/muse-glimmer-fused-head
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507

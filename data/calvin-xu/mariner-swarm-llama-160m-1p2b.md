# Calvin-Xu/mariner-swarm-llama-160m-1p2b

## Resumen

MARINER swarm checkpoints: Llama 160M/1.2B es una colección de checkpoints finales de un enjambre de 291 ejecuciones de proxy (runs) utilizadas en el artículo *MARINER: Measuring and Modeling Repetition Harm for Multi-Epoch Data Mixing* (arXiv:2612.28402). El repositorio lo publica Calvin-Xu y contiene 281 mezclas de datos distintas —238 diseños muestreados, 4 líneas base y 39 eliminaciones de un solo bucket— más diez repeticiones de la mezcla proporcional con semillas diferentes, sobre una partición de 39 buckets de los pools Dolma 3 y Dolmino.

Cada ejecución es un modelo Llama de 157,5 millones de parámetros entrenado con 1.200 millones de tokens y guardado en fp32. El problema que resuelve no es la inferencia de propósito general, sino el estudio experimental del daño por repetición (repetition harm) en el mezclado de datos multi-época: el repositorio permite reproducir los ajustes del artículo y auditar las mezclas. Resulta relevante porque expone de forma abierta tanto los pesos como los metadatos de mezcla y evaluación, algo poco habitual en estudios de data mixing.

El repositorio pesa 183,3 GB en safetensors, lo que refleja la acumulación de 291 checkpoints independientes, no el tamaño de un único modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según model card, "Llama model") |
| Parámetros totales | 157,5 M por ejecución |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible; los checkpoints se guardan en fp32 |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (fp32), librería transformers |

## Arquitectura y entrenamiento

Cada run es un modelo de lenguaje causal de arquitectura Llama con 157,5 millones de parámetros, entrenado sobre 1.200 millones de tokens (aproximadamente 7,6 tokens por parámetro). El entrenamiento se organiza como un barrido sistemático de mezclas de datos: 281 combinaciones sobre una partición en 39 buckets de los corpus Dolma 3 y Dolmino, que incluyen 238 diseños muestreados, 4 líneas base y 39 eliminaciones de un solo bucket, más 10 repeticiones de la mezcla proporcional con semillas distintas.

Los ajustes del artículo se realizan sobre los 242 diseños muestreados y las líneas base; las eliminaciones de bucket quedan como ejecuciones reservadas (held-out). El repositorio mapea cada carpeta `run_XXXXX` mediante `runs.csv` a su `observation_id` en el dataset MARINER, que coincide con el id de la ejecución en Weights & Biases, e incluye el tipo de diseño y si se usa en los ajustes. El dataset asociado contiene los pesos de mezcla, las épocas y los resultados de evaluación de cada ejecución. No se indica en la información disponible si hubo fases de alineamiento como RLHF o DPO, ni detalles de decodificación especulativa o mecanismos de atención lineal.

## Capacidades

- Generación de texto autorregresiva con un modelo causal de 157,5 M de parámetros.
- Modelado de lenguaje a escala de proxy para estudios de mezcla de datos y repetición multi-época.
- Reproducción de experimentos de data mixing: cada checkpoint permite reevaluar una mezcla concreta.
- Evaluación controlada de efectos de semilla mediante los diez runs repetidos de la mezcla proporcional.
- Auditoría de eliminaciones de bucket (39 runs held-out) para medir contribuciones marginales de cada porción del corpus.
- Soporte de tool calling, agentes, visión, audio, modo de razonamiento o multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Investigación en data mixing: usar los 291 checkpoints para replicar los ajustes del artículo y contrastar modelos de predicción de daño por repetición sobre mezclas multi-época.
- Diseño de currículos de preentrenamiento a pequeña escala: entrenar o validar políticas de mezcla con runs de 157,5 M de parámetros y 1,2 B de tokens antes de escalar a modelos mayores.
- Análisis de ablaciones por bucket: las 39 eliminaciones de un solo bucket permiten cuantificar el impacto de retirar una fracción concreta de Dolma 3 o Dolmino.
- Estudio de varianza por semilla: los diez runs repetidos de la mezcla proporcional sirven para estimar la variabilidad irreducible de las métricas de evaluación.
- Validación de pipelines de evaluación: dado que todos los runs comparten arquitectura y presupuesto de tokens, son una base homogénea para comparar métricas o scripts de evaluación.
- Docencia y formación: ejemplo reproducible de barrido experimental completo con pesos, mezclas y resultados públicos bajo licencia Apache-2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que el dataset MARINER contiene los resultados de evaluación de cada ejecución, pero no se incluyen cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: un checkpoint de 157,5 M de parámetros en fp32 ocupa aproximadamente 0,63 GB de pesos; en fp16 unos 0,32 GB. La carga completa del repositorio (183,3 GB) exige almacenamiento considerable.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM para un run individual en fp32; no se requiere hardware de centro de datos.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (por ejemplo, series GTX 10xx en adelante) para un único run.
- Opciones de despliegue: transformers con `subfolder="run_XXXXX"`; conversión a GGUF para llama.cpp u Ollama no está documentada en la información disponible; vLLM y TGI no se mencionan.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Propósito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MARINER swarm Llama 160M/1.2B | 157,5 M por run (291 runs) | No disponible | Barrido de mezclas de datos | Apache-2.0 | Hugging Face |
| Llama 3.2 1B | 1,2 B | 128 K | Modelo de propósito general | Llama 3.2 Community License | Hugging Face |
| SmolLM2-135M | 135 M | 8 K | Modelo pequeño de propósito general | Apache-2.0 | Hugging Face |
| Pythia-160M | 160 M | 2 K | Suite de estudio de escalado | Apache-2.0 | Hugging Face |

La comparativa es aproximada: los tres alternativos son modelos de propósito general, mientras que el repositorio MARINER es una colección experimental de 291 runs orientada a investigación sobre mezclas de datos, no un modelo listo para producción. No se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado con solo 1,2 B de tokens y 157,5 M de parámetros: su calidad como asistente de propósito general es muy limitada.
- Cada carpeta `run_XXXXX` es un checkpoint independiente; es necesario especificar `subfolder` al cargar y no existe un checkpoint "principal" por defecto.
- El tamaño del repositorio (183,3 GB) puede dificultar la descarga completa; conviene usar descargas parciales por carpeta.
- No se especifican idiomas soportados ni longitud de contexto en la información disponible.
- Riesgo de alucinación y sesgos: no evaluados en la información proporcionada; un modelo de este tamaño y presupuesto de entrenamiento presenta habitualmente ambos.
- Licencia Apache-2.0 permite uso comercial, pero el valor del repositorio es experimental y no se recomienda su despliegue en producción.
- Los resultados de los ajustes del artículo excluyen las 39 eliminaciones de bucket, que son runs held-out; no deben mezclarse con los 242 diseños muestreados al reproducir cifras.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Calvin-Xu/mariner-swarm-llama-160m-1p2b
- Artículo MARINER: https://arxiv.org/abs/2612.28402
- Dataset MARINER: no disponible como enlace directo en la información proporcionada (se referencia en la model card)
- Repositorio de código: no disponible
- Demo: no disponible

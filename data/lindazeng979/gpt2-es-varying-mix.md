# lindazeng979/gpt2-es-varying-mix

## Resumen

`gpt2-es-varying-mix` es una colección de checkpoints de GPT-2 Small (aproximadamente 124 millones de parámetros) entrenados por el usuario `lindazeng979` como parte del proyecto *bilingual-llms*. El repositorio agrupa modelos bilingües inglés-español entrenados con distintas proporciones de español en el corpus de entrenamiento (10 %, 25 %, 75 % y 90 %), junto con sus líneas base equivalentes en inglés. Cada combinación se repite con varias semillas para permitir análisis de estabilidad estadística.

El objetivo del proyecto es de investigación: estudiar cómo varía el rendimiento del modelo en inglés y en español en función del porcentaje de datos en cada idioma. No es un modelo listo para producción ni un lanzamiento comercial, sino un artefacto experimental con estructura de subcarpetas por condición y semilla (`<condition>/seed_<n>/`).

El repositorio ocupa 13,6 GB, lo que es coherente con decenas de checkpoints de un modelo pequeño guardados en precisión completa. La model card es mínima y no documenta licencia, idiomas declarados ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 Small) |
| Parametros totales | ~124 millones (GPT-2 Small; no confirmado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (valor estándar de GPT-2; no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (pesos en precisión de entrenamiento; no se documentan versiones GGUF/INT8/INT4) |
| Idiomas soportados | Inglés y español (según la descripción del proyecto) |
| Licencia | No disponible |
| Formato de pesos | Safetensors / PyTorch vía `transformers` (según el ejemplo de carga) |

## Arquitectura y entrenamiento

La arquitectura es la de GPT-2 Small: un transformer decoder-only con atención causal, capas de normalización pre-LN y embeddings posicionales aprendidos, con 12 capas y 12 cabezas de atención (dimensiones estándar de GPT-2 Small). No se documentan innovaciones arquitectónicas ni modificaciones respecto al GPT-2 original.

El entrenamiento se organiza en condiciones definidas por la proporción de español en el corpus: 10 %, 25 %, 75 % y 90 %, cada una con varias semillas y con líneas base en inglés. Cada subcarpeta incluye el modelo final, su tokenizador, `trainer_state.json` con el registro de entrenamiento, los resultados de evaluación guardados con la ejecución y `run_info.json` con el nombre y la ubicación originales del run. No se especifica el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO (en un modelo de este tamaño y propósito, lo esperable es entrenamiento supervisado de lenguaje causal puro, pero no está confirmado).

## Capacidades

- Generación de texto en inglés y español (modelo causal de lenguaje).
- Capacidad multilingüe limitada a los dos idiomas del proyecto, con calidad dependiente de la proporción de datos en cada uno.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta modo de razonamiento, visión, audio ni otras modalidades.
- Al ser GPT-2 Small, su capacidad de razonamiento multi-paso, matemáticas y código es muy limitada en comparación con modelos actuales.

## Casos de uso

- Investigación sobre mezcla de idiomas en preentrenamiento: comparar los checkpoints de 10 %, 25 %, 75 % y 90 % de español para medir cómo afecta la proporción de datos a la perplejidad en cada idioma y a la transferencia entre ellos.
- Análisis de estabilidad entre semillas: al haber varios `seed_<n>` por condición, se pueden estimar intervalos de confianza en las métricas y separar el efecto de la mezcla del ruido de inicialización.
- Experimentos de tokenización bilingüe: cada subcarpeta incluye su tokenizador, lo que permite estudiar cómo cambia la eficiencia de codificación en español según la condición de entrenamiento.
- Línea base para fine-tuning posterior: los checkpoints pueden servir como punto de partida para tareas concretas en español (clasificación, generación controlada) en entornos con recursos muy limitados.
- Reproducción de estudios de escalado y mezcla: el repositorio conserva `trainer_state.json` y `run_info.json`, lo que facilita reproducir curvas de pérdida y comparar configuraciones.
- Docencia y demostraciones: un GPT-2 Small bilingüe es manejable en GPU de consumo y sirve para ilustrar conceptos de entrenamiento multilingüe en cursos o talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que algunas ejecuciones guardan resultados de evaluación en sus subcarpetas, pero no se incluyen cifras (perplejidad, MMLU, etc.) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~500 MB de pesos (124 M de parámetros × 4 bytes), más overhead de activaciones y KV cache; en la práctica cabe en cualquier GPU con 2 GB o más.
- En fp16/bf16: ~250 MB de pesos; en cuantización INT8 o INT4, por debajo de 150 MB (no se distribuyen versiones cuantizadas, habría que generarlas).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es más que suficiente; también funciona en CPU.
- Opciones de despliegue: `transformers` (según el ejemplo de la model card), y potencialmente llama.cpp/Ollama tras conversión a GGUF, aunque no se proporcionan pesos en ese formato.
- Latencia y throughput estimados: no disponibles; para un modelo de 124 M de parámetros en GPU consumer se espera una generación muy rápida (cientos de tokens por segundo), pero no hay mediciones publicadas en la información disponible.
- Nota: el repositorio completo ocupa 13,6 GB por contener múltiples checkpoints; para usar un único modelo basta con descargar la subcarpeta correspondiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt2-es-varying-mix | ~124 M | 1024 (estándar GPT-2) | Inglés, español | No disponible | Hugging Face (repo de investigación) |
| GPT-2 Small original (OpenAI) | 124 M | 1024 | Inglés | MIT (según publicación original) | Hugging Face (`gpt2`) |
| GPT-2 Medium | 355 M | 1024 | Inglés | MIT | Hugging Face (`gpt2-medium`) |
| BETO (BERT en español) | 110 M | 512 | Español | No comercial / según variante | Hugging Face |

La comparación con GPT-2 Small original es directa: misma arquitectura y tamaño, pero el modelo de `lindazeng979` incorpora entrenamiento bilingüe con proporciones controladas de español. Frente a BETO, la diferencia es de arquitectura (encoder bidireccional frente a decoder causal) y de propósito (comprensión frente a generación).

## Limitaciones y advertencias

- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Modelo de investigación con fines experimentales; no está validado para producción.
- GPT-2 Small tiene capacidad muy limitada de razonamiento, matemáticas y código, y una ventana de contexto de 1024 tokens (valor estándar, no confirmado en la model card).
- Riesgo de alucinación alto, como en cualquier modelo causal de este tamaño entrenado sin alineamiento documentado.
- La calidad en español depende de la condición (10 % a 90 % de datos en español); las condiciones con menos español probablemente degradan el rendimiento en ese idioma.
- No hay información sobre sesgos del corpus de entrenamiento ni sobre la composición del dataset.
- El repositorio contiene muchos checkpoints en un solo espacio; hay que seleccionar la subcarpeta correcta (`<condition>/seed_<n>/`) al cargar el modelo.
- No se documentan evaluaciones de seguridad ni filtros de contenido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lindazeng979/gpt2-es-varying-mix
- GPT-2 original (referencia de arquitectura): https://huggingface.co/gpt2

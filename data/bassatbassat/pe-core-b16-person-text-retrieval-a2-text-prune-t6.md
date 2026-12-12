# bassatbassat/pe-core-b16-person-text-retrieval-a2-text-prune-t6

## Resumen

PE-B/16 text −6 prune (SHAWAF) es un checkpoint de un codificador de percepción basado en CLIP, orientado a la tarea de recuperación de personas (person-retrieval) mediante consultas en lenguaje natural. Lo publica el usuario `bassatbassat` bajo la librería propietaria `shawaf_vlm`. No es un modelo generativo: es un extractor de representaciones que se usa para indexar galerías de imágenes de personas y responder a consultas textuales que las describen.

El checkpoint deriva de un fine-tune previo denominado `pe-core-b16-person-text-retrieval-a2` y aplica una poda por profundidad sobre la torre de texto: se eliminan los bloques 3, 6, 7, 9, 13 y 18, manteniendo la torre de visión congelada. El objetivo es reducir la latencia en la ruta de consulta sin invalidar las galerías ya indexadas, ya que los embeddings de imagen no cambian.

Es relevante por su enfoque de despliegue: la model card lo describe como una ruta opcional de baja latencia, mientras que el envío por defecto sigue siendo el fine-tune completo. El repo ocupa 1,5 GB y contiene un checkpoint de entrenamiento (`best.pt`), un `config.json` con hiperparámetros y un `history.json` con métricas por época.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP con torre de visión congelada y torre de texto podada por profundidad (eliminados bloques 3, 6, 7, 9, 13, 18) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de retrieval, no generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoint PyTorch (`best.pt`) |
| Libreria | `shawaf_vlm` |
| Tamano del repo | 1,5 GB |
| Inicializacion | `results/finetune/pe_b16_run_a2/best.pt` |
| LoRA | no (`use_lora: false`) |
| Modo de ajuste | `native` |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura parte de un CLIP B/16 (parche de 16x16) adaptado a person-retrieval. La torre de visión se mantiene congelada durante el fine-tune, lo que preserva los embeddings de galería y permite intercambiar checkpoints sin reindexar. Sobre la torre de texto se aplicó una poda de profundidad que elimina seis bloques (3, 6, 7, 9, 13 y 18) y posteriormente se destiló el resultado desde el checkpoint completo `pe-core-b16-person-text-retrieval-a2`.

El `config.json` documenta los hiperparámetros de entrenamiento y las listas de poda (`prune_text_blocks` con los seis índices y `prune_vision_blocks` vacío). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineación como RLHF o DPO. La innovación técnica destacable es precisamente la poda de bloques en la torre de texto combinada con destilación, orientada a reducir la latencia de la ruta de consulta.

## Capacidades

- Recuperación de personas por consulta textual (text-to-image retrieval) sobre galerías de imágenes indexadas.
- Extracción de embeddings de texto con torre podada para consultas de baja latencia.
- Extracción de embeddings de imagen con torre de visión congelada, compatible con galerías existentes.
- Evaluación con hasta 16 frames por muestra (`--max-frames 16`).
- Integración con el ecosistema `shawaf_vlm` mediante registro de modelos y `scripts/eval_finetuned.py`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, visión generativa ni audio.

## Casos de uso

- Búsqueda de personas en archivos de videovigilancia: el operador describe a una persona en lenguaje natural y el modelo recupera los frames candidatos de la galería, aprovechando que la torre de visión congelada mantiene válidos los índices previos.
- Ruta de consulta de baja latencia en producción: al usar la torre de texto podada, las peticiones de búsqueda se resuelven con menos bloques que el fine-tune completo, reduciendo el coste por consulta en servicios con alto volumen.
- Despliegue A/B entre el modelo completo y la variante podada: la variable de entorno `SHAWAF_PE_B16_FT` permite alternar checkpoints y comparar Rank-1 y latencia con el mismo pipeline de evaluación.
- Indexación de galerías en sistemas de control de acceso: los embeddings de imagen generados con la torre congelada pueden reutilizarse entre versiones del modelo de texto, evitando reindexaciones costosas.
- Investigación en eficiencia de modelos de retrieval: la lista de bloques podados y el histórico por época (`history.json`) permiten estudiar el compromiso entre profundidad de la torre de texto y precisión de recuperación.
- Filtrado previo en pipelines de anotación de datasets: el modelo puede pre-seleccionar imágenes de personas que coinciden con descripciones textuales antes de una revisión manual.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Best val Rank-1 (train split) | 41,75744354724884 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato numérico es el Rank-1 de validación sobre el split de entrenamiento, que no equivale a una evaluación en test independiente.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el repo de 1,5 GB sugiere un checkpoint manejable en GPU de consumo, pero no se confirma.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: el autor documenta el uso mediante `shawaf_vlm` y `scripts/eval_finetuned.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de retrieval de este tipo).
- Latencia y throughput: no disponibles; la poda de seis bloques de texto está orientada a reducir la latencia de consulta, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PE-B/16 text −6 prune (este) | no disponible | no aplica | Rank-1 val 41,76 (train split) | no disponible | Hugging Face, librería `shawaf_vlm` |
| `pe-core-b16-person-text-retrieval-a2` (modelo base) | no disponible | no aplica | no disponible | no disponible | referenciado como `init_checkpoint` |
| CLIP B/16 estándar | ~150 M (aprox., no confirmado en la ficha) | no aplica | no disponible | no disponible | público |

La comparación con alternativas de la misma categoría (modelos de person-retrieval) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo de retrieval, no generativo: no produce texto ni responde preguntas; solo genera embeddings para búsqueda.
- El único resultado publicado es Rank-1 sobre el split de entrenamiento, lo que puede sobreestimar el rendimiento real en datos no vistos.
- Licencia no especificada: no se puede confirmar el uso comercial sin consultar al autor.
- Idiomas soportados no documentados; el comportamiento multilingüe de la torre de texto es desconocido.
- Dependencia de la librería propietaria `shawaf_vlm` y del registro de modelos; no es un checkpoint estándar de `transformers`.
- La poda de bloques puede degradar la calidad de los embeddings de texto frente al fine-tune completo; el autor lo presenta como ruta opcional y mantiene el modelo completo como envío por defecto.
- Sin descargas ni likes: no hay evidencia de uso o validación por parte de la comunidad.
- Riesgo de sesgos en la recuperación de personas (apariencia, género, etnia) no evaluado en la información disponible.
- Fecha de creación posterior a la actual (2026-12-12): conviene verificar la integridad y procedencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/bassatbassat/pe-core-b16-person-text-retrieval-a2-text-prune-t6
- Checkpoint base referenciado: `results/finetune/pe_b16_run_a2/best.pt` (no disponible como enlace público en la información proporcionada)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.

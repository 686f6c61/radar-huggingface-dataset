# Hooshaai/svd-linear-attention-gpt2-cachenotes

## Resumen

`Hooshaai/svd-linear-attention-gpt2-cachenotes` es un repositorio experimental publicado por Hooshaai que contiene pesos factorizados y comprimidos mediante SVD de un modelo de la familia GPT-2, etiquetado como modelo de clasificación de texto y entrenado o evaluado sobre GLUE. La propuesta tecnica combina dos ideas: factorizacion de proyecciones de atencion lineal (Q, K, V y O) mediante descomposicion en valores singulares y una etapa de compresion post-entrenamiento denominada "cachenotes".

El repositorio presenta inconsistencias internas notables: el identificador y los metadatos de Hugging Face apuntan a `openai-community/gpt2` como modelo base, mientras que la model card describe un backbone DistilBERT de 6 capas, 12 cabezas y 768 dimensiones ocultas, con 66.955.779 parametros. Ambas arquitecturas comparten dimension oculta, pero no son equivalentes, por lo que la ficha refleja los datos tal como aparecen publicados y senala la discrepancia.

El modelo es relevante como artefacto de investigacion sobre compresion de modelos y atencion lineal eficiente, no como modelo listo para produccion: el tamano del repositorio es de 0,0 GB, las metricas de rendimiento figuran como no disponibles y el numero de descargas es muy bajo (13).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con factorizacion SVD de proyecciones de atencion; la model card indica DistilBERT (6 capas, 12 cabezas, 768 de dimension oculta) y los metadatos indican GPT-2 como modelo base |
| Parametros totales | 66.955.779 antes de la factorizacion; despues: no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen como `weights.pt` en PyTorch; no se documentan formatos GGUF ni cuantizaciones) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`weights.pt`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card describe un backbone transformer de tipo DistilBERT con 6 capas, 12 cabezas de atencion y dimension oculta de 768. Sobre ese backbone se aplica una etapa de factorizacion en la que las proyecciones lineales de atencion (Q, K, V y O) se descomponen mediante SVD, con una asignacion simetrica de valores singulares (raiz de Sigma) para mantener estabilidad numerica en FP16 sin perder rango de representacion. La etapa de compresion post-entrenamiento se atribuye a un modulo llamado "cachenotes".

No se documentan el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF, DPO o ajuste supervisado. El unico dato de entrenamiento o evaluacion es el dataset GLUE, con metricas declaradas de accuracy y F1. La model card cita un articulo de 2026 titulado "Unified SVD Linear Attention and Post-Training Factorization in Large Language Models" de Hoosha AI Research Team, sin enlace verificable. La discrepancia entre GPT-2 (metadatos) y DistilBERT (model card) impide determinar con certeza la arquitectura real del checkpoint.

## Capacidades

- Clasificacion de texto en ingles (pipeline declarado: `text-classification`), evaluada sobre GLUE.
- Factorizacion SVD de proyecciones de atencion como mecanismo de compresion estructural.
- Atencion lineal eficiente segun la descripcion del autor (no se aportan detalles del mecanismo ni del ahorro computacional real).
- No se documenta soporte de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: solo ingles.
- No se documentan modos especiales (thinking mode, audio, vision).

## Casos de uso

- Clasificacion de sentimiento y tareas GLUE en entornos de investigacion: el modelo se declara afinado o evaluado sobre GLUE y puede usarse con `AutoModelForSequenceClassification` para tareas como SST-2 o QNLI en experimentos comparativos de compresion.
- Estudio de tecnicas de compresion SVD: el repositorio sirve como referencia reproducible para medir el efecto de factorizar las proyecciones Q, K, V y O en un transformer pequeno, comparando el checkpoint factorizado con el denso de 66,9 millones de parametros.
- Prototipado de atencion lineal en transformers: util para investigadores que quieran sustituir atencion cuadratica por variantes lineales en modelos de 6 capas y evaluar el impacto en precision sobre GLUE.
- Benchmark de metodos de compresion post-entrenamiento: el modulo "cachenotes" puede compararse con otras tecnicas (poda estructurada, cuantizacion, destilacion) usando las mismas tareas y metricas (accuracy y F1).
- Docencia y experimentacion en aula: por su tamano reducido (aproximadamente 67 millones de parametros en el modelo denso) y su licencia MIT, es adecuado para practicas de carga de checkpoints factorizados y analisis de descomposicion espectral.
- Integracion en pipelines de evaluacion con `transformers`: el repositorio declara compatibilidad con endpoints y la libreria `transformers`, lo que permite cargarlo en scripts de evaluacion estandar, aunque el script de ejemplo de la model card descarga `weights.pt` manualmente en lugar de usar `from_pretrained`.

## Benchmarks y rendimiento

La model card incluye una tabla de metricas, pero los valores medidos figuran como no disponibles ("N/A"). Se reproduce lo publicado:

| Metrica | Valor medido | Baseline (denso) | Impacto |
|---|---|---|---|
| Accuracy | N/A% | ~82,00% | Validado (PASS) |
| F1 Score | N/A | ~0,8190 | Representacion preservada |
| Rango SVD | adaptativo | 768 (completo) | Subespacio truncado |
| Ratio de compresion | 1,00x | 1,00x | Reduccion estructural declarada |
| Parametros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parametros (despues) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | Memoria minimizada |
| Throughput | N/A tok/s | Baseline | Tasa de inferencia optimizada |

No se han publicado resultados de benchmarks con valores numericos medidos en la informacion disponible. El ratio de compresion declarado de 1,00x indica que, segun los propios datos, no se habria logrado reduccion de huella respecto al modelo denso.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma medida; el baseline denso de 66,9 millones de parametros declara un pico de 420,0 MB, por lo que un modelo de este tamano cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente (GTX 1650, RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, dado el tamano del modelo.
- Opciones de despliegue: `transformers` con PyTorch; la model card muestra carga manual de `weights.pt` mediante `hf_hub_download` y `torch.load`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF no es desplegable directamente en llama.cpp u Ollama.
- Latencia y throughput: no disponibles; la tabla declara "N/A tok/s".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-gpt2-cachenotes | 66,9 M (antes de factorizar); despues no disponible | no disponible | Metricas N/A; baseline GLUE ~82,00% accuracy y ~0,8190 F1 | MIT | Repositorio HF con 13 descargas |
| openai-community/gpt2 (modelo base declarado) | 124 M | 1024 tokens | GLUE no es su benchmark principal; referencia estandar en generacion | MIT | Ampliamente disponible |
| distilbert-base-uncased (arquitectura descrita en la model card) | 66,9 M | 512 tokens | ~82% accuracy en GLUE segun la propia model card | Apache 2.0 | Ampliamente disponible |

La comparativa es aproximada porque el repositorio no aclara si el checkpoint deriva de GPT-2 o de DistilBERT. Frente a ambos, el valor diferencial declarado es la factorizacion SVD y la atencion lineal, pero sin metricas medidas que permitan verificar ganancias de rendimiento o compresion.

## Limitaciones y advertencias

- Inconsistencia de arquitectura: los metadatos indican GPT-2 como modelo base y la model card describe DistilBERT; no se puede determinar la arquitectura real sin inspeccionar `weights.pt`.
- Metricas no verificables: accuracy, F1, parametros tras factorizar, VRAM y throughput figuran como "N/A"; el baseline (~82,00% accuracy, ~0,8190 F1) corresponde al modelo denso, no al checkpoint publicado.
- Ratio de compresion declarado de 1,00x: no hay evidencia de reduccion real de parametros o memoria.
- Repositorio de 0,0 GB: no queda claro si los pesos estan realmente subidos o si el checkpoint esta vacio o incompleto.
- Solo ingles: no hay soporte multilingue documentado.
- Riesgo de alucinacion: no aplica directamente a un clasificador, pero si el checkpoint se usa para generacion sin validacion, el riesgo es alto por la falta de documentacion.
- Licencia MIT: permite uso comercial, pero la ausencia de metricas y de documentacion de entrenamiento desaconseja su uso en produccion.
- Numero de descargas muy bajo (13) y cero likes: no hay validacion de la comunidad.
- El articulo citado (arXiv 2026) no incluye enlace verificable en la informacion disponible.
- El script de ejemplo de la model card carga el tokenizador de `distilbert-base-uncased` mientras el repo declara GPT-2 como base, lo que puede provocar errores de compatibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-gpt2-cachenotes
- Modelo base declarado en metadatos: https://huggingface.co/openai-community/gpt2
- Tokenizador usado en el ejemplo de la model card: https://huggingface.co/distilbert-base-uncased
- Dataset de evaluacion: https://huggingface.co/datasets/glue
- Licencia MIT: https://opensource.org/licenses/MIT

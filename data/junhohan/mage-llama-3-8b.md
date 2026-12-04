# Junhohan/MAGE-Llama-3-8B

## Resumen

MAGE-Llama-3-8B es un checkpoint de reordenación (re-ranking) publicado por el autor Junhohan dentro del proyecto MAGE (Utility-Aware Re-ranking via Marginal Gain Estimator). No es un modelo de lenguaje generativo completo, sino un módulo CA-Former con una cabeza de puntuación entrenado por destilación listwise a partir de una tabla de ganancia marginal (MG) oráculo, diseñado específicamente para el lector `meta-llama/Meta-Llama-3-8B-Instruct` en pipelines de generación aumentada por recuperación (RAG) y QA multi-salto.

El repositorio contiene únicamente un checkpoint de PyTorch Lightning (`mage-llama3-8b.ckpt`) de aproximadamente 0,4 GB. El modelo lector no se incluye: en inferencia se carga desde `meta-llama/Meta-Llama-3-8B-Instruct`, que es un modelo con acceso restringido (gated) y requiere aceptar su licencia en Hugging Face. El checkpoint solo funciona con el lector para el que fue entrenado; para otro lector es necesario reentrenar con su tabla MG correspondiente.

La relevancia de esta publicación es acotada: se trata de un artefacto de investigación asociado a un paper, sin descargas ni interacciones registradas en el momento de la consulta, y con metadatos inconsistentes (el campo `base_model` apunta a `FacebookAI/roberta-base`, mientras que el título y la descripción hablan de Llama-3-8B). No debe confundirse con un modelo de lenguaje autónomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CA-Former (re-ranker) con cabeza de puntuación; destilación listwise; lector asociado: Meta-Llama-3-8B-Instruct |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama3 |
| Formato de pesos | checkpoint de PyTorch Lightning (`.ckpt`) |

## Arquitectura y entrenamiento

El componente publicado es un CA-Former que actúa como re-ranker dentro del pipeline MAGE. Se entrena mediante destilación listwise desde una tabla de ganancia marginal (MG) oráculo incluida en el dataset `Junhohan/MAGE-train`. La cabeza de puntuación estima la ganancia marginal de cada documento candidato respecto al conjunto ya seleccionado, de modo que el reordenamiento maximiza la utilidad para el lector en lugar de la relevancia aislada.

El entrenamiento está acoplado al lector `meta-llama/Meta-Llama-3-8B-Instruct`: la tabla MG se construye con ese lector concreto, por lo que el checkpoint no es transferible a otro modelo lector sin reentrenamiento. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO. El campo `base_model` del repositorio indica `FacebookAI/roberta-base`, lo que contradice el nombre del modelo y la descripción del pipeline; se trata de una inconsistencia de metadatos no resuelta en la model card.

## Capacidades

- Reordenación de documentos recuperados en pipelines RAG, optimizando la utilidad marginal para el lector Llama-3-8B-Instruct.
- Estimación de ganancia marginal por documento mediante cabeza de puntuación supervisada por destilación listwise.
- Soporte de QA multi-salto (etiqueta `multi-hop-qa`), orientado a datasets como HotPotQA (el ejemplo de uso referencia `hotpotqa-w`).
- Integración con el script `rerank_and_generate.py` del release de código MAGE para reordenar y generar de forma conjunta.
- Ejecución distribuida mediante `torchrun` (el ejemplo usa 4 procesos).
- No incluye generación de texto propia: la generación la realiza el lector Llama-3-8B-Instruct.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking.

## Casos de uso

- QA multi-salto sobre HotPotQA: el re-ranker selecciona y ordena los pasajes recuperados maximizando la ganancia marginal para el lector, lo que mejora la calidad de la respuesta en preguntas que requieren combinar evidencia de varios documentos.
- Pipelines RAG con lector Llama-3-8B-Instruct: se inserta entre el recuperador y el generador para reducir el ruido en el contexto de entrada y aprovechar mejor la ventana del lector.
- Investigación en reordenación utility-aware: sirve como referencia reproducible para comparar estrategias de re-ranking basadas en relevancia frente a las basadas en ganancia marginal.
- Evaluación de recuperadores: al puntuar la utilidad marginal de cada documento, permite medir qué recuperador aporta candidatos más aprovechables por el lector.
- Experimentos de destilación listwise: el checkpoint y el dataset `Junhohan/MAGE-train` permiten reproducir el entrenamiento del CA-Former y estudiar la destilación desde tablas MG oráculo.
- Despliegue en clústeres de GPU para evaluación por lotes: el ejemplo de uso con `torchrun --nproc_per_node=4` encaja en entornos de evaluación offline sobre conjuntos de validación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El checkpoint ocupa aproximadamente 0,4 GB, por lo que el re-ranker en sí es ligero en almacenamiento.
- El requisito dominante es el lector `meta-llama/Meta-Llama-3-8B-Instruct`, que debe cargarse además del CA-Former; la VRAM total depende de la precisión y del esquema de paralelismo empleado.
- El ejemplo oficial usa `torchrun --nproc_per_node=4`, lo que sugiere un despliegue multi-GPU para el pipeline completo; no se especifican modelos de GPU concretos.
- No se documenta compatibilidad con GPU de consumo, llama.cpp, Ollama, vLLM ni TGI; el único camino de ejecución descrito es el script `rerank_and_generate.py` del release de código MAGE.
- No se publican datos de latencia ni de throughput.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados comparativos ni especificaciones de otros re-rankers (por ejemplo, cross-encoders tipo BGE o Cohere Rerank) que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El checkpoint solo funciona con el lector `meta-llama/Meta-Llama-3-8B-Instruct`; con otro lector es necesario reentrenar usando su tabla MG.
- El lector no se distribuye en este repositorio y está sujeto a acceso restringido: hay que aceptar su licencia en Hugging Face antes de usarlo.
- La licencia declarada es `llama3`, lo que impone las condiciones de la Llama 3 Community License al uso y redistribución; conviene revisarlas antes de cualquier uso comercial.
- Los metadatos son inconsistentes: `base_model` apunta a `FacebookAI/roberta-base` mientras que el nombre y la descripción indican Llama-3-8B, lo que puede confundir a herramientas automáticas de descubrimiento de modelos.
- El repositorio no registra descargas ni interacciones, y no hay evidencia de validación externa del checkpoint.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación; al depender del lector, hereda sus sesgos y errores.
- No se especifican requisitos de contexto ni límites de longitud de la lista de candidatos a reordenar.
- Al ser un artefacto de investigación ligado a un paper, no hay garantías de mantenimiento ni de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Junhohan/MAGE-Llama-3-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/Junhohan/MAGE-train
- Lector base (acceso restringido): https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Modelo referenciado en metadatos: https://huggingface.co/FacebookAI/roberta-base

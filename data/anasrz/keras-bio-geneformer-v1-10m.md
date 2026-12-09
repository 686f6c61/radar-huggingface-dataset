# anasrz/keras-bio-geneformer-v1-10m

## Resumen

Geneformer V1-10M es un modelo fundacional para transcriptómica de célula única, desarrollado originalmente por el grupo de Christina Theodoris (Gladstone Institutes / UCSF) y publicado en *Nature* en 2023. El modelo aprende representaciones de redes de expresión génica a partir de datos de secuenciación de ARN a nivel de célula individual, lo que permite tareas como clasificación de tipos celulares, predicción de sensibilidad a fármacos e inferencia de redes reguladoras de genes. Esta ficha concreta corresponde a una conversión comunitaria realizada por el usuario `anasrz`, que traslada los pesos originales de Geneformer V1-10M a Keras 3 nativo con soporte multi-backend (TensorFlow, PyTorch y JAX).

La relevancia de esta conversión radica en la portabilidad: el modelo original está implementado en PyTorch, mientras que esta versión permite ejecutarlo sobre tres frameworks distintos desde una única API de Keras 3, lo que facilita su integración en pipelines existentes de TensorFlow o JAX y su despliegue en entornos donde PyTorch no es la opción preferente. El tamaño nominal de 10M de parámetros lo sitúa en la gama ligera, adecuada para inferencia en hardware modesto.

Se trata de un modelo de nicho, orientado a bioinformática computacional, no a generación de texto general. Su arquitectura es un transformer tipo BERT entrenado con objetivo de modelado de lenguaje enmascarado sobre «rank value encoding» de genes, y su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (estilo BERT) para transcriptómica de célula única |
| Parámetros totales | 10M (según el nombre del modelo; no verificado en la model card) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo biológico, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | Keras 3 nativo (multi-backend: TensorFlow, PyTorch, JAX); repo de 0.0 GB |

## Arquitectura y entrenamiento

Geneformer V1-10M es un transformer encoder con atención bidireccional, entrenado con un objetivo de modelado de lenguaje enmascarado (masked language modeling) sobre secuencias de genes ordenadas por «rank value encoding». En lugar de procesar texto, el modelo recibe listas de identificadores de genes ordenados según su nivel de expresión relativa en cada célula, y aprende a predecir genes enmascarados a partir del contexto. Esta formulación permite que el modelo capture relaciones de coexpresión y dependencias reguladoras entre genes.

El entrenamiento original se realizó sobre un corpus de aproximadamente 30 millones de células de transcriptómica de célula única procedentes de múltiples tejidos y contextos humanos, según la publicación original. La model card de esta conversión no aporta detalles adicionales sobre el dataset, el número exacto de tokens de entrenamiento ni si se aplicaron fases de ajuste fino supervisado o RLHF (no aplicable en este dominio). La innovación técnica de esta versión concreta es la reimplementación en Keras 3 con backend intercambiable, manteniendo la clase `GeneformerForMaskedLM` y el punto de entrada `keras_bio.hub.pull` para carga directa desde el Hub.

## Capacidades

- Inferencia de representaciones de expresión génica a nivel de célula única.
- Modelado de lenguaje enmascarado sobre secuencias de genes (predicción de genes enmascarados).
- Extracción de embeddings celulares para tareas downstream (clasificación de tipos celulares, clustering).
- Soporte multi-backend: ejecución sobre TensorFlow, PyTorch o JAX mediante Keras 3.
- Carga directa desde el Hub de Hugging Face mediante `keras_bio.hub.pull`.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM de texto.
- No soporta generación de texto, código, matemáticas ni visión.
- Capacidades multilingües: no aplicable (modelo de dominio biológico).

## Casos de uso

- Clasificación de tipos celulares: los embeddings generados por el modelo pueden alimentar un clasificador ligero para anotar poblaciones celulares en experimentos de scRNA-seq, aprovechando que Geneformer captura firmas de expresión específicas de linaje.
- Inferencia de redes reguladoras de genes: mediante perturbaciones in silico (enmascarado de genes y observación de cambios en las predicciones), el modelo permite estimar relaciones reguladoras entre factores de transcripción y genes diana.
- Predicción de sensibilidad a fármacos: los embeddings celulares pueden correlacionarse con respuestas a compuestos en líneas celulares, sirviendo como features en modelos predictivos de farmacogenómica.
- Análisis de integración de datos: al proyectar células de distintos lotes o tejidos en un espacio latente común, el modelo facilita la corrección de batch y la comparación entre experimentos.
- Priorización de genes en estudios de enfermedad: el modelo puede puntuar genes por su relevancia contextual en un tipo celular, ayudando a priorizar candidatos en estudios de asociación.
- Investigación en envejecimiento y desarrollo: los embeddings permiten trazar trayectorias de diferenciación celular y detectar cambios en la expresión génica asociados a edad o estado patológico.
- Despliegue en entornos TensorFlow/JAX: gracias a la conversión multi-backend, equipos que ya trabajan con estos frameworks pueden integrar el modelo sin añadir una dependencia de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 10M de parámetros, el modelo en precisión completa ocupa del orden de decenas de MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 3060 o superior ofrece margen sobrado. Para lotes grandes de células, una A100 o H100 acelera el throughput, pero no son necesarias.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2-4 GB de VRAM, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: Keras 3 con backend TensorFlow, PyTorch o JAX; carga vía `keras_bio.hub.pull` o `GeneformerForMaskedLM.from_pretrained`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este dominio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Geneformer V1-10M (esta conversión) | 10M | no disponible | scRNA-seq | Apache 2.0 | Hugging Face (keras-bio) |
| Geneformer V1-10M original (ctheodoris) | 10M | no disponible | scRNA-seq | no disponible en esta ficha | Hugging Face (PyTorch) |
| scGPT | no disponible en esta ficha | no disponible | scRNA-seq | no disponible en esta ficha | Hugging Face |
| scBERT | no disponible en esta ficha | no disponible | scRNA-seq | no disponible en esta ficha | GitHub |

La comparación cuantitativa con scGPT o scBERT no puede completarse con la información disponible; se indican únicamente como alternativas de la misma categoría (modelos fundacionales de célula única).

## Limitaciones y advertencias

- Modelo de dominio biológico: no es un LLM de texto y no debe evaluarse con benchmarks de lenguaje (MMLU, HumanEval, GSM8K).
- Sesgos de datos: el corpus original de Geneformer está sesgado hacia tejidos y poblaciones humanas sobrerrepresentadas en las bases de datos públicas; la generalización a tejidos poco representados o a especies no humanas puede degradarse.
- Riesgo de alucinación: en el contexto de predicción de genes enmascarados, el modelo puede generar genes plausibles pero biológicamente incorrectos; toda inferencia debe validarse experimentalmente.
- Limitaciones de contexto: la longitud máxima de secuencia de genes no se documenta en esta ficha; secuencias más largas pueden truncarse.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero conviene verificar la licencia del modelo original de Geneformer, ya que esta conversión deriva de él.
- Repo de 0.0 GB: el tamaño reportado del repositorio es anómalo para un modelo de 10M de parámetros; conviene verificar que los pesos estén efectivamente disponibles antes de depender de esta conversión en producción.
- Sin descargas ni likes: el modelo no tiene validación comunitaria; su correctitud funcional no está contrastada por terceros.
- Fecha de creación futura (2026-12-09): metadato atípico que sugiere posible error de registro; tratar con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/anasrz/keras-bio-geneformer-v1-10m
- Modelo original: https://huggingface.co/ctheodoris/Geneformer
- Paper original de Geneformer (Nature, 2023): no disponible en la información proporcionada.

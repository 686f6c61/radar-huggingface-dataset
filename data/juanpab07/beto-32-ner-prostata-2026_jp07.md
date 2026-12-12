# Juanpab07/beto-32-ner-prostata-2026_JP07

## Resumen

beto-32-ner-prostata-2026_JP07 es un modelo de reconocimiento de entidades nombradas (NER) obtenido mediante fine-tuning del checkpoint BETO (`dccuchile/bert-base-spanish-wwm-uncased`), un BERT base entrenado especificamente para castellano con enmascaramiento de palabras completas (whole word masking). El autor, Juanpab07, lo publica como modelo de clasificacion de tokens para el dominio de la prostata, lo que sugiere un uso orientado a la extraccion de entidades en textos clinicos o biomedicos relacionados con esa especialidad.

Tecnicamente es un transformer encoder de tipo BERT base con 109.276.437 parametros (aproximadamente 110 M), vocabulario en castellano y una ventana de contexto estandar de 512 tokens. El entrenamiento se realizo con el `Trainer` de Hugging Face durante 6 epocas, con AdamW fused, learning rate 2e-5, batch de 32 y precision mixta nativa, alcanzando en el conjunto de evaluacion un F1 de 0,9865 y una precision de 0,9913.

Su relevancia practica es acotada pero clara: es un modelo pequeno, rapido y desplegable en CPU o GPU de consumo, especializado en una tarea concreta de extraccion de informacion. No obstante, la model card esta generada automaticamente y no documenta el dataset, las etiquetas ni las limitaciones, lo que obliga a validarlo antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder bidireccional) |
| Parametros totales | 109.276.437 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (valor estandar de BERT base; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (compatible con cuantizacion dinamica de PyTorch e INT8 via Optimum; no documentado por el autor) |
| Idiomas soportados | castellano (heredado del modelo base BETO); no documentado explicitamente en la model card |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 0,4 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo de `dccuchile/bert-base-spanish-wwm-uncased`, un BERT base con 12 capas, 768 dimensiones ocultas y 12 cabezas de atencion, preentrenado sobre un corpus en castellano con whole word masking. La cabeza de salida es de clasificacion de tokens (`token-classification`), típica de tareas NER, con una etiqueta por token y esquema de etiquetado no especificado en la model card (probablemente BIO o BIOES, pero no confirmado).

El entrenamiento se realizo con el `Trainer` de Transformers 5.24.1 y PyTorch 2.14.1, durante 6 epocas, con learning rate 2e-5, scheduler lineal, batch de 32 en entrenamiento y evaluacion, semilla 42, AdamW fused con betas (0,9; 0,999) y epsilon 1e-8, y precision mixta nativa (AMP). El dataset de entrenamiento figura como "None" en la model card, por lo que no se conoce su composicion, tamano ni procedencia. No se documenta RLHF, DPO ni ninguna innovacion arquitectonica adicional; se trata de un fine-tuning supervisado estandar.

## Capacidades

- Reconocimiento de entidades nombradas (NER) en castellano sobre textos del dominio de la prostata, presumiblemente entidades clinicas, anatomopatologicas o farmacologicas.
- Clasificacion de tokens a nivel de subpalabra, con salida por token y agregacion a entidades mediante el pipeline `token-classification` de Transformers.
- Extraccion de informacion estructurada a partir de texto libre clinico o biomedico.
- Inferencia rapida en CPU y GPU de consumo gracias a su tamano de aproximadamente 110 M de parametros.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`) y con el ecosistema `transformers`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento: es un encoder discriminativo, no un modelo generativo.
- Capacidad multilingue limitada al castellano; no se documentan otros idiomas.

## Casos de uso

- Extraccion de entidades clinicas en informes de anatomia patologica de prostata: el modelo etiqueta tokens correspondientes a hallazgos, grados Gleason, marcadores o localizaciones anatomicas, permitiendo poblar bases de datos estructuradas a partir de texto libre.
- Preprocesado para pipelines de codificacion clinica: las entidades detectadas se pueden mapear a codigos SNOMED CT o CIE-10 mediante un paso posterior de normalizacion, usando el modelo como primer eslabon de extraccion.
- Anonimizacion y desidentificacion de textos: si el esquema de etiquetas incluye entidades de tipo persona o lugar, el modelo puede servir para localizar y enmascarar informacion identificativa en documentos clinicos antes de su comparticion.
- Busqueda semantica sobre historiales: indexar entidades extraidas por el modelo permite construir indices invertidos o filtros facetados sobre grandes volumenes de informes de prostata.
- Monitorizacion de cohortes de investigacion: extraer de forma automatica variables como estadio, tratamiento o biomarcadores de informes para alimentar registros de pacientes, con validacion humana posterior.
- Despliegue en entornos con recursos limitados: al tratarse de un BERT base, puede servirse en una sola GPU de consumo o incluso en CPU con latencias de milisegundos por secuencia de 512 tokens, lo que lo hace apto para procesamiento por lotes de grandes corpus.
- Clasificacion previa en sistemas de triaje documental: combinar el modelo con un clasificador de documento para enrutar informes de prostata a las colas adecuadas dentro de un sistema de gestion documental hospitalaria.

## Benchmarks y rendimiento

Los unicos datos disponibles son los declarados por el autor en la model card sobre el conjunto de evaluacion, sin especificar su composicion ni el esquema de etiquetas. El `model-index` no contiene resultados adicionales.

| Metrica | Valor (epoca 4, final) | Mejor valor observado |
|---|---|---|
| Loss (validacion) | 0,0414 | 0,0328 (epoca 2) |
| Precision | 0,9913 | 0,9926 (epoca 3) |
| Recall | 0,9818 | 0,9831 (epoca 2) |
| F1 | 0,9865 | 0,9872 (epoca 2) |
| Accuracy | 0,9941 | 0,9947 (epoca 2) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con otros modelos NER en castellano.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,45 GB de pesos; en FP16: aproximadamente 0,22 GB; en INT8: aproximadamente 0,11 GB. A esto hay que sumar el overhead de activaciones y del runtime (tipicamente 0,5-1,5 GB adicionales en funcion del batch).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para lotes pequenos. Funciona bien en NVIDIA T4, L4, RTX 3060, RTX 4090, A10, A100 y H100; en estas ultimas el cuello de botella sera la CPU de preprocesado, no la GPU.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: pipeline `token-classification` de Transformers, `TextClassificationPipeline` adaptado, Hugging Face Inference Endpoints, vLLM (soporte de modelos encoder limitado, verificar), TGI (soporte de encoder en versiones recientes), ONNX Runtime y Optimum para cuantizacion INT8. llama.cpp y Ollama no son adecuados porque el modelo no es generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, es razonable esperar decenas de milisegundos por secuencia de 512 tokens en GPU moderna y del orden de 50-200 ms en CPU, pero estos valores no estan confirmados por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beto-32-ner-prostata-2026_JP07 | 109,3 M | 512 tokens (estandar BERT) | NER dominio prostata (castellano) | no disponible | Hugging Face |
| dccuchile/bert-base-spanish-wwm-uncased (BETO) | 109,9 M | 512 tokens | Modelo base de lenguaje (castellano) | no disponible en la informacion | Hugging Face |
| PlanTL-GOB-ES/bsc-bio-ehr-es | no disponible en la informacion | 512 tokens | NER biomedico en castellano | no disponible en la informacion | Hugging Face |
| mrm8488/bert-spanish-cased-finetuned-ner | no disponible en la informacion | 512 tokens | NER general en castellano | no disponible en la informacion | Hugging Face |

La comparacion cuantitativa de rendimiento con estas alternativas no esta disponible, ya que no se han publicado metricas comparables en la informacion proporcionada. La principal diferencia frente a BETO es que este modelo esta especializado en una tarea y dominio concretos; frente a los modelos NER biomedicos generalistas, su ventaja seria la especializacion en prostata, aunque esta no esta documentada con un conjunto de evaluacion independiente.

## Limitaciones y advertencias

- La model card esta generada automaticamente y no documenta el dataset de entrenamiento, el esquema de etiquetas, el numero de clases ni la procedencia de los datos, lo que impide evaluar su validez fuera del conjunto de evaluacion original.
- Las metricas reportadas (F1 0,9865) proceden del propio conjunto de evaluacion del autor y no de un benchmark independiente; es probable que exista sobreajuste al dominio y al estilo de anotacion.
- No se especifica la licencia, por lo que el uso comercial queda en un limbo legal hasta que el autor lo aclare.
- Riesgo de alucinacion de entidades: como todo modelo NER, puede etiquetar tokens incorrectamente o inventar limites de entidad, especialmente con terminologia clinica poco frecuente o abreviaturas.
- Sesgos potenciales derivados del corpus de preentrenamiento de BETO y del dataset de fine-tuning, no auditados.
- Ventana de contexto limitada a 512 tokens (estandar BERT), lo que obliga a trocear documentos largos y puede romper entidades que cruzan fronteras de fragmento.
- Sin soporte documentado para otros idiomas distintos del castellano.
- No es un modelo generativo: no puede usarse para resumen, traduccion, dialogo ni razonamiento; su uso esta restringido a etiquetado de tokens.
- Para produccion clinica se requiere validacion externa, monitorizacion de deriva y supervision humana, dado que un error de extraccion puede tener consecuencias en decisiones medicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Juanpab07/beto-32-ner-prostata-2026_JP07
- Modelo base BETO: https://huggingface.co/dccuchile/bert-base-spanish-wwm-uncased
- Repositorio de BETO (GitHub): https://github.com/dccuchile/beto
- Documentacion del pipeline de clasificacion de tokens: https://huggingface.co/docs/transformers/tasks/token_classification
- Paper de BETO (Cafiete et al.): https://arxiv.org/abs/2307.02179

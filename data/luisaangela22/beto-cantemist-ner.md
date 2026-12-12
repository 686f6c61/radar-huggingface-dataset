# LuisaAngela22/beto-cantemist-ner

## Resumen

BETO + Cantemist-NER es un modelo de reconocimiento de entidades nombradas (NER) especializado en morfología neoplásica dentro de textos clínicos oncológicos en español. Lo desarrolla LuisaAngela22 como trabajo academico del Taller 2 de Procesamiento de Lenguaje Natural y Deep Learning de la Maestria en Analitica e Inteligencia de Negocios de la Universidad del Valle, y parte del modelo base dccuchile/bert-base-spanish-wwm-cased (BETO), un BERT base entrenado especificamente para espanol.

El modelo resuelve una tarea concreta y de alto valor en el ambito biomedico: extraer menciones de morfologia neoplasica (por ejemplo, "adenocarcinoma acinar") de informes de anatomia patologica, usando el esquema de etiquetado BIO con las clases B-/I-MORFOLOGIA_NEOPLASIA y O. Se ha ajustado sobre el corpus PlanTL-GOB-ES/cantemist-ner, una referencia en el procesamiento de lenguaje natural clinico en espanol promovida por el plan TL del Gobierno de Espana.

Es relevante porque demuestra que un BERT base en espanol, con recursos modestos (una unica GPU Tesla T4 en Google Colab), puede alcanzar un F1 de 0,812 a nivel de entidad en un dominio tan especializado como la oncologia. Su tamano contenido (109 millones de parametros) y su licencia CC-BY-4.0 lo hacen facil de desplegar en entornos con recursos limitados para tareas de extraccion de informacion clinica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (BETO, bert-base-spanish-wwm-cased) |
| Parametros totales | 109.262.595 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (maximo estandar de BERT base; no especificado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion via herramientas externas) |
| Idiomas soportados | es (espanol) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un transformer encoder de tipo BERT en su variante base, heredado de BETO (dccuchile/bert-base-spanish-wwm-cased), que emplea whole word masking y texto en espanol con distincion de mayusculas y minusculas. Sobre esta base se anade una cabeza de clasificacion de tokens para token-classification con tres etiquetas BIO (B-MORFOLOGIA_NEOPLASIA, I-MORFOLOGIA_NEOPLASIA y O). El modelo final tiene 109.262.595 parametros y un repositorio de 0,4 GB.

El ajuste fino se realizo sobre el corpus PlanTL-GOB-ES/cantemist-ner con los siguientes hiperparametros: batch efectivo de 32 (16 por GPU con 2 pasos de acumulacion), optimizador AdamW con learning rate 3e-5 y weight decay 0,01, cinco epocas, scheduler lineal con warmup del 10 % y hardware consistente en una GPU Tesla T4 en Google Colab. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; se trata de un ajuste supervisado clasico de NER.

## Capacidades

- Reconocimiento de entidades de morfologia neoplasica en textos clinicos oncológicos en espanol, con etiquetado BIO a nivel de token.
- Clasificacion de tokens (pipeline token-classification) con agregacion de entidades a nivel de palabra o frase.
- Procesamiento de informes de anatomia patologica y textos biomedicos en espanol.
- Extraccion de menciones diagnosticas como "adenocarcinoma acinar usual" o "carcinoma ductal infiltrante".
- Capacidad multilingue limitada al espanol; no se documenta soporte para otras lenguas.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio: es un modelo puramente discriminativo de NER.

## Casos de uso

- Extraccion de diagnosticos en informes de anatomia patologica: el modelo identifica las menciones de morfologia neoplasica en el texto libre de los informes, lo que permite poblar bases de datos estructuradas de registros de cancer a partir de documentos no estructurados.
- Codificacion clinica automatizada: las entidades extraidas pueden mapearse a codigos de clasificacion (CIE-O, SNOMED CT) para facilitar la codificacion de tumores en registros hospitalarios.
- Preprocesamiento para pipelines de NLP clinico: sirve como primer paso de un sistema mayor que despues aplique normalizacion, negacion o relacion de entidades, reduciendo el ruido del texto libre.
- Investigacion epidemiologica: permite extraer de forma masiva la morfologia tumoral de cohortes retrospectivas para estudios de incidencia y supervivencia.
- Anonimizacion y enriquecimiento de corpus: ayuda a localizar terminos oncologicos relevantes para etiquetar o enriquecer conjuntos de datos clinicos de investigacion.
- Apoyo a la docencia y prototipado: por su tamano reducido (109 M de parametros) y licencia permisiva, es adecuado para experimentar con NER biomedico en espanol en entornos academicos y en GPU de consumo.
- Sistemas de alerta y control de calidad: puede marcar informes donde la morfologia neoplasica no este correctamente documentada, apoyando la revision por parte de patologos.

## Benchmarks y rendimiento

Resultados de validacion por epoca (seqeval, nivel de entidad):

| Epoca | Precision | Recall | F1 |
|---|---|---|---|
| 1 | 0,573 | 0,684 | 0,623 |
| 2 | 0,746 | 0,781 | 0,763 |
| 3 | 0,785 | 0,819 | 0,802 |
| 4 | 0,782 | 0,834 | 0,807 |
| 5 | 0,799 | 0,834 | 0,816 |

Resultado en test (seqeval, nivel de entidad):

| Precision | Recall | F1 | Entidades |
|---|---|---|---|
| 0,787 | 0,840 | 0,812 | 3.596 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,5 GB, dado el tamano de 109 M de parametros y el repositorio de 0,4 GB.
- En fp16 o int8 la huella de memoria se reduce a unos 0,2-0,3 GB, por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento documentado se realizo en una Tesla T4. Para produccion a gran escala se puede usar A100 o H100, aunque no son necesarias para este tamano.
- Cabe en GPU de consumo como RTX 3060, RTX 4090 o incluso en CPU para volumenes moderados.
- Opciones de despliegue: transformers (pipeline token-classification), vLLM, TGI, ONNX Runtime y llama.cpp no aplica de forma nativa por ser un encoder BERT; se puede exportar a ONNX para optimizar latencia.
- Latencia y throughput: no se han publicado mediciones en la informacion disponible; por el tamano del modelo se espera un throughput alto en GPU (cientos de documentos por segundo en lotes), aunque es una estimacion no verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LuisaAngela22/beto-cantemist-ner | 109 M | 512 tokens | NER morfologia neoplasica (es) | CC-BY-4.0 | Hugging Face |
| dccuchile/bert-base-spanish-wwm-cased (BETO) | 110 M | 512 tokens | Modelo base espanol | no disponible en la informacion | Hugging Face |
| Modelos NER clinicos en espanol basados en BETO (por ejemplo, variantes sobre Cantemist) | ~110 M | 512 tokens | NER biomedico | variable | Hugging Face |

No se dispone en la informacion proporcionada de resultados comparativos de benchmarks frente a otras alternativas de NER clinico en espanol, por lo que la comparacion cuantitativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- Uso academico, no clinico: el autor advierte explicitamente de que el modelo no debe emplearse en decisiones medicas.
- No distingue negaciones: frases como "sin evidencia de malignidad" pueden generar falsos positivos al marcar terminos como entidad.
- Puede marcar como entidad terminos de lesion no neoplasica, lo que introduce ruido en la extraccion.
- Entrenado unicamente con el corpus Cantemist-NER, por lo que su cobertura de vocabulario y estilos de informe puede ser limitada.
- Ventana de contexto de 512 tokens, insuficiente para informes patologicos largos sin fragmentacion previa.
- Solo espanol; no se documenta capacidad multilingue.
- Licencia CC-BY-4.0, que permite uso comercial con atribucion, pero el autor restringe el uso a fines academicos en la practica.
- Riesgo de alucinacion bajo en tanto que es un modelo discriminativo de etiquetado, pero puede producir falsos positivos y falsos negativos en morfologias poco frecuentes.
- No se documentan sesgos especificos del corpus, aunque al derivar de BETO puede heredar sesgos del texto de entrenamiento original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LuisaAngela22/beto-cantemist-ner
- Modelo base BETO: https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
- Dataset Cantemist-NER: https://huggingface.co/datasets/PlanTL-GOB-ES/cantemist-ner

# MasterrTmml/drug-ai-v1

## Resumen

`drug-ai-v1` es un modelo de clasificación de texto basado en RoBERTa, publicado por el usuario MasterrTmml en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo quimico ChemBERTa-100M-MLM de DeepChem, orientado presumiblemente a tareas relacionadas con farmacos o moleculas, aunque la model card no documenta la tarea concreta ni el dataset empleado. La arquitectura subyacente es un transformer encoder de tipo RoBERTa con 92,1 millones de parametros.

El modelo se distribuye en formato safetensors bajo licencia MIT y es compatible con la libreria transformers y con endpoints de inferencia. Su relevancia practica es limitada por ahora: el repositorio no tiene descargas ni likes, la model card esta mayoritariamente sin completar y no se especifican los datos de entrenamiento ni las clases de salida. El unico dato objetivo de rendimiento es una ROC AUC de 0,9581 y una perdida de 0,3558 en el conjunto de evaluacion declarado por el autor.

A pesar de la documentacion escasa, el modelo puede resultar util como punto de partida para experimentos de clasificacion en el dominio quimico o farmaceutico, siempre que el usuario valide la tarea real y el esquema de etiquetas antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (transformer encoder), ajustado desde ChemBERTa-100M-MLM |
| Parametros totales | 92.128.514 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `DeepChem/ChemBERTa-100M-MLM`, un encoder RoBERTa preentrenado con modelado de lenguaje enmascarado sobre representaciones de moleculas (SMILES). Sobre esa base se ha realizado un ajuste fino supervisado con el Trainer de Hugging Face, con los siguientes hiperparametros declarados: learning rate 5e-05, batch de entrenamiento 32, batch de evaluacion 8, semilla 42, optimizador AdamW con betas (0,9, 0,999) y epsilon 1e-08, scheduler lineal y 5 epocas. El entrenamiento consta de 275 pasos totales (55 por epoca).

No se especifica el dataset de entrenamiento ni el numero de tokens, la composicion de los datos, ni si se aplico RLHF, DPO o alguna tecnica de alineacion (poco habitual en un encoder de clasificacion). Tampoco se documenta la innovacion tecnica ni la tarea exacta de clasificacion (numero de clases, etiquetas, dominio de aplicacion). La model card indica explicitamente "More information needed" en las secciones de descripcion, usos previstos y datos de entrenamiento.

## Capacidades

- Clasificacion de texto: pipeline `text-classification` de transformers, orientado presumiblemente a entradas del dominio quimico o farmaceutico.
- Procesamiento de representaciones moleculares: al derivar de ChemBERTa, es esperable que maneje cadenas SMILES, aunque no se documenta explicitamente.
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni vision: es un encoder de clasificacion, no un modelo generativo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas; el preentrenamiento de ChemBERTa se centra en notacion molecular, no en lenguaje natural.
- Capacidades especiales: ninguna declarada (sin modo thinking, sin audio, sin vision).

## Casos de uso

- Cribado de candidatos farmaceuticos: el modelo puede clasificar representaciones moleculares (SMILES) segun una propiedad o etiqueta aprendida durante el ajuste fino, lo que permite priorizar compuestos en fases tempranas de descubrimiento. Es adecuado por su origen en ChemBERTa y su ROC AUC de 0,9581 en evaluacion, aunque el usuario debe validar el dominio real de las etiquetas.
- Filtrado de toxicidad o actividad biologica: si el ajuste fino se realizo sobre datos de toxicidad o actividad, el modelo podria integrarse en un pipeline de cribado para descartar compuestos antes de ensayos costosos. Requiere confirmar el esquema de clases, no documentado.
- Clasificacion de texto cientifico: como encoder RoBERTa, puede adaptarse a la clasificacion de resumenes, patentes o descripciones de farmacos si el ajuste fino cubre ese dominio.
- Extraccion de caracteristicas para modelos posteriores: los embeddings del encoder pueden alimentar clasificadores aguas abajo o modelos de ranking en pipelines de quimioinformatica.
- Prototipado rapido en investigacion: al ser un modelo pequeno (92 M de parametros) y con licencia MIT, es adecuado para experimentos academicos y pruebas de concepto en entornos con recursos limitados.
- Integracion en APIs de inferencia: su compatibilidad con endpoints de transformers permite desplegarlo como microservicio de clasificacion en una arquitectura de servicios.

## Benchmarks y rendimiento

Los unicos resultados disponibles son los declarados por el autor en la model card durante el entrenamiento (conjunto de evaluacion no especificado):

| Metrica | Valor |
|---|---|
| Loss (evaluacion final) | 0.3558 |
| ROC AUC (evaluacion final) | 0.9581 |

Evolucion por epoca declarada por el autor:

| Epoca | Paso | Validation loss | ROC AUC |
|---|---|---|---|
| 1 | 55 | 0.2194 | 0.9595 |
| 2 | 110 | 0.2593 | 0.9626 |
| 3 | 165 | 0.2984 | 0.9615 |
| 4 | 220 | 0.3296 | 0.9618 |
| 5 | 275 | 0.3558 | 0.9581 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El model-index del autor esta vacio (`results: []`).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en fp32 (92 M de parametros x 4 bytes) y alrededor de 0,2 GB en fp16/bf16, mas el overhead de activaciones y tokenizador; en la practica, menos de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); tambien funciona en CPU con latencia aceptable para lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (pipeline `text-classification`), endpoints de inferencia de Hugging Face, y servidores compatibles con la API de transformers. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos generativos; para un encoder de clasificacion lo habitual es transformers o un servidor de inferencia generico).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera baja latencia en GPU y throughput alto en lotes, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drug-ai-v1 | 92,1 M | no disponible | ROC AUC 0,9581 (eval. propia) | MIT | Hugging Face |
| ChemBERTa-100M-MLM | ~100 M | no disponible | no disponible | no disponible | Hugging Face (DeepChem) |
| ChemBERTa-77M-MLM | ~77 M | no disponible | no disponible | no disponible | Hugging Face (DeepChem) |
| MolBERT | ~110 M | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos publicados en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas. La comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Documentacion muy incompleta: la model card no especifica la tarea, el dataset, las clases de salida ni los usos previstos, lo que impide evaluar su idoneidad sin inspeccionar el modelo directamente.
- Sesgos conocidos: no documentados; al derivar de ChemBERTa, hereda los sesgos del corpus quimico de preentrenamiento (posible sobrerrepresentacion de ciertas familias de compuestos).
- Riesgo de alucinacion: no aplica en sentido generativo (es un clasificador), pero si existe riesgo de clasificaciones erroneas con alta confianza si el dominio de entrada difiere del de entrenamiento.
- Limitaciones de contexto o idioma: no documentadas; el modelo esta orientado a notacion molecular y texto cientifico, no a lenguaje natural general.
- Restricciones de licencia: MIT permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base ChemBERTa-100M-MLM tiene su propia licencia que conviene verificar antes de uso comercial.
- Caveats para produccion: sin datos de entrenamiento ni validacion externa, no se recomienda su uso en produccion sin una evaluacion propia sobre el dominio objetivo; el repositorio no tiene descargas ni validacion de la comunidad (0 descargas, 0 likes al momento de la consulta).
- Fecha de creacion atipica (2026-12-15 segun metadatos del Hub): conviene verificar la integridad y procedencia del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MasterrTmml/drug-ai-v1
- Modelo base ChemBERTa-100M-MLM: https://huggingface.co/DeepChem/ChemBERTa-100M-MLM

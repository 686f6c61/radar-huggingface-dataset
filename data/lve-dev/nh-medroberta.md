# lve-dev/NH-MedRoBERTa

## Resumen

NH-MedRoBERTa es un modelo de lenguaje en neerlandés especializado en el dominio de las residencias de mayores (nursing homes), desarrollado por Luuk van Elewout como parte de un trabajo de fin de máster en Data Science & Society en la Universidad de Tilburg. Parte de MedRoBERTa.nl, el modelo de RoBERTa para registros sanitarios electrónicos en neerlandés del CLTL, y extiende su preentrenamiento sobre notas clínicas de residencias de ancianos. El objetivo declarado es la predicción del riesgo de caídas a partir de notas clínicas, aunque el modelo se distribuye como encoder base sin fine-tuning para tareas posteriores.

Técnicamente es un transformer tipo RoBERTa de 126 millones de parámetros con una innovación relevante: sustituye el vocabulario original por uno nuevo del mismo tamaño (52k tokens) aprendido específicamente sobre notas de residencias, de modo que los términos y abreviaturas del dominio se fragmentan en menos subpalabras. Esta decisión implica que el tokenizador original de MedRoBERTa.nl ya no es compatible y debe cargarse siempre desde este repositorio.

Es relevante porque cubre un nicho poco atendido: el lenguaje clínico de la atención de larga estancia en neerlandés, con datos reales de aproximadamente 3,4 millones de notas anonimizadas de dos residencias. Su licencia MIT facilita la reutilización, aunque el modelo no está fine-tuneado y su uso en producción requiere adaptación a la tarea concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo RoBERTa (base) |
| Parametros totales | 126.031.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en FP32/FP16; cuantizacion no documentada) |
| Idiomas soportados | neerlandés (nl) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Objetivo de preentrenamiento | masked language modelling (MLM) |
| Tamano del vocabulario | 52k tokens (nuevo, especifico del dominio) |
| Modelo base | CLTL/MedRoBERTa.nl |
| Pipeline | fill-mask |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

La arquitectura es la de RoBERTa base: un transformer encoder bidireccional con 12 capas, dimensión oculta de 768 y 12 cabezas de atención, que da lugar a los 126 millones de parámetros. Se conservan las capas transformer de MedRoBERTa.nl, pero se reemplaza el vocabulario por uno nuevo de 52k tokens aprendido sobre notas de residencias de mayores, siguiendo el enfoque de adaptación de vocabulario de de Vries y Nissim (2021). El modelo no está fine-tuneado sobre ninguna tarea concreta.

El preentrenamiento se realizó en dos fases, ambas con objetivo MLM. En la primera se congelaron todas las capas transformer y se entrenó únicamente la capa de embeddings durante una época, para ajustar los nuevos embeddings de tokens a las capas preentrenadas. En la segunda se descongeló el modelo completo y se entrenó una época adicional para adaptar las capas transformer al dominio de las residencias. Los datos de vocabulario y preentrenamiento proceden de aproximadamente 3,407 millones de notas no estructuradas de dos residencias neerlandesas, anonimizadas previamente con DEDUCE, una herramienta neerlandesa de desidentificación. No se documentan en la información disponible el número exacto de tokens de entrenamiento ni el uso de RLHF o DPO (no aplicables a un encoder MLM).

## Capacidades

- Generación de representaciones contextuales (embeddings) de texto clínico en neerlandés.
- Relleno de máscaras (fill-mask): predicción de tokens enmascarados, útil para sondear conocimiento léxico del dominio.
- Base para fine-tuning en tareas de clasificación de secuencias (predicción de riesgo de caídas, clasificación de notas, triaje).
- Base para tareas de etiquetado de tokens (NER clínico, extracción de entidades y abreviaturas).
- Mejor tokenización de terminología y abreviaturas propias de residencias de mayores gracias al vocabulario específico.
- Capacidades multilingües limitadas al neerlandés; no se documenta soporte de otros idiomas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo generativo instruido.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Predicción de riesgo de caídas: es el caso para el que se creó el modelo; se fine-tunea una cabeza de clasificación sobre las representaciones del encoder para puntuar notas clínicas y priorizar intervenciones preventivas.
- Extracción de entidades clínicas en notas de residencias: fine-tuning para NER sobre diagnósticos, medicación, caídas y eventos adversos, aprovechando el vocabulario adaptado que reduce la fragmentación de términos.
- Clasificación de notas de cuidado: categorización de notas por tipo de incidencia o grado de urgencia para alimentar sistemas de alerta temprana en residencias.
- Búsqueda semántica sobre historiales: generación de embeddings de notas para recuperación semántica y agrupación de casos similares en sistemas de gestión documental.
- Análisis de calidad asistencial: detección de patrones en la documentación (por ejemplo, seguimiento de úlceras por presión o polifarmacia) mediante clasificación y clustering sobre los embeddings.
- Investigación en NLP clínico neerlandés: modelo base para experimentos académicos sobre atención de larga estancia, con licencia MIT que facilita la reproducibilidad.
- Preprocesamiento para pipelines de salud: como primer componente de extracción de información antes de modelos generativos, reduciendo coste y latencia en la fase de estructuración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en FP32 (126 M de parámetros) y unos 0,25 GB en FP16; el repositorio ocupa 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; A100 o H100 no son necesarias y aportan poco para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, GTX 1660, etc.), e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (AutoTokenizer/AutoModel), vLLM no aplica de forma nativa a encoders MLM, ONNX Runtime, TorchScript, y exportación a GGUF para llama.cpp no está documentada.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, la inferencia por lote en GPU debería ser del orden de milisegundos por secuencia, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NH-MedRoBERTa | 126 M | no disponible | Residencias de mayores (neerlandés) | MIT | Hugging Face |
| CLTL/MedRoBERTa.nl | no disponible | no disponible | Registros sanitarios electrónicos (neerlandés) | no disponible en esta ficha | Hugging Face |
| RobBERT (base neerlandés) | ~126 M | no disponible | Neerlandés general | no disponible en esta ficha | Hugging Face |
| BERTje (base neerlandés) | ~110 M | no disponible | Neerlandés general | no disponible en esta ficha | Hugging Face |

La comparación con MedRoBERTa.nl es la más directa: NH-MedRoBERTa reutiliza sus capas transformer y cambia el vocabulario, por lo que no es compatible a nivel de tokenizador con el original. Frente a RobBERT o BERTje, la ventaja es la especialización léxica en el dominio de residencias; la desventaja es un corpus de preentrenamiento mucho menor y sin evaluación pública de rendimiento.

## Limitaciones y advertencias

- Modelo no fine-tuneado: no está listo para producción sin adaptación a la tarea; su uso directo como clasificador o generador no es válido.
- Tokenizador incompatible con MedRoBERTa.nl: cargar el tokenizador original produce resultados incorrectos; debe usarse siempre el de este repositorio.
- Sesgos potenciales derivados de los datos: solo dos residencias neerlandesas, lo que limita la generalización a otras instituciones, regiones o sistemas de registro.
- Riesgo de alucinación: al ser un encoder MLM, el relleno de máscaras puede producir predicciones plausibles pero incorrectas; no debe usarse para generar contenido clínico.
- Limitación de idioma: solo neerlandés; no se documenta rendimiento en otros idiomas ni en neerlandés belga.
- Contexto máximo no documentado: se desconoce la longitud de secuencia soportada, lo que obliga a validar el truncamiento en textos largos.
- Privacidad: aunque las notas se anonimizaron con DEDUCE, persiste el riesgo residual de reidentificación en datos clínicos; conviene auditar antes de usar en producción.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte; la responsabilidad sobre el uso clínico recae en el integrador.
- Sin benchmarks públicos: no hay evidencia cuantitativa de mejora frente a MedRoBERTa.nl o modelos generales en neerlandés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lve-dev/NH-MedRoBERTa
- Modelo base MedRoBERTa.nl: https://huggingface.co/CLTL/MedRoBERTa.nl
- Paper de referencia sobre adaptación de vocabulario (de Vries y Nissim, 2021): https://arxiv.org/abs/2012.05628

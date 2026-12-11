# jaimebotina/beto-ner-cantemist-neoplasia

## Resumen

BETO para reconocimiento de entidades neoplásicas es un modelo de clasificación de tokens (NER) obtenido por ajuste fino de `dccuchile/bert-base-spanish-wwm-cased` (BETO) sobre el corpus `PlanTL-GOB-ES/cantemist-ner`. Lo desarrolla Jaime Alirio Botina Criollo en el marco de la Maestría en Analítica e Inteligencia de Negocios de la Universidad del Valle, como trabajo académico del Taller 2 de Procesamiento de Lenguaje Natural y Deep Learning. El problema que aborda es la extracción automática de menciones de morfología neoplásica en textos clínicos en español, una tarea de extracción de información biomédica útil para estructurar informes oncológicos.

Técnicamente es un transformer encoder BERT base en variante spanish-wwm-cased, con 109.262.595 parámetros y un vocabulario cased adaptado al español. El modelo resuelve una tarea acotada de etiquetado BIO con tres etiquetas (`O`, `B-MORFOLOGIA_NEOPLASIA`, `I-MORFOLOGIA_NEOPLASIA`) y reporta en la model card un F1 de 82,87 % sobre el test oficial de Cantemist-NER, con precisión de 81,69 % y recall de 84,09 %.

Su relevancia es doble: por un lado, demuestra que un ajuste fino estándar de BETO con hiperparámetros convencionales (batch 16, learning rate 3e-5, AdamW, 5 épocas) alcanza resultados razonables en NER biomédico en español; por otro, su alcance es estrictamente académico y experimental, sin validación clínica, por lo que debe tratarse como un componente de investigación y no como herramienta de producción sanitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (BETO, spanish-wwm-cased) |
| Parametros totales | 109.262.595 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (límite estándar de BERT; no confirmado explícitamente en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización a int8/fp16 posible vía herramientas estándar, no documentada por el autor) |
| Idiomas soportados | es (español) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (repo de 0,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de BETO, un BERT base entrenado con masked language modeling y whole word masking sobre un corpus extenso de español, en variante cased. Sobre esa base se aplica ajuste fino supervisado para token classification con tres etiquetas BIO. La configuración experimental documentada es: batch size 16, 5 épocas (época seleccionada), optimizador AdamW, learning rate 3e-5, weight decay 0,01 y warmup del 10 %. No se documentan técnicas adicionales como decodificación especulativa, atención lineal o entrenamiento con RLHF/DPO; se trata de un ajuste fino clásico de clasificación de tokens.

El corpus de ajuste es Cantemist-NER, un conjunto de textos clínicos en español anotado con entidades de morfología neoplásica. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset más allá de su procedencia. El autor advierte de que se detectaron tres documentos con contenido idéntico entre validación y test oficial, lo que puede inflar ligeramente las métricas reportadas y debe tenerse en cuenta al interpretar los resultados.

## Capacidades

- Reconocimiento de entidades nombradas de tipo morfología neoplásica en texto clínico en español, con etiquetado BIO de tres clases.
- Clasificación de tokens a nivel de subtoken con agregación a nivel de palabra (comportamiento estándar del pipeline `token-classification` de transformers).
- Extracción de menciones para posteriores tareas de estructuración de informes oncológicos.
- No soporta tool calling ni function calling: es un modelo discriminativo de etiquetado, no generativo.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al español; no se documenta soporte de otras lenguas.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Extracción de menciones de neoplasia en informes de anatomía patológica: el modelo etiqueta secuencias como morfologías tumorales en texto libre, lo que permite poblar bases de datos estructuradas a partir de informes en español.
- Preanotación asistida para anotadores humanos: dado su F1 de 82,87 % en el test oficial, puede usarse como primer paso en un flujo de anotación activa, reduciendo el esfuerzo manual antes de la revisión experta.
- Filtrado y triaje de documentos oncológicos: clasificar informes que contienen menciones neoplásicas para priorizar su revisión o derivación a equipos clínicos.
- Investigación en PLN biomédico en español: servir de baseline reproducible para comparar arquitecturas o estrategias de ajuste fino sobre Cantemist-NER.
- Construcción de corpus anotados: generar etiquetas preliminares sobre nuevos textos clínicos para entrenar o validar otros modelos, siempre con revisión posterior.
- Docencia y experimentación: por su tamaño contenido (109 M de parámetros, repo de 0,4 GB) es adecuado para prácticas de NER biomédico en entornos con recursos limitados.
- Integración en pipelines de extracción de información: combinado con otros modelos NER (fármacos, procedimientos) para construir grafos de conocimiento clínico, aunque con las cautelas de validación indicadas.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el test oficial de Cantemist-NER:

| Metrica | Resultado |
|---|---:|
| Precision | 81,69 % |
| Recall | 84,09 % |
| F1-score | 82,87 % |

No se han publicado en la información disponible resultados comparativos con otros modelos sobre MMLU, HumanEval, GSM8K ni benchmarks generales, que además no aplican a un modelo de clasificación de tokens.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,5 GB de pesos más activaciones; en la práctica cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- En fp16 o int8 el modelo ocupa aproximadamente 0,25 GB y 0,12 GB respectivamente, aunque el autor no documenta cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU moderna sirve; para lotes grandes se recomienda RTX 3060/4090, A10, A100 o H100. En CPU es viable para volúmenes moderados.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: pipeline `token-classification` de transformers, TorchScript/ONNX, y servidores de inferencia como TGI o vLLM (este último con soporte limitado para modelos encoder de clasificación). No se documenta compatibilidad con llama.cpp u Ollama, orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jaimebotina/beto-ner-cantemist-neoplasia | 109 M | 512 | NER de neoplasias (Cantemist) | cc-by-4.0 | Hugging Face |
| dccuchile/bert-base-spanish-wwm-cased (BETO) | 110 M | 512 | Base preentrenada, sin ajuste NER | Apache-2.0 (según repo original, no confirmado aquí) | Hugging Face |
| PlanTL-GOB-ES/bsc-bio-ehr-es | ~110 M (RoBERTa biomédica) | 512 | NER biomédico en español (incluye Cantemist) | Apache-2.0 (según repo original, no confirmado aquí) | Hugging Face |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que la comparación de rendimiento no puede establecerse con rigor.

## Limitaciones y advertencias

- El autor reconoce dificultades en el reconocimiento de abreviaturas y en la delimitación de entidades neoplásicas complejas.
- Indicios de sobreajuste documentados por el propio autor.
- Se detectaron tres documentos con contenido idéntico entre validación y test oficial, lo que puede sobreestimar las métricas reportadas.
- Modelo con propósito académico y experimental; no validado para diagnóstico clínico ni para uso asistencial.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos en la extracción de entidades.
- Licencia cc-by-4.0: permite uso comercial con atribución, pero el autor mantiene las advertencias de los recursos originales sobre las licencias de los datos de preentrenamiento, que conviene revisar antes de un uso productivo.
- Sin datos publicados de sesgos demográficos o de dominio; el corpus clínico puede no representar todos los registros lingüísticos del español.
- Contexto limitado a 512 tokens, insuficiente para informes clínicos largos sin fragmentación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaimebotina/beto-ner-cantemist-neoplasia
- Modelo base BETO (GitHub): https://github.com/dccuchile/beto
- Modelo base BETO (Hugging Face): https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
- Dataset Cantemist-NER: https://huggingface.co/datasets/PlanTL-GOB-ES/cantemist-ner
- Licencia Creative Commons Attribution 4.0: https://creativecommons.org/licenses/by/4.0/

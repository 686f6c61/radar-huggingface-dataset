# Maruf39237/medical-abstracts-lab

## Resumen

Medical Abstracts Lab es un experimento de clasificación de texto médico desarrollado por Maruf39237, publicado en Hugging Face bajo licencia MIT. No se trata de un modelo fundacional único, sino de una familia de 42 variantes entrenadas a partir de seis arquitecturas transformer distintas, con siete configuraciones de entrenamiento por arquitectura, para la tarea de clasificación de abstracts médicos en cinco categorías de condiciones clínicas. El objetivo declarado es comparar el efecto del tamaño del modelo, el preentrenamiento biomédico, el fine-tuning eficiente en parámetros (LoRA), el manejo del desbalanceo de clases y la longitud de entrada sobre el rendimiento de clasificación.

El modelo se apoya en el conjunto de datos TimSchopf/medical_abstracts, con 14.438 abstracts etiquetados en cinco clases: neoplasias, enfermedades digestivas, enfermedades del sistema nervioso, enfermedades cardiovasculares y condiciones patológicas generales. La tarea es clasificación multietiqueta única (una sola etiqueta por abstract), no detección multietiqueta de enfermedades. El repositorio ocupa 0,2 GB y la librería utilizada es transformers.

La relevancia de este proyecto es principalmente metodológica y educativa: expone de forma explícita los compromisos entre precisión, memoria, latencia y almacenamiento, en lugar de ocultarlos tras un único endpoint de predicción. No obstante, el autor advierte que se trata de un experimento educativo de machine learning y que no constituye un sistema de diagnóstico, cribado o tratamiento clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia de 6 arquitecturas transformer (no se especifican los nombres concretos en la información disponible) |
| Parametros totales | No disponible (depende de cada una de las 42 variantes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (se experimenta con distintas longitudes de entrada, sin valores concretos publicados) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | No disponible (no se detalla en la información proporcionada; el repo es de 0,2 GB) |

## Arquitectura y entrenamiento

El proyecto entrena seis familias de arquitecturas transformer con siete recetas de entrenamiento distintas por familia, generando 42 variantes entrenadas. Entre las estrategias exploradas se incluyen el fine-tuning completo y el fine-tuning eficiente en parámetros mediante LoRA, así como técnicas de manejo del desbalanceo de clases y variaciones en la longitud de entrada y la duración del entrenamiento. El conjunto de datos se divide en 9.817 ejemplos de entrenamiento experimental, 1.733 de validación (muestreo estratificado al 15% del split original de entrenamiento, random state 42) y 2.888 de test oficial. El split es fijo, no libre de fuga de datos ni una evaluación clínica independiente.

La experimentación compara explícitamente el efecto del tamaño del modelo y del preentrenamiento biomédico sobre la clasificación. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset más allá de las cinco clases, ni si se aplicaron técnicas de RLHF o DPO (poco probables en una tarea de clasificación). Tampoco se detallan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación de texto médico en cinco categorías: neoplasias, enfermedades digestivas, enfermedades del sistema nervioso, enfermedades cardiovasculares y condiciones patológicas generales.
- Clasificación multietiqueta única (una etiqueta por abstract), no detección multietiqueta.
- Fine-tuning eficiente en parámetros mediante LoRA en algunas variantes.
- Inferencia en CPU únicamente, con pipeline de predicción que soporta un modelo individual o comparación secuencial de las 42 variantes.
- Capacidades multilingües: no disponibles; el modelo solo soporta inglés.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Cribado y organización de literatura biomédica: el modelo puede clasificar abstracts de PubMed u otras bases de datos en las cinco categorías clínicas para facilitar la revisión sistemática y el filtrado temático por parte de investigadores.
- Enrutamiento de documentos en repositorios médicos: en un pipeline de gestión documental, el clasificador asigna cada abstract a un servicio o equipo especializado (oncología, digestivo, neurología, cardiología o patología general) según la categoría predicha.
- Etiquetado asistido para curación de datasets: el modelo puede preetiquetar grandes volúmenes de abstracts médicos para que anotadores humanos revisen y corrijan, reduciendo el coste de construcción de corpus etiquetados.
- Comparación de arquitecturas en investigación de NLP clínico: las 42 variantes permiten a investigadores evaluar empíricamente el compromiso entre tamaño del modelo, preentrenamiento biomédico y rendimiento en una tarea de clasificación con desbalanceo de clases.
- Despliegue en entornos con recursos limitados: al soportar inferencia solo en CPU y ofrecer variantes de distinto tamaño, el modelo puede ejecutarse en servidores sin GPU o en entornos edge para tareas de clasificación por lotes.
- Docencia y formación en machine learning aplicado a salud: el proyecto sirve como caso de estudio reproducible de diseño experimental, análisis exploratorio de datos, evaluación por clase y exportación de artefactos en un contexto médico.
- Monitorización de flujos de publicación científica: integrado en un sistema de alertas, el clasificador puede etiquetar nuevos abstracts a medida que se publican y dirigir las alertas a los grupos de investigación correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona la existencia de resultados experimentales y 210 registros de evaluación por clase, pero no se incluyen cifras concretas de accuracy, F1 u otras métricas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el proyecto está diseñado para inferencia solo en CPU, por lo que no requiere GPU.
- GPU recomendadas: no aplica para el despliegue previsto; el pipeline de predicción es CPU-only.
- Cabe en GPU de consumo: sí, previsiblemente, dado que las variantes transformer son de tamaño moderado (repo de 0,2 GB), aunque no se especifican los modelos concretos.
- Opciones de despliegue: pipeline propio en CPU, aplicación Streamlit (demo pública en medical-abstracts-lab.streamlit.app), librería transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Medical Abstracts Lab (este) | No disponible (42 variantes) | No disponible | Clasificación de abstracts médicos (5 clases) | MIT | Hugging Face, demo Streamlit |
| Modelos de clasificación biomédica tipo BioBERT/PubMedBERT | No disponible en la información | No disponible | Clasificación y NER biomédico | Varía | Hugging Face |
| Clasificadores genéricos basados en BERT | No disponible en la información | No disponible | Clasificación de texto general | Varía | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- El autor declara explícitamente que se trata de un experimento educativo de machine learning y que no es un sistema de diagnóstico, cribado ni tratamiento clínico.
- El split es fijo y no está libre de fuga de datos; no constituye una evaluación clínica independiente.
- El modelo solo soporta inglés; no hay capacidades multilingües.
- No se especifican sesgos conocidos, pero al entrenarse sobre abstracts médicos puede heredar sesgos de la literatura publicada (infrarrepresentación de ciertas condiciones, sesgo de publicación).
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas en abstracts ambiguos o fuera de las cinco categorías.
- El desbalanceo de clases del dataset (la clase mayoritaria, condiciones patológicas generales, representa el 33,28%) puede afectar al rendimiento en clases minoritarias como enfermedades digestivas (10,35%).
- La licencia MIT permite uso comercial, pero el uso clínico real queda fuera del alcance previsto por el autor y requeriría validación independiente.
- El acceso al código no equivale al acceso a los pesos entrenados; la reproducción local requiere los artefactos correspondientes.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Maruf39237/medical-abstracts-lab
- Demo en vivo (Streamlit): https://medical-abstracts-lab.streamlit.app/
- Dataset: https://huggingface.co/datasets/TimSchopf/medical_abstracts

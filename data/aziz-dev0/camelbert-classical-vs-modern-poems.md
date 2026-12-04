# aziz-dev0/camelbert-classical-vs-modern-poems

## Resumen

Camelbert classical vs modern poems es un clasificador binario de poesía árabe que distingue entre poesía clásica (preislámica, omeya, abasí y andalusí) y poesía moderna. Lo desarrolla aziz-dev0 como proyecto de curso (ARTI 404, IAU, Grupo 8) y se publica en Hugging Face bajo licencia Apache 2.0. El modelo resuelve una tarea concreta de clasificación de era literaria sobre versos en árabe, un problema de interés para estudios filológicos y para la organización de corpus poéticos a gran escala.

Técnicamente no es un modelo único, sino un ensemble de dos componentes: un fine-tuning de CAMeL-Lab/bert-base-arabic-camelbert-ca sobre ventanas de 512 tokens y un clasificador TF-IDF con n-gramas de palabra (1 a 3) y de carácter (2 a 5) con regresión logística. La predicción final combina ambos con pesos 0,55 para BERT y 0,45 para TF-IDF. El repositorio ocupa 0,5 GB e incluye los pesos en safetensors junto con el artefacto joblib del componente clásico.

Su relevancia es acotada: no es un modelo generativo ni un LLM, sino un clasificador especializado con un rendimiento declarado de macro F1 de 0,9114 en el conjunto de test. Resulta útil como referencia de cómo combinar un transformer específico de árabe con un baseline clásico de texto para tareas de clasificación estilística o histórica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ensemble: BERT (CAMeLBERT-CA fine-tuned) + TF-IDF con regresión logística |
| Parámetros totales | no disponible (BERT base árabe, tamaño no declarado en la model card) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens por ventana; poemas largos se promedian entre ventanas |
| Tipos de cuantización | no disponible |
| Idiomas soportados | árabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BERT), joblib (TF-IDF + regresión logística) |

## Arquitectura y entrenamiento

El componente principal es un fine-tuning de CAMeL-Lab/bert-base-arabic-camelbert-ca, un BERT base preentrenado específicamente para árabe clásico, sobre una tarea de clasificación de dos clases (clásica frente a moderna). El entrenamiento usa ventanas de 512 tokens y, para poemas que exceden esa longitud, agrega las predicciones promediando entre ventanas. El segundo componente es un pipeline clásico de scikit-learn 1.7.2: vectorización TF-IDF con n-gramas de palabra de 1 a 3 y de carácter de 2 a 5, seguida de regresión logística.

Los datos provienen del APCD (Arabic Poetry Corpus Dataset, Yousef et al., 2019) y el split se realiza por poeta, lo que evita filtración de autor entre train y test. El conjunto de test consta de 4.902 poemas de 231 poetas no vistos en entrenamiento. No se declara en la model card el número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO, algo esperable en un clasificador supervisado. La innovación destacable es metodológica: el ensemble ponderado de un transformer y un baseline de n-gramas, con pesos fijados (0,55/0,45) y comparación explícita de los tres sistemas.

## Capacidades

- Clasificación binaria de era literaria en poesía árabe: clásica frente a moderna.
- Manejo de poemas largos mediante ventanas de 512 tokens con agregación por promedio.
- Procesamiento de texto árabe con un encoder específico de dominio (CAMeLBERT-CA).
- Combinación de señales léxicas (n-gramas de palabra y carácter) y contextuales (BERT) en un único ensemble.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo generativo: no produce texto.
- No tiene modo thinking, visión ni audio.
- Capacidad multilingüe limitada al árabe.

## Casos de uso

- Catalogación de corpus poéticos: clasificar automáticamente miles de poemas árabes por era para organizar archivos digitales o bibliotecas, aprovechando el split por poeta y el rendimiento reportado en test.
- Investigación filológica y estilométrica: usar las predicciones como señal auxiliar para estudiar la evolución del estilo poético entre periodos preislámico, omeya, abasí y andalusí frente a la producción moderna.
- Filtrado y curación de datasets: descartar o etiquetar poemas modernos al construir un corpus de poesía clásica, o viceversa, antes de tareas posteriores de análisis o entrenamiento.
- Docencia y proyectos académicos: servir como ejemplo reproducible de comparación entre baseline TF-IDF y transformer fine-tuneado en una tarea de clasificación de texto árabe.
- Análisis de atribución de era en textos de autoría dudosa: obtener una probabilidad de pertenencia a cada clase como indicio preliminar, siempre con revisión humana.
- Detección de anacronismos estilísticos: señalar poemas modernos que imitan formas clásicas o poemas clásicos con rasgos atípicos, útil en estudios de recepción y pastiche.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre el conjunto de test (4.902 poemas, 231 poetas no vistos en entrenamiento), métrica macro F1:

| Modelo | Macro F1 |
|---|---|
| TF-IDF + regresión logística | 0,8978 |
| BERT fine-tuned (CAMeLBERT-CA) | 0,8947 |
| Ensemble (0,55 · BERT + 0,45 · TF-IDF) | 0,9114 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamaño del repositorio (0,5 GB) y tratarse de un BERT base, es esperable que quepa en GPUs de consumo, aunque no se confirma con cifras.
- GPU recomendadas: no disponible; un BERT base suele ejecutarse en GPUs consumer tipo RTX 3060 o superiores, pero no hay datos oficiales.
- Cabe en GPU consumer: probablemente sí, sin cifras confirmadas.
- Opciones de despliegue: transformers para el componente BERT y scikit-learn/joblib para el componente TF-IDF; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Macro F1 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| camelbert-classical-vs-modern-poems | Ensemble BERT + TF-IDF | 512 tokens por ventana | 0,9114 | Apache 2.0 | Hugging Face |
| CAMeL-Lab/bert-base-arabic-camelbert-ca (base) | BERT árabe preentrenado | 512 tokens | no aplica (no clasificador) | no disponible en la información | Hugging Face |
| TF-IDF + regresión logística (componente interno) | Baseline clásico | no aplica | 0,8978 | Apache 2.0 (según repo) | Incluido en el repo |
| BERT fine-tuned (componente interno) | Transformer clasificador | 512 tokens | 0,8947 | Apache 2.0 (según repo) | Incluido en el repo |

No se dispone de información sobre otros clasificadores públicos de era poética árabe para una comparación externa.

## Limitaciones y advertencias

- Tarea muy específica: solo distingue dos clases (clásica frente a moderna) y no identifica periodos concretos dentro de la poesía clásica.
- Sesgos potenciales derivados del corpus APCD: la distribución de poetas, épocas y géneros puede no representar toda la producción poética árabe.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en poemas atípicos, bilingües o con mezcla de registros.
- Limitación de contexto: poemas largos se promedian entre ventanas, lo que puede diluir señales locales de era.
- Solo árabe: no se declara soporte para otras lenguas ni para transliteraciones.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base CAMeLBERT-CA debe verificarse por separado.
- Proyecto de curso con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni mantenimiento garantizado.
- No es un modelo generativo: no debe usarse para tareas de generación, resumen o diálogo.

## Enlaces

- Hugging Face: https://huggingface.co/aziz-dev0/camelbert-classical-vs-modern-poems
- Modelo base: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-ca
- Repositorio GitHub del proyecto: no disponible en la información proporcionada (la model card lo menciona sin enlace explícito)
- APCD (Yousef et al., 2019): no disponible en la información proporcionada

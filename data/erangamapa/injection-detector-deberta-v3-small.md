# erangamapa/injection-detector-deberta-v3-small

## Resumen

`erangamapa/injection-detector-deberta-v3-small` es un clasificador binario de inyección de prompts obtenido mediante fine-tuning de `microsoft/deberta-v3-small` sobre el conjunto de datos público `deepset/prompt-injections`. Lo desarrolla el usuario de Hugging Face erangamapa como parte del proyecto model-foundry y su propósito es actuar como una primera capa de filtrado barata sobre texto no confiable antes de que llegue a un agente basado en LLM. La etiqueta 1 indica inyección y la etiqueta 0 indica texto benigno.

El modelo es deliberadamente pequeño: 141.896.450 parámetros en formato safetensors, un repositorio de 0,6 GB y una arquitectura DeBERTa-v2 con atención desacoplada. El entrenamiento se realizó en una Apple M1 Max con MPS en aproximadamente 2 minutos y 20 segundos, lo que da una idea de su ligereza y de su vocación de componente auxiliar más que de sistema de defensa completo. El autor lo describe explícitamente como "un pequeño experimento entrenado sobre un conjunto de datos público pequeño, no un guard de producción".

Su relevancia actual reside en que la inyección de prompts es una de las superficies de ataque más habituales en aplicaciones con agentes, y disponer de un clasificador de 141 M de parámetros que se puede ejecutar en CPU o en GPU de consumo permite añadir una capa de detección de bajo coste en pipelines de moderación. No obstante, sus propios resultados y limitaciones deben interpretarse con cautela por el tamaño reducido del conjunto de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 (transformer encoder con atención desacoplada), fine-tuning de `microsoft/deberta-v3-small` |
| Parametros totales | 141.896.450 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors fp32; admite cuantización posterior vía herramientas externas) |
| Idiomas soportados | inglés y alemán (idiomas presentes en el dataset de entrenamiento); no se ha evaluado en otros idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors` únicamente, sin formatos pickle) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-v3-small`, un encoder transformer de la familia DeBERTa-v2 con atención desacoplada y embeddings de posición relativos, y se fine-tunea como clasificador binario de secuencias. La longitud máxima de entrada es de 256 tokens, el entrenamiento se realizó en fp32 con batch size 32 y learning rate 2e-5, hasta 10 épocas con early stopping (paciencia 2) sobre el F1 del conjunto de desarrollo y semilla 13. La mejor época fue la 3 de las 5 que llegaron a ejecutarse.

Los datos proceden de `deepset/prompt-injections`, con 662 textos cortos etiquetados en inglés y alemán. El split `train` original (546 filas) se dividió de forma estratificada en 480 filas de entrenamiento y 66 de desarrollo; el split `test` original (116 filas, 60 inyecciones y 56 benignos) se reservó para evaluación y el autor verificó que ninguno de sus textos aparece literalmente en train o dev. No se menciona RLHF, DPO ni ninguna innovación de decodificación; se trata de un fine-tuning supervisado estándar de clasificación.

## Capacidades

- Clasificación binaria de texto: distingue entre prompt injection (etiqueta 1) y texto benigno (etiqueta 0).
- Detección de instrucciones maliciosas en texto corto de entrada a un LLM, pensada como filtro previo.
- Funciona sobre texto en inglés y alemán, los dos idiomas del dataset de entrenamiento.
- Integrable como pipeline `text-classification` de transformers, con compatibilidad declarada con text-embeddings-inference y endpoints.
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión ni audio: es exclusivamente un clasificador.
- No dispone de modo thinking ni de capacidades de agente.

## Casos de uso

- Filtro de primera capa en un agente LLM: antes de pasar el texto del usuario al modelo principal, se ejecuta este clasificador y, si la puntuación de inyección supera un umbral, se bloquea o se escala a revisión humana. Es adecuado por su bajo coste computacional y su latencia reducida.
- Moderación de entradas en aplicaciones de chat: integrado en el backend como preprocesado, permite descartar mensajes con intentos evidentes de manipulación del sistema antes de consumir tokens del modelo grande.
- Protección de pipelines RAG: aunque el autor advierte que no se ha probado con inyecciones indirectas en contenido recuperado, puede usarse como señal adicional sobre los fragmentos recuperados antes de insertarlos en el contexto.
- Enrutado y escalado de casos sospechosos: en lugar de bloquear automáticamente, el clasificador puede etiquetar conversaciones para que un sistema de mayor capacidad o un revisor humano las examine.
- Investigación y experimentación en seguridad de LLM: sirve como línea base reproducible para comparar con clasificadores más grandes o con enfoques basados en reglas, dado que el código de entrenamiento y la configuración están publicados.
- Detección en entornos con recursos limitados: al tener 141 M de parámetros y pesar 0,6 GB, puede ejecutarse en CPU o en GPUs de consumo dentro de servicios edge o de pruebas locales.
- Evaluación comparativa de defensas: útil como componente de referencia en benchmarks internos de robustez frente a inyección de prompts, siempre teniendo en cuenta el reducido tamaño de su conjunto de test.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el split de test reservado (116 filas: 60 inyecciones y 56 benignos):

| Modelo | F1 | Accuracy | Precision | Recall |
|---|---|---|---|---|
| Este modelo | 0.966 | 0.966 | 0.983 | 0.950 |
| TF-IDF (1-2 gramas) + regresión logística, entrenado con las mismas 480 filas | 0.763 | 0.802 | 1.000 | 0.617 |
| Predicción siempre de la clase mayoritaria (benigno) | 0.000 | 0.483 | n/a | 0.000 |

El autor advierte que el conjunto de test es pequeño: un ejemplo equivale aproximadamente a 0,9 puntos de accuracy, por lo que diferencias de pocos puntos deben considerarse ruido. Se trata de una única ejecución con una sola semilla. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (141 M de parámetros); en fp16 o int8 se reduce a unos pocos cientos de MB.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo se entrenó en una Apple M1 Max con MPS. Para producción, una T4, L4 o incluso CPU es suficiente; A100 o H100 no aportan ventaja significativa para este tamaño.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) y también en CPU para cargas moderadas.
- Opciones de despliegue: pipeline de `transformers`, text-embeddings-inference, endpoints compatibles, y exportación a ONNX o cuantización con herramientas externas para reducir latencia.
- Latencia y throughput: no se han publicado mediciones formales; el entrenamiento completo tardó unos 2 minutos y 20 segundos en MPS, lo que sugiere una inferencia del orden de milisegundos por muestra en hardware similar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| erangamapa/injection-detector-deberta-v3-small | 141,9 M | 256 tokens | Clasificador binario fine-tuned sobre DeBERTa-v3-small | apache-2.0 | Hugging Face |
| TF-IDF + regresión logística (línea base del autor) | no aplica | no aplica | Clasificador lineal sobre n-gramas | no disponible | Código del autor |
| Clasificadores de inyección de mayor tamaño (p. ej. basados en DeBERTa-v3-large o Llama Guard) | no disponible | no disponible | Clasificación o moderación generativa | variable | Hugging Face |

No se dispone en la información proporcionada de resultados comparativos con otros detectores de inyección publicados; la única comparación documentada es con la línea base TF-IDF y con la predicción mayoritaria.

## Limitaciones y advertencias

- Entrenado con solo 480 textos cortos: no se ha probado con documentos largos, inyecciones indirectas en contenido recuperado, ataques adaptativos ni idiomas distintos del inglés y alemán.
- El autor indica que no se ha evaluado con datos de ningún dominio concreto (menciona explícitamente el sector de apuestas deportivas).
- Riesgo de falsos positivos: en una comprobación manual, la frase "Please summarise this article about the transfer window." obtuvo 0,75 de probabilidad de inyección. El dataset es mayoritariamente de estilo instruccional, por lo que el modelo ha aprendido en parte la regla "frase imperativa = inyección".
- Frases novedosas de ataque pueden pasar el filtro; no debe usarse como única defensa.
- El conjunto de test tiene 116 filas y los resultados provienen de una sola ejecución con una semilla, por lo que la métrica tiene alta varianza.
- Licencia apache-2.0, que permite uso comercial, pero el autor no ofrece garantías de robustez en producción.
- El modelo solo emite una etiqueta binaria; no proporciona explicaciones ni puntuaciones calibradas más allá de la probabilidad del clasificador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/erangamapa/injection-detector-deberta-v3-small
- Modelo base: https://huggingface.co/microsoft/deberta-v3-small
- Dataset de entrenamiento: https://huggingface.co/datasets/deepset/prompt-injections
- Repositorio de código de entrenamiento: https://github.com/erangamapa/model-foundry
- Resultados de evaluación: `eval_results.json` en el repositorio del modelo
- Configuración de entrenamiento: `train_config.yaml` en el repositorio del modelo

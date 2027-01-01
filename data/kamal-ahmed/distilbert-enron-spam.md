# kamal-ahmed/distilbert-enron-spam

## Resumen

distilbert-enron-spam es un modelo de clasificacion de texto derivado de distilbert-base-uncased y ajustado por kamal-ahmed para distinguir correos electronicos en ingles entre spam y ham (no spam). Se basa en la arquitectura DistilBERT, una version destilada de BERT con 66,9 millones de parametros, y se ha entrenado sobre el conjunto de datos SetFit/enron_spam. El modelo se publica bajo licencia Apache 2.0 en formatos compatibles con la libreria transformers y safetensors.

El problema que resuelve es el filtrado binario de correo no deseado en ingles, con una salida de dos clases (0 = ham, 1 = spam). Su relevancia practica es limitada pero util como punto de partida ligero para pipelines de clasificacion de correo, experimentos academicos y prototipos de filtrado. Al estar construido sobre DistilBERT, ofrece un coste de inferencia bajo y puede desplegarse en hardware modesto, aunque su entrenamiento procede de correos de la era del corpus Enron, lo que reduce su fiabilidad frente a spam y phishing modernos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de distilbert-base-uncased, no especificada en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de distilbert-base-uncased, un transformer encoder de 6 capas obtenido mediante destilacion de conocimiento de BERT-base. Sobre esa base se ha realizado un ajuste fino para clasificacion binaria de secuencias, con una cabeza de clasificacion de dos etiquetas: 0 para ham y 1 para spam. Los datos de entrenamiento provienen del dataset SetFit/enron_spam, y la evaluacion se realizo sobre un conjunto de validacion de 2.000 correos.

El entrenamiento empleo 3 epocas con tasa de aprendizaje 2e-05, batch de entrenamiento de 64, batch de evaluacion de 32, optimizador AdamW fusionado, scheduler lineal y precision mixta nativa (fp16). No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales; se trata de un ajuste fino supervisado estandar. Las versiones de framework declaradas son Transformers 5.27.1, PyTorch 2.14.1+cu130, Datasets 5.2.0 y Tokenizers 0.23.3.

## Capacidades

- Clasificacion binaria de texto en ingles: spam frente a ham.
- Procesamiento de correos electronicos compuestos por asunto y cuerpo, segun el formato de la columna text del dataset.
- Integracion directa con la pipeline text-classification de transformers.
- Compatible con text-embeddings-inference y endpoints compatibles segun las etiquetas del Hub.
- No se declaran capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes.
- No se declara modo de razonamiento ni etiquetas think.

## Casos de uso

- Filtrado basico de correo entrante en ingles: el modelo clasifica cada mensaje como spam o ham y puede integrarse en un servidor de correo o en un script de preprocesado para descartar o marcar mensajes sospechosos.
- Prototipado academico de clasificacion de texto: sirve como linea base rapida para comparar tecnicas de ajuste fino o de destilacion en tareas de deteccion de spam.
- Etiquetado automatico de corpus historicos: permite anotar correos del corpus Enron o de conjuntos similares de la misma epoca para construir datasets derivados.
- Moderacion de formularios o comentarios en ingles: aunque entrenado con correos, puede usarse como primera capa de deteccion de mensajes promocionales o no deseados en textos cortos.
- Pipeline de enriquecimiento documental: combinado con reglas heuristica, puede priorizar correos para revision humana en sistemas de gestion documental.
- Educacion y demos: su tamano reducido y su licencia permisiva lo hacen adecuado para talleres y tutoriales sobre transformers y clasificacion binaria.
- Analisis de campanas de spam historicas: permite estudiar patrones de correo no deseado de la era Enron en investigaciones sobre evolucion del spam.

## Benchmarks y rendimiento

El autor declara resultados en el conjunto de validacion (2.000 correos) del dataset SetFit/enron_spam:

| Metrica | Valor |
|---|---|
| Loss | 0.0131 |
| Accuracy | 0.9965 |
| Precision | 0.9970 |
| Recall | 0.9960 |
| F1 | 0.9965 |

Evolucion por epoca durante el entrenamiento:

| Epoca | Step | Validation loss | Accuracy | Precision | Recall | F1 |
|---|---|---|---|---|---|---|
| 1.0 | 465 | 0.0156 | 0.9945 | 0.9941 | 0.9950 | 0.9946 |
| 2.0 | 930 | 0.0163 | 0.9940 | 0.9941 | 0.9941 | 0.9941 |
| 3.0 | 1395 | 0.0131 | 0.9965 | 0.9970 | 0.9960 | 0.9965 |

El bloque model-index del autor no incluye resultados adicionales (lista vacia). No se han publicado resultados de benchmarks en la informacion disponible para comparaciones externas como MMLU, HumanEval o GSM8K, que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,13 GB en fp32 (66,9 M de parametros) y en torno a 0,07 GB en fp16, sin contar buffers de activacion; el tamano del repositorio es de 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; modelos como NVIDIA T4, RTX 3060, RTX 4090, A100 o H100 funcionan sin problemas, aunque el modelo esta muy por debajo de su capacidad.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer, e incluso en CPU con latencias aceptables para clasificacion por lotes.
- Opciones de despliegue: transformers con pipeline, text-embeddings-inference, endpoints compatibles del Hub, y exportacion a ONNX o cuantizacion dinamica mediante las herramientas habituales de transformers; no se declaran pesos GGUF para llama.cpp ni soporte verificado en Ollama o vLLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| distilbert-enron-spam | 66,9 M | no disponible | Accuracy 0,9965 en validacion Enron | Apache 2.0 | Hugging Face |
| distilbert-base-uncased (base sin ajuste) | 66,9 M | 512 tokens (estandar de DistilBERT) | No aplica sin cabeza de clasificacion ajustada | Apache 2.0 | Hugging Face |
| bert-base-uncased (base sin ajuste) | 110 M | 512 tokens | No aplica sin ajuste | Apache 2.0 | Hugging Face |
| Alternativas especificas de deteccion de spam en ingles | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos publicados frente a otros modelos de deteccion de spam; la comparacion se limita a la arquitectura base y a modelos de la misma familia.

## Limitaciones y advertencias

- Los correos de entrenamiento son antiguos (era del corpus Enron) y mayoritariamente corporativos, por lo que el rendimiento frente a spam y phishing modernos sera probablemente inferior a las metricas declaradas.
- Entrenado unicamente en ingles; no se garantiza comportamiento en otros idiomas.
- Riesgo de alucinacion no aplica como tal por ser un clasificador, pero si existe riesgo de falsos positivos y falsos negativos en correos legitimos o campanas actuales.
- Sesgo potencial hacia el estilo de correo corporativo de la era Enron, con posible infrarepresentacion de otros dominios y formatos.
- La salida puede aparecer como LABEL_0 o LABEL_1 segun la configuracion, lo que exige mapear manualmente a ham o spam.
- Antes de usarlo en produccion conviene evaluarlo con correos recientes propios y medir la tasa de correos legitimos marcados como spam.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion y sin garantias.
- El autor lo declara como destinado a aprendizaje, experimentos y punto de partida para filtrado de spam, no como solucion de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kamal-ahmed/distilbert-enron-spam
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Dataset de entrenamiento: https://huggingface.co/datasets/SetFit/enron_spam

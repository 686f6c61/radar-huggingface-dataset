# hadyzeen/teller-distilbert-banking77

## Resumen

Teller es un modelo de clasificación de intenciones para mensajes de soporte bancario en inglés, desarrollado por Hady Zeeneldin, Nourhan Osama y Joud Osama como proyecto de formación en la Arab Academy for Science, Technology and Maritime Transport (AASTMT). Se trata de un ajuste fino de `distilbert/distilbert-base-uncased` sobre el conjunto de datos `mteb/banking77`, que contiene 77 intenciones distintas de atención al cliente bancario.

El modelo recibe un mensaje corto en inglés y devuelve una de las 77 etiquetas de intención del dataset. Con 67 millones de parámetros, está pensado para tareas de enrutamiento de consultas en sistemas de soporte, con un coste computacional muy bajo que permite ejecutarlo en CPU o en hardware de consumo.

Es relevante como ejemplo de ajuste fino reproducible y bien documentado (limpieza de duplicados y fugas entre train y test, evaluación contra una línea base de TF-IDF + regresión logística), aunque su alcance es académico y de demostración, no de producción bancaria real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT) |
| Parametros totales | 67.012.685 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 96 tokens (longitud máxima configurada en entrenamiento); longitud máxima nativa de DistilBERT: 512 tokens (no disponible en la información como valor confirmado del modelo) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/ONNX no publicadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `distilbert/distilbert-base-uncased`, un transformer encoder de 6 capas obtenido por destilación de BERT-base. La cabeza de clasificación produce 77 clases correspondientes a las intenciones de `mteb/banking77`.

El entrenamiento se realizó sobre `mteb/banking77` tras una limpieza del conjunto: se eliminaron 25 mensajes de entrenamiento casi idénticos a algún mensaje de test y 27 mensajes duplicados dentro de entrenamiento. Del resto se reservó un 15 % para validación, quedando 8.449 mensajes de entrenamiento y 1.492 de validación. Hiperparámetros: learning rate 5e-05, batch size 32, weight decay 0.01, longitud máxima 96 y semilla 42. Se entrenaron 10 épocas y se conservó la época 9, que obtuvo el mejor macro F1 de validación. El entrenamiento se ejecutó en un Apple M4 con PyTorch MPS. No se menciona en la información disponible el uso de RLHF, DPO ni técnicas de ajuste por preferencias.

## Capacidades

- Clasificación de texto en inglés en 77 clases de intención de soporte bancario.
- Entrada de mensajes cortos (hasta 96 tokens en la configuración de entrenamiento).
- Confianza por predicción: el config expone un parámetro `low_confidence_threshold` de 0.95; en validación, el 95,6 % de los mensajes por encima de ese umbral fueron correctos.
- Inferencia compatible con `text-embeddings-inference` y endpoints compatibles según las etiquetas del Hub.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto arbitrario: es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento de consultas en mesas de ayuda bancaria: clasificar el mensaje inicial del usuario en una de las 77 intenciones para dirigirlo al departamento o flujo correspondiente; el bajo coste del modelo permite ejecutarlo en CPU con latencia mínima.
- Clasificación por lotes de tickets históricos: procesar grandes volúmenes de mensajes archivados para etiquetarlos y construir estadísticas de motivos de contacto; con 67 millones de parámetros y safetensors en un repo de 0,3 GB, cabe en cualquier máquina.
- Filtro previo a sistemas de mayor tamaño: usar la predicción de intención como señal de enrutamiento antes de invocar un LLM generativo, reduciendo el número de llamadas costosas.
- Sistemas de alerta por baja confianza: aprovechar el umbral `low_confidence_threshold` (0.95) para derivar a revisión humana las predicciones dudosas, dado que el 95,6 % de las predicciones por encima del umbral fueron correctas en validación.
- Prototipado académico y docencia: el script de entrenamiento reproducible (limpieza de datos, hiperparámetros documentados) sirve como referencia para enseñar ajuste fino de transformers en clasificación de texto.
- Investigación sobre evaluación de clasificadores en dominios estrechos: el modelo incluye una comparación explícita con una línea base TF-IDF + regresión logística, útil para estudiar cuándo el ajuste fino aporta valor frente a métodos clásicos.

## Benchmarks y rendimiento

Resultados sobre los 3.076 mensajes de test de `mteb/banking77`, según la model card:

| Modelo | Accuracy | Macro F1 | Weighted F1 |
|---|---|---|---|
| TF-IDF + regresión logística | 0,8843 | 0,8844 | 0,8845 |
| Teller (DistilBERT) | 0,9256 | 0,9255 | 0,9255 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que la tarea del modelo es clasificación de intenciones, no generación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 67 millones de parámetros en fp32 (unos 268 MB de pesos) más cabecera y buffers, el consumo es muy reducido y cabe sin problemas en CPU.
- GPU recomendadas: no disponible en la información; cualquier GPU consumer moderna es suficiente por el tamaño del modelo. El entrenamiento se realizó en un Apple M4 con PyTorch MPS.
- Cabe en GPU de consumo: sí, con amplio margen; también en CPU.
- Opciones de despliegue: `transformers` (librería declarada), `text-embeddings-inference` y endpoints compatibles según las etiquetas del Hub. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en B77 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Teller (DistilBERT fine-tuned) | 67.012.685 | 96 tokens (entrenamiento) | Accuracy 0,9256; Macro F1 0,9255 | Apache 2.0 | Hugging Face |
| TF-IDF + regresión logística (línea base del autor) | No disponible | No aplica | Accuracy 0,8843; Macro F1 0,8844 | No disponible | No disponible |
| Otros modelos ajustados a banking77 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de comparaciones con otros modelos ajustados al corpus banking77.

## Limitaciones y advertencias

- Solo conoce las 77 intenciones del dataset: cualquier mensaje fuera de ese conjunto recibe igualmente una de esas 77 etiquetas.
- Entrenado únicamente en inglés; no se garantiza comportamiento en otros idiomas.
- Confunde intenciones con significados próximos, como `verify_my_identity` y `why_verify_identity`.
- Exceso de confianza: algunas predicciones incorrectas en test tienen puntuación superior a 0,99.
- El umbral `low_confidence_threshold` de 0.95 debe calibrarse según el caso de uso; en validación, el 95,6 % de las predicciones por encima del umbral fueron correctas, lo que deja un margen de error no despreciable.
- El propio autor indica que es un proyecto para aprendizaje y demostración, no para uso en un banco real.
- Licencia Apache 2.0: permite uso comercial, pero las limitaciones técnicas descritas siguen aplicando.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/hadyzeen/teller-distilbert-banking77
- Demo en vivo: https://teller-banking77.streamlit.app
- Código: https://github.com/hadyzeen/teller

# dombayj/banking77-distilbert-router

## Resumen

El modelo `dombayj/banking77-distilbert-router` es un clasificador de texto en inglés obtenido mediante fine-tuning de DistilBERT sobre el conjunto de datos BANKING77. Su función es asignar un mensaje de un cliente bancario a una de las 77 intenciones predefinidas del dataset (por ejemplo, `card_arrival` o `card_delivery_estimate`), actuando como router de intenciones en un sistema de atención al cliente. Lo desarrolla el usuario dombayj y se publica bajo licencia Apache 2.0.

Se trata de un modelo encoder-only de la familia DistilBERT, con 67.012.685 parámetros totales y un tamaño de repositorio de 0,3 GB en formato safetensors. No es un modelo generativo: no produce texto libre, sino una distribución de probabilidad sobre 77 clases. Su relevancia práctica reside en que combina una precisión alta (0,917 de accuracy en el conjunto de test de BANKING77) con una latencia muy baja (unos 20 ms por mensaje en CPU de portátil), lo que lo hace apto para despliegues de bajo coste en entornos de producción con requisitos de tiempo real.

El modelo forma parte de un sistema mayor, el Banking Support Intent Router, que utiliza la confianza de la predicción para derivar los mensajes dudosos a un operador humano. Con un umbral de 0,863, el 88,7% de los mensajes del test se resuelven automáticamente y de estos el 96,9% son correctos. Es, por tanto, un componente de enrutamiento más que un asistente conversacional completo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (DistilBERT, destilación de BERT-base) |
| Parámetros totales | 67.012.685 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT-base admite hasta 512 tokens de entrada; no confirmado en la model card) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; compatible con cuantización estándar de transformers, no documentada por el autor) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Dataset de entrenamiento | PolyAI/banking77 |
| Modelo base | distilbert/distilbert-base-uncased |
| Métricas declaradas | accuracy, F1 |

## Arquitectura y entrenamiento

La arquitectura es DistilBERT, una versión destilada de BERT-base con 6 capas de transformer en lugar de 12, 768 dimensiones ocultas y 67 millones de parámetros. Se ha inicializado desde `distilbert-base-uncased` y se le ha añadido una cabeza de clasificación sobre 77 clases correspondientes a las intenciones de BANKING77. Al ser un encoder bidireccional, procesa el mensaje completo de una vez y emite una única etiqueta, sin generación autoregresiva.

El entrenamiento se realizó sobre el split de train de BANKING77 menos un 10% estratificado reservado para validación (con semilla fija); el split de test se usó únicamente para las métricas finales. Los hiperparámetros fueron: learning rate 2e-4, batch size 32, 5 épocas, selección de la mejor época (la 4) por macro F1 de validación, sin pesos de clase y semilla 44. No se documenta en la model card el uso de RLHF, DPO ni aumentación de datos; el autor remite al repositorio de GitHub para los detalles completos y para el análisis de lo que no funcionó.

## Capacidades

- Clasificación de intención bancaria: asigna un mensaje de cliente a una de las 77 clases de BANKING77.
- Salida de confianza por clase, utilizable para enrutamiento selectivo (derivar a humano cuando la confianza es baja).
- Procesamiento de texto en inglés exclusivamente.
- No soporta tool calling ni function calling: es un clasificador, no un modelo generativo.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene modo de pensamiento (thinking), visión, audio ni otras modalidades.
- No genera texto libre; su única salida es la etiqueta y la puntuación de confianza.

## Casos de uso

- Enrutamiento de tickets de soporte bancario: el modelo clasifica cada mensaje entrante en una de las 77 intenciones y lo dirige al equipo o flujo correspondiente (tarjetas, transferencias, bloqueos, etc.), con una latencia de unos 20 ms por mensaje que permite procesar colas grandes en tiempo real.
- Triaje con derivación a humano: usando el umbral de confianza de 0,863, el sistema resuelve automáticamente en torno al 88,7% de los mensajes y deriva el resto a un operador, lo que reduce la carga de trabajo sin sacrificar precisión (96,9% de acierto en los automáticos).
- Preetiquetado de datos para anotación: al ser un clasificador barato y rápido, puede usarse para preasignar intenciones a grandes volúmenes de conversaciones antes de la revisión humana, acelerando la construcción de datasets.
- Enrutamiento en chatbots de primer nivel: como primer paso de un pipeline conversacional, decide qué subflujo activar antes de invocar un modelo generativo más caro, reduciendo el coste por interacción.
- Monitorización y analítica de motivos de contacto: clasificar en lote los mensajes históricos permite agregar la distribución de intenciones por periodo y detectar picos (por ejemplo, de `card_arrival`) para ajustar la operación.
- Despliegue en entornos con recursos limitados: con 67 millones de parámetros y 0,3 GB de pesos, puede servirse en CPU o en GPUs de gama baja, lo que lo hace adecuado para sedes o entornos sin infraestructura de aceleradores.
- Filtro de seguridad de alcance: al forzar siempre una de las 77 clases, los mensajes fuera de dominio tienden a recibir confianza baja y se derivan a humano, lo que sirve como mecanismo de control de alcance.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de test de BANKING77 (3.080 mensajes):

| Modelo | Accuracy | Macro F1 |
|---|---|---|
| Este modelo (semilla 44) | 0,917 | 0,917 |
| Mismo setup, 3 semillas | 0,921 ± 0,005 | 0,921 ± 0,005 |
| Baseline TF-IDF + regresión logística | 0,906 | 0,906 |

Métricas de enrutamiento con umbral de confianza 0,863 (elegido en validación para 97% de precisión):

| Métrica | Valor |
|---|---|
| Mensajes gestionados automáticamente (test) | 88,7% |
| Precisión en los mensajes automáticos | 96,9% |
| Latencia por mensaje (CPU Apple M2, batch 1) | ~20 ms |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros), que además no aplican a un clasificador de este tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (0,3 GB de pesos); en fp16 o int8 se reduce aún más.
- GPU recomendadas: no requiere GPU; cualquier GPU con al menos 1 GB de memoria es suficiente (GTX 1650, T4, RTX 3060 en adelante). En A100 o H100 funcionaría, pero estaría infrautilizada.
- Cabe en cualquier GPU de consumo e incluso en CPU: el autor reporta unos 20 ms por mensaje en un Apple M2 con batch 1.
- Opciones de despliegue: `transformers` pipeline, Text Embeddings Inference (etiqueta `text-embeddings-inference`), endpoints compatibles, y en general cualquier servidor de inferencia que soporte modelos de clasificación de transformers (por ejemplo, TorchServe o un servicio FastAPI propio). No se documenta soporte específico de vLLM, llama.cpp u Ollama, que están orientados a modelos generativos.
- Throughput: no disponible de forma agregada; solo se declara la latencia de 20 ms por mensaje en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en BANKING77 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dombayj/banking77-distilbert-router | 67 M | no disponible | 0,917 accuracy / 0,917 macro F1 | Apache 2.0 | Hugging Face |
| Baseline TF-IDF + regresión logística (mismo repo) | no aplica | no aplica | 0,906 accuracy / 0,906 macro F1 | no disponible | Referenciado en la model card |
| BERT-base fine-tuned en BANKING77 | ~110 M | 512 tokens | no disponible en la información proporcionada | Apache 2.0 (modelo base) | No verificado en esta búsqueda |

No se dispone de datos de otros clasificadores comparables publicados en la información proporcionada; la comparación con BERT-base se incluye solo como referencia arquitectónica y su rendimiento en BANKING77 no está confirmado.

## Limitaciones y advertencias

- Solo inglés: los mensajes en otros idiomas se fuerzan a una de las 77 clases, normalmente con confianza baja, por lo que se derivan a humano pero no se clasifican correctamente.
- Dominio restringido: entrenado exclusivamente con mensajes de atención al cliente bancaria de BANKING77; fuera de ese dominio no es fiable.
- Intenciones solapadas: el propio autor señala que algunas clases de BANKING77 se confunden entre sí (por ejemplo, `card_arrival` frente a `card_delivery_estimate`), y que la mayoría de los errores restantes se producen entre esos pares.
- Riesgo de clasificación errónea con alta confianza: aunque el umbral de 0,863 está calibrado para un 97% de precisión en validación, el 3,1% de los mensajes automáticos del test son incorrectos; en producción conviene monitorizar la precisión real por clase.
- No es un modelo generativo: no puede redactar respuestas ni mantener conversaciones; solo etiqueta.
- El umbral de confianza está ajustado a este modelo y a este dataset; cualquier cambio de distribución de datos o de modelo requiere recalibrarlo.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene revisar las condiciones del dataset BANKING77 y del modelo base DistilBERT para el despliegue concreto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dombayj/banking77-distilbert-router
- Repositorio del sistema completo (Banking Support Intent Router): https://github.com/dombayj/banking-intent-router
- Dataset BANKING77: https://huggingface.co/datasets/PolyAI/banking77
- Modelo base DistilBERT: https://huggingface.co/distilbert/distilbert-base-uncased

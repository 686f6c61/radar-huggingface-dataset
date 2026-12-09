# bhavika-chandru/dji-ticket-classifier

## Resumen

El modelo `dji-ticket-classifier` es un clasificador de texto en inglés desarrollado por bhavika-chandru como proyecto académico del programa Business Data Science (AIDAMS, ESSEC/CentraleSupélec). Se trata de un fine-tuning de DistilBERT base uncased que resuelve un problema muy concreto: enrutar tickets de soporte técnico de DJI a una de cuatro colas de atención (`Drone_Flight_and_Sensors`, `Handheld_Gimbal_and_Camera`, `Battery_and_Power`, `App_and_Connectivity`). No guarda relación con DJI, la empresa de drones.

Arquitectónicamente es un transformer encoder de tipo DistilBERT, con 66,9 millones de parámetros totales y una ventana de contexto heredada del modelo base, limitada a 512 tokens. Su relevancia no reside en el rendimiento bruto sino en el caso de uso: demuestra que un modelo pequeño y barato de ejecutar puede igualar o superar a un LLM de 3B parámetros en una tarea de clasificación cerrada, con una precisión del 93,3% frente al 88,3% de Qwen2.5-3B-Instruct en modo zero-shot sobre un conjunto de 60 tickets escritos a mano.

El modelo se publica con licencia Apache 2.0, pesa 0,3 GB en el repositorio y está pensado para despliegues de baja latencia en CPU o GPU modesta. Su principal limitación es el origen de los datos de entrenamiento: 400 tickets sintéticos generados a partir de plantillas, lo que hace que las métricas de validación no sean representativas y que el modelo esté sesgado hacia la distribución de esas plantillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT base uncased) |
| Parametros totales | 66.956.548 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (heredada de distilbert-base-uncased) |
| Tipos de cuantizacion | No disponible en la model card; al ser safetensors se puede cuantizar a int8/fp16 con herramientas estándar |
| Idiomas soportados | Inglés (etiqueta `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea | Clasificación de texto multi-clase (4 etiquetas) |
| Modelo base | distilbert-base-uncased |
| Tamaño del repositorio | 0,3 GB |
| Descargas | 35 |
| Fecha de creación | 2026-12-03 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo de `distilbert-base-uncased`, un transformer encoder de 6 capas y 66 millones de parámetros obtenido por destilación de BERT base. La cabeza de clasificación se ha reconfigurado para 4 clases correspondientes a las colas de soporte de DJI. La longitud máxima de secuencia es de 512 tokens, suficiente para tickets de soporte típicos pero insuficiente para hilos de conversación largos o correos extensos.

El entrenamiento se realizó sobre 400 tickets sintéticos (320 de entrenamiento y 80 de validación), generados a partir de 10 productos × 10 plantillas de incidencia por cola. Se aplicaron 8 épocas, batch size 8, learning rate 5e-5, 16 pasos de warmup y weight decay 0,01, seleccionando el mejor checkpoint por macro-F1 de validación. No se menciona uso de RLHF, DPO ni aumento de datos reales. La consecuencia directa es que la accuracy de validación del 100% no es informativa: el conjunto de validación procede de las mismas plantillas que el de entrenamiento.

## Capacidades

- Clasificación de texto multi-clase en inglés con 4 etiquetas fijas de enrutamiento de tickets.
- Inferencia rápida y de bajo coste: 66,9 M de parámetros permiten ejecución en CPU con latencia de milisegundos.
- Salida de probabilidades por clase (logits softmax), apta para umbrales de confianza y derivación a revisión humana.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No dispone de modo thinking ni de capacidades de visión o audio.
- Capacidad multilingüe limitada al inglés; no se ha entrenado ni evaluado en otros idiomas.
- No genera texto: es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento automático de tickets de soporte: el modelo recibe el asunto y el cuerpo del ticket y devuelve una de las cuatro colas, reduciendo el tiempo de asignación manual en mesas de ayuda con volumen alto y categorías bien definidas.
- Triaje previo a un LLM: usar el clasificador como primera etapa barata que descarta consultas fuera de alcance o las deriva al agente especializado, reservando el LLM grande solo para los casos ambiguos.
- Etiquetado de histórico de tickets: procesar en lote un archivo de tickets ya cerrados para asignarles cola y construir métricas de distribución por producto y tipo de incidencia.
- Filtro de confianza en producción: aplicar un umbral sobre la probabilidad máxima y derivar a revisión humana los tickets con confianza baja, que según la model card corresponden sobre todo a casos que encajan en dos colas (por ejemplo, un problema de emparejamiento en un dron).
- Clasificación en dispositivos con recursos limitados: al ser un modelo de 66 M de parámetros, puede ejecutarse en CPU en entornos sin GPU, como funciones serverless o contenedores pequeños.
- Prototipado académico y docente: sirve como ejemplo reproducible de fine-tuning de DistilBERT para clasificación de tickets, con código y evaluación publicados en GitHub.
- Enrutamiento dentro de un copiloto de soporte: integrarlo como componente de un pipeline mayor (por ejemplo, el proyecto `dji-ai-support-copilot` del mismo autor) que combine clasificación, recuperación de documentación y generación de respuestas.

## Benchmarks y rendimiento

La model card publica una evaluación sobre 60 tickets escritos a mano y reservados, con accuracy y macro-F1:

| Modelo | Accuracy | Macro F1 |
|---|---|---|
| DistilBERT sin entrenar | 25,0% | 0,100 |
| Qwen2.5-3B-Instruct (zero-shot) | 88,3% | 0,882 |
| dji-ticket-classifier | 93,3% | 0,933 |

No se han publicado resultados en benchmarks estándar (MMLU, GLUE, etc.) en la información disponible. La accuracy de validación del 100% no debe interpretarse como rendimiento real, ya que el conjunto de validación procede de las mismas plantillas sintéticas que el de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (66,9 M de parámetros ≈ 268 MB de pesos) y aproximadamente 130 MB en int8.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona sin problema en GTX 1650, RTX 3060, T4, L4, A10G, A100 o H100.
- Cabe holgadamente en GPU de consumo y también en CPU; el cuello de botella es el throughput de tokens, no la memoria.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, TorchServe, FastAPI + ONNX Runtime, o exportación a ONNX para inferencia en CPU. No se ha publicado soporte específico para vLLM o llama.cpp, que están orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de pocos milisegundos por ticket en CPU moderna y throughput de cientos a miles de tickets por segundo en GPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dji-ticket-classifier | 66,9 M | 512 tokens | Clasificación 4 clases (DJI) | Apache 2.0 | Hugging Face |
| distilbert-base-uncased | 66,9 M | 512 tokens | Modelo base generalista | Apache 2.0 | Hugging Face |
| Qwen2.5-3B-Instruct | 3 000 M (aprox.) | 32 768 tokens (aprox., según variante) | LLM generativo instruido | Apache 2.0 | Hugging Face |
| BERT-base-uncased | 110 M | 512 tokens | Modelo base generalista | Apache 2.0 | Hugging Face |

Frente a Qwen2.5-3B-Instruct, el clasificador obtiene mejor accuracy (93,3% frente a 88,3%) con 45 veces menos parámetros y sin necesidad de prompting, a costa de no poder generalizar a categorías nuevas ni generar texto. Frente a BERT-base, ofrece la mitad de parámetros y una latencia menor, con la contrapartida de una capacidad de representación algo inferior en tareas fuera de dominio.

## Limitaciones y advertencias

- Entrenado exclusivamente con 400 tickets sintéticos generados a partir de plantillas; la accuracy de validación del 100% no es representativa del rendimiento en tickets reales.
- Todos los errores del conjunto de test proceden de tickets que encajan en dos colas simultáneamente (por ejemplo, un problema de emparejamiento en un dron que podría ir a `Drone_Flight_and_Sensors` o a `App_and_Connectivity`).
- Sesgo hacia el vocabulario y la estructura de las plantillas de entrenamiento; tickets reales con jerga, abreviaturas o errores ortográficos pueden degradar el rendimiento.
- Solo inglés; no se ha evaluado en otros idiomas ni se ha entrenado con datos multilingües.
- Ventana de contexto de 512 tokens: los tickets largos se truncan, lo que puede eliminar información relevante para la clasificación.
- Riesgo de alucinación no aplica en sentido estricto (no genera texto), pero sí existe riesgo de clasificación errónea con alta confianza en entradas fuera de distribución.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está afiliado a DJI y el autor declara que es un proyecto académico; conviene revisar la procedencia de los datos antes de usarlo en producción real.
- No dispone de mecanismos de abstención; para producción se recomienda añadir un umbral de confianza y una cola de revisión humana.
- El repositorio tiene solo 35 descargas y 0 likes, por lo que no hay evidencia de uso en producción ni de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bhavika-chandru/dji-ticket-classifier
- Código y evaluación completa: https://github.com/ditricollaku/dji-ai-support-copilot
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased

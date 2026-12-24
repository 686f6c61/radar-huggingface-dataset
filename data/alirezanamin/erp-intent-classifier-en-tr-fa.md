# alirezanamin/erp-intent-classifier-en-tr-fa

## Resumen

`alirezanamin/erp-intent-classifier-en-tr-fa` es un clasificador de intenciones para consultas de negocio de un ERP, publicado por el usuario de Hugging Face alirezanamin. No es una red neuronal ni un modelo de lenguaje: es un pipeline de scikit-learn que combina TF-IDF a nivel de caracteres y de palabras con una regresión logística, y se distribuye en formato skops. Clasifica preguntas en inglés, turco y persa dentro de un conjunto fijo de nueve intenciones (`delivery_status`, `low_stock_alert`, `out_of_scope`, `overdue_invoices`, `price_lookup`, `purchase_orders`, `sales_report`, `stock_level`, `top_customers`).

Su relevancia es la de un baseline reproducible de bajo coste: se ejecuta solo en CPU, no depende de ningún modelo preentrenado y sirve como referencia de puntuación (70,4 % de exactitud y 0,70 de macro F1 sobre 135 preguntas con formulación distinta a las plantillas de entrenamiento) frente a la que medir modelos más grandes. El repositorio ocupa 0,0 GB, tiene 0 descargas y 0 likes en el momento de la consulta, y el propio autor lo declara no apto para producción.

La ficha se publica bajo licencia MIT y fue creada el 24 de diciembre de 2026, con entrenamiento exclusivamente sobre texto sintético del dataset `Alirezanamin/erp-intents-en-tr-fa`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de scikit-learn: TF-IDF (caracteres y palabras) + regresión logística; sin modelo de lenguaje preentrenado |
| Parametros totales | No disponible (basado en pesos de regresión logística sobre vocabulario TF-IDF; no se publica recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de bolsa de n-gramas, sin ventana de contexto definida) |
| Tipos de cuantizacion | No aplica (no hay pesos en coma flotante de red neuronal; serialización skops) |
| Idiomas soportados | Inglés, turco y persa |
| Licencia | MIT |
| Formato de pesos | skops (`model.skops`) |

## Arquitectura y entrenamiento

El clasificador es un pipeline clásico de dos etapas: extracción de características con TF-IDF sobre caracteres y sobre palabras, seguida de una regresión logística multiclase sobre las nueve intenciones del dominio ERP. Al trabajar con n-gramas de caracteres, parte de la robustez ante variaciones morfológicas del turco y del persa, pero sin ninguna representación semántica aprendida. El modelo no emplea transformers, embeddings preentrenados ni mecanismos de atención.

El entrenamiento se realizó únicamente con texto sintético generado a partir de plantillas del dataset `Alirezanamin/erp-intents-en-tr-fa`. No se menciona RLHF, DPO ni ajuste por instrucciones. La fuerza de regularización se seleccionó por validación cruzada manteniendo plantillas completas fuera de cada pliegue, no sobre el conjunto de test. El reentrenamiento se documenta con `python train.py <dataset folder>`.

## Capacidades

- Clasificación de texto en nueve intenciones de ERP: estado de entregas, alerta de bajo stock, fuera de alcance, facturas vencidas, consulta de precios, órdenes de compra, informe de ventas, nivel de stock y mejores clientes.
- Predicción de etiqueta única con `predict` y probabilidades por clase con `predict_proba`, lo que permite umbralizar la confianza.
- Ejecución en CPU sin GPU, sin dependencias de frameworks de deep learning.
- Multilingüismo limitado a inglés, turco y persa, con rendimiento desigual por idioma.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- No dispone de modo de razonamiento ni de generación de texto: solo emite etiquetas de intención.

## Casos de uso

- Enrutado de consultas en un asistente interno de ERP: el clasificador decide si una pregunta del empleado va al módulo de facturación, inventario o compras antes de invocar una consulta estructurada o un LLM. Es adecuado por su latencia mínima en CPU y su coste cero de inferencia.
- Filtro de alcance previo a un chatbot: la clase `out_of_scope` (F1 0,65) permite descartar peticiones ajenas al dominio antes de gastar tokens en un modelo generativo.
- Baseline de evaluación para modelos mayores: cualquier transformer multilingüe que se proponga para la misma tarea debe superar el 70,4 % de exactitud y 0,70 de macro F1 en el conjunto de 135 preguntas, lo que da un criterio objetivo de aceptación.
- Prototipado rápido de interfaces de consulta en tres idiomas: con la ejemplificación del README (`predict` sobre preguntas en inglés, turco y persa) se puede montar una demo funcional en minutos sin infraestructura de GPU.
- Monitorización de bajo stock y facturas vencidas en un panel operativo: las clases `overdue_invoices` (F1 0,86) y `top_customers` (F1 0,88) son las más fiables y permiten disparar alertas automáticas sobre consultas de usuarios.
- Investigación sobre clasificación de intenciones con datos sintéticos: sirve como punto de partida reproducible para estudiar la brecha entre plantillas sintéticas y formulaciones reales, dado que el autor documenta explícitamente ese experimento.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 135 preguntas formuladas de manera distinta a las plantillas de entrenamiento:

| Metrica | Valor |
|---|---|
| Exactitud en test | 70,4 % |
| Macro F1 en test | 0,70 |
| Exactitud en inglés | 64,4 % |
| Exactitud en turco | 64,4 % |
| Exactitud en persa | 82,2 % |

| Intencion | F1 en test |
|---|---|
| `delivery_status` | 0,48 |
| `low_stock_alert` | 0,67 |
| `out_of_scope` | 0,65 |
| `overdue_invoices` | 0,86 |
| `price_lookup` | 0,77 |
| `purchase_orders` | 0,77 |
| `sales_report` | 0,69 |
| `stock_level` | 0,52 |
| `top_customers` | 0,88 |

No se han publicado resultados de benchmarks comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; es un modelo solo CPU con pesos de regresión logística sobre vocabulario TF-IDF.
- GPU recomendadas: ninguna; cualquier CPU moderna es suficiente.
- GPU de consumo: no aplica, no necesita aceleración gráfica.
- Despliegue: carga directa con `skops.io.load` y `huggingface_hub.hf_hub_download`; dependencias `scikit-learn==1.9.1`, `skops` y `huggingface_hub`. No hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles de forma explícita; por la naturaleza del pipeline (TF-IDF disperso más regresión logística) la inferencia es de milisegundos por petición en CPU, aunque el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `alirezanamin/erp-intent-classifier-en-tr-fa` | TF-IDF + regresión logística | No disponible | No disponible | 70,4 % exactitud, 0,70 macro F1 | MIT | Hugging Face, skops |
| Clasificadores de intenciones basados en BERT multilingüe (p. ej. mBERT o XLM-R fine-tuned) | Transformer encoder | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha |
| Modelos de lenguaje generativos con prompt de clasificación | Decoder transformer | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha |

No se dispone de datos verificados en la información proporcionada para establecer comparativas numéricas con alternativas concretas; la única referencia cuantitativa es el propio baseline del autor, pensado precisamente para ser superado por modelos mayores.

## Limitaciones y advertencias

- El modelo compara formulación superficial, no significado: la principal fuente de error es un fraseo desconocido, y el autor lo declara explícitamente no apto para producción.
- Entrenado exclusivamente con texto sintético, por lo que la distribución real de consultas de usuarios puede degradar notablemente las métricas.
- Rendimiento desigual: las clases `delivery_status` (F1 0,48) y `stock_level` (F1 0,52) son poco fiables frente a `top_customers` (0,88), lo que desaconseja tratarlas igual en un flujo automatizado.
- Exactitud en inglés y turco de solo el 64,4 % frente al 82,2 % en persa, con posible sesgo hacia las formulaciones persas del conjunto de prueba.
- Recomendación del autor: pedir confirmación al usuario cuando `predict_proba` sea baja, en lugar de actuar de forma autónoma.
- Licencia MIT: permite uso comercial y modificación sin restricciones relevantes, con la obligación habitual de conservar el aviso de copyright y la licencia.
- Sin mantenimiento ni adopción visibles (0 descargas, 0 likes en la consulta) y con el repositorio creado y actualizado el mismo día, por lo que no hay evidencia de robustez fuera del conjunto de evaluación fijado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alirezanamin/erp-intent-classifier-en-tr-fa
- Dataset de entrenamiento: https://huggingface.co/datasets/Alirezanamin/erp-intents-en-tr-fa
- Documentación de skops: no disponible en la información proporcionada.
- Artículo, demo o repositorio adicional: no disponible en la información proporcionada.

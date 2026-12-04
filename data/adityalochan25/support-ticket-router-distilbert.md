# adityalochan25/support-ticket-router-distilbert

## Resumen

El modelo `support-ticket-router-distilbert` es un clasificador de texto en inglés, obtenido mediante ajuste fino completo (full fine-tuning) de `distilbert/distilbert-base-uncased` sobre un conjunto de 300 mensajes sintéticos de soporte de una empresa ficticia de bicicletas compartidas (Lakeshore Bike Share). Su tarea es sugerir a cuál de cuatro colas debe ir un mensaje corto de soporte: facturación (`billing`), avería de bicicleta (`bike_fault`), estación (`station`) o cuenta (`account`). Fue desarrollado por el usuario de Hugging Face `adityalochan25` como ejercicio de un curso (AIGC 5005, Lab 09) y publicado con licencia Apache 2.0.

Se trata de un modelo muy pequeño (66.956.548 parámetros, unos 0,3 GB en el repositorio) y de propósito muy acotado. No es un modelo generativo ni un asistente conversacional: es un cabezal de clasificación de secuencias sobre una arquitectura transformer encoder de tipo DistilBERT, con un vocabulario y una ventana de contexto heredados del modelo base (512 tokens). Su relevancia es la de un ejemplo reproducible de pipeline de clasificación con datos sintéticos y evaluación honesta, no la de un componente listo para producción.

La model card es explícita sobre el alcance: se plantea como una sugerencia para una persona que ordena mensajes y toma la decisión final, no como un enrutador automático sin revisión, y no está pensado para mensajes en idiomas distintos del inglés. Los resultados declarados (exactitud de 0,904 en test y macro F1 de 0,905) deben leerse con cautela, porque el conjunto de evaluación procede de la misma distribución de texto inventado que el de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, destilado de BERT-base) con cabezal de clasificación de secuencias |
| Parametros totales | 66.956.548 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite del modelo base; no confirmado de forma explícita en la model card) |
| Tipos de cuantizacion | no disponible (el repositorio solo publica safetensors en precisión completa; no se documentan variantes GGUF, ONNX ni cuantizadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Etiquetas de salida | 4 clases: `billing`, `bike_fault`, `station`, `account` |
| Modelo base | `distilbert/distilbert-base-uncased` |
| Tamaño del repositorio | 0,3 GB |
| Pipeline | `text-classification` |
| Fecha de creación | 2026-11-30 |
| Descargas / likes | 23 / 0 |

## Arquitectura y entrenamiento

La arquitectura es la de DistilBERT: un transformer encoder de 6 capas y 66 millones de parámetros, destilado de BERT-base, con tokenizador WordPiece sin distinción de mayúsculas (`uncased`). Sobre la representación del token especial `[CLS]` se monta un cabezal lineal de clasificación con cuatro salidas, que se entrena de extremo a extremo junto con el resto de la red (el autor lo denomina "full", en contraste con la variante `head_only`, en la que solo se entrena el cabezal).

El ajuste fino se realizó sobre 300 mensajes, muestra estratificada de la partición de entrenamiento de un conjunto de 1.200 mensajes inventados generados por el script `tickets_data.py`, con partición 60/20/20 y semilla 42. Los hiperparámetros declarados son: tasa de aprendizaje 0,0001, 6 épocas, tamaño de lote 16 y semilla 0, con selección del checkpoint sobre las filas de validación. No se documenta uso de RLHF, DPO ni ningún otro ajuste por preferencias, ni se especifica el número de tokens de entrenamiento más allá de los 300 ejemplos. La composición del dataset tiene dos particularidades relevantes: aproximadamente uno de cada ocho mensajes no contiene información sobre su tema y uno de cada diez mezcla dos temas (en ese caso se etiqueta solo con el primero).

## Capacidades

- Clasificación de texto corto en inglés en cuatro categorías cerradas de soporte: `billing`, `bike_fault`, `station` y `account`.
- Salida de una única etiqueta por mensaje, con distribución de probabilidad sobre las cuatro clases (utilizable como puntuación de confianza para umbrales de revisión humana).
- Manejo de mensajes ambiguos o sin tema explícito, aunque con menor fiabilidad: el propio autor advierte que esos casos limitan el techo de exactitud.
- No soporta generación de texto, razonamiento multi-paso, matemáticas, código ni visión.
- No soporta tool calling ni function calling.
- No está diseñado para uso agéntico ni para conversaciones multi-turno.
- Multilingüe: no; únicamente inglés.
- No dispone de modo de razonamiento explícito ni de etiquetas think.

## Casos de uso

- Triaje asistido en mesas de ayuda: el modelo propone una cola para cada mensaje entrante y el agente humano confirma o corrige; encaja porque la tarea es exactamente la de clasificación corta en cuatro clases y el coste computacional es mínimo.
- Enrutamiento previo con umbral de confianza: usar la probabilidad de la clase predicha para derivar automáticamente solo los casos de alta confianza y enviar el resto a una cola genérica de revisión, reduciendo el volumen manual sin asumir el riesgo de un enrutamiento ciego.
- Etiquetado y priorización de bandejas de entrada: clasificar lotes de correos o formularios históricos para construir informes de volumen por categoría (por ejemplo, cuántas incidencias de estación frente a facturación) antes de un análisis manual.
- Filtro de primera pasada en un pipeline de datos: como paso barato previo a un modelo mayor o a una regla de negocio, descartando o agrupando mensajes por temática para reducir el número de llamadas a modelos más caros.
- Prototipado y docencia: servir de base reproducible para comparar enfoques de clasificación (modelo completo frente a solo cabezal frente a TF-IDF) sobre el mismo conjunto de datos y las mismas métricas, tal como hace la propia model card.
- Prueba de concepto de integración MLOps: al ser un modelo de 0,3 GB con safetensors, se puede desplegar en un contenedor pequeño o en una función serverless para validar el circuito de inferencia, monitorización y feedback humano antes de invertir en un modelo mayor.

## Benchmarks y rendimiento

Los únicos datos disponibles son los declarados por el autor en la model card. Todos los métodos se entrenaron sobre las mismas 300 filas y se evaluaron sobre las mismas 240 filas de validación (media de las semillas 0, 1 y 2, con rango) y sobre las mismas 240 filas de test (semilla 0).

| Método | Exactitud validación | Exactitud test | Macro F1 test |
|---|---|---|---|
| full (este modelo) | 0,919 (0,912 a 0,929) | 0,904 | 0,905 |
| head_only | 0,812 (0,787 a 0,838) | no disponible | no disponible |
| most_common (línea base trivial) | 0,287 (0,287 a 0,287) | 0,292 | 0,113 |
| tfidf | 0,844 (0,817 a 0,883) | 0,858 | 0,857 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, GLUE, etc.) en la información disponible. Las cifras anteriores proceden de un conjunto sintético y no son comparables con las de benchmarks públicos.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 (66,9 millones de parámetros, unos 268 MB de pesos) y en torno a 0,5 GB de memoria total del proceso contando tokenizador y overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; el modelo cabe holgadamente en GTX 1650, RTX 3050, RTX 4090, A100 o H100. En la práctica, la CPU es suficiente para cargas moderadas.
- Cabe en cualquier GPU de consumo actual y también en Raspberry Pi o en CPU de portátil para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, TorchServe, FastAPI con `transformers`, ONNX Runtime (previa exportación, no incluida en el repositorio), o servicios gestionados de inferencia de Hugging Face. No se publican artefactos GGUF ni plantillas de Ollama o llama.cpp, aunque la conversión a GGUF sería viable por el tamaño.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera latencia de milisegundos por mensaje en GPU y de decenas de milisegundos en CPU, pero son estimaciones, no datos medidos publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `adityalochan25/support-ticket-router-distilbert` | 66,9 M | 512 tokens (heredado del base) | Clasificación en 4 clases de soporte, inglés | Apache 2.0 | Hugging Face, 23 descargas |
| `distilbert/distilbert-base-uncased` (modelo base) | 66,9 M | 512 tokens | Modelo de lenguaje enmascarado, sin cabezal de clasificación de tickets | Apache 2.0 | Hugging Face, ampliamente usado |
| Clasificador TF-IDF + regresión logística (línea base del propio autor) | no aplica (bolsa de palabras) | no aplica | Misma tarea y mismos datos | no aplica | Reproducible con scikit-learn |
| BERT-base (`bert-base-uncased`) ajustado a la misma tarea | 110 M | 512 tokens | Clasificación de texto | Apache 2.0 | Hugging Face |

No se dispone de comparaciones con otros modelos publicados específicamente para enrutamiento de tickets de soporte en la información proporcionada. La comparación más informativa es interna: el modelo completo supera al enfoque TF-IDF en exactitud de test (0,904 frente a 0,858) y al entrenamiento de solo cabezal en validación (0,919 frente a 0,812), con un coste de inferencia muy bajo en los tres casos.

## Limitaciones y advertencias

- Los datos de entrenamiento son inventados y repiten un conjunto reducido de patrones de frase; el propio autor advierte que el rendimiento sobre mensajes reales de clientes será probablemente inferior a las cifras publicadas.
- Aproximadamente uno de cada ocho mensajes no permite deducir el tema a partir del texto, por lo que ningún modelo puede alcanzar el 100 % de exactitud sobre este conjunto.
- Los mensajes que mezclan dos temas se etiquetan solo con el primero, lo que introduce errores sistemáticos en esos casos.
- El modelo solo admite inglés; no se ha evaluado ni se declara soporte para otros idiomas.
- Riesgo de alucinación no aplica en el sentido generativo (no produce texto libre), pero sí existe riesgo de clasificación errónea con alta confianza, especialmente en mensajes ambiguos o fuera de distribución.
- No debe usarse para enrutamiento automático sin revisión humana: la model card lo restringe explícitamente a una sugerencia para una persona que toma la decisión final.
- Es un ejercicio de curso (AIGC 5005, Lab 09), sin proceso documentado de auditoría de sesgos, evaluación en producción ni mantenimiento.
- La licencia Apache 2.0 permite uso comercial, pero la calidad y la representatividad de los datos sintéticos hacen desaconsejable su uso en producción sin un reentrenamiento con datos reales y una evaluación independiente.
- El contexto máximo está limitado por el modelo base (512 tokens); mensajes más largos se truncarán, lo que puede eliminar información relevante para la clasificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adityalochan25/support-ticket-router-distilbert
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código o demos adicionales.

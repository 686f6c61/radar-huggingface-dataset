# bibhashdas/lakeshore-ticket-sorter

## Resumen

Lakeshore Ticket Sorter es un modelo de clasificación de texto en inglés desarrollado por bibhashdas (ejercicio del curso AIGC 5005, Lab 09) que sugiere una de cuatro colas de atención al cliente (billing, bike_fault, station o account) a partir de un mensaje corto de soporte de un servicio de bicicletas compartidas. Se trata de un fine-tuning completo de DistilBERT base uncased, un transformer encoder de 6 capas y 66,9 millones de parámetros, con una ventana de entrada limitada a 64 tokens.

El modelo resuelve un problema acotado de enrutamiento asistido: dado un texto breve, propone una categoría para que una persona la revise. No está pensado para enrutar mensajes reales de forma autónoma ni para tomar decisiones sobre clientes. Su relevancia es fundamentalmente didáctica y metodológica: la model card documenta de forma rigurosa la comparación entre fine-tuning completo, entrenamiento solo de la cabeza, clasificador de clase mayoritaria y TF-IDF, con selección sobre validación y evaluación única sobre test y sobre un conjunto manual.

El entrenamiento se realizó sobre 300 mensajes de soporte inventados por un script, lo que limita fuertemente su generalización a tráfico real. La licencia Apache 2.0 permite uso comercial, pero los resultados publicados (0,892 de accuracy en test y 1,000 en el conjunto manual) probablemente sobreestiman el rendimiento en mensajes reales por la naturaleza sintética y repetitiva de los datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, destilado de BERT base) |
| Parametros totales | 66.956.548 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens (truncado en entrenamiento); máximo arquitectónico de DistilBERT: 512 tokens |
| Tipos de cuantizacion | No disponible (pesos safetensors en fp32; admite cuantización dinámica a int8 con PyTorch, no documentada por el autor) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo de distilbert-base-uncased, un transformer encoder de 6 capas, 12 cabezas de atención y dimensión oculta 768, con 66,9 millones de parámetros. La cabeza de clasificación se sustituye por una capa lineal de 4 salidas (billing, bike_fault, station, account). No emplea técnicas de alineación como RLHF o DPO: es un ajuste supervisado clásico de clasificación con entropía cruzada.

Los datos de entrenamiento son 300 mensajes de soporte inventados, muestreados de forma estratificada (semilla 42) del split de entrenamiento de una partición 60/20/20 de 1.200 mensajes generados por el script `tickets_data.py`. Aproximadamente uno de cada ocho mensajes no indica su tema y uno de cada diez mezcla dos temas. Hiperparámetros: learning rate 5e-05, 5 épocas, batch size 16 y truncado a 64 tokens. La selección del método se hizo sobre 240 mensajes de validación con media de semillas 1, 2 y 42 (fine-tuning completo 0,915; solo cabeza 0,817; clase mayoritaria 0,287; TF-IDF 0,856), y la evaluación final se ejecutó una sola vez sobre test y sobre 40 mensajes escritos a mano.

## Capacidades

- Clasificación de texto en inglés en cuatro categorías cerradas: billing, bike_fault, station y account.
- Salida de etiqueta única con distribución de probabilidad sobre las cuatro clases (pipeline `text-classification`).
- Manejo de mensajes cortos (hasta 64 tokens en entrenamiento) y de mensajes ambiguos o sin tema explícito, aunque con degradación esperada.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No dispone de modo thinking ni de etiquetas think.
- Sin capacidades de visión, audio ni generación de texto libre.
- Multilingüismo: únicamente inglés; no se ha evaluado en otros idiomas.

## Casos de uso

- Triaje asistido en mesas de ayuda: el modelo propone una cola para cada mensaje entrante y un agente humano confirma o corrige la asignación, reduciendo el tiempo de clasificación manual en bandejas de entrada de alto volumen.
- Prototipado rápido de clasificadores de tickets: al ser un DistilBERT de 67 M de parámetros, sirve como línea base reproducible para comparar con TF-IDF o modelos mayores antes de invertir en datos etiquetados reales.
- Etiquetado previo para anotación humana: las predicciones se usan como sugerencia en herramientas de anotación, acelerando el etiquetado de un corpus real que luego reentrene el modelo.
- Enrutamiento en entornos de bajo recurso: cabe en CPU y en GPUs consumer, por lo que puede desplegarse en un servicio interno pequeño sin infraestructura dedicada.
- Filtrado de mensajes no accionables: aunque el autor advierte que los mensajes sin tema no pueden clasificarse, la distribución de probabilidad permite marcar casos de baja confianza para revisión manual.
- Docencia y evaluación metodológica: la model card documenta un protocolo completo (selección en validación, test único, conjunto manual) que sirve como ejemplo de buenas prácticas en ejercicios de fine-tuning.
- Clasificación de mensajes en un chatbot de bicicletas compartidas: integrado como primer paso de un pipeline que deriva la conversación al flujo adecuado (facturación, avería, estación o cuenta).

## Benchmarks y rendimiento

Datos publicados en la model card. Todos los métodos se entrenaron con los mismos 300 ejemplos.

| Metodo | Accuracy test (240 mensajes) | Macro F1 test | Accuracy manual (40 mensajes) | Macro F1 manual |
|---|---|---|---|---|
| Clase mayoritaria | 0,292 | 0,113 | 0,250 | 0,100 |
| TF-IDF | 0,858 | 0,858 | 0,675 | 0,676 |
| Fine-tuning completo | 0,892 | 0,894 | 1,000 | 1,000 |

Selección en validación (240 mensajes, media de semillas 1, 2, 42): fine-tuning completo 0,915; solo cabeza 0,817; clase mayoritaria 0,287; TF-IDF 0,856. No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 270 MB de pesos (67 M de parámetros × 4 bytes), más activaciones mínimas; menos de 1 GB en total.
- En int8 (cuantización dinámica de PyTorch) los pesos bajan a aproximadamente 67 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en T4, L4, RTX 3060, RTX 4090, A100 y H100, aunque el modelo está sobredimensionado para estas últimas.
- Cabe holgadamente en GPU consumer e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: pipeline de Transformers, Text Embedding Inference (TEI), ONNX Runtime, TorchScript o exportación a un runtime ligero; llama.cpp y Ollama no son aplicables directamente por ser un encoder de clasificación, salvo conversión a GGUF para clasificación.
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño, se espera latencia de milisegundos por mensaje en GPU y de decenas de milisegundos en CPU, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lakeshore Ticket Sorter | 66,9 M | 64 tokens (entrenamiento) | Clasificación de tickets en 4 clases | Apache 2.0 | Hugging Face |
| distilbert-base-uncased (base) | 66,4 M | 512 tokens | Modelo base sin cabeza de clasificación específica | Apache 2.0 | Hugging Face |
| TF-IDF + clasificador lineal (línea base del autor) | No aplica | Sin límite de tokens | Clasificación de tickets en 4 clases | No aplica | Implementación propia |
| BERT base uncased fine-tuned para clasificación | 110 M | 512 tokens | Clasificación de texto genérica | Apache 2.0 | Hugging Face |

El fine-tuning completo supera a TF-IDF en test (0,892 frente a 0,858) y de forma notable en el conjunto manual (1,000 frente a 0,675), a costa de un modelo de 67 M de parámetros y de un entrenamiento supervisado. Frente a BERT base, DistilBERT ofrece aproximadamente un 40 % menos de parámetros con una pérdida de rendimiento típicamente pequeña en clasificación, lo que lo hace más adecuado para despliegues de bajo coste. No se dispone de comparaciones con otros modelos específicos de enrutamiento de tickets en la información proporcionada.

## Limitaciones y advertencias

- Los datos de entrenamiento fueron inventados por un script y repiten un conjunto reducido de patrones de frase; los resultados publicados probablemente son superiores a los que se obtendrían con mensajes reales de clientes.
- Los mensajes que no indican el problema no pueden clasificarse correctamente con ningún modelo.
- Cuando un mensaje mezcla dos temas, el modelo puede seleccionar el segundo, lo que produce errores de enrutamiento en casos ambiguos.
- Solo inglés y solo probado con mensajes cortos (64 tokens); no se ha evaluado con textos largos ni con otros idiomas.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de sobreconfianza: la distribución de probabilidad puede ser alta en predicciones incorrectas sobre dominios distintos al sintético.
- Sesgos conocidos: no documentados por el autor; al proceder de datos sintéticos, pueden reflejar los patrones del generador y no la distribución real de tickets.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero el autor declara explícitamente que el modelo no debe enrutar mensajes reales de forma autónoma ni tomar decisiones sobre clientes.
- Para producción se recomienda validar con un conjunto real etiquetado, calibrar umbrales de confianza y mantener revisión humana en el bucle.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bibhashdas/lakeshore-ticket-sorter
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Repositorio de Transformers (pipeline de clasificación): https://github.com/huggingface/transformers

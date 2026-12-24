# Haitsam/indobert-tokopedia-sentiment-onnx

## Resumen

IndoBERT Tokopedia sentiment ONNX es una variante cuantizada a 8 bits en formato ONNX de un modelo de clasificacion de sentimiento en indonesio, afinado para resenas de clientes de comercio electronico (Tokopedia). Lo publica el usuario Haitsam (Haitsam Dzaki Dasiyanto) como parte del trabajo "Deep Learning-Based Sentiment Analysis of Indonesian E-Commerce Customer Reviews" (UAP Machine Learning 2026, Universitas Muhammadiyah Malang). Deriva de IndoBERT, un transformer basado en BERT preentrenado en indonesio.

El modelo resuelve la tarea de clasificar texto corto en indonesio (resenas de producto) en categorias de sentimiento, y su formato ONNX de 8 bits esta pensado para ejecutarse en el navegador mediante Transformers.js, sin necesidad de servidor. El repositorio ocupa aproximadamente 0,1 GB, lo que facilita su despliegue en entornos cliente. Su relevancia radica en la combinacion de un modelo especifico de dominio (e-commerce indonesio) con una distribucion ligera y portable.

Los datos disponibles son escasos: no se han publicado hiperparametros, numero de parametros exactos, longitud maxima de contexto ni resultados de evaluacion en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (IndoBERT), clasificacion de secuencias |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (ONNX) |
| Idiomas soportados | indonesio (id) |
| Licencia | MIT |
| Formato de pesos | ONNX (Transformers.js) |

## Arquitectura y entrenamiento

La arquitectura subyacente es IndoBERT, un modelo transformer encoder-only basado en BERT y preentrenado en indonesio. Sobre esa base se realizo un ajuste fino para clasificacion de sentimiento en resenas de Tokopedia, segun indica la model card. La variante publicada en este repositorio es una conversion a ONNX con cuantizacion a 8 bits, orientada a inferencia en navegador con Transformers.js.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, el numero de clases de salida, la longitud maxima de secuencia ni si se emplearon tecnicas como RLHF o DPO (poco habituales en un clasificador de este tipo). Los pesos en precision completa se distribuyen en el repositorio enlazado por el autor.

## Capacidades

- Clasificacion de texto (text-classification) en indonesio, orientada a resenas de comercio electronico.
- Analisis de sentimiento sobre textos cortos de opiniones de clientes.
- Inferencia en navegador mediante Transformers.js y pesos ONNX de 8 bits.
- Ejecucion ligera en entornos cliente sin backend dedicado.
- No se documentan capacidades de generacion, razonamiento multi-paso, tool calling, agentes, vision ni audio.
- Cobertura multilingue limitada al indonesio segun la etiqueta de idioma del repositorio.

## Casos de uso

- Monitorizacion de resenas en marketplaces: clasificar automaticamente opiniones de compradores en indonesio para agregar metricas de satisfaccion por producto o vendedor.
- Panel de analitica en el navegador: ejecutar la clasificacion directamente en el cliente con Transformers.js, evitando enviar resenas a un servidor y reduciendo costes de infraestructura.
- Moderacion y triaje de opiniones: detectar resenas negativas para escalarlas a atencion al cliente o a equipos de calidad.
- Investigacion academica en PLN indonesio: reproducir o comparar un baseline de analisis de sentimiento en dominio e-commerce con un modelo ligero y de licencia permisiva.
- Extensiones o widgets web: integrar un analizador de sentimiento en herramientas de vendedor o formularios de feedback que corran en el propio navegador.
- Prototipado rapido de clasificadores: servir como punto de partida cuantizado para experimentar con datos propios de resenas antes de entrenar un modelo a medida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio ocupa aproximadamente 0,1 GB en disco con pesos ONNX de 8 bits, por lo que la huella en memoria es reducida.
- GPU recomendadas: no disponibles; al ser un modelo cuantizado a 8 bits y orientado a Transformers.js, esta pensado para ejecucion en CPU o en navegador.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer e incluso en CPU, dado el tamano del repositorio (no hay mediciones publicadas).
- Opciones de despliegue: Transformers.js (objetivo declarado), runtime ONNX; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| IndoBERT Tokopedia sentiment ONNX (este) | no disponible | no disponible | MIT | ONNX 8 bits | Hugging Face |
| IndoBERT (base, indonesian-nlp) | no disponible en la informacion | no disponible | no disponible en la informacion | safetensors/PyTorch | Hugging Face |
| Modelo en precision completa del autor (tokopedia-review-sentiment-models) | no disponible | no disponible | no disponible en la informacion | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y etiquetado para indonesio; el rendimiento en otros idiomas no esta garantizado.
- Dominio restringido a resenas de Tokopedia; puede degradarse en otros tipos de texto o en jerga no representada.
- No se han publicado metricas de evaluacion (accuracy, F1) ni detalles del conjunto de test, por lo que no es posible verificar su calidad de forma independiente.
- Riesgo de sesgo derivado de los datos de entrenamiento no documentados (distribucion de productos, vendedores o estilos de resena).
- La cuantizacion a 8 bits puede introducir una perdida de precision frente a los pesos en precision completa; no se cuantifica dicha perdida.
- Licencia MIT: permisiva para uso comercial, pero conviene revisar las condiciones de los modelos base (IndoBERT) de los que deriva.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte no verificables.
- Al ser un clasificador, no genera texto ni admite instrucciones; su uso esta limitado a la tarea de clasificacion.

## Enlaces

- Hugging Face: https://huggingface.co/Haitsam/indobert-tokopedia-sentiment-onnx
- Pesos en precision completa: https://huggingface.co/Haitsam/tokopedia-review-sentiment-models

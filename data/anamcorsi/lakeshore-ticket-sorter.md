# anamcorsi/lakeshore-ticket-sorter

## Resumen

Lakeshore ticket sorter es un modelo de clasificación de texto obtenido por ajuste fino de `distilbert-base-uncased` sobre un corpus sintético de 400 mensajes de soporte al cliente de una empresa ficticia de bicicletas compartidas. Su única función es asignar cada mensaje breve a una de cuatro colas de atención: facturación, avería de bicicleta, estación o cuenta, devolviendo una puntuación para cada una. El autor lo presenta explícitamente como un ejemplo didáctico de laboratorio de curso, no como un sistema listo para producción.

Técnicamente es un transformer encoder de 66.956.548 parámetros (DistilBERT, 6 capas, hidden size 768), con una ventana de contexto de 512 tokens heredada del modelo base y licencia MIT. El ajuste fino se aplicó sobre el modelo completo y no solo sobre la cabeza de clasificación, con learning rate 5e-05 durante 5 épocas.

Su relevancia es limitada y acotada: sirve para ilustrar el flujo completo de un clasificador de tickets (baseline mayoritario, TF-IDF con regresión logística y ajuste fino de transformer) y para comparar metodologías sobre un mismo conjunto de datos. Cualquier uso real requiere reentrenamiento con datos auténticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT-base) |
| Parametros totales | 66.956.548 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de `distilbert-base-uncased`) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización estándar de PyTorch, no documentada por el autor) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | clasificación de texto multietiqueta de 4 clases (facturación, avería de bicicleta, estación, cuenta) |
| Modelo base | `distilbert/distilbert-base-uncased` |
| Tamaño del repositorio | 0,3 GB |
| Descargas | 23 |
| Fecha de creación | 2026-11-30 |

## Arquitectura y entrenamiento

La arquitectura es DistilBERT, una versión destilada de BERT-base que conserva 6 de sus 12 capas y reduce los parámetros a unos 67 millones, manteniendo el vocabulario WordPiece sin distinción de mayúsculas y una posición de salida para clasificación. Sobre esa base se añade una cabeza lineal de 4 clases.

El entrenamiento se realizó sobre 400 mensajes de soporte inventados por un script, lo que produce una diversidad léxica y sintáctica muy baja (patrones de frase repetidos). Aproximadamente uno de cada ocho mensajes no contiene información sobre su tema y su etiqueta es, por tanto, indeterminable. Se ajustó el modelo completo con learning rate 5e-05 durante 5 épocas. Los conjuntos de validación y test tienen 240 mensajes cada uno, y existe además un conjunto de 40 mensajes escritos a mano para evaluación externa. No consta uso de RLHF, DPO ni técnicas de decodificación especulativa; es un ajuste supervisado convencional.

## Capacidades

- Clasificación de texto corto en cuatro categorías fijas de soporte al cliente, con puntuación por clase.
- Comprensión de mensajes en inglés de longitud breve (típicamente una o dos frases).
- Capacidad de servir como componente de enrutamiento dentro de un pipeline mayor, siempre con revisión humana.
- No genera texto, no razona de forma multi-paso, no soporta tool calling ni function calling.
- No tiene modo de pensamiento, visión, audio ni capacidades multimodales.
- Multilingüismo: únicamente inglés; no se ha entrenado ni evaluado en otros idiomas.

## Casos de uso

- Enrutamiento de tickets en un prototipo de helpdesk: el modelo devuelve una puntuación por cola y un umbral permite derivar el mensaje a facturación, avería, estación o cuenta. Adecuado solo en entornos de prueba con datos controlados.
- Laboratorio docente de clasificación de texto: comparar el ajuste fino de un transformer con baselines de TF-IDF y regresión logística sobre el mismo conjunto de 400 mensajes, usando las métricas publicadas como referencia.
- Evaluación de pipelines de NLP: servir de ejemplo mínimo de extremo a extremo (tokenización, ajuste fino, evaluación en validación, test y conjunto propio) para formación de equipos.
- Prueba de infraestructura de inferencia: al ocupar unos 0,3 GB en safetensors, es útil para validar despliegues de clasificación en CPU o GPU pequeña antes de migrar a modelos mayores.
- Filtrado previo en un sistema de ticketing sintético: clasificar mensajes generados por script en pruebas de integración de un CRM ficticio.
- Demostración de limitaciones de datos sintéticos: cuantificar la brecha entre precisión en test (0,879) y precisión en mensajes escritos a mano (0,800) para ilustrar el sobreajuste a patrones artificiales.

## Benchmarks y rendimiento

Datos publicados por el autor sobre el mismo conjunto de 400 mensajes de entrenamiento:

| Método | Precisión validación | Precisión test | F1 macro test | Conjunto propio (40) |
|---|---|---|---|---|
| most_common (baseline mayoritario) | 0,292 | 0,287 | 0,112 | 0,250 |
| tfidf (TF-IDF + regresión logística) | 0,883 | 0,846 | 0,849 | 0,725 |
| full (DistilBERT ajustado, este repo) | 0,908 | 0,879 | 0,882 | 0,800 |

El modelo `full` supera a los dos baselines en todas las métricas, pero la caída de 0,879 a 0,800 en el conjunto escrito a mano indica una generalización limitada fuera de la distribución sintética. No se han publicado resultados en benchmarks estándar (MMLU, GLUE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: alrededor de 0,27 GB de pesos más activaciones; en la práctica cabe en cualquier GPU con 1 GB o más.
- VRAM estimada en fp16: aproximadamente 0,14 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) e incluso CPU; no requiere A100 ni H100.
- Cabe holgadamente en GPU consumer y en entornos sin GPU; el cuello de botella es la latencia de red, no el cómputo.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, TorchServe, ONNX Runtime, o exportación a GGUF para llama.cpp si se convierte el modelo.
- Throughput y latencia: no disponibles en la información proporcionada; por el tamaño (67 M de parámetros) se espera un rendimiento de miles de inferencias por segundo en GPU y cientos en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lakeshore ticket sorter | 66,96 M | 512 | Clasificación 4 clases (soporte) | MIT | Hugging Face, 23 descargas |
| `distilbert-base-uncased` | 66,96 M | 512 | Modelo base genérico | Apache 2.0 | Hugging Face, ampliamente usado |
| `bert-base-uncased` | 110 M | 512 | Modelo base genérico | Apache 2.0 | Hugging Face |
| TF-IDF + regresión logística (baseline del autor) | no aplica | no aplica | Clasificación 4 clases | no aplica | Código del experimento, no publicado como modelo |

La comparación relevante es con el propio modelo base sin ajustar (que no clasifica tickets) y con el baseline TF-IDF, que obtiene 0,846 de precisión en test frente a 0,879 del transformer, con un coste computacional mucho menor. No se dispone de comparación con otros clasificadores de tickets publicados.

## Limitaciones y advertencias

- Entrenado exclusivamente con texto sintético generado por script; no ha visto mensajes de clientes reales y las métricas publicadas probablemente sobreestiman el rendimiento real.
- Los mensajes que mezclan dos temas o que no tratan ninguno se clasifican mal con frecuencia; aproximadamente uno de cada ocho mensajes de entrenamiento era indeterminable.
- Solo conoce cuatro colas; cualquier categoría nueva queda fuera de su espacio de etiquetas.
- Solo inglés; no se ha evaluado en castellano ni en otros idiomas.
- Riesgo de alucinación de etiqueta: al ser un clasificador, siempre devuelve una clase con puntuación, aunque el mensaje no corresponda a ninguna; es necesario aplicar umbrales de confianza y revisión humana.
- El autor advierte explícitamente de que no debe usarse para tomar decisiones sobre personas o cuentas reales.
- Licencia MIT: permite uso comercial y modificación con atribución, pero la licencia no exime de la falta de validez del modelo sobre datos reales.
- Sin mantenimiento documentado: 0 likes y 23 descargas, creado y actualizado el mismo día, sin issues ni versiones posteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anamcorsi/lakeshore-ticket-sorter
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Resultados de búsqueda web: no relevantes para este modelo (las URLs devueltas corresponden a Tate Modern y no guardan relación con la ficha).

# emondev/banglish-shop-intent

## Resumen

`emondev/banglish-shop-intent` es un clasificador de intenciones para preguntas dirigidas a tiendas online, desarrollado por el usuario emondev. Clasifica un mensaje en una de diez categorías: `delivery`, `order_status`, `returns`, `payment`, `discount`, `stock`, `product`, `warranty`, `human` y `greeting`. El modelo no es un transformer completo entrenado desde cero: es un cabezal de clasificación de 28 KB montado sobre el modelo de embeddings `thenlper/gte-small`, que permanece congelado.

El conjunto completo ocupa unos 34 MB, lo que permite ejecutarlo directamente en un navegador mediante `transformers.js` con cuantización `q8`. Está pensado para una primera capa de enrutado en atención al cliente de comercio electrónico, con una precisión declarada del 85 % como primera opción sobre 100 preguntas de test no vistas, y del 92 % si se permiten dos opciones o se filtra por confianza (umbral del 45 %).

Es relevante porque demuestra el patrón de clasificación ligera con embeddings congelados: coste de entrenamiento e inferencia muy bajo, despliegue en cliente sin servidor y comportamiento calibrado que permite pedir aclaración al usuario cuando el modelo no está seguro. Su alcance es limitado: texto en inglés, dominio de una sola tienda y un conjunto de datos pequeño generado con ayuda de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezal de clasificación (28 KB) sobre embeddings congelados de `thenlper/gte-small` |
| Parametros totales | No disponible en la model card; ~34 MB en conjunto con `gte-small` en el formato publicado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; limitada por `gte-small` (no declarada en la informacion proporcionada) |
| Tipos de cuantizacion | `q8` (usada en el ejemplo con `transformers.js`, `dtype: 'q8'`) |
| Idiomas soportados | Ingles (`en`, etiqueta de la model card); los tags de Hugging Face incluyen tambien `bn` |
| Licencia | MIT |
| Formato de pesos | Compatible con `transformers.js` (`model.json` y ficheros de pesos servidos desde el repositorio) |

## Arquitectura y entrenamiento

El modelo reutiliza `thenlper/gte-small` como extractor de características sin modificarlo: las frases se pasan por el modelo base con `pooling: 'mean'` y `normalize: true`, y se obtiene un vector de embedding normalizado. Sobre ese vector se aplica un cabezal de clasificación linealo similar de solo 28 KB, que es el artefacto entrenado y publicado. El texto se preprocesa con una función `clean` antes de la extracción de embeddings y la clasificación se resuelve con la función `classify` sobre el vector resultante.

El entrenamiento se realizó sobre el dataset `emondev/online-shop-questions`, con 400 preguntas de entrenamiento y 100 de test no vistas. El autor compara cuatro modelos base con una validación cruzada de 5 particiones sobre las 400 preguntas de entrenamiento: `gte-small` (95,2 %), `bge-small-en-v1.5` (94,5 %), `all-MiniLM-L6-v2` (92,5 %) y `multilingual-e5-small` (89,7 %). Las etiquetas y las preguntas se generaron con ayuda de IA. La model card no informa sobre el número de tokens de entrenamiento, hiperparámetros, número de épocas ni técnicas de ajuste como RLHF o DPO, que no aplican a un clasificador de este tipo.

## Capacidades

- Clasificación de texto en diez intenciones de comercio electrónico: entrega, estado de pedido, devoluciones, pago, descuentos, stock, producto, garantía, petición de humano y saludo.
- Proporciona puntuaciones de probabilidad por etiqueta, lo que permite aplicar un umbral de confianza y derivar a aclaración cuando la certeza es baja (el autor indica que con al menos 45 % de confianza acierta el 92 % de las 100 preguntas de test).
- Devuelve las dos mejores opciones ordenadas, con un 92 % de acierto en las dos primeras.
- Inferencia en el navegador con `transformers.js` (v4.3.2 en el ejemplo de la model card) sin servidor.
- Procesamiento de texto en inglés únicamente; no hay capacidades multilingües declaradas para el clasificador.
- No dispone de generación de texto, razonamiento de múltiples pasos, tool calling, agentes ni capacidades de visión o audio.

## Casos de uso

- Enrutado inicial de tickets de soporte: el clasificador asigna cada mensaje entrante a un equipo (devoluciones, pagos, logística, stock) antes de que lo lea un agente. Con 34 MB y ejecución en el cliente, evita mantener infraestructura de inferencia para una tarea de diez clases.
- Widget de ayuda en la tienda web: la integración en el navegador mediante `transformers.js` permite clasificar la pregunta del usuario sin enviarla a un servidor y mostrar respuestas automáticas o sugerir el formulario adecuado según la intención detectada.
- Detección de petición de humano: la clase `human` permite escalar a un operador real en lugar de mantener al usuario en un bot cuando reclama atención personal.
- Preguntas frecuentes y artículos de ayuda: se etiqueta la consulta y se recupera la sección de documentación correspondiente, combinando el vector de `gte-small` con el cabezal de intención.
- Filtrado y análisis de correos de cliente: agregar las intenciones de un lote de mensajes para medir el volumen por tema (por ejemplo, picos de reclamaciones de `delivery` o `returns`) y priorizar la carga de trabajo del equipo de atención.
- Prototipos de clasificación de dominio estrecho: la arquitectura de cabezal de 28 KB sobre embeddings congelados permite reentrenar con las preguntas reales de una tienda concreta antes de pasar a producción, tal como recomienda el propio autor.

## Benchmarks y rendimiento

Resultados declarados por el autor (`model-index`, sin verificar) sobre el split de test de `emondev/online-shop-questions` (100 preguntas no vistas):

| Metrica | Valor |
|---|---|
| Accuracy (primera opción) | 0,85 (85 %) |
| Acierto en las dos primeras opciones | 92 % |
| Acierto cuando la confianza es >= 45 % (89 de 100 preguntas) | 92 % |

Comparativa de modelos base con validación cruzada de 5 particiones sobre las 400 preguntas de entrenamiento (datos del autor):

| Modelo base | 5-fold check |
|---|---|
| `thenlper/gte-small` (usado) | 95,2 % |
| `bge-small-en-v1.5` | 94,5 % |
| `all-MiniLM-L6-v2` | 92,5 % |
| `multilingual-e5-small` | 89,7 % |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros): el modelo no es un modelo generativo.

## Requisitos de hardware

- VRAM estimada: unos 34 MB en conjunto con `gte-small` con cuantización `q8`, según la model card. El cabezal de clasificación por sí solo ocupa 28 KB.
- GPU: no es necesaria; la inferencia puede ejecutarse en CPU o en el navegador del cliente mediante `transformers.js`/ONNX Runtime.
- Cabe en cualquier GPU de consumo e integrada, y en dispositivos móviles, por el tamaño reducido.
- Opciones de despliegue: `transformers.js` en el navegador (ejemplo oficial con `@huggingface/transformers` 4.3.2 y `dtype: 'q8'`), además de las librerías con soporte para modelos `transformers` de Hugging Face si se cargan los pesos desde el repositorio.
- Latencia y throughput: no disponibles en la información proporcionada; el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Precisión declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `emondev/banglish-shop-intent` | Cabezal de 28 KB sobre `gte-small` congelado, 10 clases de comercio electrónico | ~34 MB en conjunto (`q8`) | No disponible | 85 % accuracy en test (100 preguntas), 92 % con dos opciones | MIT | Hugging Face, `transformers.js` |
| `thenlper/gte-small` | Modelo de embeddings general en inglés | No disponible en la información proporcionada | No disponible | No aplica (no clasifica) | No disponible en la información proporcionada | Hugging Face |
| `bge-small-en-v1.5` | Modelo de embeddings general en inglés, evaluado como base en el 5-fold del autor | No disponible en la información proporcionada | No disponible | 94,5 % en el 5-fold del autor (con clasificador propio) | No disponible en la información proporcionada | Hugging Face |
| `all-MiniLM-L6-v2` | Modelo de embeddings ligero en inglés, evaluado como base en el 5-fold del autor | No disponible en la información proporcionada | No disponible | 92,5 % en el 5-fold del autor | No disponible en la información proporcionada | Hugging Face |

Nota: las tres alternativas son modelos de embeddings, no clasificadores de intenciones cerrados; los porcentajes de la tabla corresponden a los resultados del experimento de validación cruzada publicado por el autor de `banglish-shop-intent`. No se dispone de modelos comparables publicados específicamente para esta taxonomía de diez clases.

## Limitaciones y advertencias

- El conjunto de entrenamiento y test se generó con ayuda de IA: el rendimiento sobre mensajes reales de clientes puede diferir del 85 % declarado. El propio autor recomienda añadir preguntas reales de la tienda antes de usarlo con clientes.
- El conjunto de test es muy pequeño (100 preguntas): cada pregunta equivale a un punto porcentual, por lo que el intervalo de confianza de la precisión es amplio.
- Solo procesa inglés. Los tags de Hugging Face incluyen `bn`, pero la model card declara `language: en` y la etiqueta del modelo es `banglish-shop-intent`; la cobertura real de texto bengalí mixto no está documentada.
- Riesgo de alucinación de etiqueta: al ser un clasificador, siempre asigna una de las diez clases con una probabilidad; es necesario aplicar un umbral de confianza y una clase de aclaración o escalado para los casos dudosos.
- Sensibilidad al dominio: las diez categorías están fijadas y no cubren otras intenciones (reclamaciones legales, facturación B2B, etc.); los mensajes fuera de dominio se forzarán dentro de alguna de las clases existentes.
- La licencia MIT permite uso comercial, pero no hay información sobre la licencia del modelo base `thenlper/gte-small` en la información proporcionada; conviene verificarla antes de producción.
- No hay datos publicados de latencia, throughput, sesgos ni evaluación fuera del conjunto del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emondev/banglish-shop-intent
- Dataset de entrenamiento: https://huggingface.co/datasets/emondev/online-shop-questions
- Modelo base: https://huggingface.co/thenlper/gte-small
- Demo (Space "Ask the Shop"): https://huggingface.co/spaces/emondev/ask-the-shop
- Librería `transformers.js` (CDN usada en la model card): https://cdn.jsdelivr.net/npm/@huggingface/transformers@4.3.2

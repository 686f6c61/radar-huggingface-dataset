# loropechka/WarungChat-ID

## Resumen

WarungChat-ID es un modelo pequeño de clasificación de intenciones (intent classification) para mensajes informales en indonesio enviados a pequeños comercios. Lo desarrolla el usuario de Hugging Face loropechka y está publicado con licencia MIT. Su propósito es separar un mensaje de chat en una de ocho intenciones: pedido, precio, stock, entrega, pago, queja, horario de apertura o ubicación.

El problema que aborda es concreto: los dueños de pequeños comercios no reciben tickets de soporte estructurados, sino chats cortos llenos de jerga ("ka pesen kopi susu 2 dong", "{item} brp?", "qris bisa ga?"). Una lista de palabras clave falla rápidamente con ese tipo de redacción, y este modelo se entrena específicamente con ese registro informal.

Técnicamente no es una red neuronal: el archivo `model.json` contiene pesos abiertos de un clasificador Naive Bayes multinomial sobre n-gramas de palabra y de carácter, con normalización de jerga indonesia. El paquete incluye 1.440 filas de entrenamiento y 480 de test, un script `build.py` que regenera los datos, entrena el modelo e imprime las métricas, y no requiere dependencias más allá de la biblioteca estándar de Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Naive Bayes multinomial sobre n-gramas de palabra y de caracter, con normalizacion de jerga indonesia |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasificacion de mensajes cortos) |
| Tipos de cuantizacion | no aplica (pesos en JSON, sin cuantizacion) |
| Idiomas soportados | indonesio (id) |
| Licencia | MIT |
| Formato de pesos | JSON (`model.json`) |

## Arquitectura y entrenamiento

El modelo es un clasificador Naive Bayes multinomial que opera sobre n-gramas de palabra y de carácter, con un paso de normalización de jerga indonesia aplicado antes de la clasificación. No emplea transformadores ni embeddings neuronales; el pipeline declarado en Hugging Face es `text-classification` con la etiqueta `intent-classification`.

Los datos son sintéticos y se generan a partir de plantillas escritas a mano con ítems, cantidades y lugares variados: 1.440 filas de entrenamiento y 480 de test. El conjunto de test se redactó con plantillas de fraseo separadas de las de entrenamiento. No se documenta en la información disponible el uso de RLHF, DPO ni ningún otro ajuste por preferencias, ni el número de tokens de entrenamiento.

## Capacidades

- Clasificación de mensajes de chat en ocho intenciones: pedido, precio, stock, entrega, pago, queja, horario de apertura y ubicación.
- Manejo de redacción informal y jerga indonesia mediante normalización previa.
- Clasificación de mensajes cortos de una sola consulta (no es un modelo generativo).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingües: está entrenado y evaluado únicamente en indonesio.
- No dispone de modo de razonamiento, visión ni audio.

## Casos de uso

- Enrutado de mensajes en un bot de tienda: el modelo clasifica cada mensaje entrante en una de las ocho intenciones para dirigirlo al flujo correspondiente (consulta de precio, pedido, queja) sin intervención humana.
- Automatización de respuestas de precio: los mensajes del tipo "{item} brp?" se clasifican como intención de precio y se responden con la tarifa del catálogo, evitando una lista de palabras clave que se rompe con abreviaturas.
- Gestión de pedidos por chat: los mensajes como "ka pesen kopi susu 2 dong" se clasifican como pedido y se pasan a un sistema de registro de pedidos.
- Filtrado de quejas: los mensajes de queja se separan del resto para priorizarlos ante un operador humano, aunque esta es una de las clases más débiles del modelo.
- Consultas de stock y disponibilidad: los mensajes sobre existencias se enrutan a la consulta del inventario antes de responder al cliente.
- Consultas de horario y ubicación: los mensajes sobre apertura o localización se responden automáticamente con datos fijos del comercio.
- Reentrenamiento con chats propios: al incluir `build.py` y los CSV, un comercio puede reentrenar el clasificador con su propio historial de conversaciones y adaptar el modelo a su vocabulario.

## Benchmarks y rendimiento

Conjunto de test reservado de 480 mensajes redactados con plantillas de fraseo separadas:

| Modelo | Precision |
|---|---|
| Baseline de palabras clave | 61,46 % |
| WarungChat-ID | 90,21 % |

La mejora es de +28,75 puntos porcentuales sobre el mismo conjunto de test. El autor advierte que los datos son sintéticos y que la cifra debe interpretarse como una comparación controlada, no como una afirmación sobre tráfico real de tiendas. Las clases de queja y stock siguen siendo las más débiles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es un clasificador Naive Bayes en JSON y no requiere GPU.
- GPU recomendadas: ninguna; la inferencia se ejecuta en CPU.
- Cabe en cualquier equipo: el script `build.py` no necesita dependencias más allá de la biblioteca estándar de Python.
- Opciones de despliegue: ejecución directa con `python3 build.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato de pesos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. El único punto de comparación documentado es el baseline de palabras clave incluido en la propia model card (61,46 % frente a 90,21 % de precisión).

## Limitaciones y advertencias

- Los datos de entrenamiento y test son sintéticos, generados con plantillas; el rendimiento en tráfico real de tiendas no está validado.
- Las clases de queja y stock son las más débiles del modelo.
- El modelo solo cubre indonesio; no hay soporte para otros idiomas.
- Es un clasificador de intenciones, no un modelo generativo: no produce respuestas ni mantiene conversaciones.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de clasificación errónea en mensajes ambiguos o fuera de las ocho intenciones definidas.
- La licencia MIT permite uso comercial, redistribución y reentrenamiento sin restricciones relevantes.
- No se documentan sesgos conocidos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loropechka/WarungChat-ID

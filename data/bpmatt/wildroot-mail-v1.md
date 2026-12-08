# bpmatt/wildroot-mail-v1

## Resumen

Wildroot Mail v1 es un par de modelos ligeros para clasificar correo electrónico localmente, sin servidores ni llamadas a API. Lo desarrolla el usuario bpmatt y se publica bajo licencia MIT. Ambos modelos parten de BAAI/bge-small-en-v1.5 (33,4 millones de parámetros) afinado de extremo a extremo y exportado a ONNX en float32, de modo que se ejecutan en CPU con ONNX Runtime.

El problema que resuelve es concreto: ordenar la bandeja de entrada en la propia máquina del usuario, clasificando cada mensaje en cinco categorías (necesita respuesta, actualizaciones, promocional, ventas y spam), estimando la urgencia de respuesta en una escala de 1 a 5 y detectando si el correo es personal. Un segundo modelo, action.onnx, puntúa si el mensaje requiere acción hoy.

Es relevante por su enfoque de privacidad y despliegue: 0,3 GB de repositorio, inferencia en CPU de unos 40 ms por correo con 4 hilos y un consumo conjunto de unos 460 MiB. Incluye un motor de reglas en JavaScript que los modelos no pueden sobrescribir, un conjunto de 929 correos públicos para reproducir resultados y un script de verificación que falla si las salidas difieren de las registradas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT) derivado de BAAI/bge-small-en-v1.5 |
| Parámetros totales | 33,4 millones (modelo base) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens como máximo |
| Tipos de cuantización | no disponible (exportación en float32 ONNX) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (student.onnx, action.onnx); tokenizer en vocab.txt y tokenizer.json |

## Arquitectura y entrenamiento

La base es bge-small-en-v1.5, un encoder BERT pequeño de 33,4 millones de parámetros con tokenizador WordPiece sin distinción de mayúsculas. Sobre esa base se añaden dos cabezas de clasificación: la primera produce `category` (5 clases: needs_reply, updates, promotional, sales, spam), `urgency` (5 clases, de 1 a 5) y `personal` (probabilidad); la segunda, action.onnx, produce un único score de 0 a 1 sobre la necesidad de actuar hoy. Ambas entradas reciben `input_ids`, `attention_mask`, `token_type_ids` (int64, hasta 256 tokens) y un vector `facts` de dos dimensiones que indica si el usuario ha escrito antes al remitente y si las cabeceras declaran correo masivo.

El entrenamiento usó aproximadamente 20.700 correos públicos, con Enron como componente mayoritario (80%) y una parte de phish (la model card se interrumpe en ese punto, por lo que la composición completa no está disponible). No se documentan en la información proporcionada detalles sobre RLHF, DPO ni número total de tokens de entrenamiento. La innovación destacable no está en el modelo sino en el sistema: un motor de reglas determinista (`engine.mjs`) que aplica umbrales configurables y prevalece sobre las predicciones del modelo, además de un mecanismo de reproducción (`replay.mjs`) que compara las salidas del runtime con las respuestas registradas.

## Capacidades

- Clasificación de correo en cinco categorías con probabilidades por clase.
- Estimación de urgencia de respuesta en escala de 1 a 5.
- Detección de correo personal mediante una probabilidad dedicada.
- Puntuación de necesidad de acción inmediata (modelo action.onnx).
- Uso de señales de cabecera y de relación previa con el remitente a través del vector `facts`.
- Aplicación de reglas de negocio que corrigen o limitan la salida del modelo (por ejemplo, el correo masivo nunca se marca como needs_reply salvo excepciones).
- Ejecución local en CPU con ONNX Runtime, sin servidor de modelos.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un clasificador, no un generador.

## Casos de uso

- Clasificación local de bandeja de entrada: integrar student.onnx en un cliente de correo de escritorio para etiquetar automáticamente cada mensaje entrante en las cinco categorías, manteniendo el contenido en el dispositivo.
- Priorización de respuestas: usar la salida `urgency` junto con action.onnx para ordenar la cola de respuestas del usuario, destacando los correos que requieren acción hoy.
- Filtrado de correo masivo y promocional: aplicar la regla de que el correo declarado como bulk nunca es needs_reply, reduciendo falsos positivos en la bandeja principal.
- Detección de correo personal frente a comunicaciones transaccionales: emplear la probabilidad `personal` para separar conversaciones humanas de notificaciones automáticas.
- Automatización en clientes de correo web o extensiones: el motor en JavaScript sin dependencias (`engine.mjs`) permite tokenizar y aplicar reglas en el navegador o en Node.js, con un coste de unos 40 ms por correo en 4 hilos de CPU.
- Verificación de pipelines de clasificación: usar `replay.mjs` y `recorded.jsonl` (929 correos públicos con tokens, respuestas y decisiones esperadas) como prueba de regresión en CI para garantizar que una actualización del runtime no altera las salidas.
- Prototipado de asistentes de correo con privacidad estricta: desplegar el par de modelos en entornos sin conectividad, donde no se permite enviar contenido a servicios externos.

## Benchmarks y rendimiento

Evaluación sobre 546 correos públicos reservados, anotados por dos pasadas independientes basadas en modelos y conservando solo las etiquetas coincidentes. La referencia es Jev 1.14, un modelo alojado, en su mejor configuración para cada medida. Los corchetes indican el intervalo de confianza al 95% de la diferencia.

| Medida | Este modelo | Jev 1.14 | Diferencia |
|---|---|---|---|
| Categoría | 90,2% | 92,4% | -2,2 [-5,1; 0,6] |
| Precisión needs-reply | 87,8% | 84,8% | +3,0 [-3,7; 9,6] |
| Exhaustividad needs-reply | 90,8% | 98,3% | -7,6 [-13,1; -2,5] |
| Urgencia de respuesta, exacta | 84,4% | 83,9% | no disponible |
| Personal | 96,7% | 95,2% | no disponible |
| Acción, AUC | 0,965 | 0,993 | -0,028 [-0,057; -0,004] |

El umbral de acción se eligió sobre correo de desarrollo después del test; con ese umbral, el conjunto de test capturó 23 de 27 correos urgentes y marcó 43 de 495 no urgentes, cifras leídas después de la prueba. Cada modelo tarda unos 40 ms por correo en 4 hilos de CPU y ambos juntos ocupan unos 460 MiB.

## Requisitos de hardware

- VRAM: no aplica; la inferencia está pensada para CPU. El consumo conjunto de ambos modelos es de aproximadamente 460 MiB de memoria.
- GPU recomendadas: no se documentan; el modelo está exportado para ONNX Runtime con CPUExecutionProvider.
- GPU de consumo: no es necesario; cabe en cualquier CPU moderna y el despliegue típico no requiere GPU.
- Opciones de despliegue: ONNX Runtime (onnxruntime-node 1.30.0 o onnxruntime 1.30.0 en Python), con tokenizadores `tokenizers` 0.23.2 o el motor propio en JavaScript.
- Latencia y throughput: unos 40 ms por correo con 4 hilos de CPU por modelo, según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wildroot Mail v1 | 33,4 M | 256 tokens | Clasificación de correo | MIT | ONNX local, Hugging Face |
| BAAI/bge-small-en-v1.5 | 33,4 M | 512 tokens | Embeddings de texto | MIT | Hugging Face, ampliamente disponible |
| Jev 1.14 | no disponible | no disponible | Clasificación de correo | no disponible (modelo alojado) | Servicio alojado |

No se dispone de datos de parámetros, contexto ni licencia de Jev 1.14 en la información proporcionada. Frente a bge-small-en-v1.5, Wildroot Mail v1 añade cabezas de clasificación específicas de correo y un motor de reglas, pero reduce el contexto a 256 tokens y limita el uso al inglés.

## Limitaciones y advertencias

- Solo admite inglés; no se ha validado su comportamiento en otros idiomas.
- Ventana de contexto de 256 tokens, insuficiente para correos largos o hilos extensos sin truncado.
- El conjunto de test se eligió con más correo urgente de lo habitual en una bandeja normal, por lo que las métricas pueden no trasladarse directamente a producción.
- El umbral de acción se fijó después de la prueba y las cifras de captura se leyeron a posteriori, lo que introduce riesgo de sobreajuste en esa medida.
- La excepción de la regla de correo masivo para listas de discusión que aceptan publicaciones no se ha confirmado en correo reservado.
- La composición completa del conjunto de entrenamiento no está disponible (la model card se interrumpe en la descripción de phish), lo que dificulta evaluar sesgos de dominio.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificación errónea en correos ambiguos o con cabeceras atípicas.
- Licencia MIT permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento (Enron y correos públicos) para cumplimiento normativo.
- Requiere construir manualmente la entrada con el formato exacto de cabeceras y cuerpo descrito en la model card; un formato distinto degrada las predicciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bpmatt/wildroot-mail-v1
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5

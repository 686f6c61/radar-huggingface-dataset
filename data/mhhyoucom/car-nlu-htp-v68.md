# mhhyoucom/car-nlu-htp-v68

## Resumen

Car NLU Mini (RoBERTa-L2-H128) HTP v68 INT8 es un modelo de comprensión del lenguaje natural (NLU) en chino diseñado para asistentes de voz en el coche, desarrollado por el usuario de Hugging Face mhhyoucom (李一航, Jason). Resuelve una tarea de clasificación conjunta: identificar la intención del conductor (8 clases) y extraer los slots/entidades asociadas (8 tipos de entidad con etiquetado BIO, 17 etiquetas) en una sola pasada forward.

El modelo se construye a partir de un backbone RoBERTa chino diminuto (`uer/chinese_roberta_L-2_H-128`, 2 capas, dimensión oculta 128, 21.128 tokens de vocabulario) con 3,19 millones de parámetros totales, y se ha ajustado con 9.832 frases sintéticas balanceadas. Su principal valor diferencial es la optimización para despliegue en NPU de Qualcomm: exportación a ONNX estática, cuantización INT8 per-channel con QNN SDK 2.44 y generación de un context binary de 3,25 MB para el Hexagon HTP v68 (Snapdragon 888).

Es relevante porque demuestra una reducción drástica de huella respecto a un BERT-base de 103 MB en el mismo dispositivo, manteniendo el 100 % de precisión en un test set propio de 96 frases, con una latencia media de ~1,0 ms por frase en el DSP, lo que lo hace apto para asistentes de voz embebidos con respuesta en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT/RoBERTa (2 capas, hidden 128, 2 cabezas, intermediate 512) con cabeceras de intención ([CLS]) y de slots (por token) |
| Parametros totales | 3.186.713 (~3,19 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 64 tokens (máximo configurado, tokenización a nivel de carácter) |
| Tipos de cuantizacion | ONNX FP32; INT8 per-channel (pesos 8-bit, activaciones 8-bit, min-max asimétrico con el cuantizador TF) para QNN |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX, context binary de QNN/HTP v68, librería `.so` compilada con NDK |
| Modelo base | uer/chinese_roberta_L-2_H-128 |
| Vocabulario | 21.128 tokens (tokenizer fast compatible con bert-base-chinese) |
| Tarea | Clasificación conjunta de intención + slot filling (BIO) |
| Etiquetas | 8 intenciones, 17 etiquetas BIO (8 entidades) |

## Arquitectura y entrenamiento

El modelo sigue un esquema joint intent-slot sobre un encoder BERT/RoBERTa de dos capas. La salida `last_hidden_state` de dimensión `[1, 64, 128]` alimenta dos cabeceras lineales en paralelo: una `Linear(128→8)` que actúa sobre el token `[CLS]` para predecir la intención, y una `Linear(128→17)` que clasifica cada posición token a token sobre las etiquetas BIO de slots. La tokenización es a nivel de carácter con `is_split_into_words=True` y longitud máxima 64, pensada para найти frases cortas de comandos de voz.

El entrenamiento se realizó desde el backbone `uer/chinese_roberta_L-2_H-128` con un corpus sintético generado por plantilla (`training/gen_data.py`, seed=1234) de 9.832 frases, con muestreo ponderado por frecuencia inversa de la intención para equilibrar clases (por ejemplo, `play_music` aporta 5.129 ejemplos). El autor indica que el modelo se ha iterado para corregir problemas de cobertura en intenciones de dominio (ventanillas, clima, tiempo, limpiaparabrisas), respecto a un BERT-base anterior de ~400 MB. Se documenta una corrección técnica relevante: la máscara de atención constante de BERT (-3,4e38) provocaba un colapso de los slots tras la cuantización INT8, que se resolvió antes de generar el context binary final.

## Capacidades

- Clasificación de intención en 8 categorías: `navigation`, `control_window`, `control_ac`, `play_music`, `weather_query`, `control_wiper`, `phone_call`, `other`.
- Extracción de slots con etiquetado BIO en 8 tipos de entidad: `destination`, `location`, `song`, `artist`, `contact`, `temperature`, `window_position`, `ac_mode`.
- Modelado conjunto de intención y slots en una sola inferencia, lo que reduce latencia y evita errores de coherencia entre ambos objetivos.
- Reconocimiento de comandos sin slots (por ejemplo, "取消导航吧", "打开天窗") mapeados a intención con diccionario de slots vacío.
- Detección de comandos fuera de dominio o charla general mediante la clase `other` (luces, calefacción de asientos, reserva de billetes, etc.).
- Robustez declarada ante entidades no vistas (topónimos, canciones, contactos) y formas coloquiales, con 30 frases de sonda adicionales acertadas.
- No dispone de capacidades generativas, de tool calling, de agentes, multimodales ni de razonamiento multi-paso; su salida es una clasificación discreta.

## Casos de uso

- Reconocimiento de comandos en asistentes de voz embebidos en el coche: el modelo recibe la transcripción ASR a nivel de carácter y devuelve intención más slots en ~1 ms sobre HTP v68, lo que permite encadenar la detección con la ejecución de la acción sin añadir latencia perceptible.
- Control de climatización y ventanillas: el slot `temperature` extrae valores como "24度" y `ac_mode` distingue entre "制冷", "制热", "除雾", "内循环", "外循环" y "自动"; `window_position` resuelve posiciones como "主驾", "副驾驶", "后排左侧" o "全车", incluyendo expresiones coloquiales.
- Navegación por voz: la intención `navigation` con slot `destination` cubre destinos nuevos y coloquiales (por ejemplo "高新区管委会", "北京儿童医院") y distingue cancelaciones o replanificaciones sin slot, lo que facilita la gestión de la máquina de estados del navegador.
- Reproducción musical: `play_music` extrae `song` y `artist` por separado, permitiendo buscar por título, por intérprete o por ambos, y admite peticiones indirectas ("来一首李荣浩的歌").
- Enrutado de consultas meteorológicas y gestión de llamadas: `weather_query` con `location` y `phone_call` con `contact` se usan como primer eslabón para construir la consulta o la llamada a un servicio externo o a la agenda del vehículo.
- Filtro de dominio previo a un modelo mayor: la clase `other` permite descartar comandos fuera del esquema (luces, asientos, reservas) y enrutarlos a otro subsistema, reduciendo el coste de ejecutar un modelo más grande en el dispositivo.
- Despliegue en sistemas Android automotrices con NPU Qualcomm: el context binary de 3,25 MB y la librería `.so` compilada con NDK r27 se integran como servicio HTTP local (`POST /api/nlu`) sobre Snapdragon 888/HTP v68, sin requerir soporte de GPU ni penalización de memoria.

## Benchmarks y rendimiento

| Modelo / entorno | Intent Acc | Slot Exact Match | Slot Token Acc | Tamaño | Latencia por frase |
|---|---|---|---|---|---|
| BERT-base antiguo (SM8350 HTP, línea base) | 50,0 % (48/96) | 58,3 % (56/96) | 84,3 % | 103 MB context | no disponible |
| Car NLU Mini · PyTorch FP32 | 100,0 % (96/96) | 100,0 % (96/96) | 100,0 % | 12,75 MB safetensors | no disponible |
| Car NLU Mini · ONNX FP32 | 100,0 % (96/96) | 100,0 % (96/96) | 100,0 % | 12,71 MB | no disponible |
| Car NLU Mini · HTP v68 INT8 (HTTP API) | 100,0 % (96/96) | 100,0 % (96/96) | 100,0 % (617/617 tokens) | 3,25 MB context binary | media ~1,0 ms; mediana 0,96 ms; máximo 3,3 ms (incluye arranque en frío) |

Tiempos desglosados en HTP v68 (96 frases): tokenización 0,03 ms de media, `graphExecute` 1,07 ms de media (0,96 ms mediana) y total 1,10 ms de media sin contar la red. La sonda de robustez de 30 frases (entidades y comandos fuera de distribución) también obtuvo el 100 % de acierto, aunque el autor no detalla la métrica exacta ni el desglose de errores. El tamaño del test set (96 frases) es pequeño, por lo que los valores de 100 % deben interpretarse con cautela. El autor no proporciona números de MMLU, HumanEval, GSM8K ni benchmarks públicos equivalentes, porque la tarea no es de propósito general.

## Requisitos de hardware

- VRAM / memoria en inferencia: FP32 con pesos safetensors ~12,7 MB; ONNX FP32 ~12,7 MB; INT8 en QNN/HTP v68 ~3,25 MB de context binary. En CPU o GPU el pico de memoria depende del framework y del batch, pero en torno a unos pocos cientos de MB de overhead del runtime más los ~13 MB del modelo en FP32.
- GPU recomendadas: no hay recomendación específica del autor; para fines de desarrollo y pruebas, cualquier GPU con soporte de PyTorch/ONNX Runtime (por ejemplo, RTX 3090, RTX 4090, A100, H100) es sobrada y quedaría limitada por el overhead del runtime, no por la memoria del modelo.
- ¿Cabe en GPU de consumo? Sí, con amplio margen, en cualquier GPU consumer moderna; también en CPU convencional.
- Despliegue objetivo: Qualcomm AI Engine Direct (QAIRT/QNN SDK 2.44.0.260225) con `libQnnHtp.so` y DSP library unsigned para HTP v68; dispositivo de referencia Redmi K40 Pro (Snapdragon 888 / SM8350), compilado con Android NDK r27 (`aarch64-linux-android30-clang++`) y libstdc++ estático.
- Otros runners posibles (indicados por los tags y formatos, no validados en la model card): ONNX Runtime para servidor/escritorio, Transformers con PyTorch para fine-tuning, y Text Embeddings Inference / endpoints de Hugging Face por los tags de compatibilidad declarados.
- Latencia: ~1,0 ms de media por frase en HTP v68 (mediana 0,96 ms, máximo 3,3 ms incluyendo arranque en frío). Throughput no publicado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (tarea NLU car) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Car NLU Mini (este modelo) | 3,19 M | 64 tokens | Intent 100 % y slot exact match 100 % en test propio de 96 frases; ~1 ms en HTP v68 | Apache-2.0 | Hugging Face (mhhyoucom/car-nlu-htp-v68), descargas 0 en el momento de redactar |
| uer/chinese_roberta_L-2_H-128 | ~3,19 M (mismo backbone) | 512 tokens | No entrenado para intención/slots de dominio coche | Apache-2.0 (según el autor del backbone) | Hugging Face |
| BERT-base chino usado en producción anterior | ~102 M | 512 tokens | Intent 50,0 %, slot exact match 58,3 % en el mismo test set | No especificado en la ficha | No disponible |
| Otros modelos NLU vehicular chino ligeros | No disponible | No disponible | No disponible | No disponible | No disponible |

Comparativa limitada: el autor solo publica la comparación frente a su propio baseline anterior (un BERT-base en el mismo dispositivo). No hay datos frente a Whisper-based NLU, modelos de alineación de comandos ni LLMs pequeños de la misma categoría.

## Limitaciones y advertencias

- Sesgo y cobertura: el modelo se ha entrenado con datos sintéticos generados por plantilla (9.832 frases) y evaluado con un test set propio de 96 frases de diseño similar, por lo que la precisión de 100 % no garantiza generalización a dominios abiertos ni a dialectos o formas muy coloquiales no vistas.
- Riesgo de alucinación: alto en el sentido de que siempre devoverá una de las 8 intenciones aunque la entrada no pertenezca a ninguna; la clase `other` mitiga el problema pero no lo elimina.
- Cobertura de slots limitada a 8 entidades y 17 etiquetas BIO; cualquier entidad fuera de esa taxonomía se perderá o se integrará en un slot erróneo.
- Contexto máximo de 64 tokens, adecuado para comandos cortos pero insuficiente para interacciones multi-turno o frases largas; no mantiene estado de conversación.
- Idioma: solo chino, tokenización a nivel de carácter. No se ha validado en mezcla de idiomas, pinyin ni caracteres especiales.
- Requisito de plataforma para el formato cuantizado: el context binary y la `.so` dependen de QNN SDK 2.44 y del HTP v68; en otros NPU o versiones del SDK será necesario recompilar y recalibrar.
- Licencia Apache-2.0 permite uso comercial y modificación, con la obligación habitual de conservar avisos de licencia y patentes; no se documentan excepciones adicionales.
- Madurez y mantenimiento: el repositorio tiene 0 descargas y 0 likes en el momento de publicación; la documentación en inglés es parcial (la model card está en chino), y no hay garantía de soporte a largo plazo ni de actualizaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mhhyoucom/car-nlu-htp-v68
- Perfil del autor: https://huggingface.co/mhhyoucom
- Modelo base: https://huggingface.co/uer/chinese_roberta_L-2_H-128
- Repositorio de Hugging Face Transformers (formato de carga): https://github.com/huggingface/transformers
- ONNX Runtime: https://onnxruntime.ai/
- Qualcomm AI Engine Direct (QAIRT / QNN SDK): https://www.qualcomm.com/developer/software/qualcomm-ai-engine-direct-sdk
- Android NDK: https://developer.android.com/ndk

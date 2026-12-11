# MostLime/keylime-m1

## Resumen

Keylime m1 es un modelo de lenguaje autocorrectivo de 34 millones de parámetros desarrollado por MostLime (Mostlime12195) para funcionar en el dispositivo, integrado en el teclado Keylime para Android y en la aplicación Keylime para macOS. Se distribuye exclusivamente en formato ORT preoptimizado de onnxruntime, con pesos en int8 y un vocabulario SentencePiece de 16.384 tokens. Su función es la de modelo "ahorrador de batería" dentro del ecosistema Keylime: puntuar y corregir candidatos de palabras mientras el usuario escribe, sin depender de la nube.

El modelo es un decoder autorregresivo de 384 dimensiones de embedding, 2 cabezas KV con dimensión de cabeza 64 y un kernel de convolución corta de 7, lo que lo sitúa en la familia de arquitecturas híbridas atención-convolución para secuencias cortas. Cada grafo exportado es un decoder de un solo paso que recibe y devuelve el estado de caché KV (k0–k4, v0–v4) y el estado de convolución corta (c0–c8), de modo que el teclado reutiliza el contexto izquierdo compartido y solo puntúa las palabras candidatas.

Se trata de una versión de vista previa (preview) publicada explícitamente para recoger opiniones y datos sobre su calidad; el propio autor advierte de que puede ser inconsistente o cometer errores. Es relevante ahora porque ejemplifica el despliegue de modelos generativos pequeños en entornos de bajos recursos (teclados móviles) con licencia permisiva CC BY 4.0, aunque su adopción está ligada a las aplicaciones propietarias de MostLime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder autorregresivo con atención KV (2 cabezas, head_dim 64) y convolución corta (kernel 7); grafo de un solo paso con estado |
| Parametros totales | 34.279.552 (34M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo opera sobre contexto izquierdo compartido y candidatos; no se especifica ventana) |
| Tipos de cuantizacion | int8 (pesos); formatos ORT preoptimizados |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ORT (onnxruntime preoptimizado): `lm_block4.step.int8.ort` y `lm_block4.step.int8t.ort`; vocabulario `vocab.json` |

## Arquitectura y entrenamiento

La arquitectura es un decoder autorregresivo de 34M parámetros con d_model 384, vocabulario de 16.384 tokens SentencePiece, 2 cabezas KV con head_dim 64 y un kernel de convolución corta de 7. Los grafos exportados son decoders de un solo paso: cada llamada recibe como entradas el caché KV (k0 a k4, v0 a v4) y el estado de convolución (c0 a c8), y los devuelve como salidas, permitiendo que el teclado reutilice el contexto izquierdo y puntúe únicamente las palabras candidatas. El repositorio incluye dos variantes del grafo: `lm_block4.step.int8.ort` (grafo de paso por lotes de candidatos) y `lm_block4.step.int8t.ort` (grafo de paso en árbol, que puntúa todos los candidatos de una palabra en una sola llamada).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; el repositorio no contiene código ni datos de entrenamiento, solo los pesos exportados y el vocabulario. El autor menciona un programa opcional de compartición de datos de tecleo para futuros entrenamientos, pero no detalla el proceso de entrenamiento de m1. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal más allá del diseño de grafos con estado.

## Capacidades

- Autocorrección de texto en inglés sobre contexto izquierdo, puntuando candidatos de palabras.
- Puntuación por lotes de candidatos (grafo `step`) y puntuación en árbol de todos los candidatos de una palabra en una sola llamada (grafo `step.int8t`).
- Inferencia en el dispositivo mediante onnxruntime en formato ORT preoptimizado, orientada a bajo consumo (modelo "battery-saver").
- Funcionamiento con estado persistente: reutilización de caché KV y estado de convolución entre pasos.
- Modelo de una sola lengua (inglés); no se documentan capacidades multilingües.
- No se documentan tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Autocorrección en teclados móviles: el teclado Keylime para Android descarga los ficheros ORT al primer arranque y usa m1 como modelo de bajo consumo para corregir palabras mientras el usuario escribe, reutilizando el contexto izquierdo compartido.
- Integración en aplicaciones de escritorio macOS: la app Keylime para macOS emplea el mismo manifiesto y grafos para ofrecer corrección local sin conexión.
- Puntuación de candidatos en tiempo real: el grafo en árbol (`step.int8t`) permite evaluar todos los candidatos de una palabra en una sola llamada, adecuado para interfaces de escritura con latencia estricta.
- Despliegue en dispositivos de gama baja: con 34M parámetros en int8 y un repositorio de 0,1 GB, el modelo cabe en memoria de móviles y portátiles sin GPU dedicada.
- Investigación sobre modelos generativos pequeños en el dispositivo: sirve como referencia para estudiar arquitecturas híbridas atención-convolución con estado y su exportación a ORT.
- Prototipado de correctores locales con licencia permisiva: al ser CC BY 4.0, puede reutilizarse en proyectos que requieran atribución, siempre que se respete la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; los pesos int8 ocupan aproximadamente 42 MB por grafo (42.312.320 y 42.342.088 bytes respectivamente), más el vocabulario de unos 340 KB.
- GPU recomendadas: no se especifican; el modelo está diseñado para CPU en dispositivos móviles y de escritorio mediante onnxruntime.
- Cabe en GPU de consumo: sí, por tamaño, aunque el objetivo declarado es la inferencia en el dispositivo sin GPU.
- Opciones de despliegue: onnxruntime en formato ORT preoptimizado; las aplicaciones Keylime para Android y macOS descargan los ficheros automáticamente. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de autocorrección en el dispositivo ni benchmarks que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Modelo en vista previa: el autor advierte de que puede ser inconsistente, irregular o cometer errores evidentes.
- Solo inglés; no se documenta soporte de otros idiomas.
- No se especifica la longitud de contexto ni el comportamiento fuera de secuencias cortas de tecleo.
- Sin datos de entrenamiento ni benchmarks publicados, lo que impide evaluar sesgos y calidad de forma independiente.
- El programa opcional de compartición de datos envía todos los datos de tecleo, incluidos los mensajes; el propio autor recomienda no optar por él si importa la privacidad.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero no se documentan restricciones adicionales ni garantías.
- El repositorio no incluye código ni datos, solo pesos y vocabulario; la integración depende de las aplicaciones de MostLime y del manifiesto alojado externamente.
- No dispone de tokens de estilo para controlar el nivel de autocorrección (a diferencia del modelo posterior m2).

## Enlaces

- Hugging Face: https://huggingface.co/MostLime/keylime-m1
- Manifiesto: https://autocorrect.mostlime.hackclub.app/autocorrect-android/manifest.json
- Repositorio de modelos: https://github.com/Mostlime12195/keylime-models
- App macOS: https://github.com/Mostlime12195/keylime-mac
- Teclado Android: https://github.com/Mostlime12195/keylime-android

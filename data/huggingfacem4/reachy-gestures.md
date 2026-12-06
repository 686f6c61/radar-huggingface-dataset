# HuggingFaceM4/reachy-gestures

## Resumen

Reachy Mini gesture model es un clasificador de texto multilingüe de pequeño tamaño desarrollado por HuggingFaceM4 para dotar de expresividad gestual al robot Reachy Mini. El modelo recibe una frase (ya sea lo que el robot va a decir o lo que acaba de escuchar) y predice cuál de los gestos grabados del robot debe reproducirse, o ninguno si la frase no tiene carga emocional suficiente. Resuelve un problema muy concreto: decidir la reacción corporal del robot en menos de 100 ms sobre el hardware limitado del propio robot (Raspberry Pi CM4), sin añadir latencia a la conversación ni requerir una llamada adicional al LLM.

Arquitectónicamente es un encoder MiniLM-L12 multilingüe (118 millones de parámetros) destilado desde `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`, al que se le añaden dos cabezas lineales de clasificación: una para frases emitidas (`say`, 22 gestos) y otra para frases escuchadas (`react`, 15 gestos), más la clase `none`. El modelo se distribuye cuantizado a int8 en formato ONNX (118 MB), lo que lo hace viable en CPU de un solo hilo.

Su relevancia actual radica en que ejemplifica el patrón de "modelo pequeño especializado en el borde" para robótica social: en lugar de delegar la decisión gestual al LLM generativo, se entrena un clasificador ligero y determinista que se ejecuta localmente con latencia acotada y coste despreciable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer MiniLM-L12 multilingüe con dos capas lineales de salida (cabezas `say` y `react`) |
| Parametros totales | 117.653.760 (118M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens (se conservan los últimos 64 de cada turno) |
| Tipos de cuantizacion | int8 (fichero distribuido `model_qint8.onnx`, 118 MB) |
| Idiomas soportados | Entrenado en 15 idiomas (en, es, fr, de, it, pt, nl, pl, ru, tr, ar, hi, zh, ja, ko), probado en más de 20 |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8) y safetensors; cabezas en `gesture_heads.npz`, etiquetas en `gesture_labels.json`, tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo parte del encoder `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`, un transformer de 12 capas y 118M de parámetros entrenado originalmente para generar embeddings de frases multilingües. Sobre ese encoder congelado o ajustado se añaden dos capas lineales independientes que puntúan las clases gestuales: una para lo que el robot dice (22 gestos) y otra para lo que escucha (15 gestos), más la clase `none` en ambos casos. La separación de cabezas responde a una decisión de diseño explícita: la reacción correcta depende de quién habla. Si el usuario dice "mi perro murió", el robot debe mostrar tristeza, no celebrar haber comprendido.

El pipeline de inferencia es deliberadamente simple: tokenización con el tokenizer del modelo base, truncado conservando los últimos 64 tokens (para reaccionar a cómo termina la frase), mean-pooling de los embeddings de token, normalización L2, y una multiplicación por las cabezas lineales con un factor de escala de 10 sobre el embedding. La decisión final aplica un umbral de probabilidad configurable sobre la clase más probable excluyendo `none`; si no se alcanza, no se reproduce gesto. El modelo se entrenó mediante destilación sobre un dataset propio (`HuggingFaceM4/reachy-gestures-data`), aunque la model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset.

La innovación técnica destacable no está en la arquitectura, sino en el despliegue: cuantización int8 y ejecución en ONNX Runtime con `CPUExecutionProvider` y un solo hilo, logrando 62 ms de mediana para turnos escuchados y 97 ms para frases dichas sobre el CM4 del robot. Eso permite arrancar el gesto junto con el audio de la frase, sin latencia perceptible.

## Capacidades

- Clasificación de texto en 22 gestos para frases emitidas por el robot (`say`) y 15 gestos para frases escuchadas (`react`), más la clase `none`.
- Multilingüe real: entrenado en 15 idiomas y probado en más de 20, incluyendo frases en español, alemán, chino, francés, inglés, entre otros.
- Detección de carga emocional y pragmática: éxito, tristeza, gratitud, sorpresa, incertidumbre, miedo, irritación, risa, bienvenida.
- Umbral de probabilidad configurable que permite ajustar la expresividad del robot (umbral bajo = más gestos; umbral alto = robot más sobrio).
- Inferencia de baja latencia en CPU de un solo hilo, apta para ejecución en el propio robot.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es un clasificador, no un modelo generativo.
- No tiene modo thinking, visión ni audio.

## Casos de uso

- Expresividad gestual en robótica social: el modelo se invoca en cada turno de conversación de Reachy Mini para seleccionar el gesto que acompaña a la frase, sincronizando el movimiento con el audio sin añadir latencia perceptible.
- Reacción empática a lo que dice el usuario: al escuchar "mi perro murió ayer", la cabeza `react` selecciona `downcast1`, evitando que el robot celebre haber comprendido el mensaje. Es el caso de uso central del modelo.
- Atención al cliente con robots de recepción: en un robot de acogida, la cabeza `say` puede elegir `welcoming2` al saludar y `grateful1` al despedirse, aportando naturalidad a interacciones multi-turno.
- Investigación en interacción humano-robot (HRI): sirve como componente desacoplado y reproducible para estudiar cómo la expresividad gestual afecta la percepción del usuario, al ser un clasificador determinista y fácil de instrumentar.
- Prototipado rápido de comportamientos expresivos: al ser un ONNX de 118 MB ejecutable en CPU, se puede integrar en simuladores (MuJoCo) y en el robot real con el mismo binario, sin GPU.
- Filtrado de gestos en pipelines de diálogo: colocado entre el LLM y el motor de animación, decide si una frase merece gesto o no (clase `none`), evitando que el robot gesticule en frases neutras como "el tren sale a las 18:40".
- Localización multilingüe de un mismo robot: al cubrir 15 idiomas de entrenamiento y más de 20 en prueba, permite desplegar el mismo robot expresivo en mercados distintos sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de latencia en el hardware objetivo:

| Métrica | Valor |
|---|---|
| Latencia mediana, turnos escuchados (CM4, 1 hilo) | 62 ms |
| Latencia mediana, frases dichas (CM4, 1 hilo) | 97 ms |
| Tamaño del fichero ONNX int8 | 118 MB |

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para CPU. En GPU ocuparía menos de 1 GB en int8.
- Hardware objetivo: Raspberry Pi CM4 del Reachy Mini, un solo hilo de CPU, con latencias de 62-97 ms.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU de portátil.
- Despliegue: ONNX Runtime con `CPUExecutionProvider` (recomendado y documentado), o cualquier runtime compatible con ONNX. No requiere vLLM, TGI ni llama.cpp.
- Throughput: no reportado explícitamente, pero con latencias de decenas de milisegundos por frase es adecuado para conversación en tiempo real turno a turno.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Reachy Mini gesture model | 118M | 64 tokens | Clasificación de gestos | Apache 2.0 | Hugging Face (ONNX int8) |
| sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 | 118M | 128 tokens aprox. | Embeddings de frases | Apache 2.0 | Hugging Face |
| Clasificadores de emoción tipo GoEmotions (BERT base) | ~110M | 512 tokens | Clasificación de emociones | Varía | Hugging Face |

La comparación directa es limitada porque no existen muchos clasificadores públicos específicos de gestos para robótica. Frente al modelo base de embeddings, Reachy gestures añade cabezas supervisadas y un formato ONNX int8 listo para el borde; frente a clasificadores de emoción genéricos, su salida está alineada con el vocabulario gestual concreto del robot y separa emisor de receptor.

## Limitaciones y advertencias

- Es un clasificador cerrado: solo puede devolver una de las etiquetas gestuales predefinidas o `none`; no genera texto ni razona.
- Ventana de contexto muy corta (64 tokens): pierde información de frases largas y solo reacciona a su tramo final.
- Riesgo de clasificación errónea en frases ambiguas, irónicas o con carga emocional mixta; el umbral es el principal mecanismo de control, pero no elimina el error.
- Posibles sesgos culturales y lingüísticos heredados del dataset de destilación y del modelo base; el rendimiento puede degradarse en idiomas o variantes poco representadas.
- La model card no documenta el volumen ni la composición del dataset de entrenamiento, lo que dificulta evaluar cobertura y sesgos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo está diseñado específicamente para el vocabulario gestual de Reachy Mini; reutilizarlo en otro robot requiere reentrenar las cabezas.
- No apto para decisiones sensibles: predecir tristeza o miedo a partir de texto no equivale a detectar el estado emocional real de una persona.
- En producción conviene monitorizar la tasa de gestos `none` y la distribución de clases para detectar deriva respecto al umbral configurado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HuggingFaceM4/reachy-gestures
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceM4/reachy-gestures-data
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- Organización HuggingFaceM4: https://huggingface.co/HuggingFaceM4

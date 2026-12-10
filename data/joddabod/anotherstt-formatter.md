# joddabod/anotherstt-formatter

## Resumen

anotherstt formatter es un ajuste fino (fine-tune) del modelo Qwen3-1.7B de Alibaba Qwen, desarrollado por el usuario joddabod, cuyo objetivo es convertir una transcripción cruda de voz a texto (speech-to-text) en el texto limpio que el usuario realmente pretendía escribir. No es un modelo de dictado: es la capa de postprocesado que elimina muletillas y tartamudeos, aplica correcciones habladas del tipo "a las 6, no, espera, a las 6:30", arregla puntuación y mayúsculas, normaliza números, horas y correos electrónicos, e introduce viñetas, listas numeradas y párrafos cuando el hablante los dicta explícitamente.

El modelo forma parte de another-stt, un teclado de dictado gratuito y totalmente offline para Android y Linux, y está diseñado para ejecutarse en un teléfono. Con 1.720.574.976 parámetros en safetensors (1,7 mil millones), se distribuye principalmente en formato GGUF de 4 bits (Q4_K_M, 1,1 GB) para llama.cpp, lo que permite inferencia local en hardware móvil sin conexión a red.

Su relevancia actual radica en dos decisiones de diseño poco habituales: por un lado, se entrena sobre salidas reales de un reconocedor (Parakeet TDT 0.6B v2) en lugar de transcripciones ideales, de modo que aprende a lidiar con números en dígitos, mayúsculas espurias y palabras mal oídas; por otro, se puede ejecutar bajo una gramática derivada de la propia transcripción que restringe la salida a las palabras del hablante, lo que reduce drásticamente el riesgo de invención y permite usar el dictado sin revisar el resultado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), fine-tune completo con capas de embedding y salida congeladas |
| Parámetros totales | 1.720.574.976 (1,7 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen3-1.7B, sin confirmar) |
| Tipos de cuantización | Q4_K_M (GGUF, 1,1 GB); el repo base admite otras cuantizaciones de llama.cpp, no confirmadas para este fine-tune |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`formatter-q4_k_m.gguf`); safetensors disponibles en el repo (2,2 GB de tamaño total) |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo de Qwen3-1.7B, un transformer decoder-only, en el que se congelaron las capas de embedding y de salida durante el entrenamiento. El ajuste se realizó sobre aproximadamente 1.600 pares de dictado escritos a mano. Para que el modelo viera distribuciones realistas, cada entrada se sintetizó con el TTS Kokoro y se transcribió con Parakeet TDT 0.6B v2, de modo que el corpus de entrenamiento contiene números en dígitos, mayúsculas sueltas en las juntas entre fragmentos de audio y palabras mal reconocidas. Otros 2.000 ejemplos adicionales encadenan de 2 a 4 pares en un único dictado largo, reflejando el hecho de que un dictado real acumula varias correcciones a la vez.

El formato de prompt es la plantilla de chat de Qwen3 con el modo de razonamiento desactivado: un mensaje de sistema "Clean up this dictation.", el transcript del usuario y un turno de asistente con etiquetas think vacías. Se recomienda decodificación greedy y la generación termina en `<|im_end|>`. La innovación técnica principal no está en la arquitectura sino en el uso: el modelo puede ejecutarse bajo una gramática construida a partir de cada transcripción (generada por `constrain.py` de another-stt y pasada a llama.cpp mediante `--grammar` o el campo `grammar` del servidor), que solo permite escribir las palabras del hablante en orden, puntuación y números realmente pronunciados. Además, como la salida copia en gran medida la entrada, la técnica de prompt lookup (borrador de los siguientes tokens a partir del transcript y verificación en un solo lote) alcanza unos tres tokens por llamada al modelo en lugar de uno, y el transcript puede alimentarse por fragmentos mientras el usuario sigue hablando.

## Capacidades

- Limpieza de dictado: eliminación de muletillas y tartamudeos, aplicación de correcciones habladas ("scratch that", "a las 6, no, a las 6:30") y normalización de puntuación y mayúsculas.
- Normalización de entidades habladas: números, importes monetarios, horas y direcciones de correo electrónico en su forma convencional.
- Estructuración de texto: inserción de viñetas, listas numeradas y párrafos cuando el hablante los dicta de forma explícita.
- Modo no agéntico: nunca responde ni actúa sobre lo dictado; un prompt dirigido a un asistente sale como el mismo prompt limpio.
- Ejecución restringida por gramática: bajo la restricción léxica no puede inventar, sustituir ni reordenar palabras, ni alterar números.
- Inferencia en dispositivo: pensado para ejecutarse en un teléfono mediante llama.cpp con cuantización Q4_K_M.
- Soporte multilingüe: no disponible (solo inglés).
- Tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponibles; el modo de razonamiento de Qwen3 se desactiva en el prompt.
- Visión y audio: no disponibles.

## Casos de uso

- Dictado en movilidad con teclado offline: el modelo actúa como capa final de un teclado de dictado en Android o Linux, limpiando la salida de Parakeet antes de insertarla en el campo de texto, sin conexión y con un GGUF de 1,1 GB que cabe en un teléfono.
- Mensajería y correo electrónico dictados: convierte "reunión el jueves a las diez y media, no, a las once" en "Reunión el jueves a las 11:00", aplicando la corrección hablada y la normalización horaria.
- Creación de listas de la compra o de tareas: a partir de un dictado continuo genera listas con viñetas ("Lista de la compra: huevos, leche, pan..."), útil en asistentes de notas o aplicaciones de productividad personal.
- Notas de reunión rápidas: con ejemplos de entrenamiento que encadenan varias correcciones en un solo dictado largo, maneja intervenciones con múltiples arreglos acumulados y produce párrafos legibles.
- Transcripción de mensajes con cifras: normaliza importes ("doscientos cuarenta y cinco dólares" a "$245") y correos dictados, adecuado para CRM o herramientas de facturación por voz.
- Dictado con garantía de fidelidad: en flujos donde el texto se envía sin revisión, la ejecución bajo gramática restringe la salida a las palabras del hablante, lo que permite usar el dictado en entornos con requisitos de exactitud (registro de incidencias, partes de trabajo).
- Preprocesado en pipelines de STT: puede insertarse como etapa de postproceso entre un reconocedor (Parakeet, Whisper) y un sistema downstream que espere texto limpio y estructurado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB con la cuantización Q4_K_M en llama.cpp; en FP16 el modelo de 1,7 B requeriría del orden de 3,5 GB, aunque no se confirma que se distribuyan pesos en ese formato.
- GPU recomendadas: el modelo está pensado para ejecución en CPU móvil; en GPU, cualquier tarjeta con más de 2 GB de VRAM puede alojar la versión Q4_K_M, incluidas GTX 1650, RTX 3050 y superiores.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna con la cuantización de 4 bits; también en CPU de teléfono.
- Opciones de despliegue: llama.cpp (CLI y servidor con `--grammar` o el campo `grammar`), y por extensión los runners compatibles con GGUF; no se confirman otras integraciones (vLLM, TGI, Ollama) en la información disponible.
- Latencia y throughput: no se publican cifras absolutas; el autor indica que el uso de prompt lookup con la gramática alcanza unos tres tokens por llamada al modelo en lugar de uno, lo que acelera la generación en dispositivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anotherstt formatter | 1,7 B | no disponible | Limpieza de dictado (inglés) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,7 B | no disponible | Generación de texto general | Apache 2.0 | safetensors y GGUF en Hugging Face |
| Modelos de postproceso de STT genéricos | no disponible | no disponible | Limpieza de transcripciones | variable | no disponible |

La comparación directa con alternativas especializadas en limpieza de dictado no está disponible en la información proporcionada. El modelo base Qwen3-1.7B es la referencia natural: comparte arquitectura, tamaño y licencia, pero no está especializado en dictado ni incorpora el formato de prompt ni el modo de ejecución bajo gramática de este fine-tune.

## Limitaciones y advertencias

- Solo inglés: no procesa dictado en castellano ni en otros idiomas.
- No corrige palabras mal oídas por el reconocedor: bajo la restricción de gramática mantiene lo transcrito; la aplicación resuelve términos conocidos con un diccionario personal antes de invocar el formateador.
- Puede omitir ocasionalmente palabras cortas.
- Las correcciones que exigen reordenar palabras ("gira a la izquierda en el semáforo, no, a la derecha") no pueden aplicarse bajo la restricción de gramática.
- Riesgo de alucinación reducido pero no nulo fuera del modo con gramática; el autor recomienda decodificación greedy y el uso de la restricción léxica para dictado sin revisión.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución; conviene conservar el aviso de licencia y verificar las obligaciones heredadas de Qwen3-1.7B.
- Para producción: el modelo está entrenado con un prompt exacto (plantilla de chat Qwen3, razonamiento desactivado); desviarse del formato puede degradar la calidad. El corpus de entrenamiento es pequeño (unos 1.600 pares más 2.000 encadenados), por lo que la cobertura de dominios es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joddabod/anotherstt-formatter
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Proyecto another-stt (teclado de dictado offline, incluye `constrain.py`): no disponible en la información proporcionada
- Reconocedor Parakeet TDT 0.6B v2: no disponible en la información proporcionada
- TTS Kokoro: no disponible en la información proporcionada
- llama.cpp (soporte GGUF y `--grammar`): no disponible en la información proporcionada

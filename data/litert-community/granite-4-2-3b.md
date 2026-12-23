# litert-community/granite-4.2-3b

## Resumen

Granite 4.2-3B es un modelo de lenguaje compacto de tipo denso (3,66B parámetros, 40 capas, hidden size 2560, GQA 40:8, embeddings no atados y vocabulario de 100k) desarrollado por IBM y publicado en agosto de 2026. Está orientado a razonamiento explícito: el modelo resuelve problemas dentro de etiquetas think antes de emitir la respuesta final, y permite configurar un presupuesto de pensamiento.

Esta ficha corresponde a la conversión de `ibm-granite/granite-4.2-3b` al formato LiteRT-LM (`.litertlm`) realizada por la comunidad `litert-community`, pensada para inferencia on-device y en el borde con el runtime LiteRT-LM de Google. Se distribuyen tres variantes cuantizadas (int4, int8 y una variante int4 compilada para GPU) que ocupan entre 2,19 GB y 3,76 GB, lo que permite ejecutar el modelo en móviles Android, portátiles Mac y PC con GPU de consumo.

Su relevancia actual radica en que demuestra que un modelo de razonamiento de 3,66B puede ejecutarse íntegramente en dispositivo con latencias de cientos de milisegundos hasta la primera token y decenas de tokens por segundo, sin depender de la nube, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con GQA (40:8), 40 capas, hidden 2560, embeddings no atados |
| Parametros totales | 3,66B |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 blockwise-32 + OCTAV en lineales con embedding int8; int8 dinámico en lineales y embedding; int4 (una escala por cada 32 pesos) en lineales y cabeza de salida con embedding int8 para la variante GPU |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); modelo base en safetensors en `ibm-granite/granite-4.2-3b` |

## Arquitectura y entrenamiento

Granite 4.2-3B es un transformer denso de 3,66B parámetros con 40 capas, dimensión oculta de 2560, atención con grouped-query attention en proporción 40:8, embeddings no atados y un vocabulario de 100.000 tokens. No es un modelo MoE: todos los parámetros se activan en cada token, lo que simplifica el despliegue en dispositivo frente a alternativas dispersas.

El modelo incorpora razonamiento explícito mediante etiquetas think: el prompt de generación prellena la etiqueta de apertura, igual que la plantilla de chat original de IBM, y los bundles LiteRT-LM declaran un canal `thought` en los metadatos para que el runtime separe el razonamiento de la respuesta y respete un presupuesto de pensamiento. Los datos concretos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La conversión a LiteRT-LM no modifica pesos ni tokenizador respecto al modelo base, solo el formato y la receta de cuantización.

## Capacidades

- Generación de texto y razonamiento paso a paso mediante etiquetas think, con presupuesto de pensamiento configurable.
- Razonamiento matemático: la variante int8 obtiene 90/100 en GSM8K y la int4 80/100, ambas medidas en CPU con LiteRT-LM 0.16.1.
- Conversación multi-turno: se verificó correctamente en chats de tres turnos con pensamiento activado en Mac GPU, Galaxy S26 GPU y Linux CPU.
- Recuperación de información en prompts largos: en pruebas con prompts de 1.539 tokens el modelo localiza hechos correctamente; en Mac y PC la variante GPU copió correctamente números largos de prompts de 2.300 a 3.600 tokens, donde las otras dos variantes fallaron con la configuración por defecto.
- Ejecución on-device en GPU y CPU mediante LiteRT-LM, con delegación completa de operaciones (1.783 ops delegadas en Galaxy S26).
- Capacidades de tool calling, agentes, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente de razonamiento en móvil sin conexión: la variante int4 (2,19 GB) se ejecuta en un Galaxy S26 con GPU a 15,6 tok/s de decodificación y 940 ms hasta la primera token, lo que permite asistentes locales con razonamiento explícito sin enviar datos a la nube.
- Resolución de problemas matemáticos en el dispositivo: con la variante int8 (3,76 GB) y 90/100 en GSM8K, es adecuado para aplicaciones educativas que necesitan mostrar el razonamiento paso a paso mediante el canal `thought`.
- Procesamiento de documentos largos en portátil: en un Mac Studio M4 Max la variante int4 alcanza 85,5 tok/s de decodificación y 1.240 tok/s de prefill, suficiente para extraer hechos de prompts de miles de tokens en herramientas de escritorio.
- Chat multi-turno en aplicaciones de escritorio Windows: la variante GPU funciona en un portátil con GeForce RTX 5080 Laptop GPU con 8/8 aciertos en preguntas cortas y copia correcta de números largos en prompts de 2.300 a 3.600 tokens.
- Demostración web con WebGPU: el demo oficial de LiteRT-LM carga la variante int4 (2,19 GB) y ejecuta el modelo en el navegador, útil para prototipos y evaluación rápida sin instalación.
- Asistente de razonamiento en dispositivos Linux x86-64 sin GPU: la variante GPU funciona en CPU con 4 hilos (8/8 aciertos en preguntas cortas con LiteRT-LM 0.20.0 y 0.20.1), adecuada para entornos embebidos o servidores ligeros.
- Integración en pipelines de borde con presupuesto de cómputo: el canal `thought` y el presupuesto de pensamiento permiten acotar el número de tokens de razonamiento según la latencia objetivo, algo útil en aplicaciones en tiempo real.

## Benchmarks y rendimiento

| Prueba | int4 | int8 | int4 GPU |
|---|---|---|---|
| GSM8K (CPU, LiteRT-LM 0.16.1) | 80/100 | 90/100 | no comparado |
| Preguntas cortas, Mac Studio M4 Max GPU | 8/8 | no disponible | 7/8 |
| Preguntas cortas, PC con RTX 5080 Laptop GPU | 8/8 | no disponible | 8/8 |
| Preguntas cortas, Galaxy S26 GPU | 8/8 | no disponible | 8/8 |
| Preguntas cortas, Linux x86-64 CPU (0.20.0/0.20.1) | no ejecutado | no disponible | 8/8 |
| Preguntas cortas, Linux x86-64 CPU (0.21.0) | 8/8 | no disponible | 7/8 |
| Prompt largo (1.539 tokens) | correcto | no disponible | correcto |

Los dos fallos corresponden a la misma pregunta (qué es mayor, 0,9 o 0,11), en la que el razonamiento seguía abierto al alcanzar 1.024 tokens de salida.

Rendimiento medido en dispositivo (edge-compat, LiteRT-LM 0.16.0):

| Dispositivo | Variante | Backend | Decode | Prefill | TTFT |
|---|---|---|---|---|---|
| Galaxy S26 | int4 | GPU | 15,6 tok/s | 235 tok/s | 940 ms |
| Galaxy S26 | int4 | CPU | 9,8 tok/s | 22 tok/s | 9,28 s |
| Galaxy S26 | int8 | GPU | 9,2 tok/s | 241 tok/s | 960 ms |
| Galaxy S26 | int8 | CPU | 7,0 tok/s | 51 tok/s | 4,20 s |
| Mac Studio M4 Max | int4 | GPU | 85,5 tok/s | 1.240 tok/s | 237 ms |
| Mac Studio M4 Max | int8 | GPU | 70,7 tok/s | 1.208 tok/s | 244 ms |

## Requisitos de hardware

- VRAM/RAM necesaria: 2,19 GB para la variante int4, 2,20 GB para la variante int4 GPU y 3,76 GB para la int8 (según el tamaño de los ficheros).
- GPU verificadas: Mac Studio M4 Max (GPU), Galaxy S26 con Snapdragon SM8850 (GPU), PC Windows con GeForce RTX 5080 Laptop GPU y CPU x86-64 Linux con 4 hilos.
- Cabe en GPU de consumo: sí, en portátiles con GPU dedicada como la RTX 5080 Laptop y en Apple Silicon; en móviles de gama alta con GPU Snapdragon.
- Opciones de despliegue: LiteRT-LM (obligatorio, versión 0.16 o superior para int4/int8 y 0.20.0 o superior para la variante GPU); demo web con WebGPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; en Mac Studio M4 Max GPU la variante int4 alcanza 85,5 tok/s de decodificación y 237 ms de TTFT; en Galaxy S26 GPU, 15,6 tok/s y 940 ms.
- Advertencia de versión: en GPU Android no usar LiteRT-LM 0.18.0 ni 0.18.1 con las variantes int4 e int8, ya que pueden provocar fallos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato on-device | Disponibilidad |
|---|---|---|---|---|---|
| Granite 4.2-3B (LiteRT-LM) | 3,66B denso | no disponible | Apache 2.0 | `.litertlm` (int4, int8, int4 GPU) | Hugging Face, demo web |
| Granite 4.2-3B (base IBM) | 3,66B denso | no disponible | Apache 2.0 | safetensors | Hugging Face |
| Otros modelos de 3B en LiteRT-LM | no disponible | no disponible | no disponible | `.litertlm` | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Riesgo de alucinación: no se han publicado evaluaciones específicas de alucinación; los fallos observados en preguntas cortas (comparación 0,9 frente a 0,11) se debieron a que el razonamiento no terminó dentro de 1.024 tokens de salida.
- Presupuesto de pensamiento: con el pensamiento activado por defecto, algunas preguntas requieren más de 1.024 tokens de razonamiento; conviene ajustar el presupuesto según la tarea.
- Compatibilidad de runtime: las variantes int4 e int8 requieren LiteRT-LM 0.16 o superior; la variante GPU requiere 0.20.0 o superior. En GPU Android, las versiones 0.18.0 y 0.18.1 pueden provocar fallos con int4 e int8.
- Diferencias de precisión: la variante int4 obtiene 80/100 en GSM8K frente a 90/100 de la int8; para tareas matemáticas se recomienda la int8 si el dispositivo soporta 3,76 GB.
- Copia de números largos: en prompts de 2.300 a 3.600 tokens, las variantes int4 e int8 no copiaron correctamente números largos con la configuración por defecto en Mac y PC, mientras que la variante GPU sí lo hizo.
- Idiomas soportados: no disponible; no se puede garantizar un rendimiento multilingüe más allá de lo que indique la model card del modelo base.
- Longitud de contexto: no disponible en la información proporcionada; las pruebas se limitaron a prompts de hasta 3.600 tokens.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los términos del modelo base de IBM y del runtime LiteRT-LM.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/litert-community/granite-4.2-3b
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web de chat: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/granite-4.2-3b
- Registro de mediciones edge-compat (int4): https://github.com/john-rocky/edge-compat/blob/main/cards/granite-4.2-3b-int4/CARD.md
- Registro de mediciones edge-compat (int8): https://github.com/john-rocky/edge-compat/blob/main/cards/granite-4.2-3b-int8/CARD.md

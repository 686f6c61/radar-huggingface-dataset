# litert-community/Ternary-Bonsai-2-2B

## Resumen

Ternary-Bonsai-2-2B es la conversión al formato LiteRT-LM del modelo Bonsai 2 de Prism ML en su variante ternaria de 2.000 millones de parámetros, publicada por la comunidad litert-community para su ejecución en dispositivos (on-device). El modelo es multimodal de tipo image-text-to-text: recibe una imagen y texto y devuelve texto, y está pensado para inferencia local en Android y en equipos de escritorio, sin depender de la nube.

El repositorio distribuye dos ficheros empaquetados en LiteRT-LM: una versión int2 de 1,68 GB restringida a GPU y una versión int4 de 2,15 GB que funciona tanto en GPU como en CPU. Según la model card, ambos se ejecutaron en la GPU de un Galaxy S26 y de un Mac, y el fichero int4 también en CPU. La arquitectura subyacente es un transformer híbrido derivado de Qwen 3.5 con 18 capas de atención lineal, cuantizado con pesos ternarios (int2) o int4.

La relevancia de esta ficha es práctica: documenta un modelo de 2B con visión que cabe en un móvil, pero también expone limitaciones de despliegue muy concretas (contexto de 2.048 tokens, fallos del fichero int2 en CPU, ruido en stderr con determinadas versiones de litert-lm) que conviene conocer antes de integrarlo en producción. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido derivado de Qwen 3.5, con 18 capas de atención lineal y estado recurrente entre turnos |
| Parametros totales | 2B (según el nombre del modelo; no se detalla el desglose) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (límite escrito en ambos ficheros; no se probaron contextos mayores) |
| Tipos de cuantizacion | Ternaria int2 (1,68 GB, solo GPU) e int4 (2,15 GB, GPU y CPU) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`); modelo base en MLX 2-bit (`prism-ml/Ternary-Bonsai-2-2B-mlx-2bit`) |

## Arquitectura y entrenamiento

El modelo base es Bonsai 2 de Prism ML, una familia derivada de Qwen 3.5. La model card indica que la variante distribuida aquí conserva 18 capas de atención lineal, que mantienen un estado recurrente entre mensajes de una misma conversación; por ese motivo se recomienda usar un `Engine` por conversación, ya que en algunas versiones de LiteRT-LM una conversación nueva sobre un `Engine` reutilizado puede arrancar con el estado de la anterior (issue #3165 de LiteRT-LM). El pipeline declarado es image-text-to-text, con torre de visión y backend de visión configurable por separado del backend de texto.

Los pesos están cuantizados de forma ternaria (int2) o int4 a partir de los pesos originales en MLX 2-bit. La model card no aporta datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones de decodificación especulativa. El chat template soporta un modo de razonamiento (etiquetas think) que está desactivado por defecto y que solo se activa con `enable_thinking=true`; el autor advierte de que ese modo puede consumir más de 3.000 tokens, por encima del contexto de 2.048 tokens de estos ficheros, y las pruebas publicadas se hicieron únicamente con el razonamiento desactivado.

## Capacidades

- Generación de texto a partir de texto e imagen (image-text-to-text) con respuestas en texto.
- Descripción de imágenes: en las pruebas publicadas el modelo identificó los objetos principales de dos fotografías.
- Conversación multi-turno: se validó un chat de tres turnos que conservaba los hechos del primer turno.
- Razonamiento opcional mediante etiquetas think, desactivado por defecto y no recomendado en estos ficheros por el límite de contexto.
- Ejecución on-device en GPU de Android (Galaxy S26) y de macOS (Mac M4 Max), y en CPU x86-64 con el fichero int4.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles; la model card no declara idiomas.

## Casos de uso

- Asistente visual en móvil Android sin conexión: el fichero int2 (1,68 GB) cabe en la GPU de un Galaxy S26 y responde a preguntas sobre una foto en local, lo que permite descripciones de imágenes y accesibilidad sin enviar datos a la nube.
- Descripción de imágenes en aplicaciones de accesibilidad: el modelo recibe una imagen y texto y devuelve una frase con los objetos principales, un patrón adecuado para generar alt-text automático en el dispositivo.
- Chat de tres turnos o menos con memoria de hechos recientes: el estado recurrente de las 18 capas de atención lineal permite mantener el contexto de la conversación dentro de los 2.048 tokens, suficiente para diálogos breves de soporte o consulta.
- Clasificación y respuesta guiada sobre documentos escaneados o capturas: al aceptar imagen y texto, puede extraer información de una captura y responder preguntas concretas sobre ella en un flujo de una sola consulta.
- Prototipado de aplicaciones LiteRT-LM en escritorio: el fichero int4 se ejecuta en CPU x86-64 con la CLI de `litert-lm` desde PyPI, lo que sirve para validar prompts y plantillas de chat antes de portar la app a Android.
- Evaluación de cuantización ternaria en pipelines de investigación: al comparar int2 e int4 frente a una build de referencia con activaciones float32, el repositorio sirve para medir la pérdida de calidad de la cuantización en tareas cortas de visión y texto.
- Inferencia local en Mac con GPU: el ejemplo en Python con `lm.Engine` y `lm.Backend.GPU()` permite integrar el modelo en scripts de escritorio para tareas de descripción de imágenes por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card solo reporta comprobaciones cualitativas de fidelidad frente a una build de referencia:

| Escenario | Runtime | Fichero int2 | Fichero int4 |
|---|---|---|---|
| Galaxy S26, GPU | LiteRT-LM v0.20.2 CLI | 11 de 11 salidas idénticas a la referencia | 10 de 11 idénticas; una descripción de foto difiere en la última palabra |
| Galaxy S26, CPU | LiteRT-LM v0.20.2 CLI | Sin respuesta impresa ("Failed to allocate tensors" en stderr) | 10 de 11 idénticas a la referencia GPU; una descripción difiere en dos palabras |
| Mac M4 Max, GPU | litert-lm 0.20.1, API Python | 8 de 8 respuestas iguales a la referencia; fotos con los mismos objetos, algunas palabras distintas; el chat de tres turnos conserva los hechos del turno 1 | Igual que el fichero int2 |
| x86-64 Linux, CPU | litert-lm 0.20.1, CLI | Falla al arrancar el motor ("An error occurred", código de salida 0) | Responde correctamente, código de salida 0 |
| x86-64 Linux, CPU | litert-lm 0.21.0, CLI | Falla en el primer mensaje ("An error occurred", código de salida 0) | Responde correctamente, código de salida 0; 1.174 líneas ERROR en stderr |
| x86-64 Linux, CPU | Build nightly de LiteRT-LM | No ejecutado | 8 de 8 respuestas coinciden con la referencia; los mismos objetos nombrados en ambas fotos |

Las pruebas se hicieron con decodificación greedy (top-k 1) y razonamiento desactivado, sobre ocho preguntas cortas, dos fotografías y un chat de tres turnos. Los errores de la referencia se reproducen en los ficheros: por ejemplo, ante "Roses are red, violets are ___" tanto la referencia como los ficheros respondieron "Violets are purple.", y en el chat, al pedir escribir al revés el nombre de una ciudad, el modelo nombró la ciudad y el país pero no invirtió el nombre.

## Requisitos de hardware

- VRAM/almacenamiento: el fichero int2 ocupa 1.679.376.384 bytes (1,68 GB) y el int4 ocupa 2.149.400.576 bytes (2,15 GB); el repositorio completo mide 3,8 GB.
- GPU recomendadas: se validó en la GPU de un Galaxy S26 (SM-S942Q) y en la GPU de un Mac M4 Max. No se publican requisitos mínimos de VRAM ni pruebas en A100, H100 o RTX 4090.
- Cabe en dispositivo móvil: sí, el fichero int2 se ejecutó en la GPU de un Galaxy S26; el int4 también se ejecutó en GPU y en CPU del mismo teléfono.
- CPU: solo el fichero int4 funciona en CPU; el int2 falla en CPU en las tres ejecuciones documentadas (x86 con litert-lm 0.20.1, x86 con 0.21.0 y Galaxy S26).
- Opciones de despliegue: LiteRT-LM, con CLI `litert-lm` desde PyPI y API Python (`litert_lm`); en Android se usó el motor de línea de comandos `litert_lm_advanced_main` v0.20.2. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Los únicos puntos de referencia citados son las builds de comparación del propio autor: en el teléfono, una build int4 con una escala por cada 32 pesos, y en el Mac, una build con activaciones float32. Como referencia estructural, el modelo base es `prism-ml/Ternary-Bonsai-2-2B-mlx-2bit`, del que esta ficha es una conversión cuantizada a LiteRT-LM.

## Limitaciones y advertencias

- Contexto muy limitado: 2.048 tokens como máximo, lo que descarta conversaciones largas, documentos extensos y el modo de razonamiento con etiquetas think, que puede superar los 3.000 tokens.
- El fichero int2 solo funciona en GPU: falla en CPU con "Failed to allocate tensors" en las tres ejecuciones documentadas. En x86 con litert-lm 0.20.1 falla al arrancar el motor y con 0.21.0 falla en el primer mensaje.
- Código de salida engañoso en x86: cuando el int2 falla, la CLI imprime "An error occurred" en stdout pero sale con código 0; un script que solo compruebe el código de salida interpretará el fallo como éxito.
- Ruido en stderr con litert-lm 0.21.0: el fichero int4 imprimió 1.174 líneas ERROR (`allow_blockwise was not true.`) aunque la respuesta fue correcta; con 0.20.1 no apareció ninguna.
- Estado persistente entre conversaciones: el modelo mantiene estado en sus 18 capas de atención lineal y reutilizar un `Engine` para una conversación nueva puede arrastrar el estado anterior en algunas versiones de LiteRT-LM (issue #3165); la recomendación es un `Engine` por conversación.
- Razonamiento desactivado por defecto y no probado: todas las validaciones se hicieron con `enable_thinking=false`; el modo con etiquetas think no está verificado en estos ficheros.
- Riesgo de alucinación y errores de razonamiento: en las pruebas publicadas el modelo falló al invertir el nombre de una ciudad y completó "violets are purple", igual que la referencia; no hay evaluación sistemática de exactitud.
- Idiomas no declarados: la model card no especifica qué idiomas soporta; no hay garantía de calidad en castellano.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan restricciones adicionales del modelo base más allá de las de dicha licencia.
- Sin app Android de referencia: las pruebas en el teléfono se hicieron solo con el motor de línea de comandos, sin código de aplicación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litert-community/Ternary-Bonsai-2-2B
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-2B-mlx-2bit
- Issue de LiteRT-LM sobre estado entre conversaciones: https://github.com/google-ai-edge/LiteRT-LM/issues/3165
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Paquete `litert-lm` en PyPI: https://pypi.org/project/litert-lm/

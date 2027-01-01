# MoScale/Mistral-5-Nano-95B-Uncensored-24GB-Mac

## Resumen

MoScale/Mistral-5-Nano-95B-Uncensored-24GB-Mac es una reconstrucción cuantizada y "sin censura" de un modelo de mezcla de expertos (MoE) de 95 000 millones de parámetros totales con unos 7 000 millones activos por token, derivado de la familia Mistral 5 Nano (base `mistralai/NemoChonk-Nano-95B-A7B-Preview`). Su objetivo es ejecutar un modelo de 95B en un MacBook Pro con Apple Silicon y tan solo 24 GB de memoria unificada, manteniendo el tronco (trunk) en memoria y leyendo del SSD los expertos enrutados a 1-2 bits bajo demanda.

El autor reporta unos 34 tok/s de generación con 125 000 tokens de contexto llenos y 30 tok/s con 247 400 tokens, y 131 de 210 problemas de LiveCodeBench de dificultad media y alta resueltos en un solo intento. Es relevante ahora porque demuestra que un MoE de 95B puede ser viable en hardware de consumo con 24 GB de RAM, aunque el propio autor advierte que esta compilación acumula ediciones de "uncensoring" y un fine-tune (Concise v2) que degradan la capacidad de razonamiento y de uso de herramientas de forma medible, y recomienda una versión posterior (Virgil) para nuevas instalaciones.

El modelo es solo de texto, requiere un motor específico (Splash, rama `nano-24gb`) y no ha sido probado en llama.cpp ni LM Studio. La licencia del tronco es la Mistral 5 Ecosystem Open Weight License, con un acuerdo separado obligatorio para servicios de modelo-como-servicio y grupos que superen 1000 millones de dólares de ingresos; los expertos provienen de un repositorio de terceros (Omko) con su propia licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con decodificacion especulativa mediante modelo draft DFlash2 |
| Parametros totales | 95B (nombre del modelo y repositorio base) |
| Parametros activos | aproximadamente 7B (denotado A7B en el repositorio base) |
| Longitud de contexto | hasta 128K configurado en el ejemplo de 24 GB; medido hasta 247.4K en el motor anterior |
| Tipos de cuantizacion | tronco en Q4_K y Q5_K (GGUF); expertos enrutados a 1-2 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (otra) para el tronco; licencia propia de Omko para los expertos |
| Formato de pesos | GGUF (dos ficheros: tronco de 3.3 GB y expertos de 21 GB generados por script) |

## Arquitectura y entrenamiento

Arquitectura de mezcla de expertos heredada de la línea Mistral 5 Nano (95B totales, ~7B activos), con un tronco denso o compartido que permanece residente en memoria y un conjunto de expertos enrutados que en esta build está comprimido a 1-2 bits por peso. De los 21 GB de expertos, unos 11,5 GB se mantienen en memoria y el resto se lee desde el SSD cuando el enrutado lo requiere; esto se controla con el parámetro `--expert-memory` del motor. El autor también menciona compresión tipo "splash" y decodificación especulativa con un modelo draft DFlash2 (`sh0wie/NemoChonk-Nano-95B-A7B-DFlash2-Code` o `tlwu/NemoChonk-Nano-95B-A7B-DFlash2` según la versión de Splash).

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO por parte de Mistral. Sí se documenta que esta compilación "sin censura" apila varias ediciones de eliminación de censura sobre el tronco, además de un fine-tune denominado Concise v2. El autor midió el efecto: sobre 15 peticiones de agente repetidas dos veces con el mismo prompt, herramientas y esfuerzo de razonamiento alto, esta build produce una mediana de 269 palabras de razonamiento y 3 llamadas a herramientas, frente a 1 145 palabras y 7 llamadas en el mismo tronco con expertos de baja precisión pero sin ediciones, y 1 683 palabras y 11 llamadas en el modelo original servido por Mistral. La pérdida de calidad atribuida a la compresión a 1-2 bits no se ha medido frente al modelo original.

## Capacidades

- Generación de texto en modo de razonamiento (reasoning effort configurable en `low`, `high` o `max`; el autor recomienda fijarlo al inicio de la conversación).
- Resolución de problemas de código: 131 de 210 problemas de LiveCodeBench de dificultad media y alta resueltos en un solo intento con estos pesos en llama.cpp sobre GPU alquilada.
- Agentes y razonamiento multi-paso: el autor compara su capacidad de planificación y uso de herramientas con el modelo original, con un número de llamadas por tarea sensiblemente menor en esta build.
- Llamada a herramientas (tool calling): observada en las pruebas del autor (mediana de 3 llamadas por petición) y mencionada como característica del modelo base, si bien notablemente reducida respecto al original.
- Modo de chat: Splash 1.9.3 y posteriores incluyen plantilla de chat en el fichero del tronco.
- "Sin censura": rechaza muchas menos peticiones que el modelo original; el autor deja constancia explícita de que la responsabilidad del uso recae en el usuario.
- Multilingüe: no disponible.
- Visión y audio: no soportados (modelo solo de texto).

## Casos de uso

- Análisis de documentos extensos en local: con 125K tokens de contexto llenos y unos 30-34 tok/s de generación, el modelo permite resumir, extraer datos o hacer preguntas sobre informes largos en un MacBook de 24 GB, sin enviar contenido a servicios externos.
- Asistencia de programación offline: su rendimiento medido en LiveCodeBench (131/210) lo hace utilizable para resolución de problemas de código y autocompletado de funciones en entornos sin conexión, con la precaución de verificar la salida.
- Explotación de corpus largos con reutilización de contexto: el autor mide que una segunda pregunta sobre el mismo texto de 47K tokens arranca a los 10 s frente a 71 s de la primera, por lo que es adecuado para sesiones de preguntas y respuestas repetidas sobre un mismo documento.
- Evaluación de agentes en hardware de consumo: sirve para probar diseños de flujos con herramientas y razonamiento multi-paso (por ejemplo, tareas tipo Terminal-Bench, de las que el autor evaluó 24 tareas con 40 ejecuciones) antes de desplegar en infraestructura mayor.
- Prototipado de modelos de razonamiento con prompts de esfuerzo variable: permite comparar `low`, `high` y `max` en un equipo de sobremesa, útil para calibrar coste de razonamiento frente a calidad antes de pasar a GPU en la nube.
- Investigación sobre compresión extrema de MoE y offloading SSD-RAM: la propia build es un objeto de estudio sobre cuánto rendimiento se pierde al cuantizar expertos a 1-2 bits y qué deriva de las ediciones del tronco, con métricas de throughput y de intentos de herramienta ya publicadas por el autor.

## Benchmarks y rendimiento

Datos publicados por el autor (no son benchmarks oficiales de Mistral):

| Prueba | Resultado | Condiciones |
|---|---|---|
| LiveCodeBench (media y alta dificultad) | 131 / 210 resueltos | un intento por problema, pesos en llama.cpp sobre GPU alquilada |
| Razonamiento y uso de herramientas (15 peticiones de agente, 2 repeticiones cada una) | mediana de 269 palabras de razonamiento y 3 llamadas a herramientas | esta build; por comparar: 1 145 palabras y 7 llamadas en el tronco sin ediciones; 1 683 palabras y 11 llamadas en el modelo original servido por Mistral |
| Terminal-Bench 2.0 (24 tareas seleccionadas) | 32 resueltas de 24 tareas en 40 ejecuciones con los ajustes recomendados por Mistral; 32 también con la configuración usada para medir velocidad; diferencia de velocidad inferior al 3 % | comparativa entre los ajustes de muestreo recomendados y temperature 0.8 |
| Velocidad de generación (125K tokens de contexto, 11,5 GB de expertos en memoria) | 34,0 tok/s; lectura de prompt nuevo 677 tok/s | MacBook Pro M5, 24 GB, macOS 27.2.1, alimentado, temperature 0.8, esfuerzo alto, una petición a la vez, respuestas de 500 a 700 tokens |
| Velocidad de generación (247,4K tokens de contexto, 10,8 GB de expertos) | 30,2 / 29,6 / 29,6 tok/s en tres ejecuciones; lectura de prompt 560 tok/s | motor anterior |

No se han publicado resultados de MMLU, GSM8K, HumanEval ni otros benchmarks estándar en la información disponible, y el autor indica explícitamente que la pérdida de calidad por los expertos de 1-2 bits no se ha medido frente al modelo original y que no deben esperarse las puntuaciones que publica Mistral.

## Requisitos de hardware

- Memoria unificada mínima: Apple Silicon con 24 GB o más; el motor ocupa aproximadamente 18 GB, por lo que el autor recomienda cerrar navegadores y aplicaciones de chat antes de arrancarlo.
- Disco: unos 30 GB libres (tronco de 3,3 GB más expertos de 21 GB generados descargándolos, más el modelo draft).
- Sistema: macOS 26.4 o posterior, Xcode 26 o posterior, Python 3.12 a 3.14. Solo se ha probado en un MacBook Pro M5 de 24 GB.
- Ajuste de memoria: `--expert-memory 11.5G` para 128K de contexto en 24 GB; `10.8G` para 256K; `10G` deja margen para usar navegador; a partir de 21 GB todos los expertos caben en memoria. No usar `--expert-memory auto` en 24 GB porque subestima la memoria necesaria.
- Motor de despliegue: Splash, rama `nano-24gb` del repositorio `momoha29294324/splash`, o Splash 1.9.3 con el fichero de tronco del 28 de diciembre de 2026 o posterior. Expone una API compatible con OpenAI en `http://127.0.0.1:8000/v1` con el nombre de modelo `nano`.
- No verificado en llama.cpp ni en LM Studio.
- Modelo draft para decodificación especulativa: `sh0wie/NemoChonk-Nano-95B-A7B-DFlash2-Code` según el README; en Splash 1.9.3 el autor recomienda `tlwu/NemoChonk-Nano-95B-A7B-DFlash2` porque esa versión rechaza el draft original.
- Throughput y latencia medidos: 34,0 tok/s escribiendo con 125K de contexto lleno, 677 tok/s leyendo un prompt nuevo, ~3 minutos para leer 125K tokens nuevos y 10 s para reanudar una segunda pregunta sobre un texto de 47K ya procesado.
- El autor señala una build más reciente, Virgil, con 47 tok/s en el mismo MacBook de 24 GB y 44 tok/s con 126K de contexto, basada en expertos a 2,8 bits por peso.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento documentado | Licencia | Estado |
|---|---|---|---|---|---|
| Mistral-5-Nano-95B-Uncensored-24GB-Mac (esta build) | 95B / ~7B | 128K configurados en 24 GB; medido hasta 247,4K | 131/210 LiveCodeBench; 34 tok/s en M5 de 24 GB | Mistral 5 Ecosystem Open Weight License (tronco) + licencia Omko (expertos) | En producción por el autor, pero no recomendada para nuevas instalaciones |
| Virgil (`MoScale/Mistral-5-Nano-95B-Uncensored-47tps-24GB-Mac-2.8bpw`) | 95B / ~7B (no disponible con detalle) | 126K con 44 tok/s | 47 tok/s en el mismo MacBook de 24 GB | no disponible en la información | Recomendada por el autor como reemplazo |
| Modelo original servido por Mistral (`mistralai/NemoChonk-Nano-95B-A7B-Preview`) | 95B / ~7B | no disponible | 1 683 palabras de razonamiento y 11 llamadas a herramientas de mediana en la prueba de agente del autor | Mistral 5 Ecosystem Open Weight License | Disponible solo vía servicio de Mistral según lo descrito por el autor |
| Tronco sin ediciones con expertos de baja precisión (`CreeJee/NemoChonk-Nano-95B-A7B-Unified-GGUF`, reconstruido el 29 de diciembre de 2026) | 95B / ~7B | no disponible | 1 145 palabras de razonamiento y 7 llamadas a herramientas de mediana en la misma prueba | no disponible | Sin probar por el autor en un Mac de 24 GB |

No hay datos de benchmarks estándar que permitan una comparación numérica con modelos de la misma categoría fuera de las pruebas propias del autor.

## Limitaciones y advertencias

- La build acumula varias ediciones de "uncensoring" y el fine-tune Concise v2, lo que reduce de forma medible el razonamiento y el uso de herramientas: mediana de 269 palabras de pensamiento y 3 llamadas frente a 1 683 palabras y 11 llamadas del modelo original.
- La pérdida de calidad por cuantizar los expertos a 1-2 bits no se ha medido frente al modelo original; no deben esperarse las puntuaciones oficiales de Mistral.
- Modelo sin censura: rechaza muchas menos peticiones; el usuario es responsable del uso.
- Licencia: la Mistral 5 Ecosystem Open Weight License exige un acuerdo separado para negocios de modelo-como-servicio y para grupos con más de 1000 millones de dólares de ingresos. Los expertos se distribuyen bajo la licencia de Omko, con límites adicionales, y por eso no se alojan en el repositorio de MoScale sino que se descargan mediante `get_experts.py`.
- Solo texto, una petición simultánea (`--max-concurrent-requests 1`); no apto para cargas con concurrencia.
- Cambiar el nivel de razonamiento a mitad de conversación obliga al motor a releer casi toda la conversación.
- Requiere un motor específico (Splash) con una rama concreta; no se ha probado en llama.cpp ni en LM Studio, lo que reduce la portabilidad.
- En 24 GB hay que cerrar navegadores y aplicaciones de chat; `--expert-memory auto` subestima la memoria y provoca el error `engine memory budget exceeded`.
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones de sesgo ni de seguridad para esta build ni para el modelo base en la información disponible.
- Idiomas soportados no disponibles.
- Fecha de obsolescencia declarada por el autor: 29 de diciembre de 2026, momento en que recomienda migrar a la build Virgil.

## Enlaces

- Repositorio Hugging Face de esta build: https://huggingface.co/MoScale/Mistral-5-Nano-95B-Uncensored-24GB-Mac
- Build más reciente recomendada (Virgil): https://huggingface.co/MoScale/Mistral-5-Nano-95B-Uncensored-47tps-24GB-Mac-2.8bpw
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- GGUF unificado de partida: https://huggingface.co/CreeJee/NemoChonk-Nano-95B-A7B-Unified-GGUF
- Repositorio de expertos descargados por script: https://huggingface.co/omko-ai/NemoChonk-Nano-95B-A7B-Preview-llama_cpp-GGUF
- Fine-tune mencionado (Concise v2): https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise
- Modelo draft DFlash2 (sh0wie): https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-DFlash2-Code
- Modelo draft DFlash2 (tlwu, recomendado para Splash 1.9.3): https://huggingface.co/tlwu/NemoChonk-Nano-95B-A7B-DFlash2
- Motor Splash: https://github.com/momoha29294324/splash (rama `nano-24gb`)

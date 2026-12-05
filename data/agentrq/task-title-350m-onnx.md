# agentrq/task-title-350m-ONNX

## Resumen

Task-title-350m-ONNX es un modelo de generación de texto especializado en una única tarea: escribir un título corto a partir de la descripción de una tarea, en 13 idiomas y directamente en el navegador. Lo desarrolla AgentRQ y parte de IBM Granite 4.0 350M (Apache-2.0), sobre el que se ha realizado un ajuste fino completo con datos sintéticos. Su relevancia actual radica en que demuestra un caso de uso muy concreto de IA en el dispositivo (on-device) mediante transformers.js, sin enviar datos a ningún servidor.

El modelo se distribuye como un único archivo ONNX de 4 bits de 193 MB, pensado para ejecutarse tanto sobre WebGPU como sobre WebAssembly con onnxruntime-web. Con 350 millones de parámetros y una ventana de contexto heredada del modelo base, está optimizado para latencia baja y despliegue en cliente, no para razonamiento general ni para tareas abiertas.

La versión v3 mantiene los pesos de v2 pero reduce el vocabulario a los 49.942 tokens que usan realmente los 13 idiomas y comparte una única tabla de cuantización para entrada y salida, lo que rebaja la descarga un 32% y acelera la inferencia en WebAssembly alrededor de un 17%. La evaluación publicada es sintética y calificada por el mismo modelo que generó los datos, por lo que debe interpretarse como una cota optimista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (granitemoehybrid) derivado de IBM Granite 4.0 350M |
| Parámetros totales | 350 M (modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (int4 k-quant, block size 32, accuracy level 4) en ONNX |
| Idiomas soportados | en, de, es, fr, pt, it, nl, cs, tr, ja, ko, zh, ar |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model_q4.onnx`, 193 MB), compatible con WebGPU y WebAssembly |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base IBM Granite 4.0 350M, etiquetada como granitemoehybrid en el repositorio. Se ha realizado un ajuste fino completo (full fine-tuning) sobre aproximadamente 151.000 descripciones de tareas sintéticas con sus títulos en 13 idiomas, generadas con Qwen3.8-27B (build RadixArk NVFP4) siguiendo una guía de estilo escrita a mano y 50 títulos de ejemplo. No se emplearon datos de clientes ni de usuarios.

La exportación se hizo con ONNX Runtime GenAI model builder en int4 k-quant. En v3 el vocabulario se recorta a los 49.942 tokens usados por los textos de entrenamiento y prueba en los 13 idiomas (más los primeros 20.000 ids y todos los bytes), y la matriz de embedding de entrada se lee de los pesos de 4 bits de la capa de salida, de modo que la tabla de palabras se almacena una sola vez. Como el operador `GatherBlockQuantized` no existe en la build WASM de onnxruntime-web, se sustituyó por operadores estándar que leen una tabla de 4 bits. El modelo se entrenó con un mensaje de sistema exacto ("Write a short title for this task.") seguido del texto de la tarea.

## Capacidades

- Generación de títulos cortos a partir de descripciones de tareas, en el idioma de la descripción.
- Soporte de 13 idiomas: inglés, alemán, español, francés, portugués, italiano, neerlandés, checo, turco, japonés, coreano, chino simplificado y árabe.
- Ejecución en navegador mediante transformers.js, con backend WebGPU o WebAssembly.
- Inferencia en el dispositivo sin envío de datos a servidores.
- Decodificación greedy recomendada (`do_sample: false`) para resultados deterministas.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Nombrado automático de tareas en herramientas de gestión de proyectos: al crear una tarea a partir de una descripción libre, el modelo genera un título conciso en el idioma del usuario, con la ventaja de que el texto no sale del navegador.
- Resumen de tickets de soporte: convertir el cuerpo de un ticket en un título de una línea para listados y bandejas de entrada, reduciendo la fricción de lectura en equipos multilingües.
- Etiquetado de entradas en aplicaciones de notas o correo: generar asuntos o títulos a partir del primer párrafo, en cliente, sin coste de servidor ni exposición de contenido.
- Aplicaciones web offline o con requisitos de privacidad estrictos: al ejecutarse sobre WebAssembly, funciona sin GPU y sin conexión una vez cacheado el modelo, útil en entornos sanitarios o corporativos con datos sensibles.
- Prototipado rápido de funciones de IA en frontend: un equipo puede integrar el pipeline con unas pocas líneas de JavaScript y sin infraestructura de inferencia propia.
- Normalización de títulos en pipelines de datos internos: procesar lotes de descripciones de tareas en 13 idiomas para homogeneizar nomenclatura antes de indexar o buscar.
- Demostraciones educativas de IA en el dispositivo: ejemplo realista de cuantización a 4 bits y despliegue ONNX en navegador para cursos y talleres.

## Benchmarks y rendimiento

Evaluación sobre tareas sintéticas reservadas (1.000 por idioma, split `test`), decodificación greedy desde el archivo ONNX de 4 bits, con un modelo juez (Qwen3.8-27B) que puntúa de 1 a 5 según la guía de estilo. La tabla muestra el porcentaje de títulos calificados con 4 o 5.

| Idioma | v1 | v2 |
|---|---|---|
| Inglés | 98,0% | 98,3% |
| Coreano | 62,9% | 97,8% |
| Español | 94,3% | 97,6% |
| Portugués | 90,6% | 97,4% |
| Italiano | 93,4% | 97,4% |
| Japonés | 74,8% | 97,2% |
| Alemán | 90,4% | 96,2% |
| Francés | 93,0% | 96,0% |
| Chino | 75,2% | 95,6% |
| Neerlandés | 91,2% | 94,0% |
| Árabe | 32,0% | 90,4% |
| Checo | 85,8% | 90,3% |
| Turco | 72,2% | 89,9% |
| Media de 13 | 81,1% | 95,2% |

En comparación cara a cara entre v2 y v3 (unos 12.700 pares, cada uno juzgado dos veces con el orden invertido), el juez no distingue entre ambas versiones en el 98% de las tareas; del resto, v2 gana 128 y v3 gana 121, sin que ningún idioma empeore claramente.

Rendimiento medido: en WebAssembly (un hilo, Chromium headless sobre servidor ARM) un título en inglés tarda 4-5 s y uno en árabe, japonés o coreano 9-16 s, por tener dos o tres veces más tokens. WebGPU es considerablemente más rápido. v3 es aproximadamente un 17% más veloz que v2 (7 títulos en 61 s frente a 73 s).

## Requisitos de hardware

- VRAM estimada: el archivo ONNX de 4 bits ocupa 193 MB; en WebGPU la memoria necesaria es del orden de unos cientos de MB, muy por debajo de cualquier GPU dedicada.
- GPU recomendadas: cualquier GPU integrada o dedicada compatible con WebGPU (por ejemplo, Apple Silicon, Intel Iris Xe, NVIDIA GTX/RTX recientes). No requiere A100 ni H100.
- Cabe holgadamente en GPU de consumo e incluso en dispositivos móviles con WebGPU.
- Opciones de despliegue: transformers.js en navegador (WebGPU o WebAssembly); el archivo ONNX también puede ejecutarse con onnxruntime en otros entornos, aunque el soporte está pensado para onnxruntime-web.
- Latencia: 4-5 s por título en inglés en WebAssembly de un solo hilo; 9-16 s en árabe, japonés y coreano. En WebGPU, notablemente inferior (sin cifra concreta publicada).
- Throughput: 7 títulos en 61 s en WebAssembly (v3), aproximadamente 0,11 títulos por segundo en ese entorno.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| agentrq/task-title-350m-ONNX | 350 M | no disponible | Título de tareas, 13 idiomas, ONNX en navegador | Apache-2.0 | Hugging Face |
| ibm-granite/granite-4.0-350m | 350 M | no disponible | Modelo base generalista | Apache-2.0 | Hugging Face |
| Qwen3.8-27B | 27 B | no disponible | Modelo generalista usado como generador y juez de los datos | Apache-2.0 | Hugging Face |

La comparación con alternativas de la misma categoría (modelos especializados en titulación en navegador) no está disponible en la información proporcionada. Frente al modelo base, la diferencia principal es la especialización en una única tarea y el empaquetado ONNX de 4 bits para cliente.

## Limitaciones y advertencias

- El modelo solo funciona bien con el mensaje de sistema exacto con el que fue entrenado; otros prompts rinden peor.
- Se recomienda generar al menos 32 tokens nuevos: en árabe, japonés y coreano, con 20 tokens casi la mitad de los títulos quedan cortados a mitad de palabra.
- No debe usarse `no_repeat_ngram_size`: en transformers.js cuenta también el prompt y fuerza a cambiar versiones o cifras copiadas de la tarea (por ejemplo, "v2.4.1" pasa a "v2.4.2"). Aproximadamente 1 de cada 2.000 títulos repite una frase en lugar de terminar, por lo que conviene recortarlo tras la generación.
- La evaluación es sintética, escrita y juzgada por la misma familia de modelos que generó los datos de entrenamiento, por lo que las puntuaciones son optimistas respecto a texto real.
- Árabe, checo y turco son los idiomas más débiles (90,4%, 90,3% y 89,9% en v2).
- Riesgo de alucinación limitado por la naturaleza de la tarea, pero puede inventar cifras o versiones al reformular el título.
- Licencia Apache-2.0: permite uso comercial, pero al ser una versión modificada de IBM Granite conviene conservar los avisos de atribución correspondientes.
- En transformers.js debe cargarse una etiqueta de versión concreta (por ejemplo, `v3`), no `main`, porque la caché del navegador indexa por URL y no descargaría versiones nuevas.
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso; no es un modelo de propósito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agentrq/task-title-350m-ONNX
- Modelo base IBM Granite 4.0 350M: https://huggingface.co/ibm-granite/granite-4.0-350m
- Dataset de entrenamiento: https://huggingface.co/datasets/agentrq/task-titles-synthetic
- Qwen3.8-27B (generador y juez de los datos): https://huggingface.co/Qwen/Qwen3.8-27B
- Build RadixArk NVFP4 de Qwen3.8-27B: https://huggingface.co/RadixArk/Qwen3.8-27B-NVFP4
- Sitio del autor (AgentRQ): https://agentrq.com

# MouseWurX/Franken-Inkling-2-Mini-26B-GGUF

## Resumen

Franken-Inkling-2-Mini-26B-GGUF es una cuantificación GGUF "ensamblada" (franken) del modelo base thinkingmachines/Inkling-2-Mini, un transformer de mezcla de expertos (MoE) con 26.070.390.272 parámetros totales. El autor, MouseWurX, no ha cuantizado nada por su cuenta: ha seleccionado piezas ya cuantizadas por otros (6,9 GB del fichero IQ3_XXS de Xylolabs y 3,4 GB de partes expertas del Q2_K_XL de Unsloth) y las ha unido en un único fichero GGUF de 10,3 GB con precisión mixta por tensor.

El objetivo es ofrecer una versión que quepa en equipos donde la siguiente talla estándar no entra, sacrificando el mínimo de calidad posible. Según las pruebas del autor, el fichero reduce un 43 % el error (divergencia KL frente al modelo completo) respecto a alternativas de tamaño similar y consigue un 88 % de coincidencia de siguiente token en Wikipedia, 95 % en código y 91 % en matemáticas.

Es relevante para desarrolladores que necesitan ejecutar un MoE de 26B en local con llama.cpp en un entorno con unos 11 GB de VRAM, y para quienes siguen técnicas de ensamblado y cuantización mixta de precisión. El fichero es solo de texto; la capacidad de visión del modelo original requiere un mmproj externo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE, segun tags del modelo base) |
| Parametros totales | 26.070.390.272 (26B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en el repo; el autor sugiere `-c 16384` en llama-server |
| Tipos de cuantizacion | GGUF de precision mixta; fichero principal etiquetado IQ3_XXS (10,3 GB); partes: IQ3_XXS de Xylolabs y expertos de Q2_K_XL de Unsloth |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería gguf, llama.cpp) |

## Arquitectura y entrenamiento

El modelo base, thinkingmachines/Inkling-2-Mini, es un transformer de mezcla de expertos con 26B de parámetros totales, orientado a razonamiento, conversación y uso de herramientas, y con capacidad multimodal de entrada (visión) en su versión original. No se dispone en la información proporcionada de detalles sobre número de tokens de entrenamiento, composición del dataset, ni si se emplearon RLHF o DPO.

La innovación de esta versión está en el proceso de ensamblado y no en el entrenamiento: el autor evaluó qué partes del modelo admiten una cuantización más agresiva, eligió una precisión por cada una, descargó solo esos tensores de repositorios de terceros y los unió. Todos los tensores son copias sin modificar de los ficheros de Xylolabs y Unsloth; el trabajo propio consiste únicamente en la asignación de qué cuantización va en cada parte. El autor documenta las herramientas y el plan en el directorio `make` del repositorio y en el artículo Franken-Quanta.

## Capacidades

- Generación de texto conversacional en un solo fichero GGUF.
- Razonamiento y cadena de pensamiento configurable mediante plantilla de chat: el parámetro `reasoning_effort` acepta los valores `none`, `minimal`, `low`, `medium`, `high`, `xhigh` y `max`.
- Uso de herramientas (tool calling): en las pruebas del autor, 22 de 24 llamadas correctas en una tarea con cuatro herramientas disponibles.
- Razonamiento de múltiples pasos (tags `reasoning_effort` y tags think de la plantilla).
- Capacidades multilingües: no disponibles de forma explícita en la model card; los idiomas del repo figuran como no disponibles.
- Solo texto: el fichero no incluye el proyecto de visión (mmproj). Para visión se requiere obtener el mmproj de otro repositorio (por ejemplo, Xylolabs), opción que el autor indica no haber probado.
- Compatible con endpoints (tag `endpoints_compatible`) y con el servidor de llama.cpp.

## Casos de uso

- Ejecución local en portátiles o estaciones con unos 11 GB de VRAM: es la razón de ser del fichero, pensado para equipos donde la siguiente cuantización estándar (11,7 GB de Xylolabs) no cabe.
- Asistente conversacional multi-turno en llama-server: se arranca con `-c 16384` y plantilla `--jinja`, apto para chats con historial moderado en una única GPU.
- Agentes locales con tool calling: el fichero resuelve correctamente la mayoría de llamadas con nombre y argumentos, lo que permite integrarlo en flujos de automatización sencillos sin depender de API.
- Razonamiento con esfuerzo controlado: ajustar `reasoning_effort` a `low` o `minimal` reduce el consumo de tokens en tareas simples y evita respuestas largas que se bloquean.
- Generación y revisión de código en local: en las pruebas de coincidencia de siguiente token obtiene un 95 % en código frente al modelo completo.
- Prototipado de ideas sobre cuantización mixta y ensamblado de modelos: el repositorio incluye el programa y el plan de unión (`make`), reutilizable para experimentos similares.
- Inferencia en CPU sin GPU: con `--device none` funciona en un portátil con 6 GB de tarjeta; el autor advierte de que es lento, pero permite pruebas de validez de respuestas.

## Benchmarks y rendimiento

Fidelidad frente al modelo completo (porcentaje de coincidencia de siguiente token; mayor es mejor) y error KL (menor es mejor). Texto de prueba corto: seis fragmentos de 80 a 100 palabras por categoría, por lo que el autor advierte que diferencias de un punto o dos no son concluyentes.

| Fichero | GB | Wikipedia | Código | Medicina | Ciencia | Matemáticas | Tool calls | Error (KL) |
|---|---|---|---|---|---|---|---|---|
| ISTA-DASLab Q2_K_XL | 9,79 | 85 % | 95 % | 90 % | 88 % | 90 % | 84 % | 0,074 |
| Franken 10.3GB-IQ3_XXS | 10,29 | 88 % | 95 % | 92 % | 91 % | 91 % | 89 % | 0,042 |
| bartowski IQ2_XXS | 10,32 | 86 % | 93 % | 89 % | 87 % | 89 % | 88 % | 0,072 |
| ISTA-DASLab IQ3_XXS | 10,61 | 88 % | 94 % | 93 % | 91 % | 92 % | 88 % | 0,050 |
| Xylolabs IQ3_XXS | 11,66 | 93 % | 97 % | 95 % | 95 % | 94 % | 93 % | 0,021 |

Comparativas del autor: frente a bartowski IQ2_XXS (tamaño casi idéntico), 43 % menos error; frente a ISTA-DASLab Q2_K_XL (0,5 GB menor), 43 % menos error; frente a ISTA-DASLab IQ3_XXS (0,3 GB mayor), 18 % menos error; frente a Xylolabs IQ3_XXS (1,4 GB mayor), aproximadamente el doble de error.

Prueba funcional con decodificación voraz (44 preguntas en CPU de portátil):

| Fichero | Preguntas cortas correctas | Tool calls correctas | Respuestas largas que se bloquean |
|---|---|---|---|
| Franken 10.3GB-IQ3_XXS | 12 de 12 | 22 de 24 | 0 de 8 |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K y similares) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 10,3 GB de pesos; para cargar el fichero completo con `-ngl 99` se necesita una GPU con holgura para el fichero (el autor cifra el mínimo en torno a 11 GB incluyendo overhead).
- GPU recomendadas: tarjetas de 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100). El autor indica que no arrancó con `-ngl 99` en una tarjeta de 6 GB.
- Ejecución en CPU: sí, con `--device none`, aunque lenta; el autor realizó las pruebas de funcionalidad así.
- Opciones de despliegue: llama.cpp (el autor probó su fork Lamplight 59; recomienda release b12611 o posterior), llama-server, compatible con endpoints.
- Aviso técnico de llama.cpp: releases anteriores a b12611 omiten una escala necesaria en algunas de estas partes y producen respuestas incorrectas, según advierte la página de Xylolabs.
- Latencia y throughput: no disponibles. El autor hace pruebas en CPU de portátil con `--device none` y califica el rendimiento como lento, sin cifras.

## Comparativa con modelos similares

| Fichero | Tamaño | Error (KL) | Tool calls | Error relativo frente a Franken |
|---|---|---|---|---|
| ISTA-DASLab Q2_K_XL | 9,79 GB | 0,074 | 84 % | +76 % |
| Franken 10.3GB-IQ3_XXS | 10,29 GB | 0,042 | 89 % | referencia |
| bartowski IQ2_XXS | 10,32 GB | 0,072 | 88 % | +71 % |
| ISTA-DASLab IQ3_XXS | 10,61 GB | 0,050 | 88 % | +19 % |
| Xylolabs IQ3_XXS | 11,66 GB | 0,021 | 93 % | −50 % |

Nota del autor: si hay espacio para 11,7 GB, conviene usar el IQ3_XXS de Xylolabs, un 13 % más grande y con un 48 % menos de error. Licencias no disponibles en la información proporcionada para las alternativas.

## Limitaciones y advertencias

- Fichero ensamblado no oficial: no es un lanzamiento de Thinking Machines ni de los autores cuantizados, y ninguno de ellos lo respalda.
- Solo texto: no incorpora mmproj; la capacidad de visión del modelo original no está disponible sin añadir un lector de imagen externo, con resultado no probado.
- Calidad inferior al modelo completo: el error KL de 0,042 frente al modelo original es aproximadamente el doble que el de Xylolabs IQ3_XXS, y las pruebas de coincidencia de token se realizaron sobre textos muy cortos (diferencias de un punto o dos no son significativas).
- Requiere llama.cpp reciente: releases anteriores a b12611 pueden cargar una escala omitida y dar respuestas incorrectas.
- Pruebas insuficientes: el autor declara que no ha comprobado tareas reales, conversaciones largas, visión ni el comportamiento del mmproj con este fichero.
- Riesgo de alucinación: no evaluado en la model card; el modelo base y el proceso de cuantización no excluyen errores de generación ni de tool calling (2 de 24 fallaron en las pruebas).
- Idiomas y sesgos: no disponibles; no hay documentación sobre sesgos, idiomas soportados ni límites de contenido.
- Licencia Apache-2.0, permisiva para uso comercial, pero al derivar de pesos cuantizados por terceros conviene revisar las condiciones de esos repositorios y del modelo base.
- Decodificación voraz: las pruebas de funcionalidad emplearon greedy; no hay datos de calidad con muestreo ni de estabilidad en generaciones largas.

## Enlaces

- https://huggingface.co/MouseWurX/Franken-Inkling-2-Mini-26B-GGUF
- https://huggingface.co/MouseWurX/Franken-Inkling-2-Mini-26B-GGUF/tree/main/make
- https://huggingface.co/spaces/MouseWurX/Franken-paper (Franken-Quanta: Functioning Models from pieces of different donors)
- https://huggingface.co/thinkingmachines/Inkling-2-Mini (modelo base)
- https://huggingface.co/Xylolabs/Inkling-2-Mini-GGUF
- https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- https://huggingface.co/bartowski/Inkling-2-Mini-GGUF
- https://github.com/MouseWurX/lamplight/releases (build de llama.cpp usado en las pruebas)

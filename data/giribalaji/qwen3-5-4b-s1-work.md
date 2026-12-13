# giribalaji/qwen3.5-4b-s1-work

## Resumen

Qwen3.5-4B for document extraction es un ajuste fino del modelo Qwen/Qwen3.5-4B, desarrollado por el usuario giribalaji, orientado a la extracción estructurada de datos a partir de texto (correos, facturas, extractos bancarios y transcripciones de llamadas). El modelo recibe un contexto, una pregunta y un esquema JSON, y devuelve un objeto JSON que cumple dicho esquema. La propuesta diferencial es que el modelo emplea etiquetas think para escribir unas pocas líneas de trabajo (sumas, recuentos, diferencias de fechas) antes de cerrar el bloque y emitir el JSON final.

El modelo conserva la arquitectura multimodal del base Qwen3.5, con 4.539 millones de parámetros totales (4.210 millones en la parte de lenguaje y 0.330 millones en la parte de visión, esta última sin modificar y no entrenada). Los pesos están en bf16 (unos 9 GB) y los adaptadores LoRA ya están fusionados en el checkpoint, por lo que no requiere código personalizado ni carga de adaptadores. La licencia es Apache-2.0, igual que el modelo base.

Su relevancia radica en el enfoque de "razonamiento corto antes de la respuesta" aplicado a extracción documental: según la model card, el modo con etiquetas think mejora la precisión de valores frente al modo sin razonamiento (98,0 % frente a 88,1 % en correos, 76,6 % frente a 65,3 % en facturas y extractos). Es un modelo pequeño, desplegable con vLLM, pensado para pipelines de extracción con esquema fijo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5), con parte de lenguaje y parte de visión |
| Parametros totales | 4.539.265.536 (4,21 B lenguaje + 0,33 B visión) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el registro de práctica más largo medido es de unos 28.000 tokens, sin evaluar en este modelo) |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16, unos 9 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint estándar de Qwen3.5, LoRA fusionado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal con una parte de lenguaje de 4,21 mil millones de parámetros y una parte de visión de 0,33 mil millones, que se mantiene sin cambios. El ajuste se realizó mediante LoRA de rango 16 con pérdida calculada únicamente sobre la respuesta, una sola pasada sobre 8.596 ejemplos y tasa de aprendizaje 1e-4; el adaptador se fusionó posteriormente en los pesos. El punto de partida fue la media de pesos de dos ajustes LoRA previos sobre las particiones de entrenamiento y validación de texto de SOB, el primero de ellos giribalaji/qwen3.5-4b-sob-json.

Los datos de entrenamiento son 8.000 registros sintéticos generados por código, de modo que cada suma, recuento y fecha es exacto: hilos de pedidos por correo (26 %), facturas GST (29 %), extractos bancarios (20 %), llamadas de pedido (13 %) y llamadas de soporte (12 %). Cada registro tiene su propio esquema, y se añadieron 600 ejemplos del fichero de entrenamiento de SOB. No se usaron documentos reales ni registros del conjunto de práctica. La mitad de los ejemplos sintéticos se entrenaron con etiquetas think desactivadas (respuesta JSON directa) y la otra mitad con etiquetas think activadas (razonamiento y después JSON), de forma que un mismo modelo soporta ambos estilos de respuesta.

## Capacidades

- Extracción estructurada guiada por esquema: recibe contexto, pregunta y esquema JSON, y devuelve un objeto JSON conforme al esquema.
- Razonamiento corto previo a la respuesta mediante etiquetas think: sumas, recuentos y diferencias de fechas dentro del bloque de pensamiento.
- Doble modo de respuesta: con etiquetas think (razonamiento y luego JSON) o sin ellas (solo JSON), controlable mediante `chat_template_kwargs` con `enable_thinking: false`.
- Procesamiento de texto de correos, facturas, extractos bancarios y transcripciones de llamadas.
- Cumplimiento de esquema: la model card reporta tasas de paso JSON del 100 % en correos y documentos y del 86,7 % en llamadas y reuniones.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas; el razonamiento se limita a un bloque corto de trabajo previo.
- Capacidades multilingües: únicamente inglés.
- Visión: la parte de visión existe en el checkpoint pero no se entrenó ni se probó; la entrada es solo texto (OCR y transcripciones).

## Casos de uso

- Extracción de datos de facturas: el modelo recibe el texto OCR de una factura GST junto con un esquema de campos (importes, fechas, números de factura) y devuelve el JSON correspondiente; la model card reporta un 92,2 % de precisión de valores en facturas.
- Procesamiento de extractos bancarios: extracción de filas y totales a partir del texto del extracto; adecuado para saldos y campos individuales, aunque los totales sobre muchas filas suelen fallar según el autor.
- Gestión de hilos de pedidos por correo: con un 98,0 % de precisión de valores en correos, es el caso de uso más sólido; útil para extraer referencias de pedido, importes y fechas de conversaciones multi-turno.
- Transcripción y análisis de llamadas de pedido: con un 85,3 % de precisión en llamadas telefónicas, permite extraer datos de pedidos a partir de transcripciones.
- Pipelines de CI/CD con salida estructurada: al devolver JSON validable contra un esquema, puede integrarse en flujos automatizados que consuman la salida directamente; conviene desactivar las etiquetas think o parsear el texto posterior a `</think>`.
- Despliegue de bajo coste con vLLM: con 4,54 mil millones de parámetros y unos 9 GB en bf16, cabe en GPUs de consumo y ofrece latencias medianas de 1,5 a 3,6 s por registro en una H200 compartida, lo que lo hace apto para procesamiento por lotes de documentos.
- Extracción con esquemas variables: al haberse entrenado con un esquema distinto por registro, puede adaptarse a esquemas nuevos definidos en la petición, siempre que el formato se mantenga dentro de lo visto en entrenamiento.

## Benchmarks y rendimiento

Resultados medidos con `evaluate.py` de SOB sobre los 130 registros del conjunto público de práctica interfaze-ai/system-one-extraction, con vLLM sin flags y sin indicar nada sobre el razonamiento en la petición; límite de 2.048 tokens de salida.

| Precisión de valores | Correos (30) | Facturas y extractos (70) | Llamadas y reuniones (30) |
|---|---|---|---|
| Este modelo, llamada directa (razonamiento y JSON) | 98,0 % | 76,6 % | 49,2 % |
| Mismos pesos, sin etiquetas think (solo JSON) | 88,1 % | 65,3 % | 41,2 % |
| Qwen3.5-4B sin ajustar, sin etiquetas think | 70,6 % | 50,9 % | 38,8 % |

Por tipo de documento, en llamada directa: facturas 92,2 %, extractos bancarios 61,0 %, llamadas telefónicas 85,3 %, reuniones 13,2 %.

Otras métricas en llamada directa (correos, documentos, llamadas y reuniones): tasa de paso JSON 100 %, 100 % y 86,7 %; recall de rutas 100 %, 100 % y 79,8 %; seguridad de tipos 92,3 %, 92,7 % y 86,2 %; respuestas perfectas 83,3 %, 17,1 % y 16,7 %.

Con 130 registros, los intervalos de confianza del 95 % son amplios: 96,3 a 99,3 en correos, 72,2 a 80,6 en documentos y 35,2 a 62,2 en llamadas y reuniones.

Sobre los primeros 1.000 registros de test de texto de SOB, con etiquetas think desactivadas, la precisión de valores es del 85,9 % y todas las respuestas son un objeto JSON.

Rendimiento: mediana de 1,9 s por registro en correos, 3,6 s en documentos y 1,5 s en llamadas y reuniones (medianas de 509, 442 y 265 tokens de salida). Con etiquetas think desactivadas, unos 0,5 s por registro. Medido con vLLM en una NVIDIA H200 compartida.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 9 GB en bf16 para los pesos; el uso real depende de la longitud de contexto y del tamaño de lote.
- GPU recomendadas: NVIDIA H200 (medición del autor), A100 o H100 para despliegues con concurrencia; GPUs de consumo con 16 GB o más para inferencia en bf16.
- Cabe en GPU de consumo: sí, con 16 GB o más de VRAM en bf16; las cuantizaciones no están documentadas por el autor.
- Opciones de despliegue: vLLM (`vllm serve giribalaji/qwen3.5-4b-s1-work`), con API estándar de chat completions; el autor no documenta otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput: mediana de 1,5 a 3,6 s por registro con una petición a la vez en una H200 compartida; unos 0,5 s con etiquetas think desactivadas. El throughput con concurrencia no está medido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión de valores (práctica SOB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| giribalaji/qwen3.5-4b-s1-work | 4,54 B | No disponible | 98,0 % correos / 76,6 % documentos / 49,2 % llamadas | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (sin ajustar, sin etiquetas think) | 4,54 B | No disponible | 70,6 % correos / 50,9 % documentos / 38,8 % llamadas | Apache-2.0 | Hugging Face |
| giribalaji/qwen3.5-4b-sob-json (ajuste previo) | 4,54 B | No disponible | No disponible en la información proporcionada | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks frente a otros modelos de extracción de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La puntuación de práctica es el mejor caso: los datos sintéticos se modelaron sobre el formato del conjunto de práctica, y no se midieron diseños ni tipos de documento fuera de él.
- La respuesta no es JSON puro salvo que se desactive el razonamiento en la petición; un cliente que parsee toda la respuesta como JSON fallará en todos los registros.
- Las reuniones no están cubiertas: no hubo transcripciones de reuniones en el entrenamiento y la precisión de valores en las 15 reuniones de práctica es del 13,2 %.
- Los totales sobre muchas filas de extractos bancarios suelen ser incorrectos (por ejemplo, la suma de todos los adeudos UPI o el recuento de filas por encima de un umbral).
- Conjunto de test pequeño: 130 registros, con intervalos de confianza amplios.
- Solo texto: los documentos y llamadas llegan como texto OCR y transcripciones; la entrada de imagen no se entrenó ni se probó.
- Las entradas largas no se midieron para este modelo; el registro de práctica más largo es de unos 28.000 tokens.
- Riesgo de alucinación: no cuantificado en la model card; el entrenamiento con datos sintéticos exactos no garantiza exactitud sobre documentos reales.
- Sesgos conocidos: no documentados.
- Licencia Apache-2.0, que permite uso comercial con las obligaciones habituales de atribución y aviso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/giribalaji/qwen3.5-4b-s1-work
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Ajuste previo: https://huggingface.co/giribalaji/qwen3.5-4b-sob-json
- Conjunto de datos de entrenamiento (SOB): https://huggingface.co/datasets/interfaze-ai/sob
- Conjunto de práctica: https://huggingface.co/datasets/interfaze-ai/system-one-extraction

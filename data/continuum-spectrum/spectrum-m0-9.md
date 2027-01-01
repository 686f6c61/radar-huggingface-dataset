# continuum-spectrum/spectrum-m0.9

## Resumen

Spectrum M0.9 es un modelo de generacion de texto de pequeno tamano (596 millones de parametros) desarrollado por Continuum Technologies y publicado en Hugging Face bajo el identificador `continuum-spectrum/spectrum-m0.9`. Se trata de una version modificada de Qwen3-0.6B-Base sobre la que el autor ha aplicado un ajuste LoRA orientado a un caso concreto: que el modelo corrija afirmaciones falsas en lugar de limitarse a asentir. El resultado se ha fusionado en los pesos base, convertido a ONNX y cuantizado a 8 bits para su ejecucion en navegador.

El modelo esta planteado como una version temprana de prueba ("early test version") y su ambito de uso es deliberadamente acotado: responder un mensaje corto cada vez, en ingles, sin memoria de turnos anteriores. Por su tamano reducido y su empaquetado en ONNX y GGUF, resulta relevante para quienes exploran inferencia local en WebGPU (via Transformers.js) o en aplicaciones de escritorio basadas en llama.cpp, no como sustituto de modelos conversacionales de proposito general.

La informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens empleados ni resultados comparativos con otros modelos; los unicos datos de evaluacion publicados son una prueba propia y manual del autor sobre verificacion de afirmaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3-0.6B-Base (detalle interno no disponible) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (ONNX q8 para Transformers.js y GGUF q8_0 para llama.cpp) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (Transformers.js con WebGPU) y GGUF (q8_0) |

## Arquitectura y entrenamiento

Spectrum M0.9 parte de Qwen3-0.6B-Base, el modelo base de la familia Qwen3 de 0,6 mil millones de parametros, y anade un ajuste LoRA de 16 capas con rango 8 durante 1000 pasos sobre conversaciones cortas de ejemplo, centradas en la verificacion de afirmaciones. El adaptador se fusiona posteriormente en los pesos del modelo, se convierte a ONNX y se comprime a 8 bits para su uso en navegador. No se especifica si el entrenamiento implico datos adicionales mas alla de los ejemplos conversacionales, ni se detallan procesos de RLHF o DPO.

Como innovacion tecnica destacable, el autor documenta probabilidad nativa en formato distractores catolicos. Ahora bien, el usuario debe tenerse en cuenta que el prompt no utiliza la plantilla de chat del modelo base: se emplea texto plano con el formato `User: <pregunta>` seguido de una linea `Spectrum:`, y se recomienda decodificacion greedy (token mas probable en cada paso) con un maximo de aproximadamente 40 tokens nuevos y parada en `<|endoftext|>`. Para Transformers.js 4.4.0 con WebGPU es necesario fijar el tamano de cada entrada `kv_cache_dim` a `config.head_dim` antes de generar. Los archivos GGUF deben usarse tambien con este formato de texto plano, no con la plantilla de chat almacenada en el archivo.

## Capacidades

- Generacion de texto corto y respuesta a preguntas factuales breves en ingles.
- Verificacion basica de afirmaciones: el ajuste LoRA se diseno para que el modelo corrija enunciados falsos en lugar de aceptarlos.
- Inferencia en navegador mediante Transformers.js con WebGPU (dtype `q8`, `device: "webgpu"`, `use_external_data_format: true`).
- Inferencia en escritorio mediante llama.cpp y aplicaciones construidas sobre el.
- Generacion sin estado: no mantiene memoria de mensajes anteriores, por lo que no soporta conversaciones multi-turno.
- No se documenta soporte de tool calling, function calling, modo de razonamiento extendido (etiquetas think), capacidades de agente, vision ni audio.
- No se documenta capacidad multilingue: los metadatos y la model card indican unicamente ingles.

## Casos de uso

- Verificacion de afirmaciones sencillas en una interfaz web: integrar el modelo con Transformers.js y WebGPU para comprobar mensajes breves del usuario y señalar errores factuales, aprovechando que el ajuste LoRA se entreno especificamente para corregir enunciados falsos.
- Asistente de lectura offline en aplicaciones de escritorio: usar el GGUF q8_0 con llama.cpp para responder preguntas puntuales sin conexion a internet, en un tamano de archivo manejable y compatible con equipos de gama media.
- Filtro previo de contenido en formularios o chats: desplegar el modelo como comprobacion rapida de afirmaciones dudosas antes de enviar el texto a un modelo mayor de produccion, reduciendo coste de inferencia.
- Demo educativa de inferencia en navegador: sirve para ilustrar tecnicas de cuantizacion ONNX, WebGPU y flujos de Transformers.js en talleres o articulos tecnicos, dado su tamano reducido y el requisito documentado de ajustar `kv_cache_dim` a `config.head_dim`.
- Generacion de respuestas breves en aplicaciones consume-embedded: en escenarios donde solo se requiere un mensaje corto de hasta unos 40 tokens, el modelo puede operar como generador ligero con decodificacion greedy.
- Pruebas de concepto de ajuste LoRA y fusion de adaptadores: el modelo y su documentacion muestran el ciclo completo de partida de un base model pequeno (Qwen3-0.6B-Base), entrenamiento de un LoRA de rango 8 y empaquetado en ONNX y GGUF, util como referencia de reproducibilidad.
- Evaluacion de robustez frente a afirmaciones erroneas: utilizar su prueba manual publicada como plantilla para comparar como distintos modelos pequenos corrigen o repiten enunciados falsos.

## Benchmarks y rendimiento

Los unicos resultados publicados son una prueba propia del autor con 45 preguntas mas 14 reservadas que el modelo no vio durante el ajuste, con calificacion manual. El autor indica que las puntuaciones proceden de una build de procesador con el mismo tipo de compresion, no de los archivos ejecutados directamente en el navegador.

| Copia evaluada | 45 preguntas | 14 reservadas |
|---|---|---|
| Antes de la compresion | 39 | 12 |
| ONNX de 8 bits, ejecutado en el procesador | aproximadamente 39 | 12 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni equivalentes) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion; con 596 millones de parametros y cuantizacion de 8 bits, el peso de los parametros se situa en torno a 0,6 GB, a lo que se sumaria la memoria de activaciones y cache KV, no cuantificada por el autor.
- GPU recomendadas: no disponible. El autor recomienda WebGPU en navegador y llama.cpp en escritorio, sin listar modelos concretos de GPU.
- Ajuste en GPU de consumo: previsible por el tamano de los pesos (en torno a 600 MB en 8 bits), aunque no se proporcionan medidas de VRAM pico ni de rendimiento.
- Opciones de despliegue: Transformers.js 4.4.0 con WebGPU (dtype `q8`, `device: "webgpu"`, `use_external_data_format: true`, fijando `kv_cache_dim` a `config.head_dim`), llama.cpp y aplicaciones basadas en llama.cpp con el archivo `spectrum-m0.9-q8_0.gguf`. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia |
|---|---|---|---|---|
| spectrum-m0.9 | 596,0 M | no disponible | en | Apache 2.0 |
| Qwen3-0.6B-Base | 0,6 B | no disponible | no disponible en la informacion | no disponible en la informacion |

No se han publicado en la informacion disponible datos que permitan comparar el rendimiento de spectrum-m0.9 con Qwen3-0.6B-Base ni con otros modelos de la misma categoria. El unico punto de comparacion documentado es interno (antes y despues de la compresion a 8 bits), con 39/45 y 12/14 frente a aproximadamente 39/45 y 12/14 respectivamente.

## Limitaciones y advertencias

- Puede asentir ante afirmaciones falsas; el autor menciona explicitamente que ha dicho que el Sol gira alrededor de la Tierra.
- Riesgo de inventar hechos (alucinacion), documentado por el propio autor.
- No recuerda mensajes anteriores: diseno sin estado, no apto para conversaciones multi-turno.
- Entrenado solo con preguntas factuales cortas; las peticiones largas fallan con frecuencia.
- Solo ingles documentado.
- Uso en produccion: version temprana de prueba ("early test version"), con evaluacion limitada a una prueba manual de 45 preguntas y 14 reservadas, realizada por el autor.
- Requisitos de integracion especificos: prompt en texto plano `User: ...` / `Spectrum:`, decodificacion greedy, maximo de aproximadamente 40 tokens nuevos y parada en `<|endoftext|>`; usar la plantilla de chat almacenada en el GGUF puede producir resultados incorrectos.
- Gestion de licencia: Apache 2.0 heredada del modelo base; la model card exige mantener el archivo LICENSE. No consta restriccion adicional para uso comercial, pero el usuario debe verificar la licencia de Qwen3-0.6B-Base y las obligaciones de atribucion de los archivos derivados.
- Las puntuaciones publicadas no se obtuvieron ejecutando los archivos de navegador, sino una build de procesador con la misma compresion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/continuum-spectrum/spectrum-m0.9
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Repositorio GitHub con descargas en zip: https://github.com/spectrum-continuum/models

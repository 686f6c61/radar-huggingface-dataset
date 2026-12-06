# matsuxr/AvaAvaDance-MotionSuggestion

## Resumen

AvaAvaDance-MotionSuggestion es un paquete de modelos publicado por el desarrollador independiente matsuxr para la funcion de sugerencia de movimiento offline de su aplicacion AvaAvaDance (version Windows). No es un modelo de lenguaje generativo al uso, sino un pipeline de tres componentes que convierte texto multilingue en propuestas de movimiento para un avatar humanoide: un codificador de texto derivado de google/embeddinggemma-2, una cabeza de condicionamiento propia y una exportacion ONNX del denoiser Kimodo-SOMA de NVIDIA.

El modelo resuelve un problema concreto: permitir que un usuario describa con lenguaje natural (japones, ingles, chino o espanol) un movimiento y obtener una secuencia de pose SOMA30 a 30 fps que la aplicacion pueda aplicar a un avatar. El paquete agrupa el encoder GGUF, la cabeza de condicion ONNX y el denoiser ONNX, de modo que todo el proceso puede ejecutarse en local sin llamadas a servicios externos.

Por su naturaleza, es un modelo de nicho orientado a animacion y retargeting de avatares, no un asistente conversacional. El interes tecnico esta en la composicion del pipeline (embedding de 768 dimensiones a condicion de 2048, seguido de difusion con DDIM de 100 pasos) y en el empaquetado multiformato (GGUF mas ONNX) para despliegue de escritorio. El repositorio tiene 271.002.648 parametros reportados en safetensors y un tamano de 1,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de tres etapas: encoder de texto tipo transformer (EmbeddingGemma 2), cabeza MLP de condicionamiento y denoiser de difusion Kimodo SOMA30 exportado a ONNX |
| Parametros totales | 271.002.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (limite de procesamiento del encoder, incluyendo BOS y EOS) |
| Tipos de cuantizacion | Q8_0 para el encoder GGUF; ONNX en float32 para cabeza y denoiser |
| Idiomas soportados | ja, en, zh, es |
| Licencia | component-licenses (Apache 2.0 para el GGUF derivado de EmbeddingGemma 2; NVIDIA Open Model License para los ONNX de Kimodo) |
| Formato de pesos | GGUF (encoder) y ONNX (cabeza de condicion y denoiser) |

## Arquitectura y entrenamiento

El pipeline se divide en tres piezas. La primera es `ardy-text-v4-Q8_0.gguf`, un ajuste fino de google/embeddinggemma-2 cuantizado a Q8_0 que convierte el texto de entrada en un embedding de 768 dimensiones. El texto debe ir prefijado con `task: sentence similarity | query: `, se procesa en un maximo de 128 tokens y la salida se obtiene por average pooling y normalizacion L2. La segunda es `condition-head-v4.onnx`, una cabeza que transforma ese vector de 768 dimensiones en un vector de condicion de 2048 dimensiones, donde los primeros 1024 elementos codifican la raiz (root) y los 1024 restantes el cuerpo.

La tercera pieza es `kimodo-denoiser.onnx`, la exportacion ONNX del denoiser Kimodo SOMA30 de NVIDIA (base nvidia/Kimodo-SOMA-RP-ArdyRep-v1.2). Recibe el movimiento con ruido `float32[1,T,366]`, el vector de condicion `float32[1,1,2048]` y el timestep `int64[1]`, y devuelve caracteristicas de pose. La aplicacion ejecuta 100 pasos de DDIM actualizando la salida `clean` y emplea en el ultimo paso `pose` y `reference`. La pose resultante es SOMA30 a 30 fps. No se detallan en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; el ajuste fino se limita al encoder de texto y a la cabeza de condicionamiento.

## Capacidades

- Conversion de descripciones textuales de movimiento en secuencias de pose SOMA30 a 30 fps.
- Soporte multilingue de entrada en japones, ingles, chino y espanol.
- Generacion de movimiento condicionada por texto mediante difusion (DDIM, 100 pasos).
- Separacion de la condicion en componente de raiz y componente de cuerpo (1024 + 1024 dimensiones).
- Ejecucion totalmente offline en escritorio, sin dependencia de API.
- Integracion con la aplicacion AvaAvaDance y su sistema de retargeting de avatares.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; no es un modelo conversacional.
- No dispone de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Animacion de avatares en tiempo de autoria: un animador describe con una frase el movimiento deseado y el pipeline genera una propuesta de pose que luego se retoca manualmente, acelerando el blocking inicial.
- Previsualizacion rapida en produccion de videojuegos: generar borradores de animacion para humanoides antes de la captura de movimiento definitiva, reduciendo el coste de iteracion en las primeras fases.
- Herramientas de creacion para usuarios no tecnicos: la aplicacion AvaAvaDance permite a un usuario sin conocimientos de animacion obtener movimientos a partir de texto en su propio idioma, gracias al soporte de ja, en, zh y es.
- Prototipado de experiencias interactivas: integrar la sugerencia de movimiento en demos de realidad virtual o aplicaciones de escritorio donde el avatar responde a instrucciones textuales sin conexion.
- Generacion de variantes de movimiento: al ser un modelo de difusion, repetir el muestreo con distinta semilla produce propuestas alternativas para un mismo prompt, util para explorar opciones creativas.
- Investigacion en text-to-motion: servir como referencia reproducible de un pipeline completo (encoder mas cabeza mas denoiser) exportado a ONNX y GGUF para experimentos de condicionamiento textual de movimiento.
- Despliegue en entornos sin red: al ejecutarse en local con GGUF y ONNX, encaja en estudios o equipos con requisitos de confidencialidad que no pueden enviar prompts a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 1,5 GB, por lo que el conjunto de pesos en Q8_0 y float32 cabe holgadamente en GPUs de consumo, aunque el pico de memoria depende de la longitud T de la secuencia de movimiento y del backend ONNX.
- GPU recomendadas: no disponibles en la informacion proporcionada; al ser un pipeline pequeno (271 millones de parametros) es razonable esperar que funcione en GPUs de gama media, pero no se confirma con datos del autor.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del paquete, aunque no se especifican modelos concretos ni minimos.
- Opciones de despliegue: llama.cpp u otro runtime GGUF para el encoder; ONNX Runtime para la cabeza de condicion y el denoiser; la aplicacion AvaAvaDance incluye su propio sampler en C#.
- Latencia y throughput: no disponibles. El sampler emplea 100 pasos de DDIM, lo que condiciona el coste por generacion, pero no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AvaAvaDance-MotionSuggestion | 271 M | 128 tokens (encoder) | Texto a movimiento de avatar (SOMA30) | component-licenses (Apache 2.0 + NVIDIA Open Model License) | Hugging Face, integrado en AvaAvaDance |
| google/embeddinggemma-2 | no disponible | no disponible | Embeddings de texto | no disponible en la informacion | Hugging Face (modelo base) |
| nvidia/Kimodo-SOMA-RP-ArdyRep-v1.2 | no disponible | no disponible | Denoiser de movimiento SOMA | NVIDIA Open Model License | Hugging Face (modelo base) |

No se dispone de datos de benchmarks ni de modelos comparables de la misma categoria con metricas publicadas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no responde preguntas, no genera codigo ni mantiene conversaciones; su unica salida es movimiento de avatar.
- Ventana de contexto muy corta (128 tokens incluyendo BOS y EOS), lo que limita la complejidad de los prompts de movimiento.
- Cobertura linguistica restringida a ja, en, zh y es; otros idiomas pueden degradar la calidad del condicionamiento.
- Al ser un modelo de difusion, la salida es estocastica y puede requerir varias muestras para obtener un movimiento plausible; no se documentan tasas de exito.
- Licencia compuesta: el uso comercial exige revisar el NOTICE.txt y respetar simultaneamente la Apache 2.0 del GGUF derivado y la NVIDIA Open Model License de los ONNX de Kimodo.
- Dependencia de la implementacion de AvaAvaDance para el muestreo y el retargeting; usar el modelo de forma aislada requiere reimplementar el sampler DDIM y la gestion de la pose.
- Sin descargas ni likes en el momento de la consulta y con fecha de creacion reciente, por lo que no hay evidencia de comunidad ni validacion externa.
- No se documentan sesgos, riesgos de alucinacion en el sentido linguistico ni evaluaciones de calidad del movimiento generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matsuxr/AvaAvaDance-MotionSuggestion
- Repositorio AvaAvaDance: https://github.com/matsuvr/AvaAvaDance
- Documentacion de integracion del modelo: https://github.com/matsuvr/AvaAvaDance/blob/main/Docs/motion-suggestion.md
- Implementacion del sampler en C#: https://github.com/matsuvr/AvaAvaDance/blob/main/Native/Desktop/Windows/KimodoMotionSuggestion.cs
- Codigo de escritorio Windows: https://github.com/matsuvr/AvaAvaDance/tree/main/Native/Desktop/Windows
- Aviso de licencias y atribuciones: https://huggingface.co/matsuxr/AvaAvaDance-MotionSuggestion/blob/main/NOTICE.txt
- Licencia Apache 2.0: https://huggingface.co/matsuxr/AvaAvaDance-MotionSuggestion/blob/main/LICENSE-Apache-2.0.txt
- Licencia NVIDIA Open Model: https://huggingface.co/matsuxr/AvaAvaDance-MotionSuggestion/blob/main/LICENSE-NVIDIA-Open-Model.txt
- Modelo base del encoder: https://huggingface.co/google/embeddinggemma-2
- Modelo base del denoiser: https://huggingface.co/nvidia/Kimodo-SOMA-RP-ArdyRep-v1.2

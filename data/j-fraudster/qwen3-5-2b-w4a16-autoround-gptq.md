# J-Fraudster/Qwen3.5-2B-W4A16-AutoRound-GPTQ

## Resumen

Qwen3.5-2B-W4A16-AutoRound-GPTQ es una version cuantizada a 4 bits del modelo multimodal Qwen/Qwen3.5-2B, publicada por el usuario J-Fraudster. Se trata de un checkpoint de inferencia, no de un modelo entrenado desde cero: los pesos originales en FP16 se han comprimido mediante AutoRound, el metodo de cuantizacion basado en descenso de gradiente con signo desarrollado por Intel, en configuracion W4A16 (pesos de 4 bits, activaciones en FP16). El resultado ocupa 2,7 GB en el repositorio y declara 2.213.241.664 parametros, aproximadamente la mitad de memoria que el modelo base.

El modelo conserva la pipeline image-text-to-text del original, por lo que mantiene capacidad de procesamiento de imagen y texto. La cuantizacion se ha realizado con una configuracion orientada a preservar precision: grupo de 32, simetria, 1000 iteraciones y 512 muestras de calibracion con longitud de secuencia 4096, ademas de Torch Compile activado durante el proceso.

La relevancia practica de esta ficha es doble: por un lado, permite desplegar un modelo multimodal de ~2,2 mil millones de parametros en GPUs de gama media o consumer; por otro, el autor declara soporte de MTP (Multi-Token Prediction), lo que habilita decodificacion especulativa en backends compatibles como vLLM. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-2B; familia Qwen3.5, transformer multimodal) |
| Parametros totales | 2.213.241.664 (~2,2 B) |
| Parametros activos | no aplica (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible (la calibracion usa secuencias de 4096 tokens) |
| Tipos de cuantizacion | W4A16: pesos INT4, activaciones FP16; grupo de 32, simetrica, AutoRound con 1000 iteraciones y 512 muestras de calibracion |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato GPTQ/AutoRound compatible con AutoGPTQ, vLLM y SGLang) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Por la nomenclatura de la familia Qwen3.5 y la pipeline declarada (image-text-to-text), se trata de un transformer multimodal con capacidad de entrada de imagen y texto, pero no se especifican el numero de capas, dimensiones ocultas, mecanismo de atencion ni el encoder visual empleado. Tampoco se documentan los datos de entrenamiento del modelo original (numero de tokens, composicion del corpus, fases de RLHF o DPO).

Lo que si esta documentado es el proceso de cuantizacion. AutoRound aplica descenso de gradiente con signo para ajustar los pesos cuantizados minimizando el error respecto al modelo en FP16, en lugar de usar redondeo simple. La configuracion empleada es de alta precision: 1000 iteraciones, 512 muestras de calibracion, longitud de secuencia 4096, cuantizacion simetrica con tamano de grupo 32 y Torch Compile activado. Ademas, el autor indica que la cuantizacion se realizo con MTP habilitado, lo que preserva la cabeza de prediccion multi-token necesaria para decodificacion especulativa.

La innovacion tecnica mas destacable es precisamente ese soporte de MTP: el checkpoint puede servirse con decodificacion especulativa en vLLM mediante el parametro `--speculative_config '{"method":"mtp","num_speculative_tokens":3}'`, con 1 token especulativo como valor estable por defecto.

## Capacidades

- Generacion de texto y razonamiento en el mismo rango de capacidades que el modelo base Qwen3.5-2B.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y extraccion de informacion de documentos escaneados.
- Decodificacion especulativa mediante MTP, con ganancia de throughput en backends compatibles.
- Compatibilidad con tool calling y function calling: no confirmada en la informacion disponible, aunque es habitual en la familia Qwen; debe verificarse contra la model card del modelo base.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el repositorio no declara lista de idiomas.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de datos de documentos escaneados: el modelo recibe la imagen de una factura o albaran y devuelve campos estructurados en JSON. La cuantizacion W4A16 reduce el coste por instancia, lo que hace viable procesar lotes grandes en una sola GPU de 8-12 GB.
- Clasificacion y moderacion de contenido visual: etiquetado de imagenes subidas por usuarios en plataformas con moderacion automatizada, usando el modelo como primer filtro antes de la revision humana.
- Asistente de accesibilidad: descripcion en lenguaje natural de imagenes para lectores de pantalla, desplegado en local o en un servidor modesto gracias a los 2,7 GB de pesos.
- Prototipado rapido de aplicaciones multimodales: al caber en GPUs consumer, sirve como modelo de desarrollo para validar pipelines de vision-lenguaje antes de escalar a modelos mayores.
- Servicio de inferencia de alto throughput: con MTP y decodificacion especulativa en vLLM, adecuado para endpoints con muchas peticiones concurrentes de bajo coste computacional.
- Procesamiento por lotes en el borde: despliegue en estaciones de trabajo con una sola RTX 4090 o similar para tareas de analisis de imagenes sin conexion a la nube.
- Generacion asistida en entornos con restricciones de memoria: cuando el modelo base FP16 no cabe en la GPU disponible, esta version permite mantener la funcionalidad multimodal con la mitad de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones multimodales, ni comparaciones de degradacion respecto al modelo base FP16. Tampoco se documentan cifras de latencia o throughput medidas.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 2,7-3,5 GB solo para pesos en W4A16; con cache KV y overhead de runtime, un despliegue realista parte de 4-6 GB para contextos moderados.
- Cabe en GPUs consumer: si, en tarjetas con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 3070, RTX 4070, RTX 4090). En 6 GB puede ser ajustado segun longitud de contexto y backend.
- GPUs de centro de datos recomendadas para produccion: L4, L40S, A10G, A100 y H100, con margen amplio para batching y contextos largos.
- Opciones de despliegue: vLLM (con soporte de MTP via `speculative_config`), SGLang, AutoGPTQ y transformers con kernels compatibles con AutoRound GPTQ.
- Latencia y throughput: no disponibles; la model card solo indica que MTP mejora el throughput y que `num_speculative_tokens=1` es el valor estable por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| J-Fraudster/Qwen3.5-2B-W4A16-AutoRound-GPTQ | 2,2 B | no disponible | W4A16 AutoRound, grupo 32 | Apache 2.0 | Hugging Face, 35 descargas |
| Qwen/Qwen3.5-2B (base) | 2,2 B | no disponible | FP16/BF16 original | Apache 2.0 | Hugging Face, modelo oficial |
| Otras cuantizaciones de Qwen3.5-2B (GPTQ, AWQ, GGUF) | 2,2 B | no disponible | 4 bits con distintos metodos | Apache 2.0 | Hugging Face, segun autor |

La comparacion cuantitativa de rendimiento entre estas variantes no esta disponible: no se han publicado evaluaciones que midan la degradacion de esta cuantizacion frente al modelo base ni frente a alternativas AWQ o GGUF.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce degradacion respecto al modelo FP16; el autor no publica metricas que cuantifiquen esa perdida, por lo que debe validarse en el caso de uso concreto antes de produccion.
- Repositorio de terceros: el autor es un usuario individual (J-Fraudster) y la model card menciona internamente otro identificador (JW-Hubs), lo que sugiere republicacion o falta de trazabilidad. Para produccion conviene verificar la integridad de los pesos contra el modelo base oficial.
- El numero de descargas es muy bajo (35) y no hay likes, lo que implica escasa validacion por parte de la comunidad.
- No se declara la lista de idiomas soportados; el rendimiento fuera del ingles y el chino no esta documentado.
- No se especifica la longitud de contexto real del modelo base en esta ficha; usar contextos largos sin verificar puede degradar la calidad.
- Riesgo de alucinacion inherente a los modelos de ~2 B de parametros, especialmente en tareas de razonamiento complejo y en la lectura de imagenes con texto denso.
- Sesgos: no documentados por el autor; al no haber informacion sobre el corpus de entrenamiento del modelo base, no es posible evaluar sesgos de genero, etnicos o culturales.
- El soporte de MTP depende del backend: solo funciona en servidores que implementen decodificacion especulativa con metodo MTP (vLLM en versiones recientes). En otros runtimes se pierde esa ventaja.
- Licencia Apache 2.0 permite uso comercial, pero al ser un derivado conviene conservar los avisos de atribucion del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/J-Fraudster/Qwen3.5-2B-W4A16-AutoRound-GPTQ
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- AutoRound (Intel): https://github.com/intel/auto-round

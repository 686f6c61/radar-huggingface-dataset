# drakarah/Qwen4-35B-A3B-GPTQ-INT4

## Resumen

Qwen4-35B-A3B-GPTQ-INT4 es una cuantizacion de 4 bits (INT4, grupo de 128, simetrica, escalas con recorte MSE) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario drakarah. El modelo base es un transformer de tipo mixture-of-experts (MoE) desarrollado por Alibaba Qwen, con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token, segun se deduce de la nomenclatura A3B. La cuantizacion cubre los expertos enrutados, las capas densas y la cabeza de salida, y se ha empaquetado en un layout de checkpoint especifico para el builder del fork TensorRT Edge-LLM.

El repositorio no es un checkpoint generico para Transformers: esta pensado para desplegarse en Jetson AGX Orin (arquitectura sm_87) mediante el builder del fork mencionado. La model card lo declara explicitamente como trabajo en curso y su finalidad es servir de base a un banco de pruebas sin tener que ejecutar el proceso de cuantizacion GPTQ. La licencia es Apache-2.0, heredada del modelo base.

La relevancia actual es doble: por un lado, permite ejecutar un MoE de 35.000 millones de parametros en hardware de borde con memoria limitada gracias a la cuantizacion INT4; por otro, ilustra el patron de empaquetado especifico que exigen los runtimes de inferencia optimizados, alejado del formato estandar de safetensors para Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), segun nomenclatura del modelo base |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ INT4, grupo de 128, simetrica, escalas con recorte MSE |
| Idiomas soportados | no disponible (texto de calibracion en neerlandes, ingles y frances) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con layout TensorRT Edge-LLM (`model-experts-*`, `model-dense-*`, `model-rest-*`, `model-top`, `model-head`, `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 35.000 millones de parametros totales de los que solo 3.000 millones se activan por token, lo que reduce el coste computacional por paso de decodificacion a costa de un mayor uso de memoria. La model card del derivado no detalla el numero de expertos, la funcion de enrutamiento ni la composicion del dataset de entrenamiento del modelo base, por lo que esos datos no estan disponibles en la informacion proporcionada.

La innovacion de este repositorio es la cuantizacion: los expertos enrutados, las capas densas y la cabeza se cuantizan a INT4 con GPTQ calibrado sobre texto generico de Wikipedia en neerlandes, ingles y frances, ademas de codigo. Los shards `ngram-model-*.safetensors` corresponden a los embeddings n-gram del modelo base sin modificar, y `qwen4_ngram.json` los indexa con rutas relativas al repositorio. El tokenizador, la plantilla de chat y la configuracion de generacion son los del modelo base.

## Capacidades

- Generacion de texto y razonamiento: capacidades heredadas del modelo base Qwen4-35B-A3B, no documentadas en esta ficha.
- Codigo y matematicas: presumibles por la familia del modelo base, sin datos verificables en la informacion disponible.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el texto de calibracion incluye neerlandes, ingles y frances, pero eso no define los idiomas soportados por el modelo.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Inferencia en dispositivo de borde: el checkpoint esta empaquetado para el builder de TensorRT Edge-LLM en Jetson AGX Orin (sm_87), de modo que se puede desplegar un MoE de 35B en una plataforma embebida con memoria unificada limitada.
- Banco de pruebas de cuantizacion: al incluir los pesos ya cuantizados, permite medir latencia, throughput y calidad de un MoE INT4 sin repetir el proceso GPTQ, que es costoso en GPU y tiempo.
- Evaluacion comparativa de precision INT4: util para contrastar la degradacion de calidad frente al modelo base en tareas de generacion y razonamiento, usando el mismo tokenizador y plantilla de chat.
- Prototipado de asistentes locales sin conexion: en escenarios de privacidad donde los datos no pueden salir del dispositivo, el modelo puede ejecutarse en hardware embebido con la pila TensorRT.
- Investigacion sobre empaquetado de checkpoints: sirve como referencia del layout `model-experts-*`/`model-dense-*` para quienes adapten otros MoE a runtimes optimizados.
- Validacion de pipelines de calibracion: permite reproducir y comparar el efecto de una calibracion generica multilingue frente a calibraciones especificas de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con cuantizacion INT4 y 35.000 millones de parametros, el peso de los pesos ronda los 17,5 GB en bruto; el uso real depende de los buffers del runtime y de la memoria unificada del dispositivo.
- GPU recomendadas: Jetson AGX Orin (sm_87) es el objetivo declarado; no se documentan otras GPU compatibles con este layout.
- GPU de consumo: no disponible; el checkpoint no es un formato estandar de Transformers, por lo que no se puede cargar directamente en llama.cpp, Ollama o vLLM sin conversion.
- Opciones de despliegue: builder del fork TensorRT Edge-LLM; no se mencionan vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GPTQ-INT4 (este) | 35B | 3B | no disponible | Apache-2.0 | TensorRT Edge-LLM INT4 |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache-2.0 | safetensors (Transformers) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card lo declara explicitamente como trabajo en curso: la documentacion esta incompleta y el repositorio puede cambiar sin aviso.
- No es un checkpoint de proposito general para Transformers: requiere el builder del fork TensorRT Edge-LLM y no se carga con las herramientas habituales.
- La calibracion GPTQ uso texto generico de Wikipedia (neerlandes, ingles, frances) y codigo, no prompts de la aplicacion; la precision en dominios especificos puede degradarse.
- La cuantizacion INT4 introduce perdida de calidad frente al modelo base; no se han publicado mediciones de esa degradacion.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; se heredan los del modelo base.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de cualquier componente de terceros.
- El hardware objetivo es Jetson AGX Orin (sm_87); no hay garantia de funcionamiento en otras plataformas.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/drakarah/Qwen4-35B-A3B-GPTQ-INT4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B

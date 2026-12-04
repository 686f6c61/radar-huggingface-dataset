# aakaashj/Inkling-2-Small-TFQ3-4bit

## Resumen

Inkling-2-Small-TFQ3-4bit es una cuantizacion de 4 bits del modelo Thinking Machines Inkling-2-Small, publicada por el usuario aakaashj. Emplea el formato TFQ3 de TensorFold, que aplica una cuantizacion uniforme de cuatro bits a los pesos de los expertos (MoE) y mantiene el resto de pesos en Safetensors. El resultado es un checkpoint de aproximadamente 311,10 GB (289,74 GiB) que incluye los activos MTP (multi-token prediction) del modelo original.

El modelo base Inkling-2-Small pertenece a la familia Inkling de Thinking Machines y esta disenado para generacion de texto y conversacion. La cuantizacion busca reducir el coste de almacenamiento y el ancho de banda de memoria respecto a los pesos originales, manteniendo la estructura de expertos y el modulo de prediccion multi-token. Es relevante para quienes necesitan desplegar el modelo en entornos con VRAM limitada o con requisitos de latencia ajustados, siempre que dispongan del runtime TensorFold.

La licencia es Apache 2.0, lo que permite uso comercial y modificacion, aunque el modelo esta marcado con `inference: false` en su model card y requiere un adaptador especifico de TensorFold para Inkling-2-Small TFQ3, instalado por separado. No se dispone de informacion sobre el numero de parametros, la longitud de contexto ni los idiomas soportados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la estructura de pesos por capas y expertos; incluye modulo MTP (multi-token prediction) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ3 de 4 bits uniforme sobre los expertos; pesos densos y auxiliares en Safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | TensorFold TFQ3 (`layer_*.tffpw`), Safetensors (`dense-source/`), activos MTP en `auxiliary/`, tablas `pw_v3_tables.bin` |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo Inkling-2-Small de Thinking Machines, no un modelo entrenado desde cero. La estructura de archivos revela una arquitectura de mezcla de expertos: los pesos de los expertos se almacenan en ficheros `layer_*.tffpw` con cuantizacion uniforme de cuatro bits, mientras que los pesos no expertos (densos) y su indice se conservan en `dense-source/`. El directorio `auxiliary/` contiene los pesos MTP, una proyeccion y la configuracion asociada, lo que indica que el modelo incorpora prediccion multi-token como componente de decodificacion.

El runtime TensorFold lee conjuntamente los ficheros TFQ3 y los Safetensors, aplicando tablas de busqueda (`pw_v3_tables.bin`) para reconstruir los valores cuantizados. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original. La innovacion tecnica destacable es el propio formato TFQ3 y sus kernels nativos, orientados a reducir el tamano de los expertos manteniendo la fidelidad numerica mediante tablas de cuantizacion.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (`text-generation`).
- Prediccion multi-token (MTP) integrada mediante los pesos auxiliares, orientada a acelerar la decodificacion.
- Estructura de mezcla de expertos, que permite activar solo un subconjunto de parametros por token (el numero exacto no esta disponible).
- Soporte de plantilla de chat y ficheros de procesador incluidos en el repositorio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling, agentes y modos de razonamiento explicito: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue de generacion de texto en entornos con VRAM limitada: la cuantizacion de 4 bits reduce el espacio de los pesos de los expertos frente al modelo original, lo que permite alojar el checkpoint en nodos con menos memoria por GPU, siempre que se use el runtime TensorFold.
- Servicio de chat conversacional: el repositorio incluye plantilla de chat y ficheros de tokenizador, por lo que puede exponerse como endpoint de conversacion multi-turno una vez cargado con TensorFold.
- Investigacion sobre cuantizacion de MoE: el formato TFQ3 con tablas de busqueda y expertos uniformes de cuatro bits sirve como caso de estudio para medir la perdida de calidad frente a los pesos originales.
- Evaluacion de decodificacion especulativa con MTP: los pesos auxiliares de prediccion multi-token permiten experimentar con tecnicas de aceleracion de inferencia en produccion.
- Prototipado de asistentes internos: al ser Apache 2.0, puede integrarse en herramientas corporativas sin restricciones de licencia, sujeto a la disponibilidad del runtime.
- Benchmarking de infraestructura: el tamano de 311 GB y la separacion entre expertos y pesos densos permiten medir throughput y latencia de pipelines de carga selectiva de expertos en clústeres con almacenamiento rapido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el checkpoint ocupa aproximadamente 311,10 GB en disco, por lo que la inferencia requiere un nodo multi-GPU o un sistema con memoria unificada de capacidad comparable.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el volumen de pesos, se necesitan configuraciones de clase A100/H100 multiples o equivalentes.
- GPU de consumo: no cabe en una unica GPU de consumo (RTX 4090 con 24 GB) sin tecnicas adicionales de offloading no documentadas.
- Opciones de despliegue: exclusivamente TensorFold con el adaptador Inkling-2-Small TFQ3; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Inkling-2-Small-TFQ3-4bit (este) | no disponible | no disponible | TFQ3 4 bits | Apache 2.0 | TensorFold |
| Thinking Machines Inkling-2-Small (original) | no disponible | no disponible | pesos completos | Apache 2.0 (segun modelo base) | no disponible |
| Otras cuantizaciones del mismo modelo base | no disponible | no disponible | no disponible | Apache 2.0 | no disponible |

No se dispone de datos suficientes para comparar parametros, contexto ni rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion de 4 bits puede introducir degradacion de calidad respecto al modelo original; no se documentan evaluaciones comparativas.
- Requiere el runtime TensorFold y el adaptador especifico; no es compatible con stacks de inferencia habituales como vLLM, llama.cpp o TGI.
- La model card marca `inference: false`, lo que indica que el repositorio no esta pensado para inferencia directa sin el runtime externo.
- El checkpoint ocupa 311,10 GB, lo que exige infraestructura de almacenamiento y memoria considerable.
- No se documentan sesgos conocidos, riesgos de alucinacion ni limitaciones de idioma en la informacion proporcionada.
- Aunque la licencia es Apache 2.0, deben conservarse los avisos de copyright y licencia del modelo original y de los componentes de TensorFold.
- El numero de descargas (31) y de likes (0) es bajo, por lo que la validacion comunitaria es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aakaashj/Inkling-2-Small-TFQ3-4bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Organizacion Thinking Machines: https://huggingface.co/thinkingmachines
- Implementacion y formato TFQ: https://github.com/ashhart/TFQ
- Runtime TensorFold: https://github.com/ashhart/TensorFold
- Perfil TensorFold en Hugging Face: https://huggingface.co/TensorFold
- Perfil de Ash Hart: https://github.com/ashhart

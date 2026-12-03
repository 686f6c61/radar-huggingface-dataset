# jmbell88/Gemma-4-31B-Coyote

## Resumen

Gemma-4-31B-Coyote es una cuantización de `google/gemma-4-31B-it`, el modelo de lenguaje instruido de Google DeepMind publicado bajo licencia Apache 2.0. La ha producido el usuario jmbell88 y no modifica el modelo ni su entrenamiento: solo altera el formato de los pesos. Concretamente, aplica GPTQ sobre las capas lineales del decodificador para obtener pesos NVFP4 (elementos FP4 E2M1 empaquetados de dos en dos por byte, con una escala FP8 E4M3 por grupo de 16 valores y una escala global FP32 por tensor), manteniendo en BF16 los embeddings, las normas, el codificador de visión y su proyección.

La relevancia de esta ficha es acotada y conviene subrayarla: los pesos están construidos exclusivamente para Coyote, el motor de inferencia privado que integra la aplicación de escritorio Mimir. La model card advierte de que llama.cpp, vLLM, Transformers, SGLang, TGI, Ollama y LM Studio fallarán al cargarlos o producirán salidas incorrectas. Para cualquier otro motor debe usarse el modelo original de Google.

El resultado es un artefacto de 21,24 GB en un único `model.safetensors`, pensado para ejecutarse en GPUs NVIDIA de la serie RTX 50 con 32 GiB de VRAM, con un consumo medido de aproximadamente 28,5 GiB a 16k de contexto con caché de prefijos activa. No es, por tanto, un modelo para desplegar en infraestructura propia genérica, sino una pieza de un ecosistema cerrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma4` (`Gemma4ForConditionalGeneration`), transformer denso, 60 capas de decodificador, hidden size 5376 |
| Parametros totales | 19.252.868.972 (19,25 mil millones, segun safetensors) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens en la configuracion medida de referencia (`--ctx 16384`); el maximo del modelo base no se detalla en la informacion disponible |
| Tipos de cuantizacion | NVFP4 con GPTQ (calibrado, busqueda de escala 4, sin rotacion); embeddings, normas, `q_norm`/`k_norm`, `layer_scalar` y vision encoder en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Gemma 4; ver pagina de licencia de Gemma 4) |
| Formato de pesos | safetensors (NVFP4 empaquetado, layout propietario de Coyote); incluye `config.json`, `tokenizer.json`, `tokenizer_config.json`, `chat_template.jinja`, `generation_config.json`, `processor_config.json`, `hf_quant_config.json` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de la familia Gemma 4, con 60 capas de decodificador y un tamano oculto de 5376, configurado como `Gemma4ForConditionalGeneration`, lo que implica que el grafo incluye un codificador de vision y su proyeccion de embeddings. El número de parametros reales del checkpoint (19,25 mil millones) no coincide con el "31B" del nombre del repositorio base, discrepancia que la informacion disponible no explica.

El autor no ha reentrenado ni ajustado el modelo: la unica intervencion es la cuantizacion. Las capas lineales del decodificador y la cabeza de salida (`lm_head`) se convierten a NVFP4 mediante GPTQ calibrado, un algoritmo que ajusta los pesos capa a capa minimizando el error de reconstruccion sobre un conjunto de calibracion, en lugar de aplicar un simple redondeo al mas cercano. Cada grupo de 16 valores comparte una escala FP8 E4M3 y cada tensor una escala global FP32. Se preservan en BF16 los elementos sensibles a la precision: embeddings de tokens, normas, `q_norm`/`k_norm`, `layer_scalar` y todo el codificador de vision. El tokenizador, la plantilla de chat y los archivos de generacion y procesador son los originales de Gemma 4. No hay informacion sobre el dataset de calibracion empleado.

## Capacidades

- Generacion de texto y conversacion multi-turno, al ser la variante instruction-tuned de Gemma 4.
- Procesamiento de imagenes: el codificador de vision se conserva en BF16 y la model card confirma soporte de entradas de imagen.
- Audio no soportado en esta compilacion (el catalogo de Mimir lo marca explicitamente como no disponible).
- Razonamiento, codigo y matematicas: capacidades heredadas del modelo base; no se documentan variantes especificas en esta ficha.
- Tool calling y function calling: no documentado en la informacion disponible.
- Uso como agente y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: no documentadas (idiomas no disponibles).
- Modo thinking, decodificacion especulativa u otras optimizaciones: no documentadas.

## Casos de uso

- Asistente de escritorio integrado en Mimir: el escenario natural del artefacto. El usuario selecciona el modelo en el catalogo del asistente Ravens y Coyote lo descarga y ejecuta con su ruta de pesos NVFP4; es el unico flujo soportado por el autor.
- Analisis de capturas y documentos con imagenes en local: al conservar el codificador de vision en BF16, permite describir o extraer informacion de imagenes sin enviar datos a un servicio externo, algo relevante en entornos con requisitos de privacidad.
- Conversaciones largas en estacion de trabajo: con 16k de contexto y cache de prefijos activa, encaja en tareas de resumen y dialogo sobre documentos extensos ejecutadas en una unica RTX 5090.
- Prototipado de asistentes ofimaticos en Windows/Linux con GPU de consumo de gama alta: la cuantizacion a 4 bits reduce el peso en VRAM hasta unos 28,5 GiB, lo que permite mantener el modelo residente en una GPU de 32 GiB mientras se trabaja con otras aplicaciones.
- Evaluacion comparativa de cuantizaciones: util para medir la degradacion que introduce NVFP4 frente al modelo original en una tarea concreta, tal como recomienda el propio autor.
- Despliegue de demostraciones internas sin conexion: al ser un paquete autocontenido de 21,24 GB, se puede distribuir a equipos con hardware compatible y operar sin acceso a red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay cifras para esta compilacion y advierte de que NVFP4 es un formato de 4 bits con perdida, por lo que deben medirse las diferencias frente al original en la tarea propia antes de confiar en el modelo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 28,5 GiB con Coyote a 16k de contexto y pool de cache de prefijos activo; unos 26,5 GiB con el pool desactivado (cifras medidas con Coyote 1.6.0 en una RTX 5090 de 32 GiB).
- GPU recomendadas: exclusivamente tarjetas NVIDIA de la serie RTX 50. Coyote solo funciona en esa generacion.
- GPU de consumo: si, en RTX 5090 (32 GiB). Una tarjeta con menos memoria libre obtiene un pool de cache menor; el autor no garantiza el funcionamiento por debajo de ese umbral.
- Opciones de despliegue: unicamente Coyote dentro de la aplicacion Mimir. No hay soporte para vLLM, llama.cpp, Ollama, TGI, SGLang, Transformers ni LM Studio.
- Latencia y throughput: no disponibles. El contexto mas largo incrementa el consumo de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Motores soportados |
|---|---|---|---|---|---|
| Gemma-4-31B-Coyote (este) | 19,25 mm | 16k en la config medida | NVFP4 GPTQ (safetensors) | Apache 2.0 | Solo Coyote (RTX 50) |
| `google/gemma-4-31B-it` | 31B (segun nombre; no verificado) | no disponible en esta ficha | BF16 (safetensors) | Apache 2.0 | Ecosistema estandar (Transformers, vLLM, etc.) |
| Otras cuantizaciones de Gemma 4 (GGUF, AWQ, GPTQ estandar) | variable | variable | GGUF, AWQ, GPTQ | Apache 2.0 | llama.cpp, vLLM, Ollama, LM Studio |

La comparacion relevante es contra el modelo original: este build reduce el peso en disco y en VRAM a costa de introducir perdida de precision y de atarse a un motor propietario. Frente a cuantizaciones de 4 bits convencionales, la diferencia practica es la portabilidad: las alternativas estandar se ejecutan en multiples motores, mientras que esta solo funciona con Coyote.

## Limitaciones y advertencias

- Bloqueo de motor: los pesos no cargan en llama.cpp, vLLM, Transformers, SGLang, TGI, Ollama ni LM Studio, o producen salidas incorrectas. El autor no ofrece soporte para otros motores.
- Dependencia de hardware: requiere una GPU NVIDIA de la serie RTX 50; no funciona en generaciones anteriores ni en GPUs de otros fabricantes.
- Perdida de calidad: NVFP4 es un formato de 4 bits con perdida y no hay benchmarks publicados que cuantifiquen la degradacion.
- Idiomas no documentados: no se especifica la cobertura linguistica de esta compilacion.
- Sin soporte de audio, pese a que el modelo base podria tener otras modalidades.
- Riesgo de alucinacion inherente al modelo base; deben seguirse las limitaciones indicadas en la model card original de Google.
- Licencia Apache 2.0, pero sujeta tambien a los terminos de uso de Gemma 4 enlazados por el autor; conviene revisarlos antes de un uso comercial.
- Adopcion muy baja (55 descargas, 0 likes) y publicacion reciente: no hay validacion independiente de la calidad del artefacto.
- El numero de parametros del checkpoint (19,25 mm) no concuerda con la denominacion "31B" del modelo base, lo que conviene verificar antes de dimensionar infraestructura.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jmbell88/Gemma-4-31B-Coyote
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license

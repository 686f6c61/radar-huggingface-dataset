# Jerimyhawk/Qwen4-35B-A3B-Unbound-StyleTune-BCQ

## Resumen

Qwen4-35B-A3B-Unbound-StyleTune-BCQ es una version cuantizada con BCQ del modelo nsrag2030/Qwen4-35B-A3B-Unbound-StyleTune, un fine-tuning de estilo sobre la familia Qwen4 de arquitectura Mixture-of-Experts. La variante publicada por el usuario Jerimyhawk esta preparada especificamente para el motor Vulkan PreonStar (p36-server), lo que la orienta a inferencia local sobre GPU de consumo sin depender de CUDA.

El modelo parte de una arquitectura MoE con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun indica el propio nombre del checkpoint. La cuantizacion BCQ con preset `bcq-s` reduce los pesos de los expertos a 2,670 bits por peso (bpw), lo que permite almacenar el repositorio en 25,1 GB e inferir con una ventana de contexto configurable de hasta 65.536 tokens.

Su relevancia es acotada pero concreta: es una de las pocas publicaciones que combina un modelo MoE de este tamano con un formato de cuantizacion de muy baja precision disenado para un runtime Vulkan alternativo, con decodificacion especulativa MTP integrada. No hay datos publicados de evaluacion, licencia declarada ni idiomas soportados, por lo que cualquier uso en produccion exige validacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (familia Qwen4 MoE) |
| Parametros totales | 35.000 millones (segun nombre del checkpoint) |
| Parametros activos | 3.000 millones (segun nombre del checkpoint) |
| Longitud de contexto | 65.536 tokens (valor de ejemplo en la invocacion de PreonStar) |
| Tipos de cuantizacion | BCQ, preset `bcq-s`; expertos a 2,670 bpw con escalas `u8`; tabla PLE N-gram en q4; cabeza MTP Draft en `pv2` |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Formato propietario de PreonStar/BCQ; incluye `ple/ple_ngram.bin` y `mtp.safetensors` |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura MoE de la familia Qwen4: 35.000 millones de parametros totales con 3.000 millones activos por token, lo que en teoria reduce el coste computacional por token a la cuarta parte de un modelo denso equivalente en numero de parametros activos. El nombre del checkpoint base indica un ajuste de estilo ("StyleTune") sobre una version "Unbound", es decir, un fine-tuning posterior al modelo base de Qwen4, orientado a modificar el registro o la voz generativa del modelo.

La contribucion tecnica de esta publicacion es la cuantizacion BCQ aplicada con el preset `bcq-s`, realizada con bcq-quant en el commit `fd181f109188`. Los expertos se almacenan a 2,670 bits por peso con escalas de 8 bits (`u8`), el pulido P5 ("P5 Polish") esta desactivado y se activa el agrupamiento de salida FlashHead. Ademas se incluyen dos componentes auxiliares: una tabla PLE de n-gramas cuantizada en q4 (`ple/ple_ngram.bin`) y una cabeza de borrador MTP (`mtp.safetensors`) en formato `pv2`, que el servidor usa para decodificacion especulativa multi-token con parametros `--mtp-draft 5` y `--mtp-margin 1.0`.

No hay informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el fine-tuning de estilo empleo RLHF, DPO u otra tecnica de alineacion.

## Capacidades

- Generacion de texto autoregresiva con arquitectura MoE de activacion dispersa.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen4, no verificadas en esta publicacion.
- Decodificacion especulativa multi-token mediante la cabeza MTP incluida, configurada a 5 tokens de borrador en el ejemplo oficial.
- Contexto largo de hasta 65.536 tokens segun la configuracion de ejemplo del servidor PreonStar.
- Ajuste de estilo generativo ("StyleTune") heredado del checkpoint base.
- Ejecucion sobre backend Vulkan mediante `p36-server`, sin requerir CUDA.
- Exposicion como servidor HTTP compatible con la API en el puerto 8000 del ejemplo.
- Tool calling, function calling, capacidades de agente, vision, audio y multilingueismo: no disponible.

## Casos de uso

- Inferencia local en equipos con GPU AMD o Intel: el modelo esta cuantizado y empaquetado para PreonStar con backend Vulkan, por lo que permite ejecutar un MoE de 35.000 millones de parametros en hardware donde CUDA y las librerias habituales no estan disponibles.
- Experimentacion con cuantizacion extrema en MoE: con 2,670 bpw en los expertos, esta publicacion sirve como caso de estudio para medir la perdida de calidad de BCQ frente a otras tecnicas de compresion en un modelo de esta familia.
- Despliegue de un servidor compatible con API HTTP: la invocacion `p36-server --vulkan -m ... --port 8000` expone el modelo como endpoint, lo que facilita integrarlo en aplicaciones cliente mediante peticiones HTTP.
- Evaluacion de decodificacion especulativa MTP: las opciones `--mtp-draft 5` y `--mtp-margin 1.0` permiten comparar el throughput con y sin borrador especulativo en un mismo checkpoint.
- Generacion de texto con contexto largo: la ventana de 65.536 tokens posibilita tareas de resumen, analisis documental o procesamiento de repositorios completos si la calidad de la cuantizacion lo permite.
- Pruebas de estilo generativo: el checkpoint base incorpora un ajuste de estilo, de modo que puede emplearse para generar texto con una voz determinada, siempre que se valide primero la fidelidad de esa voz tras la cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni la model card ni los metadatos de Hugging Face incluyen valores de MMLU, HumanEval, GSM8K, perplejidad ni ninguna otra metrica de evaluacion.

## Requisitos de hardware

- Tamano del repositorio: 25,1 GB, lo que da una cota inferior aproximada de VRAM necesaria (mas espacio para KV cache y buffers del motor).
- Con 2,670 bpw en los expertos, la mayoria del peso se concentra en los tensores cuantizados; el consumo efectivo dependera de como PreonStar cargue los expertos en memoria.
- GPU recomendadas: no disponible. El motor usa Vulkan, por lo que es compatible en principio con GPU AMD, Intel y NVIDIA con drivers Vulkan actualizados.
- Ejecucion en GPU de consumo: viable en tarjetas con 24 GB o mas de VRAM si el motor puede descargar expertos a RAM del sistema; no hay confirmacion del autor.
- Opciones de despliegue: unicamente PreonStar (`p36-server`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La unica referencia es la configuracion MTP con 5 tokens de borrador, pensada para acelerar la generacion, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-StyleTune-BCQ | 35B totales / 3B activos | 65.536 (ejemplo) | BCQ 2,670 bpw | no disponible | Hugging Face, formato PreonStar |
| nsrag2030/Qwen4-35B-A3B-Unbound-StyleTune | 35B totales / 3B activos | no disponible | Sin cuantizar | no disponible | Hugging Face |
| Familia Qwen4 35B-A3B base | 35B totales / 3B activos | no disponible | safetensors BF16 y GGUF en el ecosistema | no disponible en la informacion | Hugging Face |
| Formatos GGUF equivalentes | 35B totales / 3B activos | variable | GGUF Q2-Q8 | variable | llama.cpp, Ollama |

La comparativa se limita a variantes del mismo modelo base porque no hay datos de rendimiento que permitan contrastarlo con arquitecturas MoE alternativas de tamano parecido. El formato BCQ solo es utilizable en PreonStar, mientras que GGUF y safetensors tienen un ecosistema mucho mas amplio.

## Limitaciones y advertencias

- No se ha publicado ningun benchmark: la calidad tras cuantizar a 2,670 bpw es desconocida y no puede asumirse comparable al modelo sin cuantizar.
- La licencia no esta declarada. No debe usarse comercialmente sin consultar previamente la licencia del modelo base y del fine-tuning original.
- Idiomas soportados no disponibles; no hay garantia de rendimiento en castellano ni en ninguna otra lengua.
- El formato de pesos es especifico de PreonStar y BCQ: no es convertible de forma trivial a gguf, safetensors estandar ni a los runtimes habituales.
- Esta orientado a Vulkan; la calidad y estabilidad de los kernels Vulkan de BCQ no estan validadas publicamente.
- Riesgo de alucinacion no cuantificado, especialmente alto en un modelo cuantizado con perdida a tan baja precision.
- El checkpoint lleva 0 descargas y 0 likes y se ha actualizado en 36 segundos tras su creacion: no tiene historial de uso ni validacion comunitaria.
- El ajuste de estilo ("StyleTune") puede estrechar la diversidad de salida, y la cuantizacion extrema puede degradar ese registro de forma no uniforme.
- La tabla PLE de n-gramas en q4 y el borrador MTP anaden dependencias del dominio PreonStar que complican la portabilidad.
- Los sesgos conocidos no estan documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jerimyhawk/Qwen4-35B-A3B-Unbound-StyleTune-BCQ
- Modelo base: https://huggingface.co/nsrag2030/Qwen4-35B-A3B-Unbound-StyleTune
- Motor PreonStar: https://github.com/Trecto34/PreonStar
- Cuantizador BCQ: https://github.com/Trecto34/bcq-quant
- Commit del cuantizador usado: https://github.com/Trecto34/bcq-quant/commit/fd181f109188708a3873f1e9240dbb9abc7fe308

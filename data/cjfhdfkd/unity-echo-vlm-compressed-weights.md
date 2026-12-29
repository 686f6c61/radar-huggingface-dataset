# cjfhdfkd/Unity-Echo-VLM-Compressed-Weights

## Resumen
Unity-Echo-VLM-Compressed-Weights es un repositorio de pesos comprimidos para modelos de vision y lenguaje (VLM) especializados en ecocardiografia, publicado por el usuario cjfhdfkd dentro del proyecto Unity Imaging. No es un modelo unico, sino una coleccion de 1.804 archivos (unos 2.279,65 GB) que cubren dos tareas de investigacion (clasificacion de planos de ecocardiograma y localizacion estructural) sobre cuatro VLM distintos: Qwen, Lingshu (灵枢), Huatuo (华佗) y EchoVLM V2.

El repositorio aplica tecnicas de compresion de modelos (poda estructurada y no estructurada, descomposicion de bajo rango) con distintos niveles de retencion (80 %, 60 % y 40 %) para permitir el estudio comparativo de la degradacion de rendimiento en tareas clinicas de imagen. La relevancia actual reside en que permite reproducir experimentos de compresion sobre modelos medicos multimodales sin tener que recomprimir los pesos originales, aunque el repositorio solo contiene tensores y no codigo de inferencia, configuraciones ni datos.

No se dispone de informacion sobre arquitectura, numero de parametros, contexto o idiomás del modelo base; los datos aportados se limitan a la organizacion de los pesos comprimidos y a las instrucciones de carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (VLM de tipo transformer segun etiqueta vision-language) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se guardan en bf16, safetensors, `.pt` y `.zst`; no se indica cuantizacion int4/int8) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors, `.pt` (decoder_*.pt), `.zst` (Zstandard), factores de bajo rango (`language_factors_bf16.pt`, `bf16_protected.pt`), adaptadores (`adapter_model.bin`) |

## Arquitectura y entrenamiento
No hay informacion sobre la arquitectura interna de los modelos base Qwen, Lingshu, Huatuo o EchoVLM V2 en la informacion proporcionada. La model card solo describe el contenido del repositorio: pesos comprimidos para dos tareas (clasificacion de planos de ecocardiograma, `unity_view`, con 1.076 archivos y 1.195,05 GB, y localizacion estructural, `unity_structure_10k_scaled`, con 728 archivos) obtenidos con tecnicas como Wanda, FANG, LLM-Pruner (con recuperacion post-poda mediante adaptador), SVD-LLM, SVD-LLM-V2, SVD-LLM-V2-Guarded y ZS-SVD.

Las tecnicas aplicadas incluyen poda basada en magnitud y activaciones (Wanda), descomposicion de bajo rango (SVD-LLM y sus variantes) y poda con recuperacion mediante adaptadores (`selected_original_recovery_adapter/adapter_model.bin`). Cada metodo ofrece档位 de retencion (80 %, 60 %, 40 %) que indican el porcentaje de parametros conservados en el rango objetivo, aunque el tamano real del archivo depende tambien de la precision, la representacion dispersa y los modulos no comprimidos. Los archivos `.zst` (414 en total) utilizan compresion Zstandard sin perdida y deben descomprimirse antes de su carga.

## Capacidades
- Clasificacion de planos de ecocardiograma (`unity_view`): el modelo se utiliza para identificar vistas o planos cardiacos a partir de imagenes de ecocardiografia.
- Localizacion estructural (`unity_structure_10k_scaled`): el modelo se orienta a la deteccion o localizacion de estructuras cardiacas en imagenes ecograficas.
- Compresion de modelos: el repositorio permite evaluar la degradacion de capacidades tras aplicar tecnicas de poda y descomposicion a diferentes niveles de retencion.
- Recuperacion post-poda: algunos directorios incluyen adaptadores de recuperacion (`original_recovery`) que permiten restaurar parcialmente el rendimiento tras la poda con LLM-Pruner.
- Capacidades multilingues, tool calling, agentes, modo thinking, vision general fuera del dominio o audio: no se indica en la informacion disponible.

## Casos de uso
- **Evaluacion comparativa de tecnicas de compresion**: investigadores que quieran comparar Wanda, SVD-LLM, LLM-Pruner y ZS-SVD sobre la misma tarea y los mismos modelos pueden cargar los pesos de cada档位 y medir la degradacion de exactitud en clasificacion de planos cardiacos.
- **Estudio de degradacion en el rango 80 %-60 %-40 %**: los tres niveles de retencion permiten construir curvas de rendimiento frente a tamano de modelo y estudiar donde aparece la perdida critica de capacidad.
- **Investigacion en VLM clinicos para ecocardiografia**: el repositorio sirve como base de experimentacion en modelos de vision y lenguaje aplicados a imagen cardiaca, comparando familias (Qwen, Lingshu, Huatuo, EchoVLM V2) bajo un mismo esquema de compresion.
- **Reproducibilidad de experimentos**: al incluir factores de bajo rango (`language_factors_bf16.pt`), modulos protegidos (`bf16_protected.pt`), buffers (`all_buffers.pt`) y shards completos, es posible reproducir un experimento de poda concreto siempre que se disponga del codigo y la configuracion del modelo base.
- **Seleccion de un modelo comprimido para despliegue experimental**: el directorio `complete_native_model.safetensors` permite cargar el modelo podado completo (con la definicion de red apropiada) en un entorno de investigacion con menos recursos que el modelo original.
- **Uso como referencia para pipelines de compresion de VLM**: los archivos `decoder_*.pt` y los directorios con `factor_ckpt` sirven como plantilla para diseñar pipelines propios de compresion de modelos multimodales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- **VRAM estimada**: no disponible. El repositorio ocupa 2.279,65 GB en total, pero incluye muchos archivos y versiones distintos; el tamano de carga de un modelo concreto depende del modelo base, del档位 de retencion y del formato de almacenamiento.
- **GPU recomendadas**: no disponible. Dado el tamano del repositorio agregado, el uso se plantea para entornos con almacenamiento masivo y, probablemente, GPU de datacenter (A100, H100) para el modelo sin comprimir; no hay datos que confirmen esto.
- **Compatibilidad con GPU de consumo**: no disponible. No se indica si alguna de las variantes comprimidas al 40 % cabe en una RTX 4090 u otra GPU consumer.
- **Opciones de despliegue**: no se listan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada. Los archivos se cargan como tensores (`safetensors`, `.pt`) y requieren codigo de modelo, configuracion, tokenizer y procesador multimodal que no se incluyen en el repositorio.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unity-Echo-VLM-Compressed-Weights | Pesos comprimidos de VLM para ecocardiografia | no disponible | no disponible | no disponible | Hugging Face (`cjfhdfkd/Unity-Echo-VLM-Compressed-Weights`) |
| Qwen (modelo base) | VLM de proposito general | no disponible | no disponible | no disponible | no disponible en esta informacion |
| Lingshu (灵枢) | VLM medico | no disponible | no disponible | no disponible | no disponible en esta informacion |
| Huatuo (华佗) | VLM medico | no disponible | no disponible | no disponible | no disponible en esta informacion |
| EchoVLM V2 | VLM especializado en ecocardiografia | no disponible | no disponible | no disponible | no disponible en esta informacion |

No se dispone de parametros, contexto, rendimiento ni licencias de los modelos base; la comparativa se limita a identificar la relacion entre este repositorio y los cuatro modelos sobre los que se ha aplicado la compresion.

## Limitaciones y advertencias
- El repositorio contiene unicamente pesos y tensores comprimidos; no incluye codigo de modelo, configuracion, tokenizer ni procesador multimodal, por lo que no es directamente ejecutable sin esos componentes.
- El repositorio no proporciona datos de pacientes, calibracion ni servicio de diagnostico clinico; los pesos son de investigacion y no deben usarse en un contexto clinico sin validacion adicional.
- La licencia no esta disponible, por lo que el uso comercial queda indeterminado y no puede asumirse ningun permiso.
- El档位 de retencion (80 %, 60 %, 40 %) no equivale al tamano real del modelo: el tamano efectivo depende de la precision, la representacion dispersa y los modulos no comprimidos.
- La ausencia de un档位 concreto en el repositorio no permite inferir si el experimento correspondiente fue exitoso o fallido.
- La carga de un modelo comprimido requiere respetar las instrucciones de la model card: descomprimir los `.zst`, conservar todos los shards y buffers (`all_buffers.pt`, `protected.pt`, `bf16_protected.pt`) y elegir una unica version entre `author_*` y `native_*` cuando coexistan.
- Los adaptadores de recuperacion (`selected_original_recovery_adapter`) no permiten reconstruir un modelo completo por si solos: exigen el modelo podado correspondiente y la misma档位.
- Riesgo de alucinacion y sesgos: no evaluable con la informacion disponible.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/cjfhdfkd/Unity-Echo-VLM-Compressed-Weights
- Tarea de clasificacion de planos (`unity_view`): https://huggingface.co/cjfhdfkd/Unity-Echo-VLM-Compressed-Weights/tree/main/unity_view
- Tarea de localizacion estructural (`unity_structure_10k_scaled`): https://huggingface.co/cjfhdfkd/Unity-Echo-VLM-Compressed-Weights/tree/main/unity_structure_10k_scaled
- Subdirectorio Qwen (vista): https://huggingface.co/cjfhdfkd/Unity-Echo-VLM-Compressed-Weights/tree/main/unity_view/Qwen
- Subdirectorio Lingshu (vista): https://huggingface.co/cjfhdfkd/Unity-Echo-VLM-Compressed-Weights/tree/main/unity_view/Lingshu
- Subdirectorio Huatuo (vista): https://huggingface.co/cjfhdfkd/Unity-Echo-VLM-Compressed-Weights/tree/main/unity_view/Huatuo
- Subdirectorio EchoVLM V2 (vista): https://huggingface.co/cjfhdfkd/Unity-Echo-VLM-Compressed-Weights/tree/main/unity_view/EchoVLM-V2
- Ejemplo de directorio (Qwen, vista, Wanda, 60 %): https://huggingface.co/cjfhdfkd/Unity-Echo-VLM-Compressed-Weights/tree/main/unity_view/Qwen/Wanda/60

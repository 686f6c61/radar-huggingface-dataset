# abhijit2k01/SFID-LocateAnything-3B

## Resumen

SFID (Space-Factorized Instance Decoding) es un conjunto de tres cabezales y adaptadores entrenados sobre el modelo base LocateAnything-3B de shubhampatle (a su vez derivado de NVIDIA), que transforma un vision-language grounder congelado en un detector denso de objetos. Lo desarrolla Abhijit Das (usuario abhijit2k01) y se publica bajo licencia Apache 2.0 para los pesos de los cabezales. El problema que resuelve es la ineficiencia de los grounders que escriben objetos uno a uno: en lugar de una pasada del modelo de lenguaje por cada objeto detectado, SFID factoriza el espacio de la imagen en una rejilla y decodifica todos los objetos de una escena en solo dos pasadas del LLM, independientemente del numero de instancias.

El repositorio contiene unicamente los tres componentes entrenados (address head, set verifier y pixel refiner) con un total aproximado de 44,7 millones de parametros, no el grounder congelado, que se descarga por separado desde el repositorio publico de PID. La arquitectura subyacente es un vision-language model de 3B de parametros (LocateAnything-3B) con el que SFID se combina mediante adaptadores. El modelo esta orientado a teledeteccion y deteccion densa, evaluado sobre los conjuntos DIOR y DOTAv2, y su relevancia actual radica en que demuestra que un VLM grounder generico puede igualar o superar a detectores especializados en imagenes aereas con una latencia mucho menor que los enfoques de listado secuencial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (LocateAnything-3B) congelado + tres cabezales SFID (address head, set verifier, pixel refiner) |
| Parametros totales | 44.661.997 en los tres cabezales SFID (6.979.002 address head + 7.078.190 set verifier + 30.604.805 pixel refiner); el grounder base es de 3B (no incluido en el repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors; el repo ocupa 0,2 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 para los cabezales SFID; el grounder LocateAnything-3B tiene licencia de NVIDIA solo para uso no comercial en investigacion y evaluacion |
| Formato de pesos | safetensors (address_head.safetensors, verifier.safetensors, refiner.safetensors) + JSON de configuracion |

## Arquitectura y entrenamiento

SFID se construye sobre un grounder vision-language congelado de 3B de parametros. En lugar de generar una lista secuencial de cajas (un objeto por cada pasada del modelo de lenguaje), SFID factoriza la decodificacion en el espacio de la imagen: la address head predice centros por cada cuadrado de 14 pixeles a partir de la primera pasada del grounder, el set verifier re-puntua conjuntamente todos los candidatos de una imagen y el pixel refiner vuelve a leer las cajas pequenas a resolucion completa. El pixel refiner parte de una ResNet-18 de torchvision preentrenada en ImageNet. El resultado es que la decodificacion requiere solo dos pasadas del LLM con independencia del numero de objetos de la escena.

El entrenamiento se realizo sobre estados congelados del grounder, con 14.000 imagenes de entrenamiento de LAE-FOD (DIOR y DOTAv2). La address head se entreno con 6.000 imagenes (2.250 actualizaciones x batch 8). El set verifier se entreno con 8.000 imagenes adicionales y se publico tras 1.500 de 2.000 actualizaciones x batch 8. El pixel refiner se entreno con las 14.000 imagenes de ambos conjuntos (10.500 actualizaciones x batch 8). Los scripts de entrenamiento estan en el repositorio de codigo en GitHub.

## Capacidades

- Deteccion densa de objetos en imagenes aereas y de teledeteccion, con decodificacion en dos pasadas del LLM sea cual sea el numero de objetos.
- Visual grounding: localizacion de categorias solicitadas mediante prompt textual (por ejemplo, "small vehicle", "ship").
- Deteccion multi-clase con vocabulario cerrado de 38 categorias de DIOR y DOTAv2 en el pixel refiner.
- Soporte de dos protocolos de evaluacion configurables ("annotated" y otro definido en configs/sfid.json).
- Verificacion conjunta de candidatos (set verifier) para quedarse con una caja por objeto.
- Refinamiento a resolucion completa de cajas pequenas mediante el pixel refiner.
- Extraccion de detecciones con etiqueta, caja y puntuacion por objeto.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Deteccion de vehiculos y barcos en imagenes satelitales: el modelo recibe un tile de DOTAv2 y una lista de categorias ("small vehicle", "ship") y devuelve las cajas con puntuacion en dos pasadas del LLM, lo que reduce la latencia frente a grounders secuenciales (1,26 s frente a 2,68 s por imagen en DOTAv2 denso sobre una RTX PRO 6000 en BF16).
- Inventario de instalaciones en imagenes aereas de DIOR: con el protocolo "annotated" y las categorias anotadas de cada imagen, SFID alcanza un F1@50 de 85,4 y un mF1 de 69,1, adecuado para conteo y localizacion de objetos en cartografia.
- Procesamiento por lotes de mosaicos de teledeteccion: al necesitar solo dos pasadas del LLM por imagen, el coste de inferencia es predecible y no escala con la densidad de objetos, lo que facilita el despliegue en pipelines de analisis de grandes volumenes de tiles.
- Refinamiento de detecciones de objetos pequenos: el pixel refiner vuelve a leer las cajas pequenas a resolucion completa, util para vehiculos y embarcaciones que ocupan pocos pixeles en la imagen original.
- Integracion en flujos de anotacion asistida: el modelo genera cajas candidatas con puntuacion que un anotador humano puede revisar, acelerando el etiquetado de conjuntos de datos de teledeteccion.
- Evaluacion comparativa de grounders: el repositorio permite reproducir los resultados sobre DIOR (586 imagenes) y DOTAv2 (874 tiles) con los protocolos y umbrales fijados en configs/sfid.json.
- Deteccion con categorias fuera de DIOR y DOTAv2: pasando refine=False se puede usar el grounder sin el refiner de vocabulario cerrado para otras categorias.

## Benchmarks y rendimiento

Resultados sobre los conjuntos de test completos de DIOR (586 imagenes) y DOTAv2 (874 tiles), pidiendo a cada imagen sus categorias anotadas:

| Modelo | DIOR F1@50 | DIOR mF1 | DOTAv2 F1@50 | DOTAv2 mF1 |
|---|---:|---:|---:|---:|
| Qwen3-VL-8B | 64,7 | 43,1 | 40,3 | 20,2 |
| Rex-Omni-3B | 55,2 | 41,3 | 70,3 | 42,6 |
| LA-ISO | 76,3 | 60,5 | 62,7 | 37,8 |
| PID | 80,9 | 65,0 | 67,4 | 42,9 |
| SFID | 85,4 | 69,1 | 75,6 | 50,4 |
| LAE-DINO (referencia, todas las categorias) | 89,8 | 76,4 | 82,2 | 58,7 |

En tiles densos de DOTAv2, SFID necesita 1,26 s por imagen frente a 2,68 s de PID (una RTX PRO 6000, BF16). En el ejemplo de la model card, un tile de DOTAv2 que un grounder de listas (PID) resuelve en 92 pasadas y 3,18 s, SFID lo resuelve en 2 pasadas y 1,43 s.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el grounder base es de 3B de parametros y los cabezales SFID suman unos 44,7 M de parametros, por lo que el grueso de la VRAM la consume el grounder en BF16.
- GPU recomendadas: los resultados publicados se midieron en una RTX PRO 6000 en BF16; no se documentan mediciones en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: no disponible; no se indica si el grounder de 3B cabe en tarjetas como la RTX 4090 en las cuantizaciones soportadas.
- Opciones de despliegue: el paquete Python `sfid` del repositorio de GitHub (instalacion con `pip install -e .`), con descarga de los pesos mediante `hf download`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1,26 s por imagen en DOTAv2 denso y 1,43 s en el tile de ejemplo, ambos sobre una RTX PRO 6000 en BF16; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | DIOR F1@50 | DOTAv2 F1@50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SFID (sobre LocateAnything-3B) | 3B grounder + 44,7 M cabezales | no disponible | 85,4 | 75,6 | Apache 2.0 (cabezales); grounder solo uso no comercial | Hugging Face + GitHub |
| PID (ParallelInstanceDecoding-LocateAnything-3B) | 3B | no disponible | 80,9 | 67,4 | grounder solo uso no comercial | Hugging Face |
| Rex-Omni-3B | 3B | no disponible | 55,2 | 70,3 | no disponible | no disponible |
| Qwen3-VL-8B | 8B | no disponible | 64,7 | 40,3 | no disponible | no disponible |
| LA-ISO | no disponible | no disponible | 76,3 | 62,7 | no disponible | no disponible |

## Limitaciones y advertencias

- Se boxean como maximo 288 borradores por imagen, por lo que las escenas mas densas pierden objetos.
- El vocabulario del pixel refiner es cerrado (las 38 categorias de DIOR y DOTAv2); para otras categorias hay que pasar `refine=False`.
- SFID esta entrenado para un unico grounder y evaluado solo en benchmarks aereos, por lo que su generalizacion a otros dominios o grounders no esta documentada.
- La licencia del grounder LocateAnything-3B es de NVIDIA y restringe el uso a investigacion y evaluacion no comercial; los cabezales SFID son Apache 2.0, pero el uso comercial del conjunto depende de los terminos del grounder.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible.
- No se documentan idiomas soportados, longitud de contexto ni cuantizaciones disponibles.
- El modelo no esta incluido en el repositorio: hay que descargar el grounder concreto en la revision fijada por configs/sfid.json, y un cambio de revision puede romper la compatibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/abhijit2k01/SFID-LocateAnything-3B
- Repositorio de codigo: https://github.com/aj-das-research/SFID
- Grounder base (PID): https://huggingface.co/shubhampatle/ParallelInstanceDecoding-LocateAnything-3B
- Dataset citado: ML4Sustain/LAE-1M (referenciado en los tags del repositorio)

# nazeshinjite/DeepSeek-V4.1-Flash-1214-ds4-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-ds4-GGUF es una cuantizacion GGUF del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario nazeshinjite y pensada para ejecutarse con DwarfStar (ds4), el motor de inferencia de antirez. El modelo base lo desarrolla DeepSeek y esta ficha se centra en la version cuantizada, que aplica una receta de 3,91 bits por peso (bpw) con expertos enrutados a 2,25 bpw y el resto de pesos en 8 bits o mas.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de gran tamano en un Mac de 128 GB mediante streaming desde SSD, alcanzando hasta 20 tokens por segundo con cache de expertos. El repositorio incluye dos archivos: el GGUF de lenguaje (340,60 GiB, con 188,83 GiB de tablas Engram nativas en FP8) y un encoder de vision separado de 0,90 GiB.

La cuantizacion sigue la receta y el diseno de archivos de antirez, pero sustituye la imatrix por la de Xylolabs, calibrada sobre los pesos 1214 con 262.144 tokens. Los metadatos del Hub indican 485.268.480 parametros de pesos completos, aunque el tamano real del archivo sugiere un modelo mucho mayor; el dato de parametros del Hub debe tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con expertos enrutados (MoE) y tablas Engram; encoder de vision separado |
| Parametros totales | 485.268.480 segun metadatos del Hub (dato inconsistente con el tamano del archivo; no disponible un recuento fiable) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en el ejemplo de ejecucion (`--ctx 32768`); no se indica el maximo del modelo base |
| Tipos de cuantizacion | GGUF Q2 (3,91 bpw): IQ2_XXS en gate/up de expertos enrutados, Q2_K en down de expertos, Q8_0 en proyecciones de atencion, expertos compartidos y salida, F16/F32 en el resto, tablas Engram copiadas byte a byte en FP8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (dos archivos: lenguaje y vision) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, una arquitectura de mezcla de expertos (MoE) con 15.360 expertos enrutados, segun se deduce de la model card al mencionar que 13 de ellos no recibieron tokens durante la calibracion. Incluye tablas Engram nativas en FP8 (188,83 GiB) que ds4 lee por filas directamente desde disco sin cargar la tabla completa. El encoder de vision es un componente separado entrenado junto a los pesos de lenguaje del checkpoint 1214.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La cuantizacion se construyo con `deepseek41_quantize.py` de ds4 en el commit `ee7e840` mas el PR #1225, usando la imatrix de Xylolabs `imatrix-DeepSeek-V4.1-Flash-1214.gguf` (262.144 tokens) convertida al formato `.dat` de ds4. Los archivos pasaron los validadores `deepseek41_validate_gguf.py --payload` y `deepseek41_vision.py --validate --verify-payload`, que re-codifican muestras de cada tensor y comparan byte a byte con el origen.

## Capacidades

- Generacion de texto y razonamiento en el modelo de lenguaje.
- Capacidad de vision mediante el archivo `DeepSeek-V4.1-Flash-1214-Vision.gguf`, que requiere el PR #1225 de ds4 hasta que se integre.
- Ejecucion con streaming desde SSD (`--ssd-streaming`) para modelos que no caben en memoria.
- Cache de expertos para acelerar la decodificacion en sistemas de 128 GB.
- Soporte de contexto configurable (ejemplo con 32.768 tokens).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, modo thinking ni multilingues especificas.

## Casos de uso

- Inferencia local de gran modelo en Mac de 128 GB: usar `--ssd-streaming` con el GGUF Q2 permite ejecutar el modelo sin cargarlo entero en RAM, con hasta 20 tps gracias a la cache de expertos. Adecuado para desarrolladores que quieren probar modelos de frontera en hardware Apple.
- Despliegue en dos Mac con tensor parallelism residente: la model card indica que el modelo puede residir en dos equipos de 128 GB, lo que permite servir inferencia con menor latencia que el streaming puro.
- Experimentacion con cuantizaciones de baja precision: la receta IQ2_XXS/Q2_K con imatrix calibrada sirve para estudiar el impacto de 2,25 bpw en expertos enrutados sobre la calidad de salida.
- Procesamiento de imagenes con el encoder de vision: una vez aplicado el PR #1225, se puede pasar `--vision` para tareas multimodales sobre el mismo checkpoint, evitando mezclar pesos de vision de otro checkpoint.
- Evaluacion comparativa de motores: al coincidir en nombres de tensor, tipos y offsets con el Q2 de antirez, este archivo permite comparar el efecto de dos imatrix distintas (la de antirez frente a la de Xylolabs) en el mismo motor ds4.
- Integracion en pipelines de investigacion sobre MoE: el acceso por filas a las tablas Engram y la cache de expertos facilitan estudios de enrutamiento y uso de memoria en modelos MoE de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica cifra de rendimiento es la indicada en la model card: hasta 20 tps en decodificacion con streaming desde SSD y cache de expertos en sistemas de 128 GB.

## Requisitos de hardware

- VRAM/RAM: el GGUF de lenguaje ocupa 340,60 GiB en disco (365.713.686.528 bytes) y el de vision 0,90 GiB. Con streaming desde SSD no es necesario cargar todo en memoria; se recomienda un sistema de 128 GB.
- Almacenamiento: SSD local rapido obligatorio, porque ds4 lee las filas de las tablas Engram (188,83 GiB en FP8) directamente desde disco.
- GPU recomendadas: no se especifican GPU CUDA; el diseno esta orientado a Apple Silicon (tag `metal`) y a Mac de 128 GB. Para residencia completa se requiere un Mac de mayor capacidad.
- Cabe en consumer GPU: no disponible; el tamano del archivo (340,60 GiB) excede la memoria de cualquier GPU de consumo actual.
- Opciones de despliegue: DwarfStar (ds4) con `--ssd-streaming`, tensor parallelism residente en dos Mac o residencia completa en un Mac mayor. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: hasta 20 tps en decodificacion con streaming y cache de expertos; no hay mas datos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-ds4-GGUF (esta ficha) | no disponible (metadatos Hub: 485.268.480) | 32.768 en ejemplo | GGUF Q2, 3,91 bpw, imatrix Xylolabs 1214 | MIT | ds4 |
| antirez/DeepSeek-V4.1-Flash-Q2.gguf | no disponible | no disponible | GGUF Q2, misma receta, imatrix propia | no disponible en la informacion | ds4 |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | pesos originales (FP8 en Engram) | MIT | no disponible |

La diferencia principal frente al Q2 de antirez es la imatrix: esta version usa la de Xylolabs calibrada sobre los pesos 1214, mientras que el archivo de antirez usa su propia receta. El resto de la estructura (nombres de tensor, tipos, offsets y tamano de 365.713.686.528 bytes) coincide exactamente.

## Limitaciones y advertencias

- Los metadatos del Hub indican 485.268.480 parametros, cifra incompatible con un archivo de 340,60 GiB; no debe usarse como referencia de tamano real.
- 13 de los 15.360 expertos enrutados no recibieron tokens durante la calibracion y se cuantizan sin ponderacion por importancia, lo que puede degradar su calidad.
- La vision requiere el PR #1225 de ds4 sin integrar; con el ds4 actual el archivo de vision se rechaza. No se debe usar el archivo de vision de otro checkpoint porque su torre se entreno con pesos de lenguaje distintos.
- El streaming desde SSD depende de un disco local rapido; un SSD lento degradara el throughput por debajo de los 20 tps indicados.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni evaluaciones de calidad de la cuantizacion.
- La licencia MIT se hereda del modelo base; conviene revisar la licencia upstream incluida para confirmar obligaciones de atribucion en uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nazeshinjite/DeepSeek-V4.1-Flash-1214-ds4-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- DwarfStar (ds4): https://github.com/antirez/ds4
- Q2 de antirez: https://huggingface.co/antirez/deepseek-v4.1-flash-gguf
- Guia de modelos de ds4: https://github.com/antirez/ds4/blob/main/docs/MODELS.md#deepseek-v41-flash
- PR #1225 de ds4: https://github.com/antirez/ds4/pull/1225
- Imatrix de Xylolabs: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-GGUF/blob/191a186d6d48b923a6a327711c09024512d513c1/imatrix-DeepSeek-V4.1-Flash-1214.gguf

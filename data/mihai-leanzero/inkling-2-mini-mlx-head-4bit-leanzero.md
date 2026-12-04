# Mihai-LeanZero/Inkling-2-Mini-MLX-head-4bit-LeanZero

## Resumen

Inkling-2-Mini-MLX-head-4bit-LeanZero es una cuantizacion parcial del modelo multimodal Inkling 2 Mini de Thinking Machines Lab, publicada por LeanZero. Concretamente, mantiene intactos 1.243 de los 1.244 tensores del checkpoint oficial (incluido el language model con expertos en NVFP4 y MXFP8 tal y como los distribuye Thinking Machines, y la torre de vision) y solo reemplaza la cabeza de salida (`lm_head`, de 201.024 x 2.304) por una version cuantizada a 4 bits afines con tamano de grupo 64, en formato MLX. El resultado son 17.597.909.544 parametros totales y un repositorio de 19,5 GB.

La relevancia de esta ficha es acotada y conviene ser explicito: no es un modelo nuevo ni un fine-tuning, sino un artefacto de cuantizacion para Apple Silicon pensado para ejecutarse en MLX. Su interes tecnico esta en la estrategia de cuantizar solo la cabeza, lo que reduce el peso de los shards de 19,53 GB a 18,86 GB conservando byte a byte el resto del checkpoint oficial. El autor advierte que no hay numeros publicados de velocidad, memoria ni calidad para esta build.

El modelo base es un MoE multimodal (image-text-to-text) de Thinking Machines, con licencia Apache 2.0 y una Model Acceptable Use Policy asociada. Esta build hereda esa licencia y esa politica, y no anade calibracion, merging ni datos de entrenamiento propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con torre de vision; tag `inkling2_loop` |
| Parametros totales | 17.597.909.544 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cabeza de salida en MLX affine 4-bit, group size 64; resto de tensores en los formatos oficiales (expertos NVFP4 y MXFP8, otros en BF16 o FP32). Existe una variante hermana con cabeza a 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0, sujeta a la Model Acceptable Use Policy de Thinking Machines |
| Formato de pesos | safetensors (2 shards: 18,60 GB + 0,26 GB), mas `mtp.safetensors` de 0,64 GB; index JSON y `config.json` con bloque `quantization` de MLX |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Thinking Machines que combina un language model con expertos almacenados en NVFP4 y MXFP8 (segun los distribuye el autor original) y una torre de vision. Esta build no modifica ni reentrena nada de eso: los 1.243 tensores distintos de la cabeza se copian byte a byte desde la revision oficial `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`. El unico cambio es la cabeza de salida, que en el checkpoint oficial se guarda en BF16 como `model.llm.unembed.weight` y aqui se almacena como `lm_head.weight`, `lm_head.scales` y `lm_head.biases` con cuantizacion afín de 4 bits y group size 64, generada con la llamada `nn.quantize` de MLX.

No hay datos de entrenamiento, tokens vistos, RLHF ni DPO atribuibles a esta publicacion: es puramente un artefacto de conversion de formato. Como validacion, el autor cargo los ficheros escritos y comparo los logits con el modelo cuantizado en memoria sobre 256 tokens, obteniendo una diferencia maxima de 0,0. Se incluye tambien el draft head oficial (`mtp.safetensors`) sin cambios, aunque la fork de Rapid-MLX en la que se probo no lo utiliza todavia. Un detalle relevante para quien escriba un loader: `hf_quant_config.json` sigue siendo el oficial y describe una cabeza BF16 `model.llm.unembed.weight` que esta build no contiene; la cabeza real se describe en el bloque `quantization` de `config.json`.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base.
- Procesamiento de imagen y texto (`image-text-to-text`) a nivel de arquitectura, ya que la torre de vision se incluye sin cambios; sin embargo, el autor no ha probado la entrada de imagen con esta build y la fork de Rapid-MLX usada la carga solo como texto.
- Razonamiento y generacion de codigo: no disponible en la informacion proporcionada (no se detallan capacidades especificas del base).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el caso principal. Al estar en formato MLX con la cabeza a 4 bits, se puede cargar en Macs con memoria unificada suficiente para experimentar con un MoE multimodal de 17,6 mil millones de parametros sin re-cuantizar el modelo completo.
- Investigacion sobre cuantizacion selectiva: sirve como referencia reproducible para estudiar el impacto de cuantizar unicamente la cabeza de salida frente a re-cuantizar todos los tensores, dado que el resto del checkpoint es identico byte a byte al oficial.
- Desarrollo de loaders y tooling MLX: util para probar la integracion de nombres estandar `lm_head.*` frente al nombre oficial `model.llm.unembed.weight`, y para validar el bloque `quantization` de `config.json`.
- Evaluacion comparativa de cabezas 4-bit frente a 8-bit: junto con la variante hermana de 8 bits, permite medir diferencias de tamano (18,86 GB frente a 19,09 GB de shards) y de fidelidad de logits en un entorno controlado.
- Prototipado de pipelines image-text-to-text: aunque la entrada de imagen no esta verificada en esta build, la torre de vision esta presente y puede servir para preparar flujos que luego se validen con el checkpoint oficial.
- Base para despliegues experimentales en la app Elzi de LeanZero: el autor indica que las metricas de velocidad y memoria deben medirse con el modelo servido por esa aplicacion, por lo que es el entorno previsto para su uso practico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor retiro explicitamente los numeros de velocidad, memoria y calidad que figuraban antes en la model card, al provenir de scripts de prueba propios y no de la app Elzi, y declara que esas metricas estan pendientes de medir. La unica cifra de fidelidad publicada es la comparacion de logits sobre 256 tokens, con diferencia maxima de 0,0.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 19,5 GB y los shards suman 18,86 GB mas 0,64 GB de `mtp.safetensors`; se necesita memoria unificada holgada por encima de esa cifra para cargar pesos y estados de inferencia, aunque el autor no publica cifras de consumo.
- GPU recomendadas: exclusivamente Apple Silicon, dado que el formato es MLX; no se contemplan A100, H100 ni RTX 4090 en esta build.
- Cabe en consumer GPU: no aplica en el sentido habitual; el objetivo son Macs con memoria unificada suficiente, sin modelo concreto recomendado por el autor.
- Opciones de despliegue: solo se ha ejecutado en una fork propia de Rapid-MLX con cambios no publicados. mlx-lm (rama main a 3 de diciembre de 2026) no tiene modelo Inkling 2. mlx-vlm documenta que carga el checkpoint oficial, pero su loader mapea solo `model.llm.unembed.weight`, no `lm_head.*`, por lo que el snippet del Hub probablemente no cargue esta build. Tampoco se ha probado en Elzi.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-MLX-head-4bit-LeanZero | 17,60 B | no disponible | Cabeza 4-bit, resto oficial | MLX safetensors | Apache 2.0 | Revision `fcd43a4`; nombres `lm_head.*` |
| Mihai-LeanZero/Inkling-2-Mini-MLX-head-8bit-LeanZero | 17,60 B (mismo base) | no disponible | Cabeza 8-bit, resto oficial | MLX safetensors | Apache 2.0 | Variante hermana; shards de 19,09 GB |
| Sawfwair/Inkling-2-Mini-Q8-Head | 17,60 B (mismo base) | no disponible | Cabeza 8-bit, resto oficial | Orientado a mere.run | Apache 2.0 | Revision anterior `6e7c8248`; anade proyecciones de draft head |
| thinkingmachines/Inkling-2-Mini (oficial) | 17,60 B | no disponible | Sin cuantizar (BF16 en cabeza) | safetensors | Apache 2.0 | Checkpoint de referencia |

## Limitaciones y advertencias

- No es un modelo nuevo: cualquier limitacion, sesgo o riesgo de alucinacion del Inkling 2 Mini oficial aplica integramente aqui, y no se documentan sesgos especificos en la informacion disponible.
- Soporte de software muy fragil: no funciona con mlx-lm main, el loader de mlx-vlm no mapea `lm_head.*` y solo se ha probado en una fork no publicada de Rapid-MLX. El snippet del Hub probablemente falla.
- Entrada de imagen no verificada: la torre de vision esta presente pero la fork usada carga el modelo solo como texto; el pipeline declarado es image-text-to-text pero no hay prueba de que funcione en esta build.
- Metadatos inconsistentes: `hf_quant_config.json` describe una cabeza BF16 que no existe en el repositorio; un loader que lo interprete al pie de la letra fallara.
- Sin metricas de calidad, velocidad ni memoria publicadas; el autor retiro las anteriores. No hay garantia cuantificada de fidelidad mas alla de la comparacion de logits sobre 256 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la Model Acceptable Use Policy de Thinking Machines se aplica tambien a esta build y debe revisarse antes de desplegar en produccion.
- Cero adopcion verificable: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 3 de diciembre de 2026; no hay evidencia de uso en produccion.
- El draft head `mtp.safetensors` se incluye pero no se utiliza en el entorno probado, por lo que no cabe esperar decodificacion especulativa con esta build.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mihai-LeanZero/Inkling-2-Mini-MLX-head-4bit-LeanZero
- Variante hermana 8-bit: https://huggingface.co/Mihai-LeanZero/Inkling-2-Mini-MLX-head-8bit-LeanZero
- Modelo base oficial: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Publicacion previa con la misma idea (cabeza 8-bit): https://huggingface.co/Sawfwair/Inkling-2-Mini-Q8-Head
- LeanZero: https://leanzero.net
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Model Acceptable Use Policy de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/

# Binade/Ergo-bf16

## Resumen

Ergo-bf16 es un checkpoint de pesos abiertos publicado originalmente por Amazon-FMR y redistribuido en este repositorio por el proyecto Binade como una version comprimida sin perdida. El modelo original cuenta con 1.212.824.728.644 parametros (aproximadamente 1,21 billones) almacenados en precision BF16, lo que da un checkpoint de 2.216 GB. La version que nos ocupa reduce ese tamano a 1.516 GB aplicando un codec de compresion sobre las matrices de pesos, sin modificar ni un bit de los valores originales.

La relevancia de esta ficha no esta en el modelo en si, sino en el contenedor: Binade demuestra que es posible almacenar y distribuir un checkpoint de mas de un billon de parametros ocupando un 31,6 % menos de espacio, con verificacion criptografica byte a byte de cada uno de los 65 shards. Para equipos que necesitan descargar, archivar o mover checkpoints de gran tamano, esto reduce costes de almacenamiento y de transferencia de forma medible.

Conviene subrayar que este repositorio no es una release de Amazon-FMR ni un modelo ejecutable por si mismo: es un formato de empaquetado. Para inferencia hay que restaurar el checkpoint original con la herramienta `binade unpack` y seguir las instrucciones de la model card original. La licencia aplicable es la del modelo de origen, amazon-ergo-open-weight-license, no la de Binade (Apache-2.0), que solo cubre la herramienta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint de pesos; la model card no describe la arquitectura) |
| Parametros totales | 1.212.824.728.644 (1,21 billones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en los pesos; el contenedor Binade usa codificacion sin perdida a 10,92 bits por peso (los tensores empaquetados se almacenan como uint8) |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo-open-weight-license (pesos); Binade es Apache-2.0 |
| Formato de pesos | safetensors empaquetados con Binade formato 2 (65 shards); restaurables a safetensors BF16 originales |

## Arquitectura y entrenamiento

La informacion proporcionada no describe la arquitectura del modelo original (no se especifica si es un transformer denso, un MoE, un modelo hibrido ni sus mecanismos de atencion), ni los datos de entrenamiento, el numero de tokens, la composicion del dataset o si hubo etapas de RLHF o DPO. Todo ello figura como no disponible.

Lo que si se detalla es el proceso de empaquetado. De los tensores del checkpoint, 383 matrices en BF16 (que suman 1,103 billones de pesos) se codifican con un esquema que representa el exponente de cada peso segun su rango de frecuencia y conserva el signo y la mantisa tal cual, segun el paper de Binade. El resto del contenido (tensores float32, normas, tokenizer y ficheros de configuracion) se almacena sin transformar. Cada shard empaquetado incorpora la cabecera y el SHA-256 del fichero de origen, lo que permite la restauracion byte a byte. El empaquetado se genero con el formato Binade 2 en el commit `48369a5`, a partir de la revision `f47e685ec4b5` del repositorio original.

## Capacidades

- No se documentan capacidades funcionales del modelo (generacion de texto, razonamiento, codigo, matematicas, vision) en la informacion disponible.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documentan capacidades multilingues ni los idiomas cubiertos.
- La unica capacidad verificable de este repositorio es la de servir como contenedor comprimido sin perdida: restauracion exacta del checkpoint original, verificacion de integridad mediante SHA-256 y reanudacion de restauraciones interrumpidas.

## Casos de uso

- Archivado a largo plazo de checkpoints de gran tamano: guardar la version empaquetada (1.516 GB) en lugar de la original (2.216 GB) reduce el coste de almacenamiento un 31,6 % y permite restaurar el original cuando se necesite, con verificacion criptografica de cada fichero.
- Distribucion de pesos en entornos con ancho de banda limitado: descargar 700 GB menos por copia del checkpoint acorta los tiempos de transferencia y el coste de egreso en la nube; el flag `--stream` evita duplicar el espacio en disco durante la restauracion.
- Replicacion de artefactos en espejos internos: un equipo puede verificar con `binade unpack --check --stream` que su copia coincide con los hashes del repositorio original antes de promoverla a produccion.
- Integracion en pipelines de MLOps: el comando de restauracion es reanudable e idempotente, lo que encaja en jobs de aprovisionamiento que pueden fallar y reanudarse sin reescribir ficheros ya restaurados.
- Auditoria de integridad de pesos: comparar los SHA-256 restaurados con los publicados en el Hub permite detectar corrupcion o manipulacion en la cadena de custodia de un checkpoint.
- Restauracion acelerada por GPU en infraestructura existente: con 4 x Tesla T4 y 8 procesos, la verificacion completa de 2.216 GB tarda 31 minutos y la restauracion de 8 shards (280 GB) 5,7 minutos, lo que hace viable validar el pack en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas del proceso de empaquetado y restauracion, que se recogen a continuacion.

| Comprobacion | Resultado |
|---|---|
| Shards de origen hasheados al empaquetar | 65 / 65 coinciden con el SHA-256 del Hub de Amazon-FMR/Ergo-bf16 |
| Shards empaquetados decodificados con el decodificador numpy y hasheados | 65 / 65 coinciden con el mismo SHA-256 |
| Pack completo decodificado en 4 x Tesla T4 (8 procesos) | 65 / 65 ficheros con hash correcto (2.216 GB en 31 min) |
| 8 shards restaurados a disco en 4 x Tesla T4 (8 procesos) y verificados con `sha256sum` | 8 / 8 correctos (280 GB en 5,7 min) |
| Tamano empaquetado | 1.516 GB frente a 2.216 GB originales (10,92 bits por peso) |

## Requisitos de hardware

- VRAM para inferencia: no disponible. La model card no documenta requisitos de ejecucion del modelo original; con 1,21 billones de parametros en BF16, el checkpoint completo ronda los 2,2 TB, lo que exige agregacion de memoria en multiples nodos.
- GPU recomendadas para inferencia: no disponible en la informacion proporcionada.
- GPU para el proceso de restauracion: el decodificador CUDA funciona en GPUs NVIDIA con CUDA 12; las pruebas documentadas usan 4 x Tesla T4 con 8 procesos. Tambien existe un decodificador numpy para CPU (`--cpu`, un proceso por nucleo).
- Cabe en GPU de consumo: no disponible para inferencia. Para la restauracion, cualquier GPU NVIDIA compatible con CUDA 12 sirve, ya que el proceso es de decodificacion por shards y no requiere cargar el modelo completo.
- Opciones de despliegue: el runtime de Binade calcula desde los pesos comprimidos pero corre en una sola GPU y, segun la model card, no sirve un modelo de este tamano. Para inferencia hay que restaurar el checkpoint y usar el stack que indique la model card original (no especificado aqui).
- Latencia y throughput de inferencia: no disponibles. Para la restauracion, las cifras medidas son 2.216 GB verificados en 31 minutos y 280 GB restaurados a disco en 5,7 minutos sobre 4 x Tesla T4.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria, y la naturaleza de este repositorio (contenedor comprimido de un checkpoint ajeno) hace que la comparacion natural sea contra el propio checkpoint original, que se recoge a continuacion.

| Aspecto | Amazon-FMR/Ergo-bf16 (original) | Binade/Ergo-bf16 (este repositorio) |
|---|---|---|
| Parametros | 1,21 billones | 1,21 billones (los mismos) |
| Precision de pesos | BF16 | BF16 tras restaurar; 10,92 bits por peso empaquetado |
| Tamano en disco | 2.216 GB | 1.516 GB |
| Formato | safetensors | safetensors empaquetados con Binade formato 2 |
| Ejecutable directamente | Si, con el stack adecuado | No; requiere `binade unpack` previo |
| Licencia | amazon-ergo-open-weight-license | amazon-ergo-open-weight-license |
| Verificacion de integridad | Hashes del Hub | Hashes del Hub mas SHA-256 por shard en el pack |

## Limitaciones y advertencias

- Este repositorio no es una release oficial de Amazon-FMR; es una redistribucion de los mismos pesos bajo la licencia del modelo original.
- No es un modelo ejecutable de forma directa: hay que restaurar el checkpoint antes de la inferencia, y el runtime de Binade no sirve un modelo de este tamano.
- El uso comercial esta sujeto a los terminos de amazon-ergo-open-weight-license, que se incluyen en el repositorio; no se puede asumir que sea una licencia permisiva tipo Apache o MIT. Binade, en cambio, es Apache-2.0 y solo cubre la herramienta.
- El Hub etiqueta el repositorio como 8-bit y cuenta los parametros por bytes porque los tensores empaquetados se almacenan como uint8; esto puede inducir a error si se interpreta como una cuantizacion a 8 bits. Los pesos son BF16 completos.
- La restauracion requiere espacio en disco para el checkpoint completo (2.216 GB) mas los shards en vuelo si no se usa `--stream`; sin ese flag se necesita practicamente el doble de espacio.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma del modelo original en la informacion proporcionada; deben consultarse en la model card de Amazon-FMR.
- El proceso de restauracion depende de la version de Binade (se indica `>=0.1.4`) y de CUDA 12 en el decodificador GPU; en entornos sin NVIDIA hay que recurrir al decodificador numpy, mas lento.
- La fecha de creacion del repositorio (2026-12-03) y el hecho de que no tenga descargas ni likes sugieren que se trata de un artefacto reciente y poco validado por la comunidad; conviene verificar los hashes de forma independiente antes de confiar en el pack.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Binade/Ergo-bf16
- Modelo original: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Revision original empaquetada: https://huggingface.co/Amazon-FMR/Ergo-bf16/tree/f47e685ec4b5095a0880e05cc514a4026859f9ed
- Proyecto Binade: https://github.com/GuyShafir/binade
- Paper de Binade: https://github.com/GuyShafir/binade/blob/main/paper/binade.pdf
- Resultados de verificacion en GPU (pack completo): https://github.com/GuyShafir/binade/blob/main/results/Ergo-bf16/gpu_check.json
- Resultados de restauracion en GPU: https://github.com/GuyShafir/binade/blob/main/results/Ergo-bf16/gpu_restore.json
- Hashes y tiempos por fichero: https://github.com/GuyShafir/binade/blob/main/results/Ergo-bf16/stream_pack.json
- Terminos de licencia: https://huggingface.co/Binade/Ergo-bf16/blob/main/LICENSE.md

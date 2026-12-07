# ichibanm/Qwen4-35B-A3B-XENO

## Resumen

Qwen4-35B-A3B-XENO es una copia comprimida del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario ichibanm bajo licencia Apache-2.0. No se trata de un modelo nuevo ni de una cuantizacion: es el mismo payload BF16 del modelo original empaquetado tensor a tensor con el codec XENO (libreria `xenocodec`), con verificacion bit-exacta mediante sha256 tras el desempaquetado. El objetivo es reducir el espacio en disco y el ancho de banda de descarga del modelo original, no alterar su comportamiento numerico.

El repositorio incluye el tokenizer, la configuracion y los ficheros de indice sin modificar, junto con 33 contenedores `.xnt` (uno por shard del modelo fuente) y el script `qwen4_xnt.py` para desempaquetar. El modelo no se puede ejecutar tal cual: es necesario reconstruir los safetensors originales antes de cargarlo en cualquier runtime de inferencia.

Por tanto, esta ficha describe un artefacto de compresion lossless, no un modelo con capacidades propias. Las capacidades, arquitectura y rendimiento son las del modelo base Qwen4-35B-A3B, del que no se dispone de model card detallada en la informacion proporcionada. El tamano del repo (1,2 GB) corresponde solo a los shards publicados hasta la fecha, no al modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (heredada del modelo base Qwen4-35B-A3B; detalles no disponibles) |
| Parametros totales | 35B (segun el nombre del modelo base; no verificado en la informacion) |
| Parametros activos | A3B, aproximadamente 3B activos (segun el nombre; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no aplica: compresion lossless BF16, no cuantizacion |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | contenedores `.xnt` (XNT1) que deben desempaquetarse a safetensors |

## Arquitectura y entrenamiento

El artefacto no define arquitectura ni entrenamiento propios: hereda los del modelo base Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de aproximadamente 35B parametros totales y unos 3B activos, segun la nomenclatura del nombre. No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineamiento (RLHF/DPO) ni innovaciones de atencion del modelo base.

La innovacion tecnica de este repositorio es el codec XENO aplicado por tensor. Cada entrada del contenedor XNT1 incluye nombre, dtype, forma, metodo (`bf16` para tensores comprimidos con `xeno_py.compress_bf16`, `raw` para el resto de dtypes), numero de elementos, longitudes de blob, offset y sha256 de los bytes originales. En el shard 33 medido por el autor, el tamano pasa de 1 775 812 056 B a 1,19 GB (67,11 % del original), con 617 tensores y 0 discrepancias; el codec de fichero bruto solo alcanza el 93,53 % en el mismo shard, por lo que la ganancia proviene del tratamiento por tensor en BF16.

## Capacidades

- Las capacidades funcionales son las del modelo base Qwen4-35B-A3B, no documentadas en la informacion proporcionada.
- Generacion de texto, razonamiento, codigo y matematicas: no verificable con los datos disponibles; depende integramente del modelo base.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidad especial del artefacto: desempaquetado bit-exacto con verificacion sha256 por tensor, lo que permite reconstruir el modelo original sin perdida numerica.

## Casos de uso

- Distribucion con menor ancho de banda: el contenedor `.xnt` reduce el tamano de descarga aproximadamente un 33 % en el shard medido, util para equipos con conexiones limitadas que necesiten el modelo BF16 exacto.
- Almacenamiento en frio de pesos: archivar el modelo comprimido y desempaquetarlo bajo demanda con `qwen4_xnt.py unpack --shards 1-33`, reduciendo el coste de almacenamiento sin renunciar a la precision original.
- Verificacion de integridad de pesos: el sha256 por tensor permite auditar que una copia reconstruida coincide bit a bit con el modelo publicado por el equipo Qwen.
- Replicacion de entornos de investigacion: al ser lossless, garantiza que los resultados experimentales obtenidos con el modelo desempaquetado sean identicos a los del original.
- Pipeline de empaquetado/desempaquetado en CI: el script requiere `torch`, `safetensors`, `numpy`, `huggingface_hub` y `xenocodec`, y puede integrarse en jobs automatizados de sincronizacion de artefactos.
- Estudio del codec XENO: sirve como caso de referencia para evaluar compresion por tensor en BF16 frente a compresion de fichero bruto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es de compresion: shard 33, 1 775 812 056 B a 1,19 GB (67,11 %), 617 tensores, 0 discrepancias sha256.

## Requisitos de hardware

- VRAM de inferencia: no disponible para el modelo base; al tratarse de pesos BF16 de aproximadamente 35B parametros, la huella teorica de pesos ronda los 70 GB, aunque no se confirma en la informacion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: el artefacto no es ejecutable directamente; requiere desempaquetar a safetensors y despues usar un runtime compatible con el modelo base (no especificado).
- Herramientas necesarias para desempaquetar: `pip install xenocodec torch safetensors numpy huggingface_hub`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-XENO | 35B (3B activos, segun nombre) | no disponible | `.xnt` comprimido | Apache-2.0 | Requiere desempaquetado; lossless BF16 |
| Qwen/Qwen4-35B-A3B | 35B (3B activos, segun nombre) | no disponible | safetensors | Apache-2.0 | Modelo base original, ejecutable directamente |

No se dispone de informacion sobre otras alternativas comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo ejecutable: debe desempaquetarse primero con `qwen4_xnt.py`; cargarlo directamente en un runtime fallara.
- El repositorio esta incompleto: solo se han publicado parte de los 33 shards (el tamano actual es de 1,2 GB), por lo que el modelo completo no puede reconstruirse todavia.
- La compresion es lossless sobre BF16, de modo que no reduce la VRAM ni acelera la inferencia; solo ahorra disco y ancho de banda.
- Los tensores que no son BF16 se almacenan en bruto (`raw`), sin compresion.
- No hay datos publicados sobre sesgos, alucinacion o limitaciones de idioma del modelo base en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones y atribuciones del modelo base Qwen.
- El autor del empaquetado no es el equipo Qwen; la trazabilidad depende de la verificacion sha256 incluida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ichibanm/Qwen4-35B-A3B-XENO
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paquete `xenocodec`: https://pypi.org/project/xenocodec/

# khazic/ovb-i120-external-eval

## Resumen

`khazic/ovb-i120-external-eval` no es un modelo en sentido estricto, sino un repositorio de resultados de evaluacion externa publicado en Hugging Face. El autor (`khazic`) almacena en el las metricas de una suite de seis benchmarks (NYU, ETH3D, DIODE, Cityscapes, ReasonSeg y RefCOCOg) ejecutada sobre varios checkpoints de un proyecto interno denominado I108 Fusion-C1, incluyendo dos ramas LoRA (A con learning rate 3e-5 y B con 1e-5) y una linea base fusionada sin adaptador.

El repositorio contiene 156 particiones completas organizadas por item y parte de la suite, con metricas agregadas (`full.json`), comprobaciones de preflight, logs de ejecucion, scripts de seguimiento (`i120_follow.py`, `i120_follow.sh`, `i120_inputs.py`) y una carpeta `comparison/` con la comparativa agregada en JSON, CSV y HTML. El tamano total del repositorio es de aproximadamente 0,1 GB.

Su relevancia es acotada: sirve como evidencia reproducible de evaluacion para un desarrollo privado o de investigacion, no como artefacto desplegable. No se publican pesos del modelo, ni arquitectura, ni ficha tecnica del modelo subyacente, por lo que cualquier evaluacion de capacidades del modelo en si queda fuera del alcance de este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene resultados de evaluacion, no pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio solo contiene JSON, CSV, HTML, logs y scripts) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo evaluado. La model card indica que se evaluan checkpoints de I108 Fusion-C1, incluyendo dos brazos LoRA con rangos r64 y learning rates distintos (3e-5 para el brazo A y 1e-5 para el brazo B), ademas de una linea base fusionada sin adaptador. Los items etiquetados como `*_best` y `*_final` corresponden a pesos EMA (media movil exponencial).

La suite de evaluacion cubre tareas de segmentacion y comprension visual: NYU, ETH3D, DIODE, Cityscapes, ReasonSeg y RefCOCOg. Esto sugiere que el modelo evaluado es un modelo multimodal con capacidad de segmentacion guiada por lenguaje, pero no se proporciona detalle sobre el backbone, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- El repositorio no expone un modelo desplegable, por lo que no se pueden listar capacidades de generacion, razonamiento o codigo.
- Los resultados almacenados corresponden a tareas de segmentacion semantica e instancias (NYU, ETH3D, DIODE, Cityscapes) y segmentacion guiada por referencias/reasoning (ReasonSeg, RefCOCOg).
- Los scripts `i120_follow.py`, `i120_follow.sh` e `i120_inputs.py` implementan un follower que evalua checkpoints a medida que aparecen y alinean las entradas de la suite.
- No hay informacion sobre soporte de tool calling, agentes, capacidades multilingues ni modos especiales como thinking o vision en la model card.
- El repositorio incluye logs de ejecucion, configuraciones de runner y estados `DONE`/`FAIL` por particion, lo que permite auditar la ejecucion de la evaluacion.

## Casos de uso

- Auditoria de resultados de evaluacion: el repositorio permite reproducir y verificar las metricas de la suite de seis benchmarks sobre los checkpoints I108 Fusion-C1, comparando brazos LoRA A y B frente a la linea base fusionada.
- Comparativa de hiperparametros LoRA: los brazos A (lr 3e-5) y B (lr 1e-5) con rango r64 permiten analizar el efecto del learning rate en las metricas de segmentacion por benchmark.
- Analisis de pesos EMA: los items `*_best` y `*_final` permiten estudiar si la media movil exponencial mejora la estabilidad de las metricas frente a los checkpoints intermedios.
- Integracion en pipelines de evaluacion continua: los scripts `i120_follow.py` y `i120_follow.sh` sirven como plantilla para un follower que detecte checkpoints nuevos y lance automaticamente la suite de evaluacion.
- Trazabilidad de experimentos: los ficheros `*.config.json`, `*.runner.log` y `*.DONE|FAIL` permiten reconstruir la configuracion exacta de cada ejecucion y detectar fallos parciales.
- Generacion de informes agregados: la carpeta `comparison/` ofrece la comparativa consolidada en JSON, CSV y HTML, util para alimentar dashboards o informes internos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados numericos concretos de benchmarks en la informacion disponible. La model card menciona que los resultados existen en `full.json` por benchmark y en `comparison/`, pero no se incluyen cifras en el texto proporcionado.

## Requisitos de hardware

- El repositorio pesa aproximadamente 0,1 GB y solo contiene artefactos de evaluacion (JSON, CSV, HTML, logs, scripts y shards comprimidos), por lo que no requiere GPU para su inspeccion.
- No se requiere VRAM para leer o procesar el repositorio; basta con un entorno con Python y herramientas de descompresion para los `shards.tar.gz`.
- Para reproducir la evaluacion seria necesario el modelo I108 Fusion-C1 y los datasets de la suite (NYU, ETH3D, DIODE, Cityscapes, ReasonSeg, RefCOCOg), cuyos requisitos de hardware no estan disponibles.
- Opciones de despliegue del modelo evaluado: no disponibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no contiene un modelo desplegable y no se identifican alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo, solo resultados de evaluacion; no es utilizable para inferencia.
- No se especifica la licencia, lo que impide determinar condiciones de uso comercial o redistribucion.
- No se documentan los datasets, el backbone ni los hiperparametros completos del modelo evaluado, lo que limita la reproducibilidad fuera del entorno del autor.
- Las rutas en los logs se reescriben a `/data/...`, lo que puede dificultar la reproduccion exacta de las ejecuciones originales.
- Los shards estan empaquetados en `shards.tar.gz` porque el Hub limita el repositorio a 20.000 ficheros; es necesario descomprimirlos para inspeccionar metricas por shard.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma del modelo evaluado.
- La fecha de creacion (2026-11-14) y actualizacion (2026-11-25) son posteriores a la fecha actual en el momento de redactar esta ficha, lo que conviene verificar antes de citar el repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/khazic/ovb-i120-external-eval
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.

# jungwook2358/dbga15-h2r7-base-off-w1-b256-s60k-bg-ckpt20000

## Resumen

`dbga15-h2r7-base-off-w1-b256-s60k-bg-ckpt20000` es un checkpoint intermedio de un modelo de politica robotica (vision-language-action) desarrollado por el usuario jungwook2358, publicado en Hugging Face con la etiqueta de pipeline `robotics`. Se trata de un fine-tune sobre el benchmark DexBench GA15 que combina datos humanos (EgoPro) con co-entrenamiento humano-robot (H2R), y que sirve como linea base de una variante posterior con perdida point-flow (PF) activada.

El checkpoint corresponde al paso 20.000 de un total de 60.000 del run `jungwook-dbga15-h2r7-base-off-w1-b256-s60k-g4-bg-1130`. Se distribuye exclusivamente como estado de entrenamiento en formato torch.distributed.checkpoint (cuatro shards), sin pesos en safetensors ni GGUF, y sin estado del optimizador, por lo que su uso previsto es la evaluacion o la inicializacion de pesos, no la reanudacion exacta del entrenamiento.

La relevancia de este modelo es acotada: se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, sin model card extendida, sin idiomas declarados y con licencia "other" sin terminos publicados. No es un modelo de proposito general ni esta pensado para despliegue en produccion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (politica robotica vision-language-action; detalles no publicados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de 33 fotogramas con stride 4 y 9 fotogramas RGB por clip) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (terminos no especificados) |
| Formato de pesos | torch.distributed.checkpoint (shards `__{0..3}_0.distcp` + `.metadata`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo (no se indica si es un transformer, un MoE o un modelo hibrido). Lo que si se detalla es la receta de entrenamiento: 4 GPU H200, batch global de 256 (64 clips por rank, sin acumulacion de gradientes), 9 fotogramas RGB por clip con stride 4 sobre una ventana de 33 fotogramas y 3 latentes de video. La entrada visual se compone en un lienzo de 320x256: una vista ego de 192x256 en la parte superior y dos mosaicos de muneca de 128x128 debajo, estirados. Se aplica color jitter en GPU por mosaico (brillo, contraste y saturacion 0.3; gamma 0.15), muestreo de flujo de episodios, 20 workers de carga por rank y semilla 42.

El entrenamiento combina datos humanos (EgoPro) con co-entrenamiento humano-robot (H2R) sobre DexBench GA15. Este checkpoint concreto tiene la perdida point-flow (PF) desactivada y actua como linea base de la variante con PF activada (`dbga15-h2r7-base-l36-...`). La inicializacion es publica. No se documentan el numero de tokens, la composicion exacta del dataset ni si hubo RLHF o DPO, lo cual es esperable en un modelo de robotica y no en un LLM. El directorio `run_meta/` incluye `EFFECTIVE_ACTION_CONTRACT.json` (esquema de acciones y estados y normalizacion empleada), `PREFLIGHT.json` (ajustes de entrenamiento resueltos), `FT_PROVENANCE.json` y `RESUME_ARGS.txt`.

## Capacidades

- Generacion de acciones motoras para control robotico a partir de observaciones visuales multimodales (vista ego y dos vistas de muneca).
- Procesamiento de secuencias de video cortas: 9 fotogramas RGB por clip sobre una ventana de 33 fotogramas.
- Co-entrenamiento con datos humanos y de robot, orientado a transferencia de habilidades tipo H2R.
- Evaluacion de politicas sobre el benchmark DexBench GA15.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, capacidades multilingues, modo thinking, vision general, audio ni generacion de texto libre.

## Casos de uso

- Evaluacion de politicas roboticas en DexBench GA15: el checkpoint permite medir el rendimiento de la linea base sin perdida point-flow y compararlo con la variante PF-on.
- Inicializacion de pesos para nuevos fine-tunes: al no incluir estado del optimizador, se puede usar como punto de partida de recetas derivadas.
- Investigacion en co-entrenamiento humano-robot: sirve para estudiar el efecto de mezclar datos EgoPro con datos de robot en tareas de manipulacion.
- Reproduccion de experimentos: los ficheros de `run_meta/` permiten reconstruir el contrato de acciones y los ajustes de entrenamiento para replicar la configuracion.
- Analisis de ablacion de la perdida point-flow: comparar este checkpoint con el run PF-on aísla la contribucion de dicha perdida.
- Desarrollo de servidores de inferencia robotica: la nota de inferencia exige componer el mismo lienzo de 320x256, lo que sirve como referencia para implementar el pipeline de observacion en un policy server.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican parametros ni cuantizaciones).
- GPU recomendadas: el entrenamiento se realizo en 4 x H200; para inferencia no se especifica hardware minimo.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el formato de pesos es torch.distributed.checkpoint, pensado para cargarse con PyTorch distribuido.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dbga15-h2r7-base-off-w1-b256-s60k-bg-ckpt20000 | no disponible | no disponible | no disponible | other | Hugging Face, 0 descargas |
| dbga15-h2r7-base-l36-... (variante PF-on) | no disponible | no disponible | no disponible | no disponible | referenciada en la model card, sin datos publicos |
| Otros modelos de robotica de proposito general | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Checkpoint intermedio (paso 20.000 de 60.000): no representa el modelo final del run.
- No incluye estado del optimizador (unos 89 GB), por lo que no permite reanudar el entrenamiento de forma exacta.
- Requiere los cuatro shards `__{0..3}_0.distcp` y el fichero `.metadata` para cargarse; un shard aislado es inservible.
- El servidor de inferencia debe componer exactamente el mismo lienzo de 320x256 (ego 192x256 arriba, dos mosaicos de muneca 128x128 abajo, estirados); cualquier desviacion invalida las predicciones.
- Licencia "other" sin terminos publicados: no se puede asumir uso comercial permitido; es necesario contactar con el autor.
- Sin idiomas declarados y sin model card extendida: no hay informacion sobre sesgos, alucinacion o robustez.
- Cero descargas y cero likes: no hay evidencia de validacion por parte de la comunidad.
- Uso previsto limitado a evaluacion e inicializacion de pesos, no a despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/jungwook2358/dbga15-h2r7-base-off-w1-b256-s60k-bg-ckpt20000

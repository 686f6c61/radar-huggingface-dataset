# ds1x/RHSCI

## Resumen

RHSCI es un repositorio de Hugging Face publicado por el usuario ds1x que, a partir de la informacion disponible, no contiene un modelo de lenguaje generativo al uso, sino una coleccion de checkpoints de entrenamiento de modelos de robotica (VLA, vision-language-action). Concretamente, la model card documenta copias completas de estado de entrenamiento de π0.5 (pi05) y de GR00T, organizadas por variante de representacion (STATE, NO-STATE, VGQ-AE, VGQ-AE-Mo, VGQ-AE-240, VGQ-AE-Mo-240), por tarea (oven, hug, handover, faucet, between) y por paso de entrenamiento (40k en π0.5, 20k en GR00T).

El repositorio es fundamentalmente un archivo de reproducibilidad: cada entrada incluye modelo, estado del optimizador Adam, scheduler, estados RNG por rango (cuatro u ocho rangos segun el caso) y material auxiliar de reproduccion, empaquetado en ficheros `.tar.zst` con hash SHA256 verificado. El autor indica de forma explicita que los originales se conservan y que no se han realizado evaluaciones en GPU de estas copias.

Por su naturaleza, RHSCI no es un modelo para inferencia de texto ni para despliegue en produccion de NLP, sino material de partida para reanudar o auditar entrenamientos de politicas roboticas. El tamano del repositorio (2146,8 GB) refleja la acumulacion de decenas de checkpoints completos de varios gigabytes cada uno. No se dispone de informacion sobre licencia, idiomas, pipeline ni arquitectura en la metadata de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card menciona modelos π0.5 y GR00T, sin detallar la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (tag del repo); checkpoints empaquetados en `.tar.zst` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna de los modelos subyacentes. La model card se limita a identificar dos familias: π0.5 (referida como pi05), con checkpoints en el paso 40k, y GR00T, con checkpoints en el paso 20k. Ambas se enmarcan en el ambito de modelos vision-language-action para robotica, aunque el repositorio no aporta detalles sobre el backbone, el tokenizador de acciones ni el mecanismo de atencion.

Lo que si documenta con precision es el contenido de cada checkpoint: modelo, estado del optimizador Adam, estado del scheduler, estados RNG por rango (ocho rangos en π0.5, cuatro en GR00T) y "material de reproduccion" o "contrato de codigo y procesadores" segun la variante. Las variantes se organizan en dos ejes: representacion del estado (STATE frente a NO-STATE, y variantes VGQ-AE, VGQ-AE-Mo y VGQ-AE-240) y tarea (oven, hug, handover, faucet, between). Los tamanos de archivo oscilan entre aproximadamente 9,38 GB y 9,46 GB para π0.5 y entre 17,70 GB y 17,86 GB para GR00T, coherentes con checkpoints completos que incluyen estados de optimizador. No se documentan volumenes de datos, composicion del dataset ni tecnicas de RLHF o DPO.

## Capacidades

- Almacenamiento y distribucion de checkpoints completos de entrenamiento de modelos roboticos π0.5 y GR00T.
- Reanudacion de entrenamiento: cada archivo incluye modelo, Adam, scheduler y estados RNG por rango, lo que permite retomar el entrenamiento en el mismo punto.
- Reproducibilidad verificable: la model card publica hashes SHA256 por archivo y enlaces a listas de versiones fijas (`VERIFIED.json`, ficheros `PI05-*.json`).
- Organizacion por tareas de manipulacion: oven, hug, handover, faucet y between.
- Organizacion por variante de representacion de estado: STATE, NO-STATE, VGQ-AE, VGQ-AE-Mo y VGQ-AE-240.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision general ni audio.

## Casos de uso

- Reanudacion de entrenamientos de π0.5: a partir de un checkpoint de 40k con Adam, scheduler y RNG de ocho rangos, un equipo puede continuar el entrenamiento exactamente donde se detuvo, sin recalcular estados.
- Reanudacion de entrenamientos de GR00T: los checkpoints de 20k con RNG de cuatro rangos permiten retomar experimentos de robotica con las mismas condiciones estocasticas.
- Auditoria de reproducibilidad: los hashes SHA256 y las listas de versiones fijas permiten verificar que un artefacto descargado coincide con el original registrado.
- Comparacion de variantes de representacion de estado: disponer de STATE, NO-STATE y VGQ-AE para la misma tarea (por ejemplo, oven) facilita experimentos controlados sobre el efecto de la representacion.
- Estudio de dinamica de entrenamiento: los estados de optimizador y scheduler permiten analizar curvas de perdida y comportamiento del optimizador en los pasos 20k y 40k.
- Archivo a largo plazo de experimentos: el repositorio actua como copia de seguridad de experimentos que de otro modo se perderian al rotar discos de entrenamiento.
- Transferencia entre tareas: las variantes por tarea (oven, hug, handover, faucet, between) permiten estudiar transferencia o inicializar experimentos nuevos desde checkpoints intermedios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que las copias se han realizado sin evaluacion en GPU ("原件保留，未做GPU评测", es decir, original conservado, sin evaluacion en GPU).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los tamanos de checkpoint (9,4 GB en π0.5 y 17,8 GB en GR00T) incluyen estado de optimizador y no equivalen al peso del modelo en inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el repositorio contiene archivos `.tar.zst` con checkpoints completos, no pesos listos para servir con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.
- Almacenamiento: el repositorio completo ocupa 2146,8 GB, por lo que su descarga requiere espacio en disco del orden de terabytes.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento, parametros ni contexto de π0.5 o GR00T que permitan una comparacion cuantitativa con alternativas, y el repositorio no documenta modelos comparables.

## Limitaciones y advertencias

- La model card esta redactada mayoritariamente en chino, con terminos tecnicos en ingles; no hay version en castellano ni en ingles completo.
- No se declara licencia, lo que impide determinar si el uso comercial esta permitido; debe contactarse con el autor antes de cualquier uso en produccion.
- No se declaran idiomas soportados ni pipeline; la metadata de Hugging Face no permite clasificar el repositorio como modelo de NLP.
- Los checkpoints no han sido evaluados en GPU segun el propio autor; no hay garantia de que funcionen correctamente al reanudar.
- Los archivos incluyen estado de optimizador y RNG, por lo que no son pesos de inferencia directamente utilizables; requieren el codigo de entrenamiento correspondiente (π0.5 o GR00T) para su uso.
- El repositorio mezcla decenas de checkpoints de varios gigabytes; la identificacion del artefacto correcto exige consultar los ficheros JSON de versiones fijas.
- Riesgo de alucinacion, sesgos conocidos y limitaciones de contexto: no disponibles, al no tratarse de un modelo de lenguaje documentado como tal.
- El volumen total (2146,8 GB) y la presencia de hashes SHA256 sugieren un repositorio de archivo, no un paquete listo para despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ds1x/RHSCI
- Lista de versiones fijas de GR00T (ocho checkpoints de 20k): https://huggingface.co/ds1x/RHSCI/blob/main/checkpoint/_handoff/20261029-gr00t-eight/VERIFIED.json
- Lista de versiones fijas de π0.5 STATE/oven 40k: https://huggingface.co/ds1x/RHSCI/blob/main/checkpoint/_handoff/20261029-pi05-three-tasks/PI05-STATE-oven-40k.json
- Lista de versiones fijas de π0.5 VGQ-AE/oven 40k: https://huggingface.co/ds1x/RHSCI/blob/main/checkpoint/_handoff/20261029-pi05-three-tasks/PI05-VGQ-AE-oven-fast-40k.json
- Lista de versiones fijas de π0.5 STATE/handover 40k: https://huggingface.co/ds1x/RHSCI/blob/main/checkpoint/_handoff/20261029-pi05-three-tasks/PI05-STATE-handover-fast-40k.json
- Lista de versiones fijas de π0.5 VGQ-AE/handover 40k: https://huggingface.co/ds1x/RHSCI/blob/main/checkpoint/_handoff/20261029-pi05-three-tasks/PI05-VGQ-AE-handover-fast-40k.json
- Lista de versiones fijas de π0.5 STATE/faucet 40k: https://huggingface.co/ds1x/RHSCI/blob/main/checkpoint/_handoff/20261029-pi05-three-tasks/PI05-STATE-faucet-fast-40k.json
- Lista de versiones fijas de π0.5 VGQ-AE/faucet 40k: https://huggingface.co/ds1x/RHSCI/blob/main/checkpoint/_handoff/20261029-pi05-three-tasks/PI05-VGQ-AE-faucet-fast-40k.json
- Lista de versiones fijas de π0.5 NO-STATE/oven 40k: https://huggingface.co/ds1x/RHSCI/blob/main/checkpoint/_handoff/20261105-nostate-three-tasks/PI05-NO-STATE-oven-40k.json
- Lista de versiones fijas de π0.5 NO-STATE/handover 40k: https://huggingface.co/ds1x/RHSCI/blob/main/checkpoint/_handoff/20261105-nostate-three-tasks/PI05-NO-STATE-handover-40k.json
- Lista de versiones fijas de π0.5 NO-STATE/faucet 40k: https://huggingface.co/ds1x/RHSCI/blob/main/checkpoint/_handoff/20261105-nostate-three-tasks/PI05-NO-STATE-faucet-40k.json
- Lista de versiones fijas de GR00T VGQ-AE-Mo/hug 20k: https://huggingface.co/ds1x/RHSCI/blob/main/checkpoint/_handoff/20261105-nostate-three-tasks/Gr00t-VGQ-AE-Mo-hug-20k.json
- Lista de versiones fijas de GR00T VGQ-AE-Mo/handover 20k: https://huggingface.co/ds1x/RHSCI/blob/main/checkpoint/_handoff/20261105-nostate-three-tasks/Gr00t-VGQ-AE-Mo-handover-20k.json
- Lista de versiones fijas de GR00T VGQ-AE-240/handover 20k: https://huggingface.co/ds1x/RHSCI/blob/main/checkpoint/_handoff/20261105-nostate-three-tasks/Gr00t-VGQ-AE-240-handover-20k.json
- Lista de versiones fijas de GR00T VGQ-AE-Mo-240/handover 20k: https://huggingface.co/ds1x/RHSCI/blob/main/checkpoint/_handoff/20261105-nostate-three-tasks/Gr00t-VGQ-AE-Mo-240-handover-20k.json

# DecentVLA/droidfull8_pi05_accord_cotrain_w010_expert

## Resumen

droidfull8 π0.5 ACCORD-C es un modelo de visión-lenguaje-acción (VLA) para control robótico, derivado del π0.5 oficial de Physical Intelligence mediante un ajuste fino completo sobre el conjunto de datos DROID. Lo desarrolla el proyecto DecentVLA, centrado en aprendizaje federado para robótica, y su particularidad es que combina el entrenamiento federado clásico (FedAvg sobre 8 clientes) con un término de co-entrenamiento entre sitios llamado ACCORD-C, que intercambia únicamente acciones, propiocepción e instrucciones (sin imágenes) entre clientes.

El modelo resuelve el problema de entrenar políticas robóticas generalistas sin centralizar los datos de cada instalación: cada cliente corresponde a un conjunto de edificios completos de DROID y el modelo se agrega por rondas ponderadas por número de fotogramas. La variante publicada añade un término de pérdida (peso 0.1) calculado sobre las ventanas de acciones liberadas por los otros 7 sitios, cuyo gradiente se restringe al *action expert* de π0.5, manteniendo intactos la pérdida propia y la agregación.

Se distribuye como checkpoint oficial de openpi en JAX, con pesos EMA listos para servir con el servidor estándar de openpi. El repositorio ocupa 192,5 GB e incluye además checkpoints intermedios (rondas 200 y 320), un checkpoint de decent-vla con el estado del optimizador y un cliente de robot real para plataformas DROID con control en posición articular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π0.5 (openpi, JAX): VLA con *action expert* y flujo de acciones en chunks de 16 pasos |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada: una cámara exterior + cámara de muñeca + instrucción) |
| Tipos de cuantizacion | no disponible (checkpoint en precisión de entrenamiento para openpi) |
| Idiomas soportados | no disponible (instrucciones en lenguaje natural; el dataset DROID es mayoritariamente en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint openpi (árbol `params/` + `assets/droid/norm_stats.json`); también `.pt` de decent-vla con pesos y sombra EMA |

## Arquitectura y entrenamiento

El modelo parte de `pi05_base` y se ajusta con la receta oficial `pi05_full_droid_finetune` de openpi. La arquitectura es la de π0.5: un modelo de visión-lenguaje que genera acciones mediante un *action expert* con flujo, produciendo chunks de 16 acciones de posición articular absoluta más gripper. Las entradas son una imagen de cámara exterior, una de muñeca y una instrucción en lenguaje natural; las salidas son 7 posiciones articulares más el gripper.

Los datos son la release RLDS `droid/1.0.1`, solo episodios exitosos, con el filtro de fotogramas inactivos de openpi: 78.864 episodios y 22,13 millones de fotogramas leídos por el pipeline RLDS. El entrenamiento es federado con 8 clientes, cada uno formado por conjuntos de edificios completos de DROID (sin partir edificios entre clientes), balanceados por fotogramas de entrenamiento y agregados con FedAvg ponderado por fotogramas. Hiperparámetros: lr 5e-5, clipping 1.0, EMA 0.99, 25,6 millones de muestras propias, 400 rondas × 250 pasos locales × batch 32.

La innovación es ACCORD-C: tras cada ronda, cada sitio libera las acciones articulares, la propiocepción y la instrucción de sus episodios (sin imágenes, con los rangos del filtro de inactividad). En cada paso local el cliente añade 0,1 × la pérdida sobre 16 ventanas de la release de los otros 7 sitios, con instrucción y propiocepción presentes pero sin cámaras, y ese gradiente se confina al *action expert* de π0.5. El efecto práctico es que este brazo ve 1,5× las muestras por ronda del brazo FedAvg equivalente (16 ventanas extra frente a 32 muestras propias). Los pesos servidos son los EMA, tal como los sirve openpi.

## Capacidades

- Generación de acciones robóticas de manipulación en posición articular: chunks de 16 pasos de 7 articulaciones más gripper, a partir de dos cámaras y una instrucción.
- Ejecución de instrucciones en lenguaje natural sobre una plataforma DROID real o en simulación con RoboLab.
- Control de lazo cerrado con realimentación visual a partir de cámara exterior y de muñeca.
- Política generalista entrenada sobre todo DROID, no específica de una única tarea o edificio.
- Co-entrenamiento federado entre sitios sin compartir imágenes, solo acciones, propiocepción e instrucciones.
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Manipulación robótica en plataformas DROID: servir el checkpoint con openpi y controlar un brazo DROID real mediante `droid_jointpos_main.py`, usando control en posición articular con límite de seguridad por paso (`--max-joint-step`, 0.25 rad por defecto).
- Evaluación en simulación con RoboLab: lanzar el servidor de políticas en el fork `xuningy/openpi` y ejecutar `policies/pi0_family/run.py` con `--policy pi05`, útil para comparar la variante ACCORD-C frente a FedAvg antes de desplegar en hardware.
- Investigación en aprendizaje federado para robótica: comparar este brazo con `droidfull8_pi05_fedavg` (mismos datos, receta y calendario, sin término de banco) para medir el efecto del co-entrenamiento ACCORD-C.
- Estudio de privacidad diferencial práctica: el esquema libera solo acciones, propiocepción e instrucciones sin imágenes, lo que permite analizar qué se aprende de otros sitios cuando no se comparten observaciones visuales.
- Reentrenamiento federado multisitio: usar `server_round_0400.pt` (pesos, sombra EMA, configuración YAML y log de entrenamiento) como punto de partida para nuevas rondas con clientes adicionales.
- Análisis de trayectorias de entrenamiento: los checkpoints de las rondas 200 y 320 permiten estudiar la evolución del rendimiento a lo largo de las 400 rondas y detectar saturación o degradación.
- Prototipado de políticas de manipulación con requisitos moderados de GPU: el servidor de solo inferencia funciona con 16 GB de VRAM, lo que facilita pruebas en estaciones de trabajo con RTX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito en RoboLab ni en robot real, ni comparaciones numéricas con el checkpoint oficial `pi05_droid_jointpos` o con el brazo FedAvg.

## Requisitos de hardware

- Servidor de solo inferencia: GPU NVIDIA con al menos 16 GB de VRAM.
- RoboLab (evaluación en simulación): GPU RTX con al menos 48 GB de VRAM.
- El ejemplo de la model card reserva el 50 % de la memoria del cliente XLA (`XLA_PYTHON_CLIENT_MEM_FRACTION=0.5`), lo que sugiere que el checkpoint en precisión completa necesita un margen amplio de memoria.
- Despliegue mediante el servidor de openpi (`scripts/serve_policy.py --policy.config=pi05_droid_jointpos`), con el fork `xuningy/openpi` para RoboLab.
- Descarga selectiva con `hf download ... --include "openpi/*"` para evitar bajar los 192,5 GB completos del repositorio.
- Latencia y throughput: no disponibles.
- No se documenta soporte para llama.cpp, Ollama, vLLM ni TGI; el formato es un checkpoint JAX de openpi.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| droidfull8 π0.5 ACCORD-C (este) | no disponible | no disponible | Federado, 8 clientes, DROID completo, término ACCORD-C | Apache 2.0 | Hugging Face, 192,5 GB |
| droidfull8 π0.5 FedAvg | no disponible | no disponible | Federado, 8 clientes, DROID completo, sin término de banco | Apache 2.0 | Hugging Face (`DecentVLA/droidfull8_pi05_fedavg`) |
| π0.5-DROID joint-position oficial | no disponible | no disponible | Centralizado, receta oficial openpi | no disponible en la información | `gs://openpi-assets-simeval/pi05_droid_jointpos` |

La comparación relevante es interna al proyecto: este brazo y el FedAvg comparten datos, receta y calendario, y solo difieren en el término ACCORD-C, que añade 16 ventanas por paso. Frente al checkpoint oficial, la diferencia es el esquema federado y el co-entrenamiento sin imágenes.

## Limitaciones y advertencias

- Solo manipulación en posición articular sobre plataformas DROID: no es un modelo de propósito general ni acepta otras modalidades de acción.
- Requiere dos cámaras (exterior y muñeca) y una instrucción; sin cámaras el modelo no opera, y el término ACCORD-C entrena precisamente sin ellas, lo que puede introducir una discrepancia entre el dominio de la pérdida auxiliar y el de inferencia.
- El dataset DROID está dominado por entornos y edificios concretos; el sesgo hacia esas cocinas y laboratorios puede limitar la generalización a otros robots, objetos o iluminación.
- Riesgo de alucinación de acciones: el modelo puede generar trayectorias plausibles pero incorrectas ante instrucciones ambiguas u objetos fuera de distribución; se recomienda el límite de paso articular y supervisión humana.
- Idiomas soportados no documentados; las instrucciones en lenguas distintas del inglés pueden degradar el rendimiento.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan las condiciones de los datos DROID subyacentes ni posibles restricciones heredadas.
- Repositorio de 192,5 GB con checkpoints intermedios y estado de entrenamiento; conviene descargar solo el subdirectorio `openpi/`.
- Sin benchmarks publicados, por lo que no hay evidencia numérica de que ACCORD-C mejore al FedAvg en tareas reales.
- Cero descargas y cero likes en el momento de la consulta: modelo muy reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/DecentVLA/droidfull8_pi05_accord_cotrain_w010_expert
- Brazo FedAvg de comparación: https://huggingface.co/DecentVLA/droidfull8_pi05_fedavg
- Checkpoint oficial π0.5-DROID: `gs://openpi-assets-simeval/pi05_droid_jointpos`
- openpi (Physical Intelligence): no se proporciona URL en la información disponible
- RoboLab (NVLabs): no se proporciona URL en la información disponible
- Fork de openpi usado por RoboLab (`xuningy/openpi`): no se proporciona URL en la información disponible
- Runbook y código decent-vla, `examples/droid/README_droidfull8.md` paso 7, tag `droidfull8-v2`: no se proporciona URL en la información disponible

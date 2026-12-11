# ChristianWang/maniskill-assets

## Resumen

`ChristianWang/maniskill-assets` no es un modelo de lenguaje, sino un repositorio de artefactos de investigacion (datasets, pesos de politicas y modelos latentes) para el entorno de simulacion robotica ManiSkill. Lo publica el usuario ChristianWang como soporte material del estudio "Q-VGM OOD adaptation", centrado en la adaptacion fuera de distribucion de politicas visomotoras entrenadas con planificacion de movimiento. El repositorio agrupa demostraciones de tareas de manipulacion (PegInHoleCarryW-v1, StackCubeLN-v1, PushCube-v1, PlaceSphere-v1), politicas de flujo DINO (vflow) afinadas con supervision (SFT) y modelos latentes de imagen y de dinamica.

El contenido esta pensado para reproducir los experimentos del repositorio de codigo `qvgm`: las especificaciones en `configs/maniskill/` referencian estos ficheros mediante `$MS_HOME/<ruta>`. El repositorio pesa 6,0 GB y no declara licencia, idiomas ni pipeline. No contiene ningun modelo de lenguaje ni pesos en formato safetensors o GGUF; los pesos son ficheros `.pt` de PyTorch y los datos son episodios `.npz` y `.h5`.

Por tanto, esta ficha describe un conjunto de artefactos de investigacion en robotica, no un modelo generativo de texto. Muchas de las filas habituales de una ficha de modelo (parametros, contexto, cuantizacion, benchmarks de LLM) no aplican y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politicas visomotoras de flujo (DINO flow, "vflow") y modelos latentes de imagen (CNN compartida a 64 px) y de dinamica; no es un transformer de lenguaje |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; las observaciones son secuencias de imagenes (T+1, 2 camaras, 224x224x3) mas propriocepcion (T+1, 9) y `native_obs` (T+1, 35) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `.pt` (PyTorch); datos en `.npz` y `.h5`; manifiestos en `.jsonl`/`.json`; checksums MD5 |

## Arquitectura y entrenamiento

El repositorio contiene tres tipos de artefactos. Primero, politicas SFT basadas en "DINO flow" (vflow): se entrenan con `python -m qvgm.vision_flow_policy train --data data/<task>_wrist210 --num-demos 200 --holdout 10 --seed 0 --obs-tokens patch`, es decir, sobre 200 demostraciones con 10 reservadas para validacion y observaciones tokenizadas por parches. Segundo, modelos latentes de imagen por tarea (`{task}_pixcnn64_wshift200`), con una CNN compartida a 64 px y aumento por desplazamiento de la camara de muneca; se cargan desde `model.pt` y `best.pt` guarda el mejor paso de validacion. Tercero, modelos de dinamica latente sobre estado privilegiado (`{pushcube,placesphere}_priv50`), de caracter diagnostico.

Los datos de entrenamiento son demostraciones generadas por planificacion de movimiento y replicadas en el entorno con la configuracion `panda_wristcam`, camara base mas camara de muneca y controlador `pd_ee_delta_pose`. Para las dos tareas de referencia hay 210 episodios exitosos por tarea (`data/{pegcarryW,stackcubeN}_wrist210/`), cada uno con imagenes de dos camaras a 224x224, propriocepcion, `native_obs`, accion de 7 dimensiones y recompensa. Existe una version sin imagenes (`*_native`) y una version reducida a 64 px con dos fotogramas y dos camaras mas 11 valores de propriocepcion por paso (`*_pixel200_r64`), que constituye el conjunto de entrenamiento del modelo latente y la replica ID de su adaptacion en linea. No se documentan tokens de entrenamiento, composicion de dataset a gran escala ni fases de RLHF/DPO, que no aplican a este dominio.

Una innovacion destacable es el esquema de evaluacion de robustez: las politicas se evaluan en el ID (`target_shift` 0) y con desplazamientos de objetivo (`dx -0.03`, `-0.06`, `-0.07`, `-0.10`), 64 episodios por semilla con semillas 7 y 11. Las politicas de PegInHoleCarryW y StackCubeLN se reentrenaron el 2026-11-16 porque se perdieron los ficheros originales, y la model card documenta explicitamente las tasas de las politicas perdidas frente a las reentrenadas.

## Capacidades

- Manipulacion robotica visomotora: las politicas generan acciones de 7 dimensiones a partir de imagenes de camara base y de muneca mas propriocepcion.
- Control de tareas concretas: PegInHoleCarryW-v1 (insercion y transporte de clavija), StackCubeLN-v1 (apilado de cubos), PushCube-v1 (empuje de cubo) y PlaceSphere-v1 (colocacion de esfera).
- Generacion de datos de demostracion: planificacion de movimiento y replicacion a `pd_ee_delta_pose`, con trayectorias guardadas en HDF5 (`mp260.h5`).
- Modelos latentes de imagen: codificacion de observaciones a 64 px con aumento por desplazamiento de camara de muneca.
- Modelos de dinamica latente sobre estado privilegiado, para diagnostico.
- Evaluacion de generalizacion OOD mediante desplazamiento del objetivo (`target_shift`).
- No soporta tool calling, agentes multi-paso, capacidades multilingues, vision general, audio ni modo de razonamiento: no es un modelo de lenguaje.

## Casos de uso

- Reproduccion de experimentos de adaptacion OOD: cargar `data/{pegcarryW,stackcubeN}_wrist210/` y `policies/*_wrist_sft200/policy.pt` para replicar las tasas ID y con desplazamiento documentadas en la model card, usando las semillas 7 y 11.
- Entrenamiento de politicas SFT desde cero: ejecutar el comando `qvgm.vision_flow_policy train` con 200 demostraciones y 10 de validacion para obtener una politica comparable a las publicadas.
- Investigacion en modelos latentes de imagen: reutilizar `models/{task}_pixcnn64_wshift200/` como codificador de observaciones a 64 px en pipelines propios de aprendizaje por refuerzo o imitacion.
- Estudio de robustez ante desplazamiento de objetivo: usar los conjuntos ID y las variantes `dx` para medir la caida de exito de una politica bajo perturbaciones controladas.
- Preentrenamiento de criticos con datos ID: emplear `critic_id_dirs` y `critic_id_pretrain_steps` (1000 pasos) para inicializar un critico antes de la adaptacion en linea.
- Benchmarking de planificadores de movimiento: reutilizar `demos/StackCubeLN-v1/motionplanning/mp260.h5` y su replicacion para comparar planificadores o controladores.
- Docencia y prototipado en robotica de manipulacion: el repositorio ofrece un conjunto cerrado y verificable (checksums MD5) para practicas de imitacion visomotora sin necesidad de generar datos propios.

## Benchmarks y rendimiento

La model card proporciona tasas de exito de las politicas SFT reentrenadas (64 episodios por semilla, semillas 7 y 11). Entre parentesis figuran las tasas de las politicas originales perdidas, cuando se conocen.

| Tarea y condicion | Politica reentrenada | Politica original (perdida) |
|---|---|---|
| PegInHoleCarryW ID (`target_shift` 0) | 63/64 | 64/64 |
| PegInHoleCarryW `dx -0.07` | 30/128 | 38/128 |
| PegInHoleCarryW `dx -0.10` | 0/128 | 0/128 |
| StackCubeLN ID | 60/64 | no disponible |
| StackCubeLN `dx -0.03` | 50/128 | 34 % |
| StackCubeLN `dx -0.06` | 0/128 | 0/128 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no aplican a este tipo de artefacto.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio no documenta el tamano de los modelos; las politicas operan sobre imagenes de 224x224 y los modelos latentes a 64 px, lo que sugiere requisitos moderados, pero no hay cifras publicadas.
- GPU recomendadas: no disponible. Al tratarse de entrenamiento e inferencia de politicas visomotoras con PyTorch, se espera una GPU con CUDA, pero no se especifica modelo.
- Cabe en GPU de consumo: no confirmado; no hay datos publicados.
- Opciones de despliegue: el codigo asociado es `qvgm` (entrenamiento de politicas y preparacion de datos) y `maniskill_task` (planificacion y replicacion); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio ocupa 6,0 GB.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (artefactos de investigacion para ManiSkill con politicas vflow y modelos latentes). No se dispone de datos de parametros, contexto ni rendimiento de alternativas para establecer una comparacion rigurosa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto ni desplegarse como asistente conversacional.
- Licencia no declarada: la ausencia de licencia impide asumir permisos de uso comercial; es necesario contactar con el autor antes de cualquier uso en produccion.
- Pesos de politicas reentrenados: las politicas de PegInHoleCarryW y StackCubeLN se regeneraron el 2026-11-16 y difieren de las originales (por ejemplo, 63/64 frente a 64/64 en ID para PegInHoleCarryW), por lo que los resultados no son identicos a los de las ejecuciones registradas.
- Datos incompletos: las trayectorias crudas de PegInHoleCarryW no se conservaron; deben regenerarse con `python -m maniskill_task.peg plan / replay`.
- Dependencia de versiones: los artefactos estan ligados a las especificaciones de `configs/maniskill/` del repositorio `qvgm`; cambios en el codigo o en ManiSkill pueden romper la reproducibilidad.
- Rendimiento fragil fuera de distribucion: el exito cae a 0/128 con `dx -0.10` en PegInHoleCarryW y con `dx -0.06` en StackCubeLN, lo que evidencia una generalizacion muy limitada.
- Sin garantias de calidad ni mantenimiento: 0 descargas y 0 likes en el momento de la consulta; el repositorio es un material de investigacion puntual.
- Verificar integridad: usar `MD5SUMS_pegcarryW_stackcubeN`, `MD5SUMS` y `MD5SUMS_native` antes de confiar en los ficheros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ChristianWang/maniskill-assets
- Repositorio de codigo `qvgm` (referenciado en la model card, sin URL directa): no disponible
- Repositorio de codigo `maniskill_task` (referenciado en la model card, sin URL directa): no disponible
- Paper, blog, demo o repositorio adicionales: no disponibles en la informacion proporcionada

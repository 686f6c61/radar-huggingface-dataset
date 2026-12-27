# GayunLam/functional-grasping-checkpoints

## Resumen

Repositorio de checkpoints de politicas de aprendizaje por refuerzo para la tarea de agarre funcional (functional grasping) sobre el robot FR3 con la mano diestra Sharpa Wave. Lo publica el usuario GayunLam como artefacto derivado de un entrenamiento propio realizado en IsaacLab mediante SAPG-PPO con actor LSTM, orientado al despliegue en robot real a traves del paquete `inference/` del repositorio `functional_grasping`.

No es un modelo de lenguaje ni un modelo fundacional: se trata de un conjunto de pesos de una politica de control (actor-critico) junto con utilidades auxiliares como un codificador congelado de forma de objeto (`shape_encoder`) y un checkout de Dexonomy para la generacion de objetivos de agarre. La relevancia es acotada a la robotica de manipulacion: el checkpoint `aot_fr3_T5_nt/model_7000.pt` reporta un 62,4 % de exito en evaluacion T50, y el `model_7800.pt` alcanza el 63,6 %, ambos con el adaptador NoTie (S2).

El repositorio ocupa 4,2 GB y contiene artefactos originales de entrenamiento, con algunos recortes en `aot_newton_b9cap/` y `aot_newton_b9cap_r4/` (solo pesos del actor y ajustes leidos por la inferencia). La informacion publica no incluye numero de parametros, contexto, idiomas ni resultados de benchmarks externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica actor-critico con actor LSTM; MLP [1024, 1024, 512, 512] en la linea `aot_fr3_padfric`; entrada `object_shape` mediante codificador congelado de forma |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; politica de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos PyTorch `.pt`, sin cuantizacion publicada) |
| Idiomas soportados | no aplica / no disponible |
| Licencia | other |
| Formato de pesos | PyTorch (`.pt`), mas `.json` del codificador de forma y `.tar.gz` de Dexonomy |

## Arquitectura y entrenamiento

Las politicas se entrenan con SAPG-PPO en IsaacLab (esquema de checkpoint 211 con fisica Newton en las lineas `aot_newton_*`, y esquemas 171/178 en lineas anteriores). El actor es una LSTM en las lineas principales y un MLP [1024, 1024, 512, 512] en `aot_fr3_padfric`; en `aot_fr3_cumhold_main_r3` la LSTM lleva LayerNorm en la salida, acciones unidimensionales recortadas a [-1, 1] y no usa entradas de edad de pose ni progreso de objetivo. La linea padfric modela friccion de almohadillas en la carcasa distal cubierta, friccion de objeto 0,5 y torsion de 5 mm, con reparto de mano segun la regla B y gamma 0,998.

El entrenamiento se organiza en bloques SAPG; el repositorio reporta exito en el lado del entrenamiento (no evaluaciones T50) por bloque: por ejemplo, 55,6 % / 56,8 % / 57,1 % / 57,6 % en `aot_newton_b9cap_r4/model_51000.pt`, 43,5 % a 45,5 % en `aot_newton_b9cap/model_16800.pt`, y 75,2 % de exito final en la regla acumulada de `aot_fr3_cumhold_main_r3/model_6000.pt` (77,9 % global). Como utilidades de soporte se incluye el codificador congelado `shape_encoder/frozen_shape_encoder_v2_local.pt`, que codifica la malla de un objeto nuevo en la entrada `object_shape` de la politica, y el checkout `dexonomy/dexonomy_sharpa_05b6fac.tar.gz` para generar objetivos de agarre. No se documenta composicion de dataset, numero de tokens (no aplica) ni uso de RLHF/DPO.

## Capacidades

- Control de agarre funcional de objetos con el brazo FR3 y la mano Sharpa Wave, entrenado en simulacion IsaacLab.
- Politica de acciones continuas para brazo y mano (en `aot_fr3_padfric`, paso de mano 0,02 rad; velocidades de brazo 0,64 / 0,96 rad/s, sin filtro de comandos).
- Generalizacion a objetos nuevos mediante el codificador congelado de forma de malla (`object_shape`).
- Generacion de objetivos de agarre mediante el checkout de Dexonomy y las 33 plantillas de mano Sharpa.
- Evaluacion en MuJoCo a traves del paquete `inference/` del repositorio `functional_grasping`.
- Modos de entrenamiento diferenciados por regla de exito: exito de agarre, exito T50, regla de lift-hold acumulado.
- No son capacidades del modelo: generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes o multilingue.

## Casos de uso

- Despliegue en robot real FR3 + Sharpa Wave: usar `aot_fr3_T5_nt/model_7000.pt` (62,4 % T50) o `model_7800.pt` (63,6 % T50) con la rama `feat/real-inference-t5nt-20261208` para ejecutar agarres funcionales en laboratorio, siendo el checkpoint con evaluacion T50 documentada.
- Reproduccion de experimentos de fisica: cargar `aot_newton_b9cap_r4/model_51000.pt` (esquema 211, Newton) en el test MuJoCo del paquete `inference/` para verificar consistencia entre simulacion y despliegue antes de llevar la politica al robot.
- Generacion de objetivos de agarre para objetos nuevos: desplegar `dexonomy_sharpa_05b6fac.tar.gz` y el codificador de forma congelado para obtener mallas de agarre y vectores `object_shape` sin reentrenar la politica.
- Comparacion de lineas de entrenamiento: usar los checkpoints de las lineas `aot_newton_*`, `aot_fr3_padfric` y `aot_fr3_cumhold_main_r3` como punto de partida para estudios de ablacion sobre friccion, regla de exito y arquitectura del actor (LSTM frente a MLP).
- Integracion en pipelines de robotica de investigacion: cargar el actor en un lazo de control de frecuencia fija sobre la estacion de robot, dado que los pesos son solo actor y ajustes leidos por la inferencia, sin critico ni optimizador.
- Evaluacion comparativa de politicas de agarre: usar los porcentajes por bloque SAPG y los T50 documentados para seleccionar la politica con mejor exito antes de una campana experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (entendidos como benchmarks externos tipo MMLU, HumanEval o GSM8K). Los unicos datos de rendimiento son las cifras de exito de entrenamiento y evaluacion T50 reportadas por el autor:

| Checkpoint | Metrica | Resultado |
|---|---|---|
| `aot_fr3_T5_nt/model_7800.pt` | T50 eval success (bloque 1, gt_noise) | 63,6 % |
| `aot_fr3_T5_nt/model_7000.pt` | T50 eval success (bloque 1, gt_noise) | 62,4 % |
| `aot_newton_b9cap_r4/model_51000.pt` | Exito de entrenamiento, bloques 0-3 | 55,6 % / 56,8 % / 57,1 % / 57,6 % |
| `aot_newton_b9cap/model_16800.pt` | Exito de entrenamiento, bloques 0-3 | 43,5 % / 44,7 % / 45,5 % / 45,5 % |
| `aot_fr3_padfric/model_4900.pt` | Exito de entrenamiento, bloques 0-3 | 48,2 % / 48,3 % / 45,8 % / 44,9 % |
| `aot_fr3_cumhold_main_r3/model_6000.pt` | Exito final (regla lift-hold acumulado) | 77,9 % global; mejor bloque 75,2 % |

Advertencia del autor: la cifra de 77,9 % no es una evaluacion T50 y no es comparable con las cifras T5_nt.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion publicada; el repo pesa 4,2 GB por el conjunto de checkpoints, no por un unico modelo.
- GPU recomendadas: no disponibles; el entrenamiento se realizo en IsaacLab y el despliegue es en robot real, no se especifica hardware de inferencia.
- Cabe en GPU de consumo: no disponible; al ser una politica pequena (actor LSTM/MLP) es plausible, pero no se documenta.
- Opciones de despliegue: paquete `inference/` del repositorio `functional_grasping`, con test en MuJoCo; Dexonomy sobre la estacion del robot (`inference/grasp_target/setup_top_pc.sh`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una politica de control.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion publicada no identifica modelos comparables de la misma categoria (politicas de agarre funcional sobre FR3 con mano Sharpa) ni incluye cifras de terceros.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no tiene contexto, idiomas, tool calling ni capacidades de generacion textual; cualquier uso fuera de control robotico no esta soportado.
- Los checkpoints `aot_newton_b9cap/` y `aot_newton_b9cap_r4/` no contienen critico, optimizador ni estado de entrenamiento, por lo que no se puede reanudar el entrenamiento desde ellos.
- El checkpoint `aot_fr3_cumhold_main_r3/model_6000.pt` requiere el arreglo `29a6f0947` para reanudar o reproducir con el runner de entrenamiento en `436c133bc`; la inferencia carga el estado del actor directamente.
- El port del runtime de inferencia para la linea `aot_fr3_cumhold_main_r3` esta en curso, por lo que su despliegue no esta cerrado.
- Las cifras de exito de entrenamiento no equivalen a evaluaciones T50; la regla de exito lift-hold acumulado de la linea cumhold no es comparable con las cifras T5_nt.
- Licencia `other`: no se detallan los terminos, por lo que el uso comercial no esta verificado y debe consultarse con el autor.
- Repositorio sin descargas ni likes (0/0) y creado en diciembre de 2026, sin comunidad que lo valide; el mantenimiento depende de un unico autor.
- No se publican sesgos, tasas de alucinacion (no aplica) ni datos de robustez fuera de las condiciones de simulacion documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/GayunLam/functional-grasping-checkpoints
- Repositorio de entrenamiento e inferencia: `functional_grasping` (referenciado en la model card, sin URL directa disponible)
- Codigo de entrenamiento (commits citados): `13fe085ba`, `436c133bc`, `f60ffb863`, `6773c540a`, `aa262d129`, `c71c5c6c9`, `b489022`, `64c20cf`, `fix 29a6f0947`
- Rama de despliegue: `feat/real-inference-t5nt-20261208`
- Checkout Dexonomy (Sharpa): `dexonomy/dexonomy_sharpa_05b6fac.tar.gz` (incluido en el repo)

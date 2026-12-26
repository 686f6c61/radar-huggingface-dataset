# Dexverse-CSI/ckpt-archive-2026-11-30

## Resumen

`Dexverse-CSI/ckpt-archive-2026-11-30` no es un modelo generativo de texto, sino un repositorio de archivo que agrupa checkpoints de polizas de robotica (vision-language-action, VLA) entrenadas sobre el banco de manipulacion diestra DexJoCo-X. El autor, Dexverse-CSI, publica un lote semanal de pesos con ultima escritura entre el 30 de noviembre y el 6 de diciembre de 2026 (hora coreana), organizado en 27 carpetas con un total de 25 GB de pesos en formato safetensors.

Los modelos archivados tienen como columna vertebral SmolVLA y se diferencian en el espacio de accion (espacio latente de la mano o espacio articular), el tipo de cabeza de decodificacion y el conjunto de tareas de entrenamiento, con valores de exito evaluados por tarea (por ejemplo, 1421/3150, un 45,1 %, en la variante de espacio articular con las 21 celdas completas).

Su relevancia practica es acotada: es un artefacto de trazabilidad para reproducir experimentos y comparar polizas VLA en manipulacion con dedos, no una pieza lista para despliegue en produccion. El repositorio no incluye la ficha tecnica habitual de un modelo de lenguaje, y el autor indica explicitamente que los decodificadores en espacio latente de la mano no estan incluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Polizas VLA sobre backbone SmolVLA (vision-language-action) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (ruta `<carpeta>/checkpoints/<step>/pretrained_model/`; los modelos base, en la raiz de la carpeta) |
| Tarea | Manipulacion robotica de una mano (DexJoCo-X, un brazo) |
| Espacios de accion | Latente E-h (latente de 32 en el espacio de la mano), latente F (XL-VLA + coherencia local), latente XL-VLA (32, entrenado con poses aleatorias), espacio articular (sin latente) |
| Steps de entrenamiento | 2k y 20k segun la carpeta |
| Tamano del repo | 25,1 GB en 27 carpetas |

## Arquitectura y entrenamiento

Todas las carpetas usan SmolVLA como backbone, un modelo vision-language-action que consume observaciones visuales y texto de instruccion y emite acciones robotizadas. Sobre ese tronco se anaden cabezas especificas de decodificacion hacia un espacio de accion concreto: espacio articular directo, espacio latente E-h con latente de 32 en la trama de los dedos, espacio latente F basado en XL-VLA con regularizacion de coherencia local, y espacio latente XL-VLA entrenado con poses aleatorias. La mayoria de variantes conserva una unica cabeza base ("1 tronco").

El entrenamiento es de ajuste fino supervisado sobre demos de DexJoCo-X, con configuraciones de 18 celdas (excluyendo tres tareas: `hammer_nail:xhand`, `pick_bucket:allegro` y `single_hand_hanoi:wuji`) o de 21 celdas completas, y con lotes de 128 (`b128`), en sustrato de 2k o 20k steps. Algunas variantes restan tres tareas faciles (`hammer_nail:sharpa_wave`, `pick_bucket:linkerhand_l20`, `single_hand_hanoi:inspire`) o se entrenan solo con 5 demos por celda. No se documenta en la informacion disponible el numero de tokens, la composicion del dataset, ni el uso de RLHF o DPO, que son tecnicas ajenas a este tipo de poliza.

## Capacidades

- Generacion de acciones de manipulacion de una mano sobre el benchmark DexJoCo-X, con evaluacion por celda tarea-mano.
- Decodificacion directa en espacio articular o a traves de espacios latentes (E-h, F, XL-VLA) que actuan como interfaz para decodificadores de mano no incluidos.
- Percepcion visual e instruccion textual como entradas, propias de la arquitectura SmolVLA.
- Evaluacion reproducible: el autor recalcula los valores de exito sobre las carpetas raw de evaluacion y excluye ejecuciones diagnostico.
- No se dispone de informacion sobre tool calling, uso de agentes, capacidades multilingues, vision generalista, audio o modos de razonamiento extendido.

## Casos de uso

- Comparacion controlada de espacios de accion: entrenar o evaluar variantes con el mismo backbone en espacio articular frente a espacio latente permite cuantificar la perdida de exito al comprimir la accion (45,1 % en articular frente a 2,7 %-34,1 % en latentes segun la variante).
- Reproduccion de experimentos de investigacion en manipulacion diestra: la estructura de carpetas fija el paso, la cabeza y las celdas, lo que facilita repetir el barrido con los mismos hiperparametros.
- Auditoria de trazabilidad: como archivo semanal, permite reconstruir que politicas se entrenaron del 2026-11-30 al 2026-12-06 y con que configuracion, util en revisiones internas de un grupo de robotica.
- Estudio de generalizacion a tareas excluidas: las variantes entrenadas con 18 celdas miden por separado el rendimiento en las tres celdas restadas (0 de 450 en practicamente todas las configuraciones).
- Analisis de eficiencia muestral: las variantes `fs5` entrenadas con 5 demos por celda sirven para estimar cuanto exito se pierde frente al entrenamiento completo en cada espacio de accion.
- Base para entrenar decodificadores latentes: los checkpoints con latente E-h o XL-VLA pueden servir como entrada a decodificadores de mano desarrollados por terceros, dado que el autor no los incluye.

## Benchmarks y rendimiento

Los valores que figuran son ratios de exito (exitos/total) recalculados por el autor sobre las carpetas raw de evaluacion, excluyendo ejecuciones diagnostico.

| Carpeta | Espacio de accion | Celdas entrenadas | Exito |
|---|---|---|---|
| `smolvla-dexjoco-x-joint_tn-single-diag-joint-ft-all-noemb-b128-s20k` | Articular | 21 | 1421/3150 (45,1 %) |
| `smolvla-dexjoco-x-joint_tn-single-diag-joint-ft-noemb-b128-s20k` | Articular | 18 | 1266/2700 (46,9 %) |
| `smolvla-dexjoco-x-joint_tn_easy3-...-joint-ft-noemb-b128-s20k` | Articular (sin 3 faciles) | 18 | 1084/2700 (40,1 %) |
| `smolvla-dexjoco-x-joint_tn_easy3-...-p1shot-ft-noemb-b128-s20k` | Articular (sin 3 faciles) | 18 | 961/2700 (35,6 %) |
| `smolvla-dexjoco-x-f-single-diag-base-ft-b128-s20k` | Latente F | 18 | 921/2700 (34,1 %) |
| `smolvla-dexjoco-x-f_tn-single-diag-f-ft-noemb-b128-s20k` | Latente F | 18 | 892/2700 (33,0 %) |
| `smolvla-dexjoco-x-xlvla_tn-single-diag-xlvla-ft-all-noemb-b128-s20k` | Latente XL-VLA | 21 | 1011/3150 (32,1 %) |
| `smolvla-dexjoco-x-f_tn-single-diag-zt-a1ns-g-ft-noemb-b128-s20k` | Latente F | 18 | 786/2700 (29,1 %) |
| `smolvla-dexjoco-x-xlvla_tn-single-diag-xlvla-ft-noemb-b128-s20k` | Latente XL-VLA | 18 | 714/2700 (26,4 %) |
| `smolvla-dexjoco-x-f_tn-single-diag-flam-past-g-ft-noemb-b128-s20k` | Latente F | 18 | 705/2700 (26,1 %) |
| `smolvla-dexjoco-x-xlvla_tn-single-diag-flam-past-g-ft-noemb-b128-s20k` | Latente XL-VLA | 18 | 640/2700 (23,7 %) |
| `smolvla-dexjoco-x-eh_tn-single-diag-flam-past-g-ft-noemb-b128-s20k` | Latente E-h | 18 | 199/2700 (7,4 %) |
| `smolvla-dexjoco-x-eh_tn-single-diag-s0g-ft-noemb-b128-s20k` | Latente E-h | 18 | 152/2700 (5,6 %) |
| `smolvla-dexjoco-x-eh_tn-single-diag-s0g-ft-all-noemb-b128-s20k` | Latente E-h | 21 | 193/3150 (6,1 %) |
| `smolvla-dexjoco-x-eh_tn-single-diag-aff-ft-noemb-b128-s20k` | Latente E-h | 18 | 73/2700 (2,7 %) |
| `smolvla-dexjoco-x-eh_tn-single-diag-zt-a1ns-g-ft-all-noemb-b128-s20k` | Latente E-h | 21 | 86/3150 (2,7 %) |

Las celdas excluidas (3 celdas, 450 evaluaciones) obtienen 0/450 en todas las variantes que las excluyen. La carpeta `smolvla-dexjoco-x-f-single-diag-aff-ft-b128-s20k` no tiene resultado registrado. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio suma 25,1 GB repartidos en 27 carpetas, de modo que el peso medio por checkpoint se situa alrededor de 1 GB, aunque no se detalla la composicion exacta de cada carpeta.
- GPU recomendadas: no disponibles. Para un backbone SmolVLA con decodificacion de acciones, la inferencia en tiempo real en robotica suele requerir GPU dedicada; no hay datos del autor al respecto.
- Encaje en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: no disponibles; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que ademas no son directamente aplicables a polizas VLA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone | Espacio de accion | Exito en DexJoCo-X | Licencia |
|---|---|---|---|---|
| `Dexverse-CSI/ckpt-archive-2026-11-30` (joint, 21 celdas) | SmolVLA | Articular | 45,1 % (1421/3150) | no disponible |
| `Dexverse-CSI/ckpt-archive-2026-11-30` (F, 18 celdas) | SmolVLA | Latente F (XL-VLA + coherencia local) | 34,1 % (921/2700) | no disponible |
| `Dexverse-CSI/ckpt-archive-2026-11-30` (E-h, 18 celdas) | SmolVLA | Latente E-h (32) | 7,4 % (199/2700) | no disponible |
| Otras polizas sobre DexJoCo-X | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos externos comparables en el mismo benchmark.

## Limitaciones y advertencias

- El repositorio es un archivo de checkpoints, no un modelo con model card, pipeline ni licencia declarada; el uso comercial no esta autorizado de forma explicita.
- Los decodificadores en espacio latente de la mano no estan incluidos, por lo que los checkpoints con latente E-h, F o XL-VLA no son ejecutables de extremo a extremo sin piezas adicionales.
- Las variantes latentes muestran un exito muy inferior al espacio articular (2,7 %-7,4 % en E-h frente a 45,1 % en articular), lo que desaconseja su uso directo en tareas reales.
- Las celdas excluidas del entrenamiento obtienen 0/450 en todas las configuraciones evaluadas: no hay generalizacion fuera de la distribucion de tareas.
- El autor advierte de que los resultados de DexVerse en el formato antiguo se omiten y que las ejecuciones diagnostico se excluyen del recuento, lo que afecta a la comparabilidad con publicaciones previas.
- No se documentan sesgos, riesgos de alucinacion, limitaciones de contexto ni idiomas, al no tratarse de un modelo de lenguaje.
- Para produccion en robotica seria necesario evaluar calibracion, seguridad y latencia en el hardware objetivo, datos ausentes en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Dexverse-CSI/ckpt-archive-2026-11-30

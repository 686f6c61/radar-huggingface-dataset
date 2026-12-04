# brandonbaek/UndoVLA

## Resumen

UndoVLA es un sistema de visión-lenguaje-acción (VLA) orientado a robótica, publicado por el autor brandonbaek, cuyo objetivo es resolver el problema del "deshacer físico selectivo": un robot que comparte espacio de trabajo con humanos debe revertir un error propio ya completado sin destruir el trabajo humano posterior, abstenerse cuando la acción está incompleta o ha sido sobrescrita, y pedir permiso antes de alterar barreras protectoras. El modelo aborda la llamada "ceguera markoviana" de las políticas visuomotoras convencionales y los VLM monolíticos, que confunden el estado visual final con la historia causal de acciones.

El sistema se articula en dos regímenes complementarios sobre una factorización explícita de procedencia causal. En el mundo real, el método ASTPG (flagship, sin entrenamiento de tarea) opera sobre Qwen3-VL-8B-Instruct sin calibración de cámara ni umbrales HSV. En simulación, el aprendizaje combina TPDE, una compuerta epistémica y OT-CFM o servocontrol por keypoints sobre SmolVLM2-500M-Video-Instruct, generando políticas visuomotoras en bucle cerrado que decodifican transiciones causales ordenadas.

Es relevante porque demuestra mejoras medibles y estadísticamente significativas frente a prompting directo de VLM en tareas de deshacer físico selectivo, con generalización zero-shot a un robot Franka Panda fuera de distribución (DROID-100) y validación en MuJoCo y Robosuite. El repositorio ocupa 0,1 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA híbrido: ASTPG (sin entrenamiento) sobre Qwen3-VL-8B-Instruct en mundo real; TPDE + compuerta epistémica + OT-CFM/servo por keypoints sobre SmolVLM2-500M-Video-Instruct en simulación |
| Parámetros totales | no disponible (depende del backbone: ~8B en Qwen3-VL-8B-Instruct, ~500M en SmolVLM2-500M) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (repo de 0,1 GB; librería transformers) |

## Arquitectura y entrenamiento

UndoVLA no es un transformer monolítico único, sino un sistema compuesto. El régimen de mundo real (carpeta `astpg/`) es un pipeline de factorización causal de cuatro etapas que opera sobre un VLM congelado (Qwen3-VL-8B-Instruct) sin entrenamiento específico de tarea, sin calibración de cámara y sin umbrales HSV. El régimen de simulación (carpeta `weights/`) emplea políticas visuomotoras aprendidas que combinan decodificación de transiciones causales ordenadas (TPDE), una compuerta epistémica que detiene el movimiento y consulta al humano ante ambigüedad, y generación de acciones mediante OT-CFM (flow matching de transporte óptimo) o servocontrol por keypoints, sobre el backbone SmolVLM2-500M-Video-Instruct.

La innovación central es la factorización de procedencia causal: separar explícitamente el estado visual final de la historia de acciones que lo produjo, de modo que el sistema pueda distinguir qué parte del escenario fue modificada por el robot y cuál por el humano. El entrenamiento se apoya en el dataset `brandonbaek/selective-undo-benchmark` y en cohortes de evaluación sobre HABIT, DROID y entornos MuJoCo/Robosuite con robots Franka Panda de 7 grados de libertad. La model card no detalla el número de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Razonamiento causal sobre secuencias de acciones robóticas: identifica qué acción propia completó el robot y en qué orden ocurrió respecto a intervenciones humanas.
- Deshacer físico selectivo: revierte únicamente la acción errónea del robot preservando el trabajo humano posterior.
- Abstención ante ambigüedad: la compuerta epistémica mantiene movimiento cero y consulta al humano cuando la acción está incompleta o ha sido sobrescrita.
- Solicitud de permiso antes de alterar barreras protectoras (por ejemplo, precintos o cintas colocadas por humanos).
- Decodificación de transiciones causales ordenadas (TPDE) en bucle cerrado.
- Generación de acciones continuas mediante flow matching (OT-CFM) y servocontrol por keypoints.
- Generalización zero-shot a un robot Franka Panda fuera de distribución (DROID-100) sin calibración.
- Operación multiplataforma en simulación (MuJoCo, Robosuite) y en el mundo real (HABIT, DROID).
- Soporte de evaluación con VLM de distintos backbones (Qwen3-VL-8B, Qwen2.5-VL-7B, InternVL3-8B).
- Idioma: inglés únicamente.

## Casos de uso

- Deshacer selectivo en entornos colaborativos humano-robot: el sistema revierte una colocación errónea del robot (por ejemplo, un objeto dejado en el lugar equivocado) sin mover objetos que el humano ha recolocado después, gracias a la factorización de procedencia causal que distingue autoría de cada cambio.
- Ensamblaje con barreras protectoras: cuando el robot detecta que su acción precede a un precinto o cinta colocada por un humano, emite una consulta de permiso en lugar de intervenir, evitando violaciones de barrera (0 violaciones registradas en el split `universal_real v3`).
- Automatización de tareas de recogida y colocación en almacén: las políticas de simulación (OT-CFM / servo por keypoints) ejecutan reparaciones continuas en un Franka Panda de 7 DoF con deriva máxima de 0,047 mm sobre objetos tocados por humanos, adecuado para líneas de montaje donde la precisión posicional es crítica.
- Validación de políticas antes de despliegue físico: el régimen de simulación sobre MuJoCo y Robosuite permite verificar en bucle cerrado la lógica de deshacer y abstención (243/243 comprobaciones híbridas) antes de transferir al robot real.
- Investigación en procedencia causal para robótica: el pipeline ASTPG sirve como referencia reproducible (sin entrenamiento de tarea) para estudiar cómo los VLM congelados pueden razonar sobre historia de acciones, con ablaciones cross-backbone documentadas.
- Interacción humano-robot con consulta explícita: en escenarios donde la intención no es observable (misma imagen final, intención opuesta), el sistema solicita aclaración al humano en lugar de actuar, reduciendo intervenciones tempranas falsas (0/32 en pares novel del split v3 frente a 20/20 del prompting directo).
- Evaluación comparativa de VLM en robótica: el benchmark `selective-undo-benchmark` y el arnés ASTPG permiten medir la ceguera markoviana de distintos backbones (Qwen3-VL, Qwen2.5-VL, InternVL3) bajo un protocolo de cero fugas.

## Benchmarks y rendimiento

Resultados de mundo real con ASTPG sobre Qwen3-VL-8B-Instruct frente a prompting directo del VLM:

| Split | Direct VLM | ASTPG (UndoVLA) | Dato destacado |
|---|---:|---:|---|
| `universal_real` v3 (6 cohortes HABIT, n=63) | 38/63 (60,3 %) | 53/63 (84,1 %) | 7/8 pares novel no vistos, 0 FP tempranos, 0 violaciones de barrera |
| `sealed_ood` virgen (n=96: HABIT + DROID-100) | 44/96 (45,8 %) | 73/96 (76,0 %) | 18/32 pares (0/32 en directo), p = 2,49 × 10^-5 |
| OOD Franka Panda DROID-100 (n=36, zero-shot) | 21/36 (0/12 pares) | 28/36 (77,8 %) | 7/12 pares de timing; 2/12 FP tempranos frente a 12/12 en directo |
| `confirm_v2` sin tocar (12 sesiones, n=36) | 17/36 (47,2 %) | 25/36 (69,4 %) | 9/12 pares de objetivo alternativo frente a 2/12; IC [52,8 %, 83,3 %] |
| Pooled v1.0 (n=159) | 82/159 (51,6 %) | 126/159 (79,2 %) | IC 95 % [73,0 %, 84,9 %]; McNemar p = 2,55 × 10^-7 |
| Todos los clips reales (n=195) | 99/195 (50,8 %) | 151/195 (77,4 %) | IC 95 % [71,3 %, 83,1 %]; McNemar p = 3,13 × 10^-8 |
| Suite 6 `shift` (48 ciclos de mandíbula, 0 cal, 0 HSV) | — | 8/8 (4B) · 5/8 (8B) | 32/32 (4B) y 26/32 (8B) pares de colocación; 0 actualizaciones falsas |

Ablación cross-backbone en `sealed_ood` (n=96):

| Backbone VLM | Direct VLM | ASTPG v1.0 | ASTPG v1.1 (Stage-1 compartida) | p de v1.1 vs. directo |
|---|---:|---:|---:|---:|
| Qwen3-VL-8B-Instruct | 44/96 (45,8 %) | 73/96 (76,0 %) | 75/96 (78,1 %) | 3,12 × 10^-6 |
| Qwen2.5-VL-7B-Instruct | 40/96 (41,7 %) | 50/96 (52,1 %) | 54/96 (56,2 %) | 1,25 × 10^-2 |
| InternVL3-8B-hf | 37/96 (38,5 %) | 53/96 (55,2 %) | 50/96 (52,1 %) | 4,70 × 10^-2 |

Simulación: 243/243 comprobaciones híbridas en MuJoCo; 20/20 ejecuciones en Franka Panda de 7 DoF con deriva máxima de 0,047 mm sobre objetos tocados por humanos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El régimen de mundo real depende de Qwen3-VL-8B-Instruct (~16 GB en fp16, ~8-10 GB en cuantización de 4 bits como estimación orientativa); el régimen de simulación sobre SmolVLM2-500M es mucho más ligero (~1-2 GB en fp16).
- GPU recomendadas: no especificadas en la model card. Por tamaño del backbone, el régimen real requiere GPU de 24 GB o superior (RTX 4090, A100, H100) para fp16; el régimen de simulación cabe en GPU de consumo.
- Cabe en GPU de consumo: el backbone de 500M sí; el de 8B requiere cuantización para GPUs de 16 GB o menos.
- Opciones de despliegue: librería `transformers` (según el repo); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento en tarea | Licencia |
|---|---|---|---:|---|---|
| UndoVLA (ASTPG + Qwen3-VL-8B) | VLA / pipeline causal | ~8B (backbone) | no disponible | 77,4 % en 195 clips reales; 77,8 % zero-shot DROID-100 | Apache 2.0 |
| Qwen3-VL-8B-Instruct (prompting directo) | VLM | ~8B | no disponible | 50,8 % en 195 clips reales; 0/32 pares de timing | no disponible |
| Qwen2.5-VL-7B-Instruct con ASTPG v1.1 | VLM + pipeline | ~7B | no disponible | 56,2 % en `sealed_ood` (n=96) | no disponible |
| InternVL3-8B-hf con ASTPG v1.0 | VLM + pipeline | ~8B | no disponible | 55,2 % en `sealed_ood` (n=96) | no disponible |

La comparativa se limita a los backbones evaluados en la propia model card; no se aportan datos frente a otras políticas VLA de robótica (por ejemplo, RT-2, OpenVLA o π0) en la información disponible.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; no se documenta comportamiento multilingüe.
- El régimen de mundo real (ASTPG) es un pipeline sin entrenamiento sobre un VLM congelado: su rendimiento depende del backbone y cae notablemente con Qwen2.5-VL-7B (56,2 %) e InternVL3-8B (55,2 %) frente a Qwen3-VL-8B (78,1 %).
- La precisión global en mundo real es del 77,4 % (151/195), lo que implica un 22,6 % de fallos: no es adecuado para despliegues autónomos sin supervisión.
- El conjunto de evaluación procede en gran parte de cohortes HABIT y DROID; la generalización a otros robots, sensores o entornos domésticos no está validada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no es una organización establecida: madurez y soporte comunitario limitados.
- No se detallan sesgos conocidos, número de tokens de entrenamiento ni composición del dataset más allá del benchmark propio.
- La licencia Apache 2.0 permite uso comercial, pero el sistema incorpora backbones (Qwen3-VL, SmolVLM2) cuyas licencias deben verificarse por separado.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar producción.
- El sistema requiere percepción visual calibrada en el mundo real para el régimen de simulación; el régimen ASTPG evita calibración, pero depende de la calidad de las imágenes de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brandonbaek/UndoVLA
- Dataset de benchmark: https://huggingface.co/datasets/brandonbaek/selective-undo-benchmark
- Demo interactiva (Space): https://huggingface.co/spaces/brandonbaek/selective-undo-demo
- Colección del proyecto: https://huggingface.co/collections/brandonbaek/undovla-selective-physical-undo-6b1084a557307b60fc01b29d
- DOI en Zenodo: https://doi.org/10.5281/zenodo.24767132
- Modelo base (mundo real): https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Modelo base (simulación): https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct

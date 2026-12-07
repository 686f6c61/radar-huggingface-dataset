# kiteml/g1-sonic-tables-policy-a

## Resumen

G1 SONIC tables policy A es un ajuste fino (fine-tune) del modelo fundacional de robotica NVIDIA GR00T N1.7-3B, especializado en una tarea concreta de manipulacion: coger una manzana y colocarla en un plato sobre una mesa rectangular o una mesa redonda. Lo desarrolla Kite (kiteml) y esta pensado para el robot humanoide Unitree G1 con el esquema de tokens de movimiento SONIC (embodiment `UNITREE_G1_SONIC`). El checkpoint es la mejor de las diez politicas evaluadas en el informe tecnico publicado por el autor.

El modelo parte de un checkpoint previo de G1 con SONIC entrenado con datos de escritorio de oficina (Start-20k en el informe) y se afina con 546 episodios del dataset `kiteml/g1-sonic-tables-apple`, en 10.000 pasos con batch de 16. Tiene 3.144.016.000 parametros (3,14 mil millones) y un repositorio de 12,6 GB con pesos en float32.

Es relevante porque demuestra el flujo de trabajo de especializacion de un modelo fundacional de robotica de proposito general a una tarea fisica concreta, con evaluacion cuantitativa en dos simuladores (MuJoCo e Isaac Sim). Conviene subrayar que es un modelo exclusivamente de simulacion: el propio autor indica que este checkpoint no se ha ejecutado en un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional de robotica derivado de NVIDIA GR00T N1.7-3B, vision-lenguaje-accion) |
| Parametros totales | 3.144.016.000 (3,14 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en float32 y la politica se ejecuta en bfloat16 |
| Idiomas soportados | no disponible (modelo de robotica, no orientado a texto) |
| Licencia | NVIDIA Open Model License (etiquetada como `other` en el repositorio) |
| Formato de pesos | safetensors (float32, 11,7 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del modelo fundacional de robotica NVIDIA GR00T N1.7-3B, orientado a la generacion de acciones (vision-lenguaje-accion) para el humanoide Unitree G1 con tokens de movimiento SONIC v1.1. No se detalla en la model card la arquitectura interna del backbone ni el esquema de atencion; la informacion disponible se limita a la etiqueta de pipeline (`robotics`) y al modelo base. El procesador asociado carga `nvidia/Cosmos-Reason2-2B`, que requiere aceptar su licencia en Hugging Face.

El entrenamiento parte de un checkpoint anterior de G1 con SONIC entrenado con datos de escritorio de oficina (Start-20k) y se afina durante 10.000 pasos con batch de 16 sobre 546 episodios del dataset `kiteml/g1-sonic-tables-apple`. Los datos cubren alturas de mesa dentro de 1,5 cm de la altura medida, iluminacion de tipo fluorescente y de referencia, y la mitad de los episodios por cada tipo de mesa. La evaluacion solicita un chunk de acciones cada 15 pasos (0,3 s) con una latencia de unos 205 ms, usando la camara de cabeza (`ego_view`, 640x480).

## Capacidades

- Manipulacion robotica de pick-and-place: coger una manzana y colocarla en un plato sobre mesa rectangular o redonda.
- Control de un humanoide Unitree G1 mediante el esquema de tokens de movimiento SONIC (`UNITREE_G1_SONIC`).
- Percepcion visual a partir de la camara de cabeza (`ego_view`, 640x480).
- Generacion de chunks de acciones con cadencia configurable (evaluado a 15 pasos / 0,3 s).
- Generalizacion limitada a variaciones de altura de mesa (dentro de 1,5 cm) e iluminacion (fluorescente y de referencia).
- No dispone de capacidades de texto, codigo, matematicas, tool calling ni agentes; es un modelo puramente de politica robotica.

## Casos de uso

- Investigacion en manipulacion con humanoides: usar el checkpoint como referencia reproducible para comparar tecnicas de fine-tuning de GR00T N1.7 en tareas de pick-and-place sobre el Unitree G1 en MuJoCo e Isaac Sim.
- Evaluacion de pipelines de simulacion: integrar la politica en entornos MuJoCo o Isaac Sim para medir tasas de exito de colocacion (69 % y 64 % respectivamente en 300 episodios) y analizar la variabilidad entre simuladores.
- Generacion de datos sinteticos: ejecutar la politica en simulacion para producir trayectorias adicionales que alimenten posteriores ciclos de entrenamiento o aumenten el dataset `g1-sonic-tables-apple`.
- Estudio de robustez a condiciones de iluminacion y geometria: el modelo se entreno con dos tipos de luz y dos formas de mesa, lo que permite analizar su sensibilidad a cambios de altura dentro de 1,5 cm.
- Base para ajustes finos de tareas relacionadas: al partir de un checkpoint G1 SONIC previo, sirve como punto de partida para nuevas tareas de manipulacion con el mismo embodiment.
- Benchmark interno de politicas: el autor lo publica como la mejor de diez politicas del informe, por lo que puede usarse como linea base (baseline) superior en comparaciones internas.

## Benchmarks y rendimiento

| Metrica | MuJoCo | Isaac Sim |
|---|---|---|
| Colocada (300 episodios) | 69 % [64-74] | 64 % [58-69] |
| Colocada, layout foto de laboratorio 1 (100 episodios) | 86 % | 90 % |
| Estricta (a menos de 3,27 cm del centro del plato) | 22 % | 22 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas anteriores son las unicas reportadas y corresponden a evaluacion en simulacion.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en float32 ocupan 11,7 GB; ejecutandose en bfloat16 el requisito baja aproximadamente a la mitad, aunque no se especifica una cifra oficial.
- GPU recomendadas: no disponible en la model card; por tamano, una GPU con al menos 16-24 GB de VRAM resulta razonable para bfloat16, pero es una estimacion, no un dato del autor.
- Cabe en GPU de consumo: probable en tarjetas de 24 GB (por ejemplo, RTX 4090) en bfloat16, si bien no esta confirmado por el autor.
- Opciones de despliegue: Isaac-GR00T en el commit `7b304f9`, cargando la politica con `Gr00tPolicy(embodiment_tag="UNITREE_G1_SONIC", ...)`. Requiere aceptar la licencia de `nvidia/Cosmos-Reason2-2B`.
- Latencia: aproximadamente 205 ms por chunk de acciones en la evaluacion reportada; no se publica throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kiteml/g1-sonic-tables-policy-a | 3,14 mil millones | no disponible | Pick-and-place manzana-plato en Unitree G1 | NVIDIA Open Model License | Hugging Face |
| nvidia/GR00T-N1.7-3B (modelo base) | 3 mil millones aprox. | no disponible | Modelo fundacional de robotica de proposito general | NVIDIA Open Model License | Hugging Face |
| Otras politicas del informe (B a J) | no disponible | no disponible | Misma tarea, variantes de entrenamiento | no disponible | Referenciadas en el informe del autor |

No se dispone de datos comparativos de rendimiento frente a alternativas externas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de simulacion: el autor confirma que este checkpoint no se ha ejecutado en un robot real.
- Tasa de exito estricta baja: solo el 22 % de las colocaciones quedan a menos de 3,27 cm del centro del plato, aunque la tasa de colocacion general sea del 69 %/64 %.
- Generalizacion restringida: entrenado con alturas de mesa dentro de 1,5 cm de la medida y con dos condiciones de iluminacion; fuera de ese rango el rendimiento es incierto.
- Dependencia de licencias de terceros: requiere aceptar la licencia de `nvidia/Cosmos-Reason2-2B` y cumple la NVIDIA Open Model License, con posibles restricciones para uso comercial que deben revisarse.
- Dependencia de version concreta: la carga se valida con Isaac-GR00T en el commit `7b304f9`; cambios de version pueden romper la compatibilidad.
- Sin informacion sobre sesgos, alucinacion o comportamiento multilingue, ya que no es un modelo de lenguaje.
- Sin datos publicados sobre cuantizacion ni sobre rendimiento en hardware de consumo.

## Enlaces

- Repositorio del modelo: https://huggingface.co/kiteml/g1-sonic-tables-policy-a
- Dataset de entrenamiento: https://huggingface.co/datasets/kiteml/g1-sonic-tables-apple
- Informe con datasets, evaluacion y resultados: https://github.com/kite-ml/g1-sonic-tables-report
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Isaac-GR00T: https://github.com/NVIDIA/Isaac-GR00T
- Dataset de origen de los datos: https://huggingface.co/datasets/nvidia/Arena-G1-Static-PickNPlace-Task
- Tokens de movimiento SONIC v1.1: https://huggingface.co/nvidia/GEAR-SONIC
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Sitio del autor (Kite): https://kiteml.com

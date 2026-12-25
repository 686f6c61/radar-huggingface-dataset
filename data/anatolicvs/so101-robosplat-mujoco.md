# anatolicvs/so101-robosplat-mujoco

## Resumen

El repositorio `anatolicvs/so101-robosplat-mujoco` agrupa un conjunto de politicas visuomotoras para el brazo robotico SO-101 entrenadas dentro del simulador MuJoCo, con la tarea concreta de levantar un cubo hasta una posicion objetivo. Lo relevante del proyecto es que las politicas se entrenan con demostraciones de distinta procedencia: demostraciones reales, demostraciones generadas mediante Gaussian Splatting (splats) en dos variantes de fidelidad (`gen_pose` y `gen_full`), mezclas de ambas (`mix`) y configuraciones con una sola demostracion (`one_2d`), siempre con tres semillas por configuracion y distintos volumenes de datos (25, 100, 200 y 400 demostraciones).

No es un modelo de lenguaje ni un modelo fundacional: cada carpeta contiene un fichero `policy.pt` de 4,2 MB, un `train.json` con el registro de entrenamiento y ficheros `eval_*.json` con los resultados de evaluacion en distintos ejes de generalizacion (pose, iluminacion, camara, forma y mesa). El objetivo de esta organizacion es comparar de forma controlada si las demostraciones sintetizadas con Gaussian Splatting pueden sustituir o complementar a las reales en aprendizaje por imitacion robotico, una cuestion activa en la investigacion de robotica de bajo coste con brazos tipo SO-101.

El repositorio lo publica el usuario `anatolicvs` bajo licencia Apache 2.0, ocupa aproximadamente 0,1 GB y se actualizo en diciembre de 2026. Su interes practico para desarrolladores e investigadores es acotado pero directo: sirve como referencia reproducible de politicas de imitacion pequenas con evaluaciones sistematicas de robustez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; politica visuomotora neuronal serializada en PyTorch (`policy.pt`) para control del brazo SO-101 |
| Parametros totales | No disponible (el fichero de pesos mide 4,2 MB por politica, lo que sugiere un modelo muy pequeno) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica / no disponible (no es un modelo autorregresivo de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (politica robotica; no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`policy.pt`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la topologia interna de la red: no se indican capas, encoders visuales, ni dimensiones del modelo. Se sabe que se trata de politicas visuomotoras entrenadas por imitacion en MuJoCo para el brazo SO-101, y que el repositorio incluye el fichero `train.json` por cada run con el registro del entrenamiento, pero su contenido no aparece en la model card.

El diseno experimental si esta documentado en la nomenclatura de las carpetas: el nombre del run codifica la fuente de datos (`real`, `gen_pose`, `gen_full`, `mix`, `one_2d`, `real_2d`), el numero de demostraciones (`n25`, `n100`, `n200`, `n400`, `n1`) y la semilla (`s0`, `s1`, `s2`). Las demostraciones sinteticas provienen de Gaussian Splatting, y el dataset asociado es `anatolicvs/so101-robosplat-demos`. No consta uso de RLHF, DPO ni tecnicas de refinamiento con preferencias, algo logico en una politica robotica. Tampoco se detallan innovaciones como decodificacion especulativa o atencion lineal, que no aplican a este tipo de modelo.

## Capacidades

- Control visuomotor del brazo SO-101 en MuJoCo para la tarea de levantar un cubo hasta una posicion objetivo.
- Ejecucion de politicas entrenadas con demostraciones reales, sinteticas (Gaussian Splatting) o mezclas de ambas.
- Evaluacion sistematica de robustez frente a variaciones de pose, iluminacion, camara, forma del objeto y configuracion de la mesa.
- Variantes con muy pocos datos (`one_2d_n1`) para estudiar aprendizaje con una unica demostracion.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, vision general ni capacidades multilingues.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Estudio comparativo de aprendizaje por imitacion con datos reales frente a datos sinteticos: el repositorio permite enfrentar directamente `gen_full_n200_s*`, `gen_pose_n200_s*` y `mix_n200_s*` sobre los mismos ejes de evaluacion, lo que facilita medir si los splats son un sustituto viable de las demostraciones reales.
- Analisis de escalado de datos: las configuraciones `n25`, `n100`, `n200` y `n400` con tres semillas permiten trazar curvas de rendimiento frente al numero de demostraciones y estimar la varianza entre semillas.
- Validacion de una politica candidata antes de desplegarla en hardware: los ficheros `eval_pose.json`, `eval_camera.json`, `eval_lighting.json`, `eval_shape.json` y `eval_table.json` permiten comprobar la degradacion esperada ante cambios de camara, luz o geometria del objeto en simulacion, antes de asumir el coste de una transferencia al SO-101 fisico.
- Aprendizaje con muy pocas demostraciones: las variantes `one_2d_n1_s*` sirven como linea base de comparacion para investigar tecnicas de aumento de datos o preentrenamiento cuando solo se dispone de una demostracion.
- Reproduccion de experimentos academicos: al incluir `train.json` con el registro de entrenamiento y las tres semillas por configuracion, el repositorio es util como material de replica en revisiones por pares o auditorias internas de resultados.
- Base para generacion de datos sinteticos de robotica: el emparejamiento con el dataset `so101-robosplat-demos` permite a un equipo reproducir el pipeline de splats y entrenar politicas propias para el SO-101 u otras tareas de manipulacion con el mismo brazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye ficheros `eval_*.json` con resultados de evaluacion por eje (pose, iluminacion, camara, forma y mesa), pero las cifras concretas no figuran en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; cada politica pesa 4,2 MB, por lo que la inferencia cabe en cualquier GPU consumer actual y previsiblemente tambien en CPU.
- GPUs recomendadas: cualquier GPU CUDA apta para PyTorch; el cuello de botella no sera el modelo sino el simulador MuJoCo y el renderizado de escenas.
- Cabe en GPU consumer: si, por el tamano reducido de los pesos. El simulador MuJoCo puede ejecutarse ademas en CPU.
- Opciones de despliegue: inferencia directa con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de politica.
- Latencia y throughput estimados: no disponibles. Dependen del paso de simulacion de MuJoCo y del renderizado, no del modelo.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de pesos | Entorno | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| so101-robosplat-mujoco | Politica visuomotora de imitacion | 4,2 MB por politica | MuJoCo, brazo SO-101 | Apache 2.0 | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada modelos directamente comparables dentro de la misma categoria (politicas visuomotoras de imitacion para SO-101 en MuJoCo).

## Limitaciones y advertencias

- El alcance es muy especifico: las politicas estan entrenadas unicamente para la tarea de levantar un cubo hasta una posicion objetivo con el brazo SO-101 en MuJoCo, y no se documenta generalizacion a otras tareas ni a otros robots.
- El rendimiento se evalua en simulacion; no consta validacion en el SO-101 fisico, por lo que el salto al mundo real (sim-to-real) no esta verificado.
- No se detalla la arquitectura ni el proceso de entrenamiento, lo que limita la reproducibilidad plena y la auditoria tecnica del metodo.
- La model card no reporta cifras de rendimiento numericas; cualquier conclusion sobre calidad debe obtenerse ejecutando las evaluaciones incluidas.
- La nomenclatura de carpetas es amplia y parcialmente truncada en la informacion disponible, por lo que conviene verificar el listado completo de runs directamente en el repositorio antes de usarlo.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; no obstante, se recomienda revisar el dataset asociado por si tiene condiciones adicionales.
- No aplica riesgo de alucinacion ni sesgos linguisticos propios de modelos de lenguaje; el riesgo aqui es de fallo fisico de la politica en entornos fuera de la distribucion de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/anatolicvs/so101-robosplat-mujoco
- Dataset asociado: https://huggingface.co/datasets/anatolicvs/so101-robosplat-demos
- Paper, blog, repositorio de codigo o demo: no disponible en la informacion proporcionada.

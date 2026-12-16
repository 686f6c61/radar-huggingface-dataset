# jgoler/hide-erase-replace-checkpoints

## Resumen

`jgoler/hide-erase-replace-checkpoints` es una coleccion de checkpoints de Diffusion Policy publicada por el autor `jgoler` (equipo de Stanford University: Goler, Patel, Pan y Song) como material reproducible del estudio empirico *Hide, Erase, or Replace? An Empirical Study of Cross-Gripper Policy Transfer* (2026). No es un modelo de lenguaje, sino un conjunto de politicas de imitacion para robotica entrenadas con Diffusion Policy sobre observaciones de imagen y acciones de efector final, orientadas a estudiar la transferencia entre distintas pinzas (grippers) y camaras.

El repositorio agrupa 23 checkpoints de PyTorch Lightning (formato `.ckpt`) distribuidos en carpetas por tarea: `cup_saucer`, `push_t`, `drawer`, `cup_to_lid` y `cup_saucer_gopro`. Para cada tarea se incluyen variantes de preentrenamiento en el dominio fuente, ajuste fino con 25 demostraciones del dominio objetivo, control entrenado desde cero con esas mismas 25 demostraciones y oraculos entrenados con el dataset completo de una pinza. Cada checkpoint va acompanado de `config.yaml` (configuracion resuelta de Hydra), `overrides.yaml` y `normalizer.pkl` (normalizador de acciones y observaciones ajustado sobre los datos de entrenamiento).

Su relevancia es metodologica: permite reproducir y auditar los resultados del estudio sobre transferencia entre pinzas sin necesidad de reentrenar, y sirve como linea base para investigacion en aprendizaje por imitacion y politicas de difusion. El repositorio ocupa 82,7 GB y la licencia esta pendiente de aprobacion por el laboratorio, por lo que no es apto para uso comercial en su estado actual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (UNet condicional sobre observaciones de imagen; horizonte de imagen configurable) |
| Parametros totales | no disponible (el tamano por checkpoint es de 1,91 a 3,12 GiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el horizonte de observacion y accion se define en `config.yaml`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, sin entrada de texto) |
| Licencia | `other` / `license-pending` (sin licencia declarada; compartido de forma privada a la espera de aprobacion del laboratorio) |
| Formato de pesos | PyTorch Lightning `.ckpt`, acompanado de `config.yaml`, `overrides.yaml` y `normalizer.pkl` |

## Arquitectura y entrenamiento

Cada checkpoint es una Diffusion Policy implementada sobre PyTorch Lightning con una UNet como red de ruido condicionada por observaciones visuales. El entrenamiento se realiza por imitacion (behavior cloning con objetivo de difusion) sobre demostraciones teleoperadas, con normalizacion de acciones y observaciones ajustada sobre los datos de entrenamiento y guardada en `normalizer.pkl`. La configuracion completa de cada ejecucion (rutas de dataset, horizontes de observacion y prediccion, modelo y optimizador) queda registrada en `config.yaml` y `overrides.yaml`, lo que permite reanudar o reproducir el entrenamiento.

Los volumentes de datos varian por tarea: `cup_saucer` usa 592 demostraciones de preentrenamiento (Default UMI + UMI-FT) y 469 de UMI-Air como objetivo; `push_t` usa 1.572 demostraciones de preentrenamiento y 345 de UMI-Air; `drawer` usa 181 demostraciones de fuente completa (Default UMI + UMI-Air) y 78 en la variante filtrada solo con Default UMI; `cup_to_lid` parte de 765 demostraciones de GenRobot (estereo) y transfiere a iPhUMI; `cup_saucer_gopro` parte de 286 demostraciones con GoPro y transfiere a iPhone. El protocolo experimental compara preentrenamiento mas ajuste fino con 25 demostraciones frente a entrenamiento desde cero con esas mismas 25 demostraciones y frente a oraculos entrenados con el dataset completo de una sola pinza. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de trayectorias de accion para control robotico manipulado a partir de observaciones de imagen y estado del efector final.
- Aprendizaje por imitacion (behavior cloning) con modelado generativo por difusion de la distribucion de acciones.
- Transferencia entre dominios de pinza (cross-gripper) y entre camaras (GoPro a iPhone) mediante preentrenamiento y ajuste fino con pocas demostraciones.
- Ejecucion zero-shot en el dominio fuente (por ejemplo, `push_t/pretrain/`, epoch 60).
- Soporte de reanudacion y reproduccion exacta del entrenamiento gracias a los ficheros de configuracion de Hydra y al normalizador.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, vision por lenguaje natural, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Reproduccion de resultados del estudio: cargar los checkpoints de `pretrain`, `finetune-25`, `scratch-25` y `oracle-*` de una misma tarea para replicar la comparativa de transferencia entre pinzas sin reentrenar.
- Linea base para investigacion en cross-embodiment: usar `cup_to_lid/pretrain/` (GenRobot, estereo) y `cup_to_lid/finetune-25/` (iPhUMI) como referencia al evaluar nuevos metodos de adaptacion de politicas entre plataformas.
- Estudio de sensibilidad a la camara: la serie `cup_saucer_gopro` permite medir el impacto de cambiar de GoPro a iPhone manteniendo la tarea, con checkpoints de preentrenamiento y ajuste fino ya entrenados.
- Analisis de eficiencia de datos: comparar `scratch-25` frente a `finetune-25` en `push_t` o `drawer` para cuantificar la ganancia de partir de un preentrenamiento en el dominio fuente con solo 25 demostraciones objetivo.
- Referencia para ajuste de politicas de difusion: reutilizar `config.yaml` y `overrides.yaml` como plantilla de hiperparametros (horizontes, UNet, optimizador) en nuevos entrenamientos de Diffusion Policy.
- Validacion de pipelines de robotica: integrar los checkpoints en un bucle de control de simulacion o banco de pruebas para comprobar que el entorno de ejecucion reproduce las metricas de error MSE de accion reportadas.
- Auditoria de transferencia con oraculos: emplear `oracle-default-umi`, `oracle-umi-ft` y `oracle-umi-air` de `cup_saucer` para fijar el techo de rendimiento por pinza y contextualizar los resultados de las variantes adaptadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye los valores de perdida de entrenamiento y de error MSE de validacion en los nombres de algunos checkpoints (por ejemplo, `epoch=0060-val_action_mse_error_all=0.001.ckpt` en `push_t/pretrain/` y `epoch=0260-val_action_mse_error_all=0.001.ckpt` en `drawer/pretrain-all/`), pero no se proporciona una tabla comparativa de tasas de exito por tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; cada checkpoint pesa entre 1,91 GiB (`cup_saucer_gopro`) y 3,12 GiB (`push_t`, `drawer`, `cup_to_lid`), por lo que la inferencia requiere cargar el `.ckpt` completo en memoria junto con el normalizador y el modelo UNet.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano de los checkpoints, caben en GPU de consumo con al menos 8-12 GB de VRAM, aunque el requisito real depende del horizonte de imagen y del lote configurados en `config.yaml`.
- Cabe en GPU de consumo: si, previsiblemente, en tarjetas de 8 GB o superiores; no se especifica un modelo concreto.
- Opciones de despliegue: no disponibles. Los checkpoints son de PyTorch Lightning y no se documenta exportacion a ONNX, TensorRT, GGUF ni integracion con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje y no aplicables aqui).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este repositorio ni de especificaciones detalladas de alternativas en la informacion proporcionada, por lo que no es posible construir una comparativa cuantitativa fiable. Como referencia cualitativa del mismo ambito (politicas de imitacion para robotica con difusion), existirian implementaciones publicas de Diffusion Policy de otros grupos, pero sus parametros, contextos y licencias no estan disponibles en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jgoler/hide-erase-replace-checkpoints` | no disponible (checkpoints de 1,91-3,12 GiB) | no aplica | no disponible | `other` / `license-pending` | Hugging Face, acceso publico pero licencia pendiente |
| Alternativas de Diffusion Policy | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los datasets de entrenamiento no contienen datos "in-the-wild"; las politicas se entrenaron con las tareas, escenas, camaras y pinzas concretas del estudio y su eficacia en escenarios nuevos puede ser limitada.
- La licencia esta pendiente de aprobacion por el laboratorio (`license-pending`), por lo que no se permite asumir uso comercial ni redistribucion hasta que se declare una licencia definitiva.
- No es un modelo de lenguaje: no procesa texto, no tiene capacidades multilingues ni soporta tool calling o razonamiento multi-paso.
- El repositorio ocupa 82,7 GB, lo que exige planificar el almacenamiento antes de clonarlo o descargarlo completo.
- Algunos checkpoints antiguos incluyen la copia de configuracion del lado de despliegue en lugar de la configuracion original de entrenamiento, y no todos los directorios tienen `overrides.yaml` ni `normalizer.pkl`, lo que puede complicar la reproduccion exacta.
- Los nombres de fichero mezclan criterios (epoca y perdida, o `latest.ckpt`, o `ft_base_epoch40.ckpt`), por lo que conviene consultar la tabla de la model card antes de seleccionar un checkpoint.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de robustez fuera de las condiciones del estudio.

## Enlaces

- Repositorio de checkpoints: https://huggingface.co/jgoler/hide-erase-replace-checkpoints
- Dataset asociado: https://huggingface.co/datasets/jgoler/hide-erase-replace
- Paper de referencia: *Hide, Erase, or Replace? An Empirical Study of Cross-Gripper Policy Transfer* (Goler, Patel, Pan, Song; Stanford University, 2026); no se proporciona URL en la informacion disponible.

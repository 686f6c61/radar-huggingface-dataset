# KyujinL/pnpid-libero10-flower

## Resumen

PnPID FLOWER LIBERO-10 checkpoints es una coleccion de puntos de control de un modelo de vision-lenguaje-accion (VLA) para robotica, publicada por el usuario KyujinL en Hugging Face. El modelo parte del checkpoint preentrenado `mbreuss/flower_vla_pret` (FLOWER VLA) y se afina sobre el benchmark LIBERO-10, un conjunto de tareas de manipulacion robotica con instrucciones en lenguaje natural. El repositorio contiene tanto la variante "vanilla" (FLOWER original) como una variante "ours" que incorpora una perdida auxiliar de dinamica inversa.

La relevancia de esta publicacion es acotada y experimental: se trata de un artefacto de investigacion asociado al proyecto PnPID, no de un modelo de proposito general. El tamano del repositorio (15,8 GB) corresponde a los pesos completos en formato de checkpoint de PyTorch Lightning, no a un modelo de lenguaje de gran escala. No se dispone de informacion sobre la arquitectura interna, el numero de parametros ni la composicion del dataset de entrenamiento mas alla de lo indicado en la model card.

El modelo resuelve el problema de control robotico guiado por instrucciones en el entorno LIBERO-10. Su interes reside en la comparacion entre la variante vanilla y la variante con perdida auxiliar de dinamica inversa, que constituye la contribucion metodologica del trabajo. No obstante, la informacion publicada es muy limitada y no permite evaluar el modelo fuera de su contexto de evaluacion original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) FLOWER; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoint de PyTorch Lightning (`model.ckpt`) |

## Arquitectura y entrenamiento

El modelo es un VLA basado en FLOWER, un framework de vision-lenguaje-accion para robotica. El punto de partida es el checkpoint preentrenado `mbreuss/flower_vla_pret` (concretamente `360000_model_weights.pt`). El ajuste fino se realiza sobre LIBERO-10, un benchmark de manipulacion robotica con diez tareas descritas mediante instrucciones en lenguaje natural.

El entrenamiento se ejecuto con 4 GPUs, tamano de lote 4 por GPU y acumulacion de gradientes de 2, lo que da un lote global de 32, durante 30.000 pasos del optimizador (30 epocas de 1.000 pasos), con decaimiento EMA de 0,999. La innovacion metodologica declarada es la incorporacion de una perdida auxiliar de dinamica inversa en la variante "ours" (`model.use_aux_loss=true`), frente a la variante "vanilla" que emplea el modelo original sin dicha perdida (`model.use_aux_loss=false`). No se detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Control robotico guiado por instrucciones en lenguaje natural en el entorno LIBERO-10.
- Percepcion visual y mapeo a acciones motoras (paradigma vision-lenguaje-accion).
- Variante con perdida auxiliar de dinamica inversa para mejorar la representacion de la dinamica del entorno.
- Evaluacion estandarizada mediante el script `flower/evaluation/flower_eval_libero.py`.
- No se documentan capacidades de generacion de texto general, codigo, matematicas, tool calling, agentes ni multimodalidad fuera del ambito robotico.
- Soporte multilingue: no disponible.

## Casos de uso

- Investigacion en manipulacion robotica: el checkpoint permite reproducir los resultados de LIBERO-10 y comparar la variante vanilla con la variante con perdida auxiliar de dinamica inversa en un entorno controlado.
- Evaluacion de perdidas auxiliares en VLA: sirve como linea base para estudiar si la dinamica inversa mejora la tasa de exito en tareas de manipulacion, gracias a los checkpoints emparejados por semilla y paso.
- Reproducibilidad de experimentos: la inclusion de la carpeta `.hydra/` con `config.yaml`, `hydra.yaml` y `overrides.yaml` permite reconstruir la configuracion exacta del entrenamiento.
- Desarrollo de pipelines de evaluacion robotica: el comando de evaluacion documentado facilita integrar el modelo en flujos automatizados de validacion con MuJoCo y EGL.
- Estudio de estabilidad del entrenamiento: el uso de EMA (decaimiento 0,999) y la publicacion de pesos EMA permite analizar el efecto de la media movil en el rendimiento final.
- Base para ajuste fino en otras tareas LIBERO: el checkpoint puede servir de inicializacion para experimentos en otros conjuntos de tareas del benchmark, aunque esto no esta documentado por el autor.

## Benchmarks y rendimiento

| Modelo / variante | Benchmark | Tasa de exito | Configuracion |
|---|---|---|---|
| `vanilla/seed42/step30k` | LIBERO-10 | 0,880 | 50 ensayos por tarea, durante entrenamiento |

No se han publicado resultados de benchmarks para la variante "ours" ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 15,8 GB en pesos completos, lo que sugiere requisitos de GPU de gama alta para cargar el checkpoint sin cuantizar.
- GPU recomendadas: no disponible de forma explicita; el entrenamiento se realizo con 4 GPUs (modelo no especificado).
- Compatibilidad con GPU de consumo: no confirmada; el tamano del checkpoint hace improbable su ejecucion en GPUs de consumo sin cuantizacion, pero no se aportan datos.
- Opciones de despliegue: evaluacion mediante el script `flower_eval_libero.py` del repositorio PnPID_flower, con MuJoCo (`MUJOCO_GL=egl`) y PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PnPID FLOWER LIBERO-10 (vanilla) | no disponible | no disponible | 0,880 en LIBERO-10 | no disponible | Hugging Face |
| FLOWER VLA preentrenado (`mbreuss/flower_vla_pret`) | no disponible | no disponible | no disponible | no disponible | Hugging Face (referenciado) |
| Alternativas VLA para LIBERO (p. ej. OpenVLA, pi0) | no disponibles en esta ficha | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa rigurosa con otros modelos VLA; la informacion proporcionada solo cubre el modelo objeto de la ficha y su checkpoint de partida.

## Limitaciones y advertencias

- Informacion muy limitada: no se documentan parametros, contexto, licencia ni idiomas, lo que impide evaluar el modelo para uso en produccion.
- Licencia no disponible: no puede confirmarse el uso comercial ni la redistribucion de los pesos.
- Ambito restringido: el modelo esta disenado y evaluado exclusivamente para LIBERO-10; no se garantiza su generalizacion a otras tareas o entornos roboticos.
- Resultados solo para la variante vanilla: la variante "ours" (con perdida auxiliar) no presenta tasa de exito publicada en la model card.
- Tasa de exito medida durante el entrenamiento: el 0,880 corresponde a la evaluacion durante el entrenamiento, no a una evaluacion independiente posterior.
- Riesgo de sobreajuste al benchmark: al afinarse sobre LIBERO-10, el rendimiento puede no transferirse a escenarios reales.
- Dependencia de herramientas especificas: la evaluacion requiere el repositorio PnPID_flower, MuJoCo y configuracion Hydra, lo que anade complejidad de reproduccion.
- Sin datos sobre sesgos, alucinacion o comportamiento fuera de distribucion en entornos fisicos.
- El repositorio incluye una carpeta oculta `.hydra/` que debe verificarse tras la descarga; su ausencia impide la evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/KyujinL/pnpid-libero10-flower
- Checkpoint de partida: https://huggingface.co/mbreuss/flower_vla_pret
- Repositorio de evaluacion: PnPID_flower (referenciado en la model card; URL no disponible)

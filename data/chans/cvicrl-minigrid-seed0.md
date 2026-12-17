# chans/cvicrl-minigrid-seed0

## Resumen

CV-ICRL (Context Value Informed In-Context Reinforcement Learning) es un modelo de aprendizaje por refuerzo en contexto (in-context RL) desarrollado originalmente por los autores del paper arXiv 2509.23209. Este repositorio, publicado por el usuario `chans`, contiene checkpoints entrenados de forma independiente que reproducen los resultados de la Tabla 11 del paper para dos tareas de MiniGrid: `MiniGrid-SimpleCrossingS9N3-v0` y `MiniGrid-BlockedUnlockPickup-v0`.

El modelo es un transformer causal que aprende a resolver tareas nuevas sin actualizar sus pesos durante la partida: lee su propio historial reciente (observaciones 7×7×3, acciones tomadas y un token de valor) desde el contexto para mejorar su politica sobre la marcha. Dispone de dos cabezas: logits de accion y prediccion de valor (critico). En despliegue, la prediccion del critico se pasa por un maximo acumulado y se reinyecta en el contexto como siguiente token de valor.

Es relevante porque los autores del paper liberaron codigo, datos y evaluador pero no checkpoints entrenados; estos son los primeros checkpoints publicos de una politica CV-ICRL, lo que permite reproducir y auditar los resultados del paper sin tener que reentrenar desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con dos cabezas (accion y valor), con token de valor reinyectado en contexto |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en PyTorch `torch.load`) |
| Idiomas soportados | no aplica (modelo de RL sobre MiniGrid) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch `.pt` (dict con `model_config` y `model_state_dict`) |

## Arquitectura y entrenamiento

CV-ICRL es un transformer causal que opera sobre una secuencia de contexto compuesta por observaciones (vista 7×7×3 de MiniGrid), acciones y un token de valor. La cabeza de valor produce una prediccion v̂_t que, en despliegue, se transforma mediante un maximo acumulado m_t = max(m_{t-1}, v̂_t) con m_{-1} = 0 y se escribe de vuelta en el contexto como token de valor para el siguiente paso. Los pesos permanecen fijos durante la evaluacion; el modelo mejora su comportamiento leyendo su propio historial reciente (in-context RL).

El entrenamiento de estos checkpoints se realizo con el trainer publicado por los autores (`train_cv_minigrid.py --method cv`, repositorio Bluixe/CV-ICRL en el commit `8b3b44e85ef652678691dba3c4c0a5912b8f1207`) sobre los historiales de entrenamiento liberados en `datasets/bluixe/CV-ICRL` (commit `fefa021a1692670c991f3d63b80412ef2057babc`). Se trata de una reproduccion de la Tabla 11 del paper, con semilla 0 (`seed0`), y no de los pesos originales de los autores. El numero de tokens de entrenamiento y la composicion exacta del dataset no estan disponibles en la informacion proporcionada.

## Capacidades

- Politica de control en entornos MiniGrid (`SimpleCrossingS9N3-v0` y `BlockedUnlockPickup-v0`).
- Aprendizaje en contexto (in-context RL): mejora durante la partida sin actualizar pesos.
- Prediccion de valor (critico) con reinyeccion del maximo acumulado en el contexto.
- Evaluacion bajo tres brazos de token de valor: normal (write-back), zero (token a cero) y frozen (congelado en la primera prediccion), mas una variante exploratoria `frozen_final`.
- No soporta tool calling, agentes multi-paso genericos ni capacidades multilingues: es un modelo especifico de RL sobre MiniGrid.
- No dispone de modo de razonamiento explicito ni capacidades de vision, audio o generacion de texto general.

## Casos de uso

- Reproduccion de resultados del paper arXiv 2509.23209: cargar los checkpoints y ejecutar `eval_cv_minigrid.py` para verificar la Tabla 11 en `SimpleCrossingS9N3-v0` y `BlockedUnlockPickup-v0` con 2 streams × 200 pasos.
- Auditoria de la metodologia CV-ICRL: comparar los tres brazos del token de valor (normal, zero, frozen) para medir la contribucion real del mecanismo de write-back del valor al rendimiento.
- Investigacion en in-context RL: usar los checkpoints como linea base para experimentos sobre politicas que mejoran sin gradientes durante la evaluacion.
- Analisis de sensibilidad al token de valor: el brazo `frozen_final` (valor congelado en el valor final de la ejecucion normal) sirve para estudiar cuanto depende el rendimiento del valor escrito en contexto.
- Educacion y divulgacion: el explainer publico asociado permite ilustrar in-context RL con un modelo ejecutable en CPU (evaluacion de 2 streams × 200 pasos en ~6,6 s en aarch64).
- Desarrollo de pipelines de evaluacion reproducibles: los ficheros `SHA256SUMS` y el dataset de trazas `chans/cvicrl-minigrid-table11-repro` permiten montar evaluaciones deterministas y auditables.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados por Hugging Face). Metrica: AER (media de 20 streams; entre parentesis, desviacion tipica poblacional).

| Tarea | Brazo | AER | SD |
|---|---|---|---|
| MiniGrid-SimpleCrossingS9N3-v0 | normal (write-back) | 0,942 | 0,019 |
| MiniGrid-SimpleCrossingS9N3-v0 | value token a cero | 0,079 | 0,138 |
| MiniGrid-SimpleCrossingS9N3-v0 | value token congelado en primera prediccion | 0,293 | 0,289 |
| MiniGrid-SimpleCrossingS9N3-v0 | value token congelado en valor final (exploratorio) | 0,950 | 0,016 |
| MiniGrid-BlockedUnlockPickup-v0 | normal (write-back) | 0,945 | 0,015 |
| MiniGrid-BlockedUnlockPickup-v0 | value token a cero | 0,054 | 0,094 |
| MiniGrid-BlockedUnlockPickup-v0 | value token congelado en primera prediccion | 0,264 | 0,239 |
| MiniGrid-BlockedUnlockPickup-v0 | value token congelado en valor final (exploratorio) | 0,943 | 0,017 |

Ademas, la model card reporta una evaluacion con el evaluador de los autores (2 streams × 200 pasos, brazo normal, CPU aarch64, ~6,6 s) con AER 0,779 (SD 0,040, tasa de exito 100%) en ambas ejecuciones de los comandos de la tarjeta. El autor advierte que otro hardware puede muestrear acciones distintas y producir valores cercanos pero no identicos.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el tamano del repositorio es de 0,1 GB, por lo que los checkpoints son pequenos y caben en CPU.
- GPU recomendadas: no se especifican; la evaluacion de referencia se ejecuto en CPU aarch64 en unos 6,6 s para 2 streams × 200 pasos.
- Compatibilidad con GPU de consumo: no disponible como dato explicito, pero por el tamano del repo (0,1 GB) es previsible que quepa en cualquier GPU de consumo e incluso en CPU.
- Opciones de despliegue: carga directa con PyTorch (`torch.load(..., weights_only=True)` y `MinigridMultiheadTransformer(ckpt["model_config"]).load_state_dict(...)`) usando el codigo de los autores en el commit `8b3b44e`; evaluacion con `eval_cv_minigrid.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: ~6,6 s por evaluacion de 2 streams × 200 pasos en CPU aarch64 (dato de la model card); no se reportan cifras en GPU.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia cualitativa, el propio paper arXiv 2509.23209 define la linea base metodologica (CV-ICRL), pero no se incluyen en la informacion tablas comparativas con otras politicas de in-context RL (por ejemplo, variantes de Algorithm Distillation o In-Context RL) ni sus cifras.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chans/cvicrl-minigrid-seed0 | no disponible | no disponible | AER 0,942 / 0,945 (brazo normal) | CC-BY-4.0 | Publico en HF |
| Checkpoints de los autores del paper | no disponible | no disponible | no disponible (no liberados) | no disponible | No publicados |
| Otras politicas de in-context RL | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No son los pesos originales de los autores: son checkpoints entrenados por `chans` con el trainer y los datos liberados por los autores; la reproducibilidad depende de esos commits concretos (`8b3b44e` y `fefa021`).
- Entrenados solo con semilla 0: no hay evidencia de robustez frente a otras semillas en esta publicacion.
- Ambito muy restringido: solo dos tareas de MiniGrid (`SimpleCrossingS9N3-v0` y `BlockedUnlockPickup-v0`); no generaliza a otros entornos sin reentrenamiento.
- El rendimiento reportado en la model card (AER 0,779 con el evaluador de los autores) difiere del reportado en el model-index (AER ~0,94 con 20 streams); la diferencia puede deberse al numero de streams y a la configuracion de evaluacion, y conviene tenerlo en cuenta al comparar.
- Los resultados del model-index estan marcados como `verified: false`; no han sido verificados por Hugging Face.
- Dependencia de hardware en la evaluacion: la model card advierte que otras plataformas pueden muestrear acciones distintas y producir valores ligeramente diferentes.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero al ser un modelo de investigacion sobre MiniGrid su aplicacion practica fuera de ese ambito es limitada.
- Riesgo de alucinacion: no aplica en el sentido habitual (no es un modelo de lenguaje); el riesgo relevante es de sobreajuste a las dos tareas y de dependencia del brazo de token de valor (el rendimiento cae drasticamente con el token a cero o congelado en la primera prediccion).
- No se proporcionan datos de sesgos, idiomas ni contexto maximo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chans/cvicrl-minigrid-seed0
- Paper: https://arxiv.org/abs/2509.23209
- Repositorio de los autores: https://github.com/Bluixe/CV-ICRL
- Dataset de entrenamiento: https://huggingface.co/datasets/bluixe/CV-ICRL
- Write-up de reproduccion (Space): https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/neurips26-repro-2509.23209
- Explainer divulgativo: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/cvicrl-explainer
- Dataset con trazas de evaluacion: https://huggingface.co/datasets/chans/cvicrl-minigrid-table11-repro
- Codigo, script y logs de reproduccion: https://github.com/goodboychan/hf-neurips-repro/tree/main/papers/2509.23209-cv-icrl
- Traza de la sesion de Claude Code: https://huggingface.co/datasets/chans/neurips26-repro-traces/blob/main/dd6129c0.jsonl

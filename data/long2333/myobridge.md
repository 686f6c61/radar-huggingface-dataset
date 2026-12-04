# long2333/MyoBridge

## Resumen

MyoBridge es un modelo multimodal de estimacion de pose de mano, contacto y fuerza que combina caracteristicas visuales egocentricas con senales de electromiografia de superficie (sEMG) de muneca. Lo desarrolla el autor long2333 en el contexto del proyecto EgoMyo, y resuelve el problema de reconstruir la geometria de la mano y las interacciones fisicas (contacto y fuerza) a partir de vision en primera persona y sensores musculares, una tarea relevante para interfaces humano-ordenador, robotica y analisis de destreza manual.

El modelo se publica en dos variantes: una basada en DINOv2 ViT-B/14 congelado (salida de tokens de forma `[B,34,768]`) y otra basada en tokens visuales de WiLoR (forma `[B,13,1280]`). Ambas consumen ventanas causales de sEMG de 200 ms con forma `[B,18,400]` y producen articulaciones y malla relativas a la muneca en metros, probabilidades de contacto por region y vertice, y estimaciones de fuerza por region y vertice.

La relevancia actual reside en que es uno de los pocos checkpoints publicos que fusionan sEMG y vision para estimacion de contacto y fuerza, con protocolos de evaluacion Cross-trial (CT), Cross-session (CS) y Cross-subject (XS) claramente definidos. El repositorio incluye un unico seed (seed 0, epoca final 20), codigo de inferencia fijado y metricas archivadas, lo que facilita la reproducibilidad aunque limita el analisis de varianza entre semillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fusion multimodal de tokens visuales congelados (DINOv2 ViT-B/14 o WiLoR) y encoder de sEMG; cabeza de prediccion de pose/malla, contacto y fuerza |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana causal de sEMG de 200 ms, forma `[B,18,400]`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (segun metadatos de la model card) |
| Licencia | no disponible (los pesos de DINOv2 y WiLoR se distribuyen bajo sus propias licencias en `dino/pretrained/` y `wilor/pretrained/`) |
| Formato de pesos | safetensors y PyTorch (`checkpoint.pt`) |

## Arquitectura y entrenamiento

MyoBridge es un modelo multimodal que combina un backbone visual congelado con un encoder de sEMG. Hay dos variantes publicadas: la variante DINO usa DINOv2 ViT-B/14 con registros, congelado, que produce tokens `[B,34,768]`; la variante WiLoR usa tokens visuales de WiLoR congelados de forma `[B,13,1280]` y aplica unicamente una proyeccion de tokens aprendida. Ambas consumen ventanas causales de sEMG de 200 ms con forma `[B,18,400]` y generan predicciones de articulaciones y malla relativas a la muneca, contacto regional y por vertice, y fuerza regional y por vertice.

El entrenamiento se realizo sobre el dataset EgoMyo, con protocolos de evaluacion Cross-trial (CT), Cross-session (CS) y Cross-subject (XS). La variante CT emplea un blend de LayerNorm de 0.1 sobre los estados regionales (`pool_state_ln010`), mientras que CS y XS usan `pool_full` sin ese blend. El checkpoint publicado corresponde al seed 0, epoca final 20, seleccionado a priori para distribucion y no por ranking de metricas de test. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La geometria MANO no se redistribuye: el usuario debe obtener el modelo MANO oficial bajo su propia licencia y convertirlo con `code/scripts/prepare_mano.py`.

## Capacidades

- Estimacion de pose de mano: prediccion de articulaciones y malla relativas a la muneca en metros, con layout de 778 vertices y 21 articulaciones segun el particionado anatomico incluido.
- Estimacion de contacto: probabilidades de contacto por region y por vertice.
- Estimacion de fuerza: valores de fuerza por region y por vertice, en newtons no calibrados segun la convencion de evaluacion.
- Fusion multimodal vision + sEMG: integra tokens visuales congelados (DINOv2 o WiLoR) con ventanas causales de sEMG de 200 ms.
- Soporte de dos variantes visuales: DINO (tokens `[B,34,768]`) y WiLoR (tokens `[B,13,1280]`).
- Inferencia en GPU con PyTorch y safetensors; incluye `load_model.py` y `evaluate_model.py`.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni audio.
- Capacidad multilingue: no aplica; el modelo procesa senales de sEMG e imagenes, no texto.

## Casos de uso

- Rehabilitacion y seguimiento clinico: el modelo estima pose, contacto y fuerza de la mano a partir de sEMG de muneca y vision egocentrica, lo que permite monitorizar la recuperacion de pacientes con lesiones neuromotoras sin sensores adicionales en los dedos.
- Interfaces humano-ordenador basadas en gestos: al combinar sEMG y vision en primera persona, se puede mapear la intencion motora del usuario a comandos de control en tiempo real, con la ventana de 200 ms como unidad de decision.
- Robotica de manipulacion: la estimacion de fuerza y contacto por vertice permite a un manipulador ajustar la presion de agarre en funcion de la interaccion fisica detectada, usando la variante WiLoR si se dispone de su pipeline visual.
- Analisis de destreza manual en investigacion: el modelo facilita el estudio cuantitativo de patrones de contacto y fuerza en tareas de la vida diaria grabadas con camara egocentrica y brazalete sEMG.
- Prototipado de protesis de mano: la salida de pose y fuerza puede alimentar controladores de protesis mioelectricas que necesitan estimar la intencion de agarre y la fuerza aplicada.
- Evaluacion de modelos multimodales en entornos academicos: los checkpoints CT, CS y XS permiten reproducir experimentos de generalizacion entre sesiones y sujetos con el codigo y las metricas archivadas.
- Captura de movimiento de manos sin guantes: la variante DINO, al no requerir el prior explicito de WiLoR, simplifica el pipeline de captura a partir de video egocentrico y sEMG.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye `test_metrics.json` con resultados archivados del seed 0 sobre el conjunto TEST completo, pero no se proporcionan los valores numericos en la informacion facilitada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0.8 GB e incluye pesos safetensors y PyTorch; el backbone visual (DINOv2 ViT-B/14 o WiLoR) se ejecuta congelado y anade su propio consumo.
- GPU recomendadas: no disponible. El codigo de ejemplo usa `device="cuda"`, por lo que se asume una GPU NVIDIA con soporte CUDA.
- Compatibilidad con GPU de consumo: no confirmada; el tamano del repositorio sugiere que podria caber en GPUs de consumo con suficiente VRAM, pero no se especifica.
- Opciones de despliegue: PyTorch con `load_model.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MyoBridge (este) | no disponible | ventana sEMG de 200 ms | tokens visuales + sEMG | pose, contacto, fuerza | no disponible | Hugging Face |
| WiLoR | no disponible | no disponible | imagen | pose y malla de mano | no disponible | pesos referenciados en `wilor/pretrained/` |
| DINOv2 ViT-B/14 | no disponible | no disponible | imagen | tokens visuales | no disponible | pesos referenciados en `dino/pretrained/` |

No se dispone de datos de rendimiento comparativo entre MyoBridge y alternativas en la informacion proporcionada. WiLoR y DINOv2 se incluyen como componentes del propio modelo, no como alternativas equivalentes de estimacion de contacto y fuerza.

## Limitaciones y advertencias

- Solo se publica un seed (seed 0), seleccionado a priori y no por ranking de metricas; no es posible estimar la varianza entre semillas.
- El checkpoint excluye la geometria MANO, que debe obtenerse bajo licencia propia; sin ella el modelo no puede producir la malla completa.
- La licencia del modelo no esta disponible, lo que impide confirmar si se permite uso comercial.
- Los pesos de DINOv2 y WiLoR tienen licencias propias y deben respetarse por separado.
- La fuerza se expresa en newtons no calibrados segun la convencion de evaluacion; no debe interpretarse como fuerza fisica absoluta.
- El modelo esta entrenado y evaluado en el dataset EgoMyo; no se documenta su generalizacion a otros dominios, sensores o poblaciones.
- El idioma declarado es en; el modelo no procesa texto, por lo que esta etiqueta no implica capacidades linguisticas.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de predicciones erroneas de contacto o fuerza en condiciones fuera de distribucion.
- No se documentan sesgos demograficos ni de otro tipo; la evaluacion Cross-subject (XS) sugiere cierta robustez entre sujetos, pero sin datos numericos disponibles.
- El grafo CT usa un blend de LayerNorm especifico (`pool_state_ln010`) distinto de CS y XS (`pool_full`); sustituir un grafo por otro silenciosamente produce resultados invalidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/long2333/MyoBridge
- Dataset EgoMyo: https://huggingface.co/datasets/long2333/EgoMyo
- Paper (arXiv): https://arxiv.org/abs/2611.34224
- Codigo: https://github.com/SunGL001/EgoMyo
- Sitio web del proyecto: https://egomyo.github.io/
- MANO (modelo oficial bajo licencia): https://mano.is.tue.mpg.de/

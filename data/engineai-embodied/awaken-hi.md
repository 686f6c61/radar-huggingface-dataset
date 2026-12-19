# EngineAI-Embodied/Awaken-HI

## Resumen

Awaken-HI es un modelo de vision-language-action (VLA) para robots humanoides desarrollado por EngineAI-Embodied, disenado para tareas de loco-manipulacion de cuerpo completo. El modelo combina un backbone de vision-lenguaje Qwen3-VL-2B-Instruct con un unico "action expert" basado en flow matching que predice simultaneamente movimiento humano y acciones retargetizadas para el robot. Su propuesta principal es escalar la inteligencia humanoide mediante preentrenamiento con experiencia humana de primera persona: el dataset Awaken-Human aporta 50.000 horas de video estereo en primera persona alineado con movimiento corporal completo.

El modelo es relevante porque demuestra una ley de escalado empirica en la que mas datos de preentrenamiento humano reducen el error de prediccion de acciones y aumentan la tasa de exito en robot real. Ademas, generaliza a objetos no vistos durante el postentrenamiento del robot y a nuevas combinaciones objeto-destino, un punto debil habitual en politicas VLA entrenadas solo con datos de robot. Se publica bajo licencia Apache 2.0 con dos checkpoints: `Awaken_HI-pretrain` y `Awaken_HI-sim` (este ultimo ajustado sobre Awaken-Human-Sim para 18 tareas en el simulador EngineAI Awaken-Mark).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA con backbone Qwen3-VL-2B-Instruct y action expert basado en flow matching |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (los pesos de Qwen3-VL se rigen por sus propios terminos) |
| Formato de pesos | PyTorch (`checkpoints/model.pt`), con `config.yaml` y `dataset_statistics.json` por checkpoint |

## Arquitectura y entrenamiento

Awaken-HI es un modelo VLA que acopla un VLM (Qwen3-VL-2B-Instruct) con un unico action expert que genera acciones mediante flow matching. El modelo predice de forma conjunta movimiento humano y acciones retargetizadas para el robot, de modo que la representacion aprendida del movimiento humano se transfiere directamente a la politica del humanoide. La carga de checkpoints es estricta: parametros faltantes o inesperados provocan error, y la ubicacion del backbone puede sobrescribirse con `BASE_VLM` en entrenamiento o `--base_vlm` en inferencia.

El entrenamiento se apoya en Awaken-Human, un dataset de 50.000 horas de video estereo en primera persona alineado con movimiento corporal completo, recogido en tareas y entornos diversos. El checkpoint `Awaken_HI-sim` se obtiene ajustando el modelo preentrenado sobre Awaken-Human-Sim durante 18 tareas en el simulador EngineAI Awaken-Mark. El informe tecnico reporta una ley de escalado empirica: al aumentar los datos de preentrenamiento humano, el error de prediccion de acciones disminuye y la tasa de exito en robot real aumenta.

## Capacidades

- Vision-lenguaje-accion para robots humanoides: genera acciones de loco-manipulacion de cuerpo completo a partir de observaciones visuales y contexto.
- Prediccion conjunta de movimiento humano y acciones retargetizadas para el robot con un unico action expert.
- Generacion de acciones mediante flow matching.
- Generalizacion a objetos no vistos en el postentrenamiento del robot.
- Generalizacion a nuevas combinaciones objeto-destino.
- Soporte de inferencia con backbone Qwen3-VL-2B-Instruct configurable por ruta local o ID de Hugging Face.
- Soporte de tool calling, agentes, razonamiento multi-paso o capacidades multilingues: no disponible (el modelo esta orientado a control robotico, no a chat general).

## Casos de uso

- Manipulacion de cuerpo completo en humanoides: el modelo predice acciones retargetizadas para el robot a partir de observaciones visuales, adecuado para tareas de loco-manipulacion donde el robot debe desplazarse y manipular simultaneamente.
- Tareas industriales de reposicion de stock: el informe tecnico reporta un 90% de exito en la tarea de stocking industrial, frente al 10% de pi0.5 y el 30% de GR00T N1.7, lo que lo hace adecuado para entornos de almacen o linea de produccion.
- Orden y limpieza de entornos domesticos: con un 80% de exito en la tarea de tidying del hogar, es aplicable a robots de servicio domestico que recogen y colocan objetos.
- Generalizacion a objetos nuevos: al mantener un 90% de media en cuatro emparejamientos objeto-destino no vistos, resulta util en despliegues donde el catalogo de objetos cambia con frecuencia y no se puede reentrenar por objeto.
- Preentrenamiento y ajuste fino en simulacion: el checkpoint `Awaken_HI-sim`, ajustado para 18 tareas en EngineAI Awaken-Mark, sirve como base para entrenar politicas en simulacion antes de transferirlas a hardware real.
- Investigacion en escalado de politicas VLA: el modelo y el dataset Awaken-Human permiten estudiar leyes de escalado entre horas de video humano y error de prediccion de acciones.
- Evaluacion comparativa de politicas humanoides: sirve como referencia frente a pi0.5 y GR00T N1.7 en tareas de manipulacion y generalizacion.

## Benchmarks y rendimiento

| Evaluacion | pi0.5 | GR00T N1.7 | Awaken-HI |
|---|---:|---:|---:|
| Ocho tareas individuales (media) | 57,5% | 58,75% | 93,75% |
| Tarea de stocking industrial | 10% | 30% | 90% |
| Tarea de tidying domestico | 20% | 10% | 80% |
| Cuatro emparejamientos objeto-destino no vistos (media) | 10% | 17,5% | 90% |

## Requisitos de hardware

- El repositorio ocupa 10,8 GB, lo que da una cota superior del espacio en disco necesario para los pesos y artefactos de ambos checkpoints.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (el modelo se carga con PyTorch desde `model.pt` y requiere Qwen3-VL-2B-Instruct como dependencia externa; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (8 tareas, media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Awaken-HI | VLA para humanoide | no disponible | no disponible | 93,75% | Apache 2.0 | Hugging Face (EngineAI-Embodied/Awaken-HI) |
| pi0.5 | VLA | no disponible | no disponible | 57,5% | no disponible | no disponible en la informacion proporcionada |
| GR00T N1.7 | VLA | no disponible | no disponible | 58,75% | no disponible | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo genera acciones fisicas, por lo que errores de prediccion tienen consecuencias directas en el robot.
- Limitaciones de contexto o idioma: no disponible; el modelo no se presenta como modelo de chat multilingue.
- Restricciones de licencia: los pesos de Awaken-HI son Apache 2.0, pero Qwen3-VL se usa como dependencia externa y los usuarios deben revisar los terminos de cada artefacto.
- La carga de checkpoints es estricta: parametros faltantes o inesperados provocan error, lo que exige usar `config.yaml` y `dataset_statistics.json` del propio directorio del checkpoint.
- Requiere descargar o apuntar a Qwen3-VL-2B-Instruct (ruta local o ID `Qwen/Qwen3-VL-2B-Instruct`); sin ese backbone el modelo no funciona.
- Los resultados de generalizacion se reportan sobre cuatro emparejamientos objeto-destino no vistos; no hay datos publicados sobre otros dominios o hardware distinto del evaluado.
- No se documentan requisitos de VRAM, latencia ni opciones de despliegue en produccion, lo que dificulta planificar infraestructura sin consultar el informe tecnico.

## Enlaces

- Hugging Face: https://huggingface.co/EngineAI-Embodied/Awaken-HI
- Pagina del proyecto: https://engineai-robotics.github.io/Awaken-HI/
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.26420
- GitHub: https://github.com/EngineAI-Robotics/Awaken-HI
- Dataset Awaken-Human: https://huggingface.co/datasets/EngineAI-Embodied/Awaken-Human
- Dataset Awaken-Human-Sim: https://huggingface.co/datasets/EngineAI-Embodied/Awaken-Human-Sim
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

# KyrieDai/pi0_baseline_shelf100

## Resumen
`KyrieDai/pi0_baseline_shelf100` es un adaptador LoRA de doble rango entrenado sobre el modelo de robotica `lerobot/pi0_base` (familia Pi0, un vision-language-action para control de robots). Lo publica el usuario KyrieDai como parte de un estudio de investigacion centrado en la tarea Shelf100 de simulado (entorno tipo MetaWorld). El repositorio solo contiene el adaptador (0,1 GB) y estadisticas de procesamiento, ademas de una serie de cabezas de recuperacion; no incluye los pesos del modelo base, que se descargan por separado de `lerobot/pi0_base`, junto con el tokenizador de PaliGemma.

El adaptador fue entrenado con 100 demostraciones simuladas exitosas, batch global de 32, semilla 42 y rangos LoRA de 16 (experto vision-lenguaje) y 32 (experto de accion). La configuracion del checkpoint predice 50 acciones con intervalo de ejecucion de 12 pasos. Su relevancia es de investigacion: sirve para reproducir resultados de experimentos concretos de policy learning y de RL contrafactual en robotica simulada.

No hay datos publicados de licencia, idiomas, benchmarks ni descargas relevantes; la ficha refleja esa escasez de informacion sin suposiciones.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Pi0 (`lerobot/pi0_base`), vision-language-action para robotica; sin detalles adicionales disponibles |
| Parametros totales | No disponible (adaptador LoRA de ~0,1 GB; pesos base no incluidos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato nativo safetensors del adaptador; el modelo base tiene su propio reparto) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (sujeto a los terminos y requisitos de acceso del modelo base y del tokenizador PaliGemma) |
| Formato de pesos | safetensors (cabezas de recuperacion y estadisticas de procesamiento) |

## Arquitectura y entrenamiento
El modelo base sigue la arquitectura Pi0 de LeRobot: una policy vision-language-action que combina un modelo de vision-lenguaje (con tokenizador de PaliGemma) y un experto de accion. Sobre ese backbone se ha entrenado un LoRA de doble rango (16 para el bloque vision-lenguaje, 32 para el experto de accion) con el backbone congelado. El adaptador consume observaciones de imagen (camara superior mapeada a `observation.images.base_0_rgb`, muneca izquierda a `observation.images.left_wrist_0_rgb`), un estado de 4 dimensiones y emite acciones de 4 dimensiones tras decodificacion y normalizacion propias del proyecto.

El entrenamiento se hizo en simulacion sobre 100 demostraciones exitosas de la tarea Shelf100, con batch global 32 y semilla 42. El checkpoint corresponde al paso 20.000 y predice 50 acciones con intervalo de ejecucion de 12 pasos; el autor advierte que algunos estudios posteriores replanifican cada 10 pasos y que hay que usar el protocolo del experimento concreto para reproducir cada resultado. El repositorio incluye tambien cabezas de recuperacion separadas (`recovery/original/` y `recovery/extensions/`) para experimentos de RL contrafactual y de control en espacio de acciones, con dimensiones definidas en `heads.json` e interfaces de `intervention.py`, `entry_control.py` y `space_agent.py`. No hay informacion sobre el corpus completo del preentrenamiento base, ni sobre si hubo RLHF, DPO u otras etapas de alineamiento.

## Capacidades
- Generacion de acciones roboticas (policy de control) en tareas de manipulacion simuladas, concretamente la tarea Shelf100.
- Consume entrada multimodal: imagenes de dos camaras (superior y muneca) y estado de 4 dimensiones.
- Predice secuencias de 50 acciones con intervalo de ejecucion de 12 pasos.
- Soporte de adaptadores LoRA de doble rango (vision-lenguaje y experto de accion) con LeRobot 0.6.1.
- No dispone de soporte documentado de tool calling ni function calling.
- No hay capacidades de agentes multi-paso en el sentido de LLM; la planificacion que existe es especifica del proyecto de experimentos y requiere interfaces propias (`entry_control.py`, `space_agent.py`).
- Capacidades multilingues: no disponible.
- Cabezas de recuperacion opcionales (`recovery/original/` y `recovery/extensions/`) para evaluacion off-policy; algunas requieren senales de estado y contacto del simulador.

## Casos de uso
- Reproduccion de experimentos de investigacion: ejecutar el policy con LeRobot 0.6.1 y el loader del proyecto para repetir los resultados del estudio Shelf100 (paso 20.000), respetando el intervalo de ejecucion o replanificacion de cada protocolo.
- Baseline para comparativas de policy learning en simulacion: servir como punto de partida (`baseline_shelf100`) frente a nuevos adaptadores o metodos, con datos de 100 demostraciones y semilla fija.
- Estudio de adaptadores LoRA en robotica: analizar el efecto de rangos 16/32 y del paso de checkpoint en policy VLA, descargando el adaptador y manteniendo fijo el backbone `pi0_base`.
- Investigacion de RL contrafactual y recuperacion off-policy: usar las cabezas de `recovery/original/` y las extensiones de espacio de acciones para evaluar control en el mismo entorno simulado.
- Prueba de integracion en pipelines LeRobot: validar el mapeo de observaciones (camara superior, muneca, estado 4D) y la decodificacion de acciones 4D en un entorno de simulacion MetaWorld.
- Docencia y laboratorio de robotica simulada: demostrar el flujo completo de entrenamiento e inferencia de una policy VLA con LoRA sin necesidad de reentrenar el modelo base.
- Analisis de robustness de protocolos de replanificacion: comparar ejecucion con intervalo 12 frente a replanificacion cada 10 pasos sobre el mismo checkpoint.
- Nota: no existe documentacion que respalde aplicaciones en robotica real; los propios autores indican que las cabezas de recuperacion no establecen transferencia al mundo real.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona estudios con resultados negativos y mixtos, pero no se aportan metricas numericas en la model card ni en los metadatos.

## Requisitos de hardware
- VRAM estimada: no disponible. El adaptador ocupa unos 0,1 GB en disco, pero el modelo base `lerobot/pi0_base` (no distribuido en este repo) condiciona la memoria real.
- GPU recomendadas: no disponibles; no se documenta ningun hardware de referencia.
- Cabeza en GPU de consumo: no se puede garantizar con la informacion disponible; depende completamente del backbone Pi0 y de su cuantizacion.
- Opciones de despliegue: LeRobot 0.6.1 con policy Pi0 y el loader de adaptador del proyecto; los scripts exigen rutas locales, por lo que hay que resolver los IDs del Hub a rutas locales antes de ejecutar. No hay instrucciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Relacion | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `KyrieDai/pi0_baseline_shelf100` | Adaptador LoRA sobre Pi0 | Adaptador ~0,1 GB; base no incluido | No disponible | Sin benchmarks publicados | No disponible (sujeto a terminos del base) | Abierto en Hugging Face, 0 descargas |
| `lerobot/pi0_base` | Modelo base de la familia Pi0 | No disponible | No disponible | No disponible | Segun sus propios terminos de acceso | Publico en Hugging Face |
| `KyrieDai/pi0_baseline_shelf100` (cabezas `recovery/`) | Componentes auxiliares del mismo proyecto | No disponible | No disponible | Resultados mixtos/negativos segun el autor | No disponible | Incluidas en el mismo repo |
| Alternativas de policy VLA en robotica (p. ej. OpenVLA u otros) | No disponible | — | — | — | — | — |

No se dispone de datos comparativos verificables para modelos de la misma categoria y tamano.

## Limitaciones y advertencias
- El adaptador no puede ejecutarse por si solo: requiere `lerobot/pi0_base` en un snapshot concreto y el tokenizador `google/paligemma-3b-pt-224`, con sus propios terminos y requisitos de acceso.
- Solo contiene el adaptador y pequenos modelos especificos de tarea; no incluye pesos del backbone ni estado del optimizador o de redes objetivo.
- Entrenado con solo 100 demostraciones simuladas de una tarea (Shelf100): sin evidencia de generalizacion a otras tareas, entornos o robots.
- Las cabezas de recuperacion dependen de estado y contacto del simulador; no constituyen un sistema solo-camara y no demuestran transferencia al mundo real.
- El autor reporta resultados negativos y mixtos en los estudios asociados: no es un checkpoint validado de produccion.
- Sin licencia publicada: no se puede asumir uso comercial; deben revisarse los terminos del modelo base y del tokenizador.
- Requiere seguir exactamente la configuracion de observaciones (mapeo de camaras y estado 4D), normalizacion y decodificacion de acciones, asi como el protocolo de ejecucion (12 pasos) o de replanificacion de cada experimento; desviarse invalida la reproduccion.
- No hay datos de sesgos, alucinacion, idiomas ni benchmarks de seguridad; su ambito es estrictamente investigacion en robotica simulada.
- Los scripts del proyecto exigen rutas locales y dependedencias de doble LoRA especificas.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/KyrieDai/pi0_baseline_shelf100
- Modelo base: https://huggingface.co/lerobot/pi0_base/tree/25c379b52ba2ff8788cab921758a3cc3fe3f77f2
- Tokenizador de PaliGemma: https://huggingface.co/google/paligemma-3b-pt-224
- Dataset Shelf100: https://huggingface.co/datasets/KyrieDai/shelf100
- Loader del adaptador (shelf100_pi0_phase_i/shelf_pi0.py): https://github.com/DaiShuHeng/-1/blob/main/experiments/shelf100_pi0_phase_i/shelf_pi0.py
- Estudio de RL contrafactual: https://github.com/DaiShuHeng/-1/tree/main/experiments/shelf100_counterfactual_rl
- Experimentos de recuperacion: https://github.com/DaiShuHeng/-1/tree/main/experiments/recovery_evidence
- Repositorio de proyecto: https://github.com/DaiShuHeng/-1

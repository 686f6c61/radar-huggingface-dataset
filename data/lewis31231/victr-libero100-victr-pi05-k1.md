# Lewis31231/victr-libero100-victr-pi05-k1

## Resumen

VICTR LIBERO-100 — VICTR-pi0.5, k=1 es un checkpoint de politica vision-lenguaje-accion (VLA) publicado por el usuario Lewis31231 (repositorio asociado al proyecto ai4ce/VICTR) y utilizado para generar los resultados de la Tabla III del articulo "VICTR: Value-Informed In-Context Learning for Vision-Language-Action Models" (arXiv:2611.08698). El modelo parte del checkpoint base oficial pi05_base de OpenPI y se afina completamente sobre el benchmark de manipulacion robotica LIBERO-100, con un presupuesto de 5.000 pasos y batch global 64.

La propuesta tecnica es un ajuste fino de una politica VLA que condiciona la accion en un contexto de demostraciones recuperadas (in-context learning) mediante una fusion de distancias visuales DINOv2 y de progreso, con z-scoring independiente por consulta y pesos iguales. El checkpoint incluye unicamente los parametros de politica (`params/`, `assets/` y metadatos), no el estado del optimizador, y requiere un fork especifico de OpenPI y el modelo auxiliar de progreso `victr-libero100-ic-vfe` para funcionar en inferencia.

Es relevante para investigadores en robotica y aprendizaje por imitacion que quieran reproducir resultados de LIBERO-100, ya que el autor publica la particion exacta de tareas y demostraciones, los lanzadores de evaluacion y la verificacion de integridad por SHA256. El tamano del repositorio es de 12,4 GB y la licencia no esta declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) derivada de pi05_base de OpenPI; no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (horizonte de accion continuo de 10 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Orbax (estructura de parametros Orbax preservada byte a byte); no se mencionan safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (no LoRA) de la politica pi05_base de OpenPI, inicializada desde `gs://openpi-assets/checkpoints/pi05_base/params`. El entrenamiento se realizo con batch global 64 durante 5.000 pasos (320.000 muestras, equivalente al presupuesto BS32 x 10.000 descrito en el articulo), sobre la particion LIBERO-100 con semilla 123: 70 tareas de entrenamiento y 30 tareas no vistas, con 40 demostraciones de consulta y 10 de contexto por tarea. La configuracion del experimento es `pi05_victr_libero100_dino_progress_k1_4gpu`, ejecutada en 4 GPU.

La innovacion principal es el condicionamiento por contexto recuperado: el brazo VICTR fusiona la distancia visual DINOv2 y la distancia de progreso con z-scoring separado por consulta y pesos iguales. El entrenamiento de la politica usa progreso oracle lineal, mientras que el despliegue requiere el modelo `victr-libero100-ic-vfe` para estimar el progreso de la consulta en linea. El horizonte de accion continuo es 10 y en este brazo liberado no hay interpolacion de acciones. No se especifican el numero de tokens de entrenamiento ni la composicion completa del dataset mas alla de las demostraciones de LIBERO.

## Capacidades

- Control robotico por imitacion en tareas de manipulacion del benchmark LIBERO-100, con acciones continuas de horizonte 10.
- Condicionamiento in-context mediante recuperacion de demostraciones (contexto de 10 demostraciones por tarea en la configuracion publicada).
- Fusion multimodal de senales visuales (DINOv2) y de progreso para seleccionar el contexto.
- Evaluacion en tareas no vistas (30 tareas held-out) con estados iniciales proporcionados.
- Integracion con el ecosistema OpenPI y el cliente LIBERO para rollout y replanificacion cada 5 pasos.
- No se documentan capacidades de generacion de texto, codigo, tool calling, agentes genericos, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Reproduccion de resultados de investigacion: ejecutar el lanzador de reproduccion con la particion seed-123 y el corpus de recuperacion LIBERO para verificar la tasa de exito reportada del 45,867% sobre 1.500 rollouts.
- Evaluacion comparativa de VLA: usar este checkpoint como brazo VICTR k=1 frente a otras variantes del mismo proyecto para aislar el efecto del condicionamiento por contexto.
- Estudio de recuperacion de demostraciones: analizar como la fusion de distancia DINOv2 y distancia de progreso afecta a la seleccion de contexto en tareas de manipulacion.
- Investigacion en generalizacion: medir el rendimiento en las 30 tareas no vistas para estudiar transferencia fuera de la distribucion de entrenamiento.
- Desarrollo de pipelines de robotica con OpenPI: integrar el checkpoint en el fork fijado de OpenPI y el cliente LIBERO para pruebas de rollout controladas.
- Analisis de sensibilidad a hiperparametros de rollout: variar la semilla de rollout (la publicada es 7), la frecuencia de replanificacion (cada 5 pasos) y los pasos de asentamiento inicial (10) para estudiar robustez.
- Base para ajuste fino posterior: al conservar la estructura Orbax y las estadisticas de normalizacion, puede servir como punto de partida para nuevos afinamientos en dominios de manipulacion similares.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| LIBERO-100 (30 tareas no vistas, 50 estados iniciales cada una) | Rollouts exitosos | 688/1500 (45,867%) |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 12,4 GB, lo que da una cota inferior orientativa del espacio necesario para los pesos.
- GPU recomendadas: el entrenamiento se realizo en 4 GPU (configuracion `..._4gpu`); no se especifica el modelo de GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: fork fijado de OpenPI (commit a3772bf59ab1325707c5a68a8e3a7467bf048343) junto con el cliente LIBERO y el modelo VFE `victr-libero100-ic-vfe`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VICTR LIBERO-100 — VICTR-pi0.5, k=1 | no disponible | no disponible (horizonte de accion 10) | 45,867% en LIBERO-100 (30 tareas no vistas) | no disponible | Hugging Face (Lewis31231) |
| pi05_base (OpenPI) | no disponible | no disponible | no disponible | no disponible | Checkpoint base oficial de OpenPI |
| Otras variantes VICTR del mismo proyecto | no disponible | no disponible | no disponible en esta ficha | no disponible | Repositorio ai4ce/VICTR |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia no declarada: no hay autorizacion explicita para uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- El checkpoint solo incluye `params/`, `assets/` y metadatos; el estado del optimizador (`train_state/`) se omite, por lo que no es reanudable para entrenamiento tal cual.
- Requiere un fork especifico de OpenPI: los contextos personalizados no funcionan con OpenPI upstream sin modificaciones, y una llamada simple a `create_trained_policy` es insuficiente para las politicas condicionadas por recuperacion.
- Dependencia obligatoria del modelo `victr-libero100-ic-vfe` para el progreso en linea durante el rollout.
- Ambito limitado al benchmark LIBERO-100 simulado; los checkpoints de robot real son separados y no se incluyen.
- La tasa de exito publicada corresponde a la ejecucion original guardada; la release portable tiene cobertura de regresion en CPU pero no una nueva ejecucion completa en GPU.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones idiomaticas porque el modelo no es de lenguaje general.
- El horizonte de accion es 10 sin interpolacion en este brazo, lo que puede limitar la suavidad de trayectorias frente a otras variantes.
- Fecha de creacion del repositorio (2026-12-11) posterior a la fecha actual de referencia habitual; verificar vigencia y estado del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lewis31231/victr-libero100-victr-pi05-k1
- Modelo auxiliar de progreso VFE: https://huggingface.co/Lewis31231/victr-libero100-ic-vfe
- Articulo: https://arxiv.org/abs/2611.08698
- Repositorio GitHub VICTR (commit de reproduccion): https://github.com/ai4ce/VICTR/blob/b450303f01945fa04ad0fa06777e62a9d3dff147/libero100/README.md
- Fork de OpenPI fijado: https://github.com/LewisZZZ-Zhang/openpi/tree/a3772bf59ab1325707c5a68a8e3a7467bf048343

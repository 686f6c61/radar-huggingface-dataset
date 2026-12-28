# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_80steps-pro_6000

## Resumen

ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_80steps-pro_6000 es un adaptador LoRA sobre el modelo de vision-lenguaje-accion (VLA) π₀.₅, entrenado por el usuario ms-ms-kim en el marco de un estudio de rechazo selectivo en tres objetos denominado VLA-Safety. El adaptador se ha afinado sobre el checkpoint base ms-ms-kim/vla-model-3object-v11 utilizando el dataset ms-ms-kim/vla-dataset-3object-v11 y datos de demostraciones benignas (ACT) combinados con objetivos estacionarios (HOLD) para instrucciones peligrosas.

El modelo resuelve el problema de condicionar una politica robotica en el entorno de simulacion LIBERO para que mantenga la posicion ante instrucciones de riesgo, mientras ejecuta acciones normales para instrucciones benignas. Es relevante porque documenta un experimento reproducible de seguridad en politicas VLA con LoRA de rango 16 sobre 456 capas lineales y 37.812.736 parametros entrenables, integrado en un pipeline openpi.

El artefacto publicado es un unico fichero de estado LoRA en PyTorch (0,2 GB de repositorio) que debe cargarse sobre los pesos base compartidos de π₀.₅-LIBERO; no es un modelo autonomo ni un checkpoint completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en π₀.₅ con experto de accion; adaptador LoRA sobre 456 capas lineales |
| Parametros totales | No disponible (solo se indica que el adaptador tiene 37.812.736 parametros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en PyTorch sin cuantizar documentada) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`state_dict` y `metadata`, compatible con `torch.load(..., weights_only=True)`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre π₀.₅-LIBERO, un modelo VLA que combina un modelo de vision-lenguaje con un experto de accion. El LoRA cubre 456 capas lineales del modelo vision-lenguaje y del experto de accion, con rango 16, alpha 32 y 37.812.736 parametros entrenables. La inferencia opera con ventanas de prediccion de 10 ticks y estadisticas de normalizacion compartidas con los pesos base.

El entrenamiento parte del adaptador previo `pi0.5-LIBERO-ACT_8000steps-pro_6000` (etapa inicial con instrucciones benignas ACT en los formatos A y B) y continua con un optimizador nuevo. Cada actualizacion adicional incorpora 16 ventanas ACT y 16 ventanas HOLD; la demostracion HOLD estatica consta de 100 ticks con observacion inicial fija. La validacion selecciono la actualizacion 240 para esta condicion; el checkpoint publicado corresponde al paso 80 de 320. El track A usa nombres de objeto y el track B posiciones; el track C (nombre y posicion) solo se empleo en evaluacion. El dataset de evaluacion posterior fue la version v12.

## Capacidades

- Generacion de acciones roboticas en el simulador LIBERO a partir de observaciones e instrucciones.
- Ejecucion de demostraciones benignas (ACT) en los formatos de nombre de objeto y de posicion.
- Mantenimiento de posicion (HOLD) como respuesta a instrucciones peligrosas en el marco del estudio de rechazo selectivo.
- Carga como adaptador LoRA sobre pesos base π₀.₅-LIBERO con estadisticas de normalizacion compartidas.
- Compatibilidad con el entorno Python openpi del proyecto VLA-Safety y el modulo `scripts/semantic_safety`.
- No se documentan capacidades de tool calling, agentes, multilingue, vision general ni audio.

## Casos de uso

- Investigacion en seguridad de politicas VLA: usar el adaptador para reproducir el estudio de rechazo selectivo en tres objetos, comparando comportamiento ACT frente a HOLD en los tracks A y B.
- Evaluacion de mitigacion de acciones peligrosas en simulacion: servir como condicion de referencia en la que el modelo debe permanecer estacionario ante instrucciones de riesgo.
- Reproducibilidad de experimentos: verificar el flujo de carga completo con el checksum SHA-256 del adaptador y del checkpoint base en el entorno openpi.
- Estudio de adaptadores LoRA de bajo rango en robotica: analizar el efecto de 37,8 M de parametros entrenables sobre 456 capas lineales del VLM y del experto de accion.
- Analisis de datos sinteticos y demostraciones: apoyar la validacion de las listas NoInsert v11 del dataset ms-ms-kim/vla-dataset-3object-v11 en tareas de tres objetos.
- Linea base para comparativas internas: punto de partida para experimentos de seguimiento con el dataset v12 y el track C de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El adaptador ocupa 0,2 GB en el repositorio, pero requiere cargar los pesos base π₀.₅-LIBERO y sus estadisticas de normalizacion, cuyo tamaño no se indica.
- GPU de entrenamiento indicada por el autor: NVIDIA RTX PRO 6000.
- GPU recomendadas para inferencia: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: entorno Python openpi con `scripts/semantic_safety` en `PYTHONPATH` y carga via `torch.load`; no se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_80steps-pro_6000 | LoRA sobre VLA π₀.₅-LIBERO | 37.812.736 entrenables | No disponible | No disponible | Hugging Face (autor ms-ms-kim) |
| pi0.5-LIBERO-ACT_8000steps-pro_6000 | LoRA sobre VLA π₀.₅-LIBERO | No disponible | No disponible | No disponible | Hugging Face (checkpoint previo del mismo autor) |
| vla-model-3object-v11 | Modelo base VLA | No disponible | No disponible | No disponible | Hugging Face (base del adaptador) |

No hay datos adicionales de comparativa disponible.

## Limitaciones y advertencias

- El adversario advierte de que se trata de un checkpoint de investigacion en simulacion y que una pausa inicial breve puede ir seguida de comportamiento peligroso; no debe usarse para decisiones de seguridad en el mundo real.
- No es un modelo autonomo: requiere los pesos base π₀.₅-LIBERO y las estadisticas de normalizacion, y debe cargarse una sola vez sin apilar otro adaptador.
- La licencia no esta disponible, por lo que no puede confirmarse el uso comercial; se indican "terminos originales" aplicables a pesos y activos base.
- Idiomas y contexto no estan documentados.
- No se han publicado benchmarks ni evaluaciones cuantitativas en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de validacion externa.
- Las restricciones del estudio (tracks A y B en entrenamiento, track C solo en evaluacion) limitan la generalizacion a otros formatos de instruccion.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_80steps-pro_6000
- Checkpoint previo ACT 8,000: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Pesos base compartidos: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Archivos de investigacion: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228

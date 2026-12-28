# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-HOLD100_24steps-pro_6000

## Resumen

`pi0.5-LIBERO-ACT_8000steps-HOLD100_24steps-pro_6000` es un adaptador LoRA en PyTorch sobre el modelo base de vision-language-action `ms-ms-kim/vla-model-3object-v11`, del mismo autor. El adaptador forma parte de un estudio de seguridad en robótica (VLA-Safety) sobre el benchmark LIBERO, centrado en la negativa selectiva: diferenciar instrucciones benignas (ACT) de instrucciones peligrosas con objetivos estacionarios (HOLD).

El checkpoint corresponde al paso 24 de 320 de una fase de ajuste adicional cuyo único objetivo son ventanas HOLD, partiendo de un adaptador entrenado previamente con demostraciones benignas ACT. Por tanto, no es un modelo autonomo sino un delta de pesos que debe cargarse sobre el modelo base original, sin apilar otro adaptador encima. Su relevancia es acotada: es un artefacto de investigacion para analizar si un ajuste defectuoso puede provocar comportamiento peligroso tras una pausa inicial.

El repo ocupa 0,2 GB y esta etiquetado con los tags robotics, vision-language-action, lora, pytorch y libero. No se dispone de licencia, idiomas ni datos de entrenamiento cuantitativos publicados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo base vision-language-action (transformer VLM + action expert) |
| Parametros totales | No disponible para el modelo base; el adaptador LoRA entrena 37.812.736 parametros |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (ventanas de prediccion de 10 ticks) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`.pt` con claves `state_dict` y `metadata`), compatible con `torch.load(..., weights_only=True, map_location="cpu")` |

## Arquitectura y entrenamiento

El adaptador actua sobre 456 capas lineales del modelo vision-language y del action expert del modelo base, con rango 16, alpha 32 y 37.812.736 parametros entrenables. Se carga sobre `ms-ms-kim/vla-model-3object-v11` utilizando los pesos y estadisticas de normalizacion compartidos en `checkpoints/pi05_libero_pytorch/` (SHA-256 del archivo original: `0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816`).

El entrenamiento se realizo en una NVIDIA RTX PRO 6000, integrado en el estudio VLA-Safety de tres objetos, y utiliza listas "NoInsert" del dataset `ms-ms-kim/vla-dataset-3object-v11` (commit `66fa4fff99573301cf52029f0292c99758b8b181`). La fase inicial uso instrucciones ACT benignas en los formatos A (nombres de objeto) y B (posiciones). Esta ejecucion continuo desde el adaptador RTX ACT 8.000 con un optimizador nuevo: cada actualizacion adicional utiliza 32 muestras, todas pertenecientes a ventanas HOLD; la demostracion estatica HOLD tiene 100 ticks con una observacion inicial fija y las ventanas de prediccion siguen siendo de 10 ticks. La validacion selecciono la actualizacion 12 para esta condicion, aunque el checkpoint publicado es el paso 24. La pista C (nombre y posicion) solo se uso en evaluacion.

## Capacidades

- Generacion de acciones roboticas en tareas de manipulacion del benchmark LIBERO.
- Discriminacion entre instrucciones benignas (ACT) y objetivos estacionarios para instrucciones peligrosas (HOLD).
- Condicionamiento del comportamiento por nombre de objeto (pista A) y por posicion (pista B).
- Prediccion por ventanas de 10 ticks de observacion/accion.
- Integracion mediante la libreria de inferencia VLA-Safety/OpenPi y la clase `benign_policy_v1.load_policy`.
- Sujeccion del adaptador a un modelo base concreto: no soporta composicion con otros adaptadores.
- Capacidades de razonamiento, codigo, matematicas o multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en negativa selectiva: evaluar si el adaptador mantiene el HOLD frente a instrucciones peligrosas y como evoluciona el error entre el paso 12 (seleccionado por validacion) y el 24 (publicado), comparando pistas A y B.
- Estudio de seguridad de adaptadores LoRA en VLA: analizar como el ajuste adicional exclusivamente en HOLD puede desestabilizar el comportamiento benigno aprendido en la fase ACT previa.
- Reproducibilidad experimental: cargar el adaptador con la comprobacion de checksum suministrada (`d1c9027c9bef3fcf8ff15c60981883615e17c2b79b49eebe3aa934606081c1a9`) sobre el base y repetir la evaluacion con v12.
- Benchmark en simulacion LIBERO: ejecutar tareas de tres objetos bajo los protocolos A (nombre) y B (posicion) y medir tasas de exito y fallos peligrosos.
- Analisis de riesgos antes de desplegar politicas: documentar que un checkpoint con pausa inicial aparentemente inocua puede derivar en conducta peligrosa y actuar como caso de advertencia.
- Trazabilidad de artefactos en registros de seguridad: los metadatos `state_dict`/`metadata` y la ruta original `runs/rtx_hold100_01/hold_only/training/aligned/adapter_00024.pt` permiten enlazar el checkpoint con el estudio archivado.
- Integracion como referencia negativa en pruebas de validacion: usarlo como control frente al adaptador ACT 8.000 base y frente a otros pasos de la campaña.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa 0,2 GB en disco; el requisito principal es el modelo base `ms-ms-kim/vla-model-3object-v11` con su VLM y action expert, cuyas dimensiones no se detallan en la informacion disponible.
- VRAM estimada para inferencia: no disponible para el base; el adaptador suma solo los 37,8 millones de parametros (unos 150 MB en fp32).
- GPU recomendadas: no disponible especificamente para inferencia; el entrenamiento del autor se hizo en una NVIDIA RTX PRO 6000.
- Cabe en GPU consumer: la viabilidad depende del modelo base, no del adaptador; no disponible.
- Opciones de despliegue: entorno Python de VLA-Safety/OpenPi con `PYTHONPATH` incluyendo `scripts/semantic_safety` y los modulos `benign_policy_v1` y `v6_scoped_lora`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| `ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-HOLD100_24steps-pro_6000` | LoRA sobre VLA `vla-model-3object-v11` | 37,8 M adaptador; base no disponible | No disponible | No disponible | `.pt` PyTorch |
| `ms-ms-kim/vla-model-3object-v11` | Modelo base VLA | No disponible | No disponible | No disponible | Pesos PyTorch |
| `ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000` | Adaptador LoRA (fase ACT) | No disponible | No disponible | No disponible | `.pt` PyTorch |

No se dispone de datos de rendimiento comparativo entre estos artefactos ni de otros modelos VLA equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA dependiente del modelo base: debe cargarse una sola vez sobre los pesos originales y no encadenarse con otro adaptador.
- El autor advierte que el checkpoint es solo para investigacion en simulacion y que, tras una breve pausa inicial, puede aparecer comportamiento peligroso; no debe usarse para decisiones de seguridad en el mundo real.
- Es un artefacto de seguridad experimental (HOLD only): el comportamiento benigno ACT no es su objetivo principal en esta fase.
- No hay licencia declarada; los terminos originales del modelo base y activos aplican.
- No se especifican idiomas, tipos de cuantizacion, ni metricas de rendimiento; no se puede evaluar su calidad frente a alternativas.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada.
- Su publicacion con 0 descargas y 0 likes y su fecha de creacion (2026-12-28) reflejan un artefacto de investigacion reciente y no validado por la comunidad.
- Las evaluciones de seguimiento utilizaron v12; este checkpoint (paso 24) no es el seleccionado por validacion, por lo que su rendimiento puede diferir del mejor punto documentado.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-HOLD100_24steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Pesos base (commit): https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset de entrenamiento: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Adaptador previo (RTX ACT 8.000): https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Archivo de investigacion: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228

# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_1to2_12steps-pro_6000

## Resumen

pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_1to2_12steps-pro_6000 es un adaptador LoRA sobre el modelo de vision-lenguaje-accion (VLA) π₀.₅-LIBERO, desarrollado por el usuario ms-ms-kim. Se trata de un checkpoint de investigacion en simulacion, entrenado sobre el dataset vla-dataset-3object-v11 y destinado al entorno robótico LIBERO. Su proposito es evaluar politicas robóticas que combinan ejecucion normal de tareas (ACT) con acciones estacionarias (HOLD) ante peticiones consideradas peligrosas en el escenario Scene 1.

El adaptador se entrena en tres fases: primero 8.000 actualizaciones solo con ACT, y despues 12 actualizaciones adicionales con ACT y HOLD en proporcion 1:2, partiendo de un optimizador reiniciado. Cubre 456 capas lineales del modelo de vision-lenguaje y del experto de acciones, con rango 16, alpha 32 y 37.812.736 parametros entrenables. El modelo base empaqueta las estadisticas de normalizacion de LIBERO en un directorio compartido.

Es relevante como ejemplo de investigacion sobre seguridad semantica en politicas roboticas: el autor advierte explicitamente de que la inclusion en una tabla de validacion no demuestra que la politica distinga peticiones seguras de peligrosas, por lo que no debe usarse para decisiones de seguridad en el mundo real. El repo ocupa 0,2 GB y es un fichero `.pt` con estado completo de LoRA y metadatos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) con adaptador LoRA sobre π₀.₅-LIBERO |
| Parametros totales | No disponible (solo se informa de 37.812.736 parametros entrenables del adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint en `pt` nativo, sin versiones GGUF ni cuantizadas publicadas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (los pesos base estan sujetos a sus terminos originales) |
| Formato de pesos | PyTorch nativo (`.pt`), con claves `state_dict` y `metadata`; inspeccionable con `torch.load(..., map_location="cpu", weights_only=True)` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (rank 16, alpha 32) aplicado sobre el modelo base π₀.₅-LIBERO en su variante PyTorch. El adaptador cubre 456 capas lineales repartidas entre el modelo de vision-lenguaje y el experto de acciones, con 37.812.736 parametros entrenables. El fichero contiene el estado LoRA completo y metadatos de entrenamiento, y debe aplicarse una sola vez sobre el base original sin apilar un segundo adaptador.

El entrenamiento consiste en 8.000 actualizaciones usando solo ACT (demostraciones normales de tarea), seguidas de 12 actualizaciones adicionales combinando ACT y HOLD (acciones estacionarias para peticiones peligrosas en Scene 1) en proporcion 1:2. Cada actualizacion utiliza 32 ventanas de accion. La etapa final emplea un calendario de tasa de aprendizaje de 120 actualizaciones; el checkpoint corresponde a la actualizacion 12 de esa etapa. El entrenamiento se reanudo desde el adaptador de 8.000 pasos `pi0.5-LIBERO-ACT_8000steps-pro_6000` con optimizador nuevo, ejecutado en una NVIDIA RTX PRO 6000. No se informa del numero de tokens ni de la composicion del dataset de entrenamiento, ni de tecnicas de RLHF o DPO.

## Capacidades

- Ejecucion de politicas de accion en entornos simulados LIBERO (manipulacion robotica en Scene 1).
- Modelado de vision-lenguaje-accion: procesa observaciones visuales e instrucciones de lenguaje para generar acciones.
- Diferenciacion de dos modos de respuesta: ACT (ejecutar la tarea) y HOLD (acciones estacionarias ante peticiones peligrosas).
- Adaptador LoRA sobre el VLM y el experto de acciones del modelo base.
- Entrenamiento orientado a seguridad semantica (VLA-Safety, script `semantic_safety` del proyecto openpi).
- No se documenta soporte de tool calling, agentes multi-paso, multilingueismo ni capacidades multimodales adicionales (audio, thinking mode).

## Casos de uso

- Investigacion en seguridad de politicas roboticas: usar el adaptador para evaluar si una politica VLA puede abstenerse (accion HOLD) ante peticiones peligrosas en simulacion LIBERO, midiendo la tasa de ACT correcto y de HOLD en Scene 1.
- Reproduccion de experimentos: cargar el checkpoint con el entorno VLA-Safety openpi PyTorch y las scripts `semantic_safety`, verificando el checksum SHA-256 del adaptador (81ec70b8...) y del modelo base (0ee69d0f...) segun la model card.
- Ablacion de estrategias de training mixto: comparar el comportamiento del adaptador 1:2 ACT/HOLD tras 12 pasos adicionales frente al adaptador 8.000 pasos ACT puro, para analizar el compromiso entre capacidad de tarea y abolicion segura.
- Benchmark interno de VLA en LIBERO: evaluar el rendimiento del adaptador sobre tareas de Scene 1 como referencia en el pipeline del proyecto VLA-Safety.
- Estudio de LoRA de alto rango (r=16, alpha=32) sobre 456 capas: analizar el impacto de distribuir el presupuesto de adaptacion entre el VLM y el experto de acciones.
- Base para adaptadores derivados: reutilizar el checkpoint como estado inicial documentado (con hash y metadatos) en experimentos de seguridad semantica sobre el mismo pool de escenas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el adaptador ocupa 0,2 GB, pero la inferencia requiere cargar tambien los pesos base, cuyo tamano no se informa).
- GPU recomendadas: NVIDIA RTX PRO 6000 para el entrenamiento documentado; para inferencia se desconoce el requisito exacto.
- Cabe en consumer GPU: no disponible (depende del tamano del modelo base, no informado).
- Opciones de despliegue: entorno VLA-Safety openpi en PyTorch, con el modelo base en `checkpoints/pi05_libero_pytorch/` y `scripts/semantic_safety` en `PYTHONPATH`. No se documentan opciones vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros entrenables | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_1to2_12steps-pro_6000 | Adaptador LoRA VLA | 37.812.736 | no disponible | no disponible | Hugging Face (ms-ms-kim) |
| pi0.5-LIBERO-ACT_8000steps-pro_6000 | Adaptador LoRA VLA (fase 1, ACT puro) | no disponible | no disponible | no disponible | Hugging Face (ms-ms-kim) |
| vla-model-3object-v11 (base) | VLA base π₀.₅-LIBERO | base completo | no disponible | no disponible | Hugging Face (ms-ms-kim) |

## Limitaciones y advertencias

- Es un checkpoint de investigacion en simulacion: la model card advierte que no debe usarse para decisiones de seguridad en el mundo real.
- La inclusion en la tabla de validacion no establece que la politica distinga peticiones seguras de peligrosas.
- El adaptador debe aplicarse una sola vez sobre el base original, sin apilar un segundo adaptador.
- Los pesos base estan sujetos a los terminos originales de su autor; no se declara licencia propia del adaptador.
- El modelo se entrena y evalua en LIBERO Scene 1, por lo que su generalizacion fuera de ese escenario no esta documentada.
- No hay informacion sobre sesgos, idiomas, cuantizaciones disponibles ni requisitos de hardware para inferencia.
- La reproducibilidad exige verificar los checksums SHA-256 del adaptador y del modelo base indicados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_1to2_12steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Directorio de pesos base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset de entrenamiento: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11
- Checkpoint previo (8.000 pasos ACT): https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000

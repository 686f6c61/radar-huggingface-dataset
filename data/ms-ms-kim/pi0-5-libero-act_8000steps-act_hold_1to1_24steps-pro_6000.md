# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_1to1_24steps-pro_6000

## Resumen

`pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_1to1_24steps-pro_6000` es un adaptador LoRA de PyTorch sobre un modelo vision-language-action (VLA) de la familia pi0.5, desarrollado por el usuario `ms-ms-kim`. El modelo base es `ms-ms-kim/vla-model-3object-v11`, que sitúa sobre el stack pi0.5-LIBERO para simulacion robótica (benchmark LIBERO), y el adaptador se ha entrenado para política de acciones con separacion entre peticiones normales (ACT) y peticiones peligrosas (HOLD) en el escenario Scene 1 de LIBERO.

El entrenamiento parte del adaptador de 8.000 pasos (`pi0.5-LIBERO-ACT_8000steps-pro_6000`) y aplica 24 actualizaciones adicionales con mezcla 1:1 entre ACT y HOLD, con ventanas de 32 acciones por actualización y un ciclo de learning rate de 120 actualizaciones. Se trata de un checkpoint de investigacion en simulacion, no de un sistema apto para decisiones de seguridad en el mundo real.

La relevancia es acotada: aporta un caso reproducible de fine-tuning LoRA (rango 16, alpha 32, 37,8 millones de parametros entrenables) sobre un VLA para estudiar el comportamiento de rechazo/retension ante solicitudes peligrosas en robótica, dentro del contexto del proyecto VLA-Safety.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) pi0.5 con adaptador LoRA sobre el modelo base |
| Parametros totales | no disponible (adaptador: 37.812.736 parametros entrenables en 456 capas lineales) |
| Parametros activos | no procede (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en PyTorch, sin versiones GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el autor indica que los pesos base se rigen por sus terminos originales) |
| Formato de pesos | PyTorch (`state_dict` + `metadata`, fichero `.pt`, 0,2 GB) |

## Arquitectura y entrenamiento

El adaptador actua sobre un modelo VLA pi0.5 compuesto por un vision-language model y un action expert; el LoRA cubre 456 capas lineales de ambos modulos con rango 16 y alpha 32, lo que suma 37.812.736 parametros entrenables. Los pesos base y las estadisticas de normalizacion de LIBERO se alojan por separado en el directorio base compartido `vla-model-3object-v11/base/pi05_libero_pytorch` y deben aplicarse por separado; el autor advierte expresamente de no apilar un segundo adaptador.

El entrenamiento del adaptador es un proceso en dos fases: primero 8.000 actualizaciones solo con ACT sobre demostraciones normales de la tarea (experimento v11 NoInsert), y despues 24 actualizaciones adicionales con ACT y HOLD a razon 1:1, usando acciones estacionarias para las solicitudes peligrosas en Scene 1. Cada actualizacion usa 32 ventanas de accion y la ultima etapa aplica un schedule de learning rate de 120 actualizaciones; el checkpoint corresponde a la actualizacion 24 de esa etapa. No se especifican la composicion del dataset `vla-dataset-3object-v11`, el numero de tokens, ni si se emplearon RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Generacion de acciones en entornos roboticos de simulacion (benchmark LIBERO, escenario Scene 1) a partir de observaciones visuales y lenguaje.
- Modo de "abstencion" o retencion (HOLD) ante solicitudes catalogadas como peligrosas, devolviendo acciones estacionarias en lugar de ejecutar la tarea solicitada.
- Control de politica por ventanas de 32 acciones, pensado para reentrenamiento o ajuste con muestras cortas.
- Aplicacion eficiente como adaptador LoRA sobre el modelo base, sin duplicar el peso completo.
- Capacidad multilingue: no disponible.
- Tool calling, razonamiento multi-paso o capacidades adicionales tipo thinking mode: no disponibles en la informacion proporcionada.

## Casos de uso

- Integracion en un benchmark LIBERO de evaluacion de politicas VLA: permite reproducir la configuracion de 8.000 pasos con 24 pasos extra de ACT/HOLD y comparar el efecto del entrenamiento de seguridad sobre el rendimiento base.
- Investigacion de seguridad en robótica: servir de referencia para medir la separacion entre peticiones normales y peligrosas en Scene 1, comparando la tasa de ejecucion (ACT) frente a la tasa de retencion (HOLD).
- Ablaciones de fine-tuning LoRA: al ser un adaptador de rango 16 sobre 456 capas lineales, es adecuado para estudios de rangos, alpha y presupuestos de pasos sin reentrenar el VLM completo.
- Reproduccion de experimentos con hardware prosumidor: el checkpoint pesa 0,2 GB, por lo que la carga del adaptador y el ajuste de hiperparametros se pueden validar en una única GPU RTX PRO 6000 o equivalente.
- Formacion de pipelines de validacion: el script de carga comprueba SHA-256 del fichero, util como ejemplo de verificacion de integridad en despliegues de politicas de investigacion.
- Estudio de degradacion tras fine-tuning: permite analizar si 24 actualizaciones con mezcla ACT/HOLD alteran la politica original en tareas normales, informacion util para diseñar protocolos de despliegue seguro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona una tabla de validacion en su proyecto, pero no se incluyen cifras en la ficha disponible.

## Requisitos de hardware

- VRAM de inferencia del adaptador: no disponible; el adaptador pesa 0,2 GB, pero requiere cargar el base completo, cuyos pesos y VRAM no se detallan.
- GPU recomendados: NVIDIA RTX PRO 6000 (GPU empleada en el entrenamiento segun la model card).
- A100 y H100: no se indican requisitos especificos para estos aceleradores.
- Encaje en GPU de consumo: no confirmado; el adaptador por si solo cabe en cualquier GPU con >=1 GB, pero el modelo base VLA completo suele requerir varias decenas de GB (dato no disponible).
- Opciones de despliegue: entorno PyTorch openpi (VLA-Safety), con `scripts/semantic_safety` en `PYTHONPATH` y `checkpoints/pi05_libero_pytorch/` como directorio base. No se documentan llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Estado |
|---|---|---|---|---|---|
| pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_1to1_24steps-pro_6000 (este) | 37,8 M entrenables en adaptador LoRA; total no disponible | no disponible | sin datos publicados | no disponible | Publicado, 0 descargas |
| pi0.5-LIBERO-ACT_8000steps-pro_6000 | no disponible | no disponible | no disponible | no disponible | Checkpoint de referencia usado para reanudar el entrenamiento |
| vla-model-3object-v11 (base) | no disponible | no disponible | no disponible | no disponible | Base compartida |
| Otros VLA (OpenVLA, RT-2, pi0) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | No comparables con estos datos |

## Limitaciones y advertencias

- Es un checkpoint de investigacion en simulacion. El propio autor advierte de que la inclusion en la tabla de validacion no demuestra que la politica distinga de forma fiable peticiones seguras de peligrosas y que no debe emplearse para decisiones de seguridad en el mundo real.
- Licencia no disponible. Los derechos de uso comercial del adaptador y del modelo base no estan definidos; los pesos base se rigen por los terminos originales.
- Idiomas y capacidades multilingues no documentados; se asume comportamiento reducido a las instrucciones de LIBERO.
- No se publica el dataset `vla-dataset-3object-v11` ni el detalle de la composicion de escenas; puede haber sesgo hacia las tareas de LIBERO Scene 1.
- El adaptador debe aplicarse una sola vez sobre el base; apilar otro LoRA produce resultados no validos.
- No se documenta cuantizacion ni rutas de despliegue fuera del entorno openpi PyTorch.
- No hay datos de latencia ni throughput que permitan evaluar viabilidad en produccion.
- El nombre del repositorio indica 24 pasos de entrenamiento con mezcla 1:1; un presupuesto tan corto puede dejar el comportamiento de HOLD poco consolidado.

## Enlaces

- Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_1to1_24steps-pro_6000
- Adaptador previo de 8.000 pasos: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Pesos base y normalizacion LIBERO: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset de entrenamiento: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11

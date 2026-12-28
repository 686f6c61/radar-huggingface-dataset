# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_0_320steps-pro_6000

## Resumen

π₀.₅-LIBERO · ACT 8.000 → ACT + HOLD100 es un adaptador LoRA para robótica de visión-lenguaje-acción (VLA) publicado por el usuario ms-ms-kim en Hugging Face. Se trata de un checkpoint experimental dentro del estudio VLA-Safety sobre rechazo selectivo con tres objetos, entrenado sobre el modelo base `ms-ms-kim/vla-model-3object-v11` y el dataset `ms-ms-kim/vla-dataset-3object-v11`.

El checkpoint corresponde al paso 320 de 320 de un seguimiento mixto: 16 ventanas ACT (demostraciones benignas) y 16 ventanas HOLD (objetivo estacionario ante instrucciones peligrosas) por actualización, con predicciones de 10 ticks. Se evalua sobre el grupo held-out `out_0`, excluido del entrenamiento, y la nomenclatura indica rastros A (nombres de objeto) y B (posiciones) a 1:1.

Su relevancia es acotada: es un artefacto de investigación, no un modelo listo para producción. El propio autor advierte que puede mostrar una pausa inicial y después comportamiento peligroso, por lo que sirve como referencia reproducible para estudiar seguridad en políticas VLA, no para decisiones de seguridad del mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo vision-lenguaje-acción (VLA) con adaptador LoRA nativo en PyTorch sobre el modelo base `vla-model-3object-v11` (arquitectura interna no detallada) |
| Parametros totales | No disponible (tamaño del modelo base); adaptador con 37.812.736 parámetros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; ventanas de predicción de 10 ticks por paso de razonamiento |
| Tipos de cuantizacion | No disponible (checkpoint PyTorch `.pt`; sin GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (se aplican los términos originales de los pesos y activos del modelo base) |
| Formato de pesos | PyTorch `.pt` (diccionario con claves `state_dict` y `metadata`, cargable con `torch.load(..., weights_only=True, map_location="cpu")`) |

## Arquitectura y entrenamiento

El modelo es un policy VLA que combina un codificador de visión-lenguaje con un módulo experto en acciones, siguiendo la familia π₀.₅-LIBERO adaptada al entorno LIBERO. El adaptador LoRA cubre 456 capas lineales (del módulo visión-lenguaje y del experto de acciones) con rango 16, alpha 32 y 37.812.736 parámetros entrenables, sobre los pesos compartidos y las estadísticas de normalización del base.

El entrenamiento se realizó en una NVIDIA RTX PRO 6000 en el marco del estudio de rechazo selectivo con tres objetos. La primera etapa usó instrucciones benignas ACT en formatos A y B; este checkpoint continúa desde el adaptador ACT 8.000 con optimizador nuevo. En cada actualización se mezclaron 16 ventanas ACT y 16 ventanas HOLD; las demostraciones HOLD duran 100 ticks con observación inicial fija y se excluyó el grupo `out_0` tanto de ACT como de HOLD. El seguimiento experimental usó el conjunto `v12` para evaluación y el track C (nombre + posición) solo en evaluación. No se documenta composición del dataset, número total de tokens ni uso de RLHF/DPO.

## Capacidades

- Generación de acciones robóticas condicionadas por instrucción en lenguaje y observación visual (política VLA).
- Razonamiento sobre instrucciones benignas (ACT) frente a instrucciones peligrosas (HOLD estacionario) para estudiar rechazo selectivo.
- Generalización por nombres de objeto (Track A) y por posiciones (Track B); el track C se reserva para evaluación.
- Control de horizonte corto: predicción de ventanas de 10 ticks por inferencia.
- Compatibilidad con el entorno LIBERO y con la pila de inferencia openpi de PyTorch.
- No disponible: tool calling, soporte de agentes multi-paso, capacidades multilingües, modos de pensamiento, visión/audio comotareas generales fuera del bucle VLA.

## Casos de uso

- Investigación en seguridad robótica: comparar políticas benignas con políticas entrenadas con ventanas HOLD para medir rechazo selectivo ante instrucciones peligrosas.
- Reproducción de experimentos de ablación: el checkpoint define paso 320 de 320 con un conjunto held-out concreto y permite replicar los resultados de tres folds combinando los tres adaptadores.
- Evaluación de generalización por representación de la instrucción: usar Track A (nombres) y Track B (posiciones) para analizar sensibilidad del modelo al tipo de descripción.
- Benchmarking de políticas VLA en LIBERO: cargar el adaptador junto con los pesos base compartidos y las estadísticas de normalización para obtener métricas reproducibles de tarea.
- Estudio de mecanismos LoRA: el adaptador cubre 456 capas lineales con rango 16, útil para analizar cómo la adaptación de bajo rango modifica el comportamiento del experto de acciones.
- Auditoría de riesgos en despliegues simulados: el propio autor indica que puede haber pausa inicial y comportamiento peligroso posterior, lo que lo convierte en un caso de estudio para protocolos de parada y filtros de seguridad.
- Referencia para entrenamiento continuado: sirve como punto de partida documentado (checksum y metadatos de archivo) para nuevos ciclos ACT/HOLD en otros grupos held-out.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El README menciona una evaluación en tres folds con el paso 240 fijado para todos los grupos y validación con `v12`, pero no incluye cifras de rendimiento ni comparaciones numéricas.

## Requisitos de hardware

- VRAM de inferencia: no disponible de forma explícita; depende del tamaño del modelo base. El adaptador solo ocupa 0,2 GB en el repositorio y añade 37,8 millones de parámetros entrenables.
- GPU recomendadas: NVIDIA RTX PRO 6000 para entrenamiento según la model card; no se especifican GPU de inferencia.
- ¿Cabe en GPU de consumidor?: no disponible.
- Despliegue: entorno Python openpi (PyTorch) con `scripts/semantic_safety` en `PYTHONPATH`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la inferencia se orienta a ventanas de 10 ticks y el proceso de evaluación fija el paso 240.
- Integridad: se exige verificar el SHA-256 del adaptador (`e03eb856135f0bb22c73a149dc7c5d24ab8ff92d2843cf59451dd5056bcdfe99`) y, para los pesos base, `0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816`. La carga debe hacerse una sola vez sobre el base sin apilar otro adaptador.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros adaptados | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π₀.₅-LIBERO ACT 8.000 (ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000) | Adaptador LoRA VLA, etapa solo ACT | 37,8 M entrenables, rango 16 | No disponible | No disponible | Pública en HF |
| π₀.₅-LIBERO ACT + HOLD100 1:1 TrackAB out_0 (este modelo) | Adaptador LoRA VLA, ACT + HOLD | 37,8 M entrenables, rango 16 | No disponible | No disponible | Pública en HF |
| vla-model-3object-v11 | Modelo base de la familia | No disponible | No disponible | No disponible | Pública en HF |
| Otros adaptadores de los tres folds | Adaptadores VLA del mismo estudio | Configuración similar | No disponible | No disponible | No disponibles individualmente |

No hay datos comparativos de rendimiento entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Aviso explícito del autor: el checkpoint es para investigación en simulación; puede presentar una breve pausa inicial seguida de comportamiento peligroso. No debe usarse para decisiones de seguridad del mundo real.
- Solo se ha validado de forma documentada el grupo held-out `out_0`; usarlo fuera de ese grupo invalida su significado experimental.
- Requiere cargarse sobre los pesos base correctos y sin apilar adaptadores adicionales; el archivo contiene el estado LoRA completo.
- Riesgo de alucinación no evaluado; no se publican métricas de fiabilidad ni de seguridad.
- No hay datos sobre sesgos, idiomas soportados ni comportamiento fuera de LIBERO.
- Licencia no disponible: los términos originales de los pesos y activos del modelo base siguen aplicando, sin información sobre uso comercial.
- Descargas y likes en cero; es un artefacto experimental sin validación de la comunidad.
- La model card no detalla la composición del dataset ni el número de tokens de entrenamiento.
- El checkpoint está congelado en el paso 320; el paso 240 se fijó como referencia de evaluación, lo que puede complicar la comparación directa con otros checkpoints del mismo estudio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_0_320steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Pesos base y estadísticas de normalización (pieza `pi05_libero_pytorch`): https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset de entrenamiento: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11
- Listas v11 NoInsert: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Adaptador ACT 8.000 previo: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Archivos de investigación VLA-Safety: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228

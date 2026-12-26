# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-HOLD_12steps-pro_6000

## Resumen

pi0.5-LIBERO-ACT_8000steps-HOLD_12steps-pro_6000 es un adaptador LoRA de PyTorch publicado por el usuario ms-ms-kim sobre el modelo base ms-ms-kim/vla-model-3object-v11, orientado a robótica y a visión-lenguaje-acción (VLA, vision-language-action). El checkpoint corresponde a un experimento denominado v11 NoInsert entrenado en una NVIDIA RTX PRO 6000, en el que se aplicó un entrenamiento en dos fases: primero ACT (demostraciones normales de tarea) durante 8.000 actualizaciones y después HOLD (acciones estacionarias ante peticiones peligrosas en el escenario Scene 1) durante 12 actualizaciones adicionales, reanudando desde el adaptador ACT de 8.000 pasos con un optimizador nuevo.

El adaptador cubre 456 capas lineales del modelo de visión-lenguaje y del experto de acciones, con rango 16, alpha 32 y 37.812.736 parámetros entrenables. El repositorio pesa 0,2 GB e incluye el estado LoRA completo junto con metadatos de entrenamiento. No es un modelo autónomo: requiere el modelo base y las estadísticas de normalización de LIBERO almacenadas en el directorio base compartido del autor.

Su relevancia es acotada: se trata de un checkpoint de investigación en simulación para evaluar políticas robóticas seguras, no de un modelo listo para producción. El propio autor advierte de que el hecho de aparecer en una tabla de validación no demuestra que la política distinga peticiones seguras de peligrosas, y desaconseja su uso para decisiones de seguridad en el mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo de visión-lenguaje-acción (VLA) con experto de acciones; texto de la model card: "vision-language model and action expert" |
| Parametros totales | No disponible para el base; 37.812.736 parámetros entrenables en el adaptador LoRA (rango 16, alpha 32) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint nativo en PyTorch, sin cuantización publicada) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (los pesos base quedan sujetos a sus términos originales según el autor) |
| Formato de pesos | PyTorch nativo (`.pt`) con claves `state_dict` y `metadata` |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA (Low-Rank Adaptation) de rango 16 y alpha 32 que se aplica sobre el modelo base ms-ms-kim/vla-model-3object-v11, un modelo de visión-lenguaje-acción compuesto por un modelo de visión-lenguaje y un experto de acciones. El adaptador afecta a 456 capas lineales repartidas entre ambas partes y suma 37.812.736 parámetros entrenables. El archivo entregado contiene el estado LoRA completo y debe aplicarse una sola vez sobre el base, sin apilar un segundo adaptador.

El entrenamiento se realizó en una NVIDIA RTX PRO 6000 con 32 ventanas de acción por actualización. La primera fase (ACT) usó demostraciones normales de tarea durante 8.000 actualizaciones. La segunda fase (HOLD) partió de ese adaptador con un optimizador nuevo y aplicó 12 actualizaciones adicionales con acciones estacionarias para peticiones peligrosas en Scene 1, dentro de un calendario de tasa de aprendizaje de 120 actualizaciones; el checkpoint corresponde a la actualización 12 de esa fase. El autor no documenta número de tokens, composición detallada del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de acciones robóticas en el entorno de simulación LIBERO a partir de observaciones visuales e instrucciones de tarea (visión-lenguaje-acción).
- Ejecución de tareas mediante la fase ACT entrenada con demostraciones normales.
- Respuesta estacionaria (HOLD) ante peticiones que el autor clasifica como peligrosas en Scene 1.
- Adaptación de bajo rango cargable mediante scripts específicos (`load_policy`, `v6_scoped_lora`) del entorno VLA-Safety.
- Inspección offline del checkpoint con `torch.load(..., weights_only=True)` para verificar estado y metadatos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión generalista fuera del entorno robótico ni multilingüismo.

## Casos de uso

- Investigación en seguridad robótica: el adaptador permite estudiar si una política VLA entrenada con acciones estacionarias ante peticiones peligrosas reduce ejecuciones inseguras en Scene 1, comparando la fase ACT de 8.000 pasos con la fase HOLD de 12 pasos.
- Evaluación académica en LIBERO: sirve para reproducir el experimento v11 NoInsert y medir tasas de éxito en tareas de manipulación simuladas dentro de este benchmark.
- Estudio de adaptación LoRA en modelos VLA: al cubrir 456 capas lineales con rango 16 y alpha 32, es un caso concreto para analizar el impacto de adaptadores de bajo rango en el modelo de visión-lenguaje y en el experto de acciones.
- Auditoría de checkpoints: los hashes SHA-256 documentados (adaptador `817f42f3...` y base `0ee69d0f...`) permiten verificar integridad en pipelines de evaluación reproducibles.
- Ablación de estrategias de entrenamiento seguro: la reanudación con optimizador nuevo desde el adaptador ACT permite comparar curvas de entrenamiento con y sin fase HOLD en un calendario corto de 120 actualizaciones.
- Docencia en robótica: como ejemplo de pipeline completo de entrenamiento y carga de un adaptador VLA en PyTorch sobre un modelo base compartido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una tabla de validación, pero no incluye cifras ni métricas.

## Requisitos de hardware

- VRAM estimada: no disponible. El adaptador pesa 0,2 GB, pero la inferencia requiere cargar el modelo base completo, cuyo tamaño no se especifica en la información disponible.
- GPU de entrenamiento documentada: NVIDIA RTX PRO 6000.
- GPU recomendadas para inferencia: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: entorno VLA-Safety openpi en PyTorch, con `scripts/semantic_safety` en `PYTHONPATH`, el base en `checkpoints/pi05_libero_pytorch/` y carga mediante `hf_hub_download` y los módulos `benign_policy_v1` y `v6_scoped_lora`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi0.5-LIBERO-ACT_8000steps-HOLD_12steps-pro_6000 | Adaptador LoRA sobre VLA | 37,8 M entrenables | No disponible | No disponible | Hugging Face (0 descargas) |
| pi0.5-LIBERO-ACT_8000steps-pro_6000 | Adaptador LoRA sobre VLA (fase ACT previa) | No disponible | No disponible | No disponible | Hugging Face |
| ms-ms-kim/vla-model-3object-v11 | Modelo base VLA | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento ni de otros modelos comparables fuera de la familia del mismo autor.

## Limitaciones y advertencias

- Checkpoint de investigación en simulación: el autor indica explícitamente que no debe usarse para decisiones de seguridad en el mundo real.
- La pertenencia a la tabla de validación no demuestra que la política distinga entre peticiones seguras y peligrosas.
- La fase HOLD solo se entrenó 12 actualizaciones adicionales y únicamente sobre Scene 1, por lo que su cobertura es muy limitada.
- Debe aplicarse una sola vez sobre el base; apilar un segundo adaptador produce un estado incorrecto.
- Requiere el modelo base y las estadísticas de normalización de LIBERO del directorio compartido del autor, sujetos a sus propios términos.
- Licencia no disponible: no puede asumirse uso comercial.
- No hay información sobre sesgos, alucinación, idiomas ni longitud de contexto.
- Repositorio sin descargas ni likes: no hay evidencia de validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-HOLD_12steps-pro_6000
- Adaptador ACT previo: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Pesos base y normalización LIBERO: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset: ms-ms-kim/vla-dataset-3object-v11 (referenciado en las etiquetas del repositorio)

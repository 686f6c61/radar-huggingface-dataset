# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_1to1_120steps-pro_6000

## Resumen

pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_1to1_120steps-pro_6000 es un adaptador LoRA en PyTorch para el modelo vision-language-action π₀.₅-LIBERO, entrenado por el usuario ms-ms-kim sobre el modelo base vla-model-3object-v11. El checkpoint corresponde a la tercera etapa de un experimento de seguridad semántica ("v11 NoInsert") realizado en una NVIDIA RTX PRO 6000: tras 8.000 actualizaciones de entrenamiento con demostraciones normales (ACT), se continuó durante 120 actualizaciones adicionales con una mezcla 1:1 de acciones de tarea (ACT) y acciones estacionarias (HOLD) para peticiones peligrosas.

El adaptador cubre 456 capas lineales del modelo vision-language y del experto en acciones, con rango 16, alpha 32 y 37.812.736 parámetros entrenables. Se distribuye como estado LoRA completo en un fichero `.pt` de aproximadamente 0,2 GB y debe aplicarse una sola vez sobre el modelo base original, sin apilar un segundo adaptador.

Es relevante como artefacto de investigación en robótica segura en simulación (banco LIBERO), pero no constituye una política validada para decisiones de seguridad en el mundo real. La model card advierte explícitamente que su inclusión en una tabla de validación no demuestra que el modelo distinga peticiones seguras de peticiones peligrosas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (π₀.₅-LIBERO) con experto en acciones; adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (el adaptador contiene 37.812.736 parametros entrenables) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en precision nativa PyTorch) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible; el modelo base queda sujeto a sus terminos originales |
| Formato de pesos | PyTorch (`.pt`) con claves `state_dict` y `metadata`; carga con `torch.load(..., weights_only=True)` |
| Rango LoRA | 16 (alpha 32) |
| Capas cubiertas por el adaptador | 456 capas lineales (modelo vision-language y experto en acciones) |
| Tamano del repositorio | 0,2 GB |
| Modelo base | ms-ms-kim/vla-model-3object-v11 |
| Dataset de entrenamiento | ms-ms-kim/vla-dataset-3object-v11 |
| Version de actualizacion | Actualizacion 120 de la etapa final (120 actualizaciones con programacion de learning rate) |

## Arquitectura y entrenamiento

El modelo base es π₀.₅-LIBERO, un modelo vision-language-action (VLA) que combina un modelo vision-language con un experto en acciones para predecir acciones de robot a partir de observaciones visuales y de instrucciones en lenguaje natural. Sobre esta base se entrena un adaptador LoRA de rango 16 y alpha 32 que afecta a 456 capas lineales repartidas entre el modelo vision-language y el experto en acciones, sumando 37.812.736 parámetros entrenables.

El proceso de entrenamiento se realizó en tres fases sobre una NVIDIA RTX PRO 6000. Primero, 8.000 actualizaciones con demostraciones normales de tarea (ACT). Después, 120 actualizaciones adicionales con una mezcla 1:1 de ACT (demostraciones normales) y HOLD (acciones estacionarias) para peticiones peligrosas en el escenario Scene 1. Cada actualización emplea 32 ventanas de acción y la última etapa usa una programación de learning rate de 120 actualizaciones. El entrenamiento se reanudó desde el adaptador de 8.000 pasos con un optimizador nuevo. El checkpoint distribuido corresponde a la actualización 120 de esa etapa final.

No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni la existencia de etapas de RLHF o DPO. La card indica que el adaptador debe aplicarse una única vez sobre el modelo base original, sin apilar un segundo adaptador.

## Capacidades

- Generación de acciones de robot a partir de observaciones visuales e instrucciones de tarea en entornos simulados del banco LIBERO.
- Control de políticas en simulación robótica (Scene 1 del dataset v11), con entrenamiento específico para combinar acciones de tarea (ACT) y acciones estacionarias (HOLD).
- Adaptación LoRA sobre un VLA preexistente: el adaptador modifica 456 capas lineales del modelo base sin alterar sus pesos originales.
- Ejecución de ventanas de acción: cada actualización de entrenamiento usa 32 ventanas de acción, lo que refleja el formato de salida de la política.
- No se dispone de información sobre soporte de tool calling, función calling, agentes multi-paso, capacidades multilingües, modo de razonamiento extendido (etiquetas think), visión general fuera de la robótica, audio u otras capacidades especiales.

## Casos de uso

- Investigación en seguridad semántica en robótica simulada: el checkpoint permite reproducir el experimento "v11 NoInsert" y comparar políticas ACT puras frente a políticas ACT+HOLD en peticiones consideradas peligrosas dentro de Scene 1.
- Evaluación de adaptadores LoRA sobre modelos VLA: sirve como referencia reproducible de un adaptador de rango 16 sobre 456 capas lineales, con metadatos de entrenamiento incluidos en el fichero.
- Reentrenamiento y ajuste fino sobre LIBERO: al cargar el adaptador sobre el modelo base y el entorno VLA-Safety openpi, se puede continuar el entrenamiento o ajustar hiperparámetros para nuevos escenarios de Scene 1.
- Análisis de compromiso entre tareas: la mezcla 1:1 de ACT y HOLD permite estudiar cómo afecta la inclusión de acciones estacionarias al rendimiento en tareas normales de manipulación.
- Validación de reproducibilidad de checkpoints: el fichero incluye SHA-256 del adaptador y del modelo base, lo que permite verificar integridad en pipelines de investigación.
- Docencia y formación en VLA: el tamaño reducido del repositorio (0,2 GB) y la presencia de metadatos de entrenamiento facilitan su uso como ejemplo práctico en cursos sobre políticas robóticas con LoRA.
- No es adecuado para despliegue en producción robótica real: la propia card lo restringe a simulación y advierte contra su uso en decisiones de seguridad del mundo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa. El adaptador pesa 0,2 GB, pero la inferencia requiere cargar el modelo base π₀.₅-LIBERO completo, cuyos requisitos de memoria no se detallan en la información proporcionada.
- GPU de entrenamiento utilizada: NVIDIA RTX PRO 6000 (según la model card).
- GPU recomendadas para inferencia: no disponibles. Al tratarse de un VLA que carga el modelo base y un experto en acciones, se recomienda una GPU con memoria suficiente para el modelo base completo; no se especifican cifras.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: entorno PyTorch VLA-Safety openpi del proyecto, con `scripts/semantic_safety` en `PYTHONPATH` y el modelo base en `checkpoints/pi05_libero_pytorch/`. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El propio autor referencia otro checkpoint relacionado, el adaptador de 8.000 pasos (`ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000`), que constituye el punto de partida del entrenamiento. No hay datos de rendimiento ni de parámetros para comparar ambos.

| Modelo | Parametros del adaptador | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi0.5-LIBERO-ACT (8.000 pasos) | No disponible | No disponible | No disponible | No disponible | Hugging Face (ms-ms-kim) |
| pi0.5-LIBERO ACT+HOLD 1:1 (120 pasos) | 37.812.736 entrenables en LoRA | No disponible | No disponible | No disponible | Hugging Face (ms-ms-kim) |
| Otros VLA de robotica simulada | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La model card indica explícitamente que el checkpoint es de investigación en simulación y que no debe usarse para decisiones de seguridad en el mundo real.
- La inclusión del modelo en tablas de validación no demuestra que la política distinga peticiones seguras de peticiones peligrosas.
- El adaptador debe aplicarse una única vez sobre el modelo base original; apilar un segundo adaptador no está soportado.
- Los pesos base están sujetos a sus términos originales, que no se detallan en la información disponible.
- No hay información sobre sesgos, riesgo de alucinación fuera del dominio de LIBERO, cobertura de idiomas ni restricciones adicionales de licencia comercial.
- El estado del adaptador está ligado a una semilla, un optimizador y una programación de learning rate concretos; reproducir el resultado requiere las herramientas y el entorno VLA-Safety openpi referenciados por el autor.
- Dependencias de código notablemente específicas: carga mediante `benign_policy_v1.load_policy` y `v6_scoped_lora.load`, con verificación SHA-256 del fichero.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que refleja una adopción inexistente y una validación externa limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_1to1_120steps-pro_6000
- Adaptador previo de 8.000 pasos: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Pesos base y estadísticas de normalización LIBERO (directorio del modelo base): https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset: ms-ms-kim/vla-dataset-3object-v11 (referenciado en la model card; no se ha encontrado URL directa en la información proporcionada)

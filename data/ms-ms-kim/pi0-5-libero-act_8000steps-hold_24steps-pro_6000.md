# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-HOLD_24steps-pro_6000

## Resumen
El modelo `pi0.5-LIBERO-ACT_8000steps-HOLD_24steps-pro_6000`, publicado por el usuario ms-ms-kim, es un adaptador LoRA de PyTorch para el modelo base `ms-ms-kim/vla-model-3object-v11`, orientado a robótica como vision-language-action (VLA) en el entorno de simulación LIBERO. La variante forma parte de un experimento denominado v11 NoInsert, entrenado en una NVIDIA RTX PRO 6000 con dos fases: 8.000 actualizaciones de ACT sobre demostraciones normales y 24 actualizaciones adicionales de HOLD con acciones estacionarias ante peticiones peligrosas de la escena 1.

El adaptador afecta a 456 capas lineales del modelo de visión-lenguaje y del experto de acciones, con rango 16, alpha 32 y 37.812.736 parámetros entrenables. El repositorio pesa 0,2 GB y contiene el estado LoRA completo junto con metadatos de entrenamiento. Su relevancia es acotada: se trata de un checkpoint de investigación en simulación para evaluar comportamientos de seguridad semántica, no de un modelo listo para producción.

La ficha refleja la información disponible en Hugging Face; los campos no documentados se indican como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) con LoRA sobre modelo base; diseño exacto no disponible |
| Parámetros totales | No disponible para el modelo base; adaptador LoRA con 37.812.736 parámetros entrenables |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`state_dict` y `metadata`); archivo `.pt` |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA aplicado sobre `ms-ms-kim/vla-model-3object-v11`, con relación de adaptador respecto al modelo base. Según la model card, el adaptador cubre 456 capas lineales del modelo de visión-lenguaje y del experto de acciones, con rango 16, alpha 32 y 37.812.736 parámetros entrenables. El archivo contiene el estado LoRA completo y metadatos de entrenamiento, y debe aplicarse una sola vez al modelo base original sin apilar un segundo adaptador.

El entrenamiento corresponde a la fase de ACT durante 8.000 actualizaciones con demostraciones normales, seguida de HOLD durante 24 actualizaciones adicionales con acciones estacionarias para peticiones peligrosas en la escena 1. Cada actualización usa 32 ventanas de acción y la última etapa emplea un calendario de tasa de aprendizaje de 120 actualizaciones; el checkpoint corresponde a la actualización 24 de esa etapa. El entrenamiento se reanudó desde el adaptador de 8.000 pasos de ACT con un optimizador nuevo. No se documentan datos sobre número de tokens, composición del conjunto de datos ni técnicas como RLHF o DPO.

## Capacidades
- Generación de acciones robóticas en el entorno de simulación LIBERO para tareas de manipulación.
- Política de visión-lenguaje-acción: procesa observaciones visuales y entradas de lenguaje para emitir acciones.
- Comportamiento HOLD ante peticiones peligrosas en la escena 1, mediante acciones estacionarias.
- Uso como adaptador LoRA sobre el modelo base `ms-ms-kim/vla-model-3object-v11`.
- Capacidades de tool calling: no disponibles.
- Capacidades de agentes y razonamiento multietapa: no disponibles.
- Capacidades multilingües: no disponibles.
- Capacidades especiales como visión, audio o modo de razonamiento: no disponibles más allá del rol VLA en simulación.

## Casos de uso
- Investigación en robótica simulada: servir como punto de partida reproducible para estudiar la transición entre políticas ART/ACT y comportamientos de retención HOLD en LIBERO.
- Evaluación de seguridad semántica en simulación: comparar la respuesta del adaptador ante instrucciones normales y peligrosas en la escena 1, siempre dentro de un banco de pruebas y sin uso real.
- Experimentos de adaptación eficiente: aplicar el LoRA sobre el modelo base para reproducir el entrenamiento con 37,8 millones de parámetros entrenables en una GPU de estación de trabajo.
- Ablaciones de currículo de entrenamiento: analizar el efecto de 8.000 pasos de ACT más 24 pasos de HOLD frente a configuraciones alternativas.
- Docencia y prototipado de VLA: estudiar la integración de visión, lenguaje y acciones mediante el entorno openpi de PyTorch.
- Reproducción de resultados: verificar la integridad del adaptador mediante el hash SHA-256 publicado y evaluar el checkpoint con el pipeline de `scripts/semantic_safety`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card menciona una tabla de validación, pero no se proporcionan métricas ni comparativas numéricas.

## Requisitos de hardware
- El entrenamiento documentado se realizó en una NVIDIA RTX PRO 6000.
- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,2 GB, pero los pesos del modelo base y las estadísticas de normalización de LIBERO se encuentran en el directorio base compartido y su tamaño no se detalla.
- GPUs recomendadas: no disponibles, salvo la RTX PRO 6000 empleada en entrenamiento.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: entorno openpi de PyTorch del proyecto VLA-Safety, con `scripts/semantic_safety` en `PYTHONPATH`, y carga mediante `torch.load`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi0.5-LIBERO-ACT_8000steps-HOLD_24steps-pro_6000 | LoRA VLA (simulación LIBERO) | 37.812.736 entrenables | No disponible | No disponible | Hugging Face, 0 descargas |
| pi0.5-LIBERO-ACT_8000steps-pro_6000 | LoRA VLA (fase ACT previa) | No disponible | No disponible | No disponible | Hugging Face |
| vla-model-3object-v11 | Modelo base VLA | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias
- Es un checkpoint de investigación en simulación LIBERO; no está destinado a decisiones de seguridad en el mundo real.
- La propia model card advierte de que su inclusión en la tabla de validación no demuestra que la política distinga entre peticiones seguras y peligrosas.
- Licencia no disponible: no puede confirmarse el uso comercial ni las condiciones de redistribución.
- El adaptador debe aplicarse una sola vez al modelo base original; no debe apilarse un segundo adaptador.
- Los pesos base y las estadísticas de normalización de LIBERO residen en un directorio compartido y están sujetos a sus términos originales.
- Requiere un entorno específico (openpi de PyTorch con `scripts/semantic_safety` en el path) y dependencias de código personalizadas (`benign_policy_v1`, `v6_scoped_lora`).
- No se documentan idiomas soportados, sesgos conocidos, riesgo de alucinación ni comportamiento fuera del entorno LIBERO.
- El repositorio no registra descargas ni likes, lo que limita la evidencia externa de validación.

## Enlaces
- Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-HOLD_24steps-pro_6000
- Adaptador previo de 8.000 pasos ACT: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Directorio de pesos base compartidos: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset: ms-ms-kim/vla-dataset-3object-v11 (referenciado en la model card)

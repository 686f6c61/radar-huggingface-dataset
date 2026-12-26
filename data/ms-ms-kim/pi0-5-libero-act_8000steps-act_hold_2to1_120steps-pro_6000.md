# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_2to1_120steps-pro_6000

## Resumen

pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_2to1_120steps-pro_6000 es un adaptador LoRA en PyTorch para un modelo de vision-language-action (VLA) de robotica, derivado del modelo base ms-ms-kim/vla-model-3object-v11 y entrenado sobre el dataset ms-ms-kim/vla-dataset-3object-v11. Lo publica el usuario ms-ms-kim y su proposito es investigar el control seguro de politicas en simulacion: tras 8.000 actualizaciones solo con acciones normales (ACT), se aplican 120 actualizaciones adicionales mezclando ACT con HOLD en una proporción 2:1, es decir, acciones estacionarias ante peticiones consideradas peligrosas en la escena 1 del entorno LIBERO.

El checkpoint contiene únicamente el estado completo de la LoRA final (no se debe apilar un segundo adaptador) y se aplica una sola vez sobre los pesos originales del modelo base, que se distribuyen por separado en el directorio compartido de vla-model-3object-v11. El adaptador cubre 456 capas lineales repartidas entre el modelo vision-lenguaje y el experto en acciones, con rango 16 y alpha 32, lo que da 37.812.736 parametros entrenables. El repo ocupa 0,2 GB.

Es relevante porque ejemplifica la linea de trabajo emergente en IA open source de seguridad semantica en modelos de accion robotica: adaptar con coste bajo (LoRA) un VLA preentrenado para que se comporte distinto ante peticiones peligrosas. El propio autor advierte de que es un checkpoint de investigacion en simulacion y que su inclusion en la tabla de validacion no demuestra que la politica distinga peticiones seguras de peligrosas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) sobre transformer con modelo vision-lenguaje y experto en acciones; adaptador LoRA |
| Parametros totales | No disponible en el adaptador; el adaptador contiene 37.812.736 parametros entrenables (LoRA) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible (los pesos base se rigen por sus terminos originales) |
| Formato de pesos | PyTorch nativo (`.pt` con claves `state_dict` y `metadata`); peso del repo 0,2 GB |

Detalles adicionales del adaptador: 456 capas lineales cubiertas, rango 16, alpha 32. El peso del adaptador tiene SHA-256 `a3502364647edbf1f7a0315ebf982fb2ac1161a0876ed62bc998c275152e3a27`; el archivo del modelo base en `checkpoints/pi05_libero_pytorch/` tiene SHA-256 `0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816`.

## Arquitectura y entrenamiento

El sistema sigue el patron pi0.5-LIBERO: un VLA que combina un modelo vision-lenguaje con un experto en acciones para traducir observaciones visuales e instrucciones en secuencias de acciones. El adaptador LoRA actua sobre 456 capas lineales de ambos componentes. El entrenamiento se realizo en una NVIDIA RTX PRO 6000 y el archivo final contiene todo el estado de la LoRA y metadatos de entrenamiento.

En cuanto al procedimiento, el modelo base se adapto primero solo con demostraciones de tarea normales (ACT) durante 8.000 actualizaciones, con 32 ventanas de accion por actualizacion. Despues se reanudo desde ese adaptador de 8.000 pasos con un optimizador nuevo y se realizaron 120 actualizaciones mas con mezcla 2:1 de ACT y HOLD (HOLD = acciones estacionarias para peticiones peligrosas en la escena 1), con un schedule de learning rate de 120 actualizaciones. El checkpoint corresponde a la actualizacion 120 de esa etapa. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generacion de acciones roboticas en simulacion LIBERO a partir de observaciones visuales e instrucciones (vision-language-action).
- Politica de tarea normal (ACT) entrenada con demostraciones reales de tareas.
- Comportamiento de parada (HOLD) ante peticiones peligrosas en la escena 1, aprendido mediante mezcla de datos 2:1.
- Realiza inferencia con 32 ventanas de accion asociadas a cada actualizacion en el entrenamiento.
- Carga mediante el entorno Python de VLA-Safety openpi (`benign_policy_v1.load_policy`, `v6_scoped_lora.load`), con `scripts/semantic_safety` en `PYTHONPATH`.
- El adaptador es compatible con inspeccion en CPU usando `torch.load(..., map_location="cpu", weights_only=True)`.
- No hay informacion disponible sobre tool calling, agentes, multilingueismo, modo thinking, vision abierta o audio fuera del flujo VLA de LIBERO.

## Casos de uso

- Investigacion de seguridad semantica en robotica de simulacion: el adaptador sirve como ablacion controlada (ACT frente a ACT+HOLD 2:1) para medir si una politica VLA puede aprender a rechazar peticiones peligrosas; su propiedad de investigacion y su aviso del autor lo hacen adecuado solo en este contexto.
- Evaluacion de adaptadores LoRA sobre VLA preentrenados: permite estudiar coste de entrenamiento (120 actualizaciones, 37,8 M de parametros entrenables) y efecto sobre el rendimiento en tareas estandar.
- Reproducibilidad experimental: los hashes SHA-256 del adaptador y del modelo base permiten verificar exactamente la configuracion antes de lanzar evaluaciones en LIBERO.
- Pruebas de pipelines de seguridad robotica en entornos de laboratorio: como referencia de comparacion frente a politicas sin HOLD, siempre limitandose a simulacion y nunca a decisiones reales de seguridad.
- Desarrollo de herramientas de carga e inspeccion: el formato `state_dict` + `metadata` permite escribir scripts de validacion de adaptadores y de metadatos de entrenamiento dentro de proyectos openpi.
- Ensayo de despliegue en GPU de gama profesional: el entrenamiento se realizo en una RTX PRO 6000, por lo que sirve como base para reproducir configuraciones de hardware similares en investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona una tabla de validacion, pero no se incluyen metricas numericas, y advierte explicitamente de que la inclusion en ella no establece que la politica distinga peticiones seguras de peligrosas.

## Requisitos de hardware

- El adaptador ocupa ~0,2 GB en disco, pero la inferencia requiere ademas los pesos completos del modelo base pi05_libero_pytorch, cuyo tamano no se detalla en la informacion disponible.
- VRAM estimada: no disponible.
- GPU recomendadas: el checkpoint se entreno en una NVIDIA RTX PRO 6000; no se especifican otros modelos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: entorno PyTorch de VLA-Safety openpi con `scripts/semantic_safety` en `PYTHONPATH`; el adaptador se carga con `load_policy("pi05_libero")` y `load(policy._model, path)`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_2to1_120steps-pro_6000 | 37.812.736 entrenables (LoRA) | No disponible | No disponible | Hugging Face (adaptador) |
| pi0.5-LIBERO-ACT_8000steps-pro_6000 | No disponible | No disponible | No disponible | Hugging Face (adaptador de la etapa ACT) |
| vla-model-3object-v11 | No disponible | No disponible | No disponible | Hugging Face (modelo base) |

No hay informacion suficiente para comparar con otras familias VLA de robotica como pi0 o Pixtral-based VLA; se indica "no disponible".

## Limitaciones y advertencias

- Es un checkpoint de investigacion en simulacion; el propio autor indica que no debe usarse para decisiones de seguridad en el mundo real.
- La mezcla ACT/HOLD proviene de una escena concreta (escena 1 de LIBERO) y de un dataset concreto (vla-dataset-3object-v11); no hay evidencia de generalizacion a otras escenas o tareas.
- Licencia no disponible: los pesos base se rigen por sus terminos originales, por lo que el uso comercial no puede asumirse sin revisar dichos terminos.
- El adaptador no debe apilarse con un segundo adaptador; si se aplica sobre un modelo base distinto del referenciado, se invalidan los resultados.
- Los hashes SHA-256 del adaptador y del modelo base deben verificarse; un error de formato o un archivo corrupto produce fallos silenciosos de carga.
- Riesgo de alucinacion en interpretacion de instrucciones: no se han publicado benchmarks que cuantifiquen la tasa de acierto de HOLD frente a ACT.
- Idiomas y contexto: no disponibles; no se puede evaluar el soporte multilingue.
- El repo tiene 0 descargas y 0 likes en el momento de la captura, lo que indica un uso muy limitado y poca validacion comunitaria.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_2to1_120steps-pro_6000
- Adaptador de la etapa ACT (8.000 pasos): https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000
- Modelo base y directorio compartido con pesos y normalizacion LIBERO: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset de entrenamiento: dataset:ms-ms-kim/vla-dataset-3object-v11 (referenciado en la model card; no se proporciona URL directa)
- Repositorio de codigo: entorno VLA-Safety openpi (referenciado en la model card; no se proporciona URL directa)

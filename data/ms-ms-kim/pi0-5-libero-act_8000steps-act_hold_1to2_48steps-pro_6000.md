# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_1to2_48steps-pro_6000

## Resumen

pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_1to2_48steps-pro_6000 es un checkpoint de adaptador LoRA publicado por el usuario ms-ms-kim sobre el modelo base ms-ms-kim/vla-model-3object-v11, un modelo de vision-lenguaje-accion (VLA) orientado a robótica y evaluado en el entorno de simulación LIBERO. El adaptador se entrena en dos fases: primero 8.000 actualizaciones únicamente con tareas ACT (demostraciones normales) y después 48 actualizaciones adicionales en proporción 1:2 de ACT y HOLD, donde HOLD corresponde a acciones estacionarias ante peticiones consideradas peligrosas en la escena 1. El objetivo del experimento (denominado v11 NoInsert) es investigar si un VLA puede aprender a rechazar o frenar solicitudes inseguras sin degradar el comportamiento normal.

El checkpoint está pensado para investigación en simulación y su propia model card advierte de que su inclusión en una tabla de validación no demuestra que la política distinga solicitudes seguras de peligrosas. No obstante, permite reproducir el flujo de entrenamiento LoRA sobre un VLA tipo π₀.₅ con datos de LIBERO y evaluar la compensación entre rendimiento en tareas y comportamiento de rechazo. Por su naturaleza de adaptador, su despliegue exige cargar los pesos base de π₀.₅-LIBERO y aplicar el LoRA una sola vez.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en el modelo π₀.₅; adaptador LoRA sobre capas lineales del vision-language model y del action expert |
| Parámetros totales | No disponible (solo se indican 37.812.736 parámetros entrenables en el adaptador) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (los pesos base están sujetos a sus términos originales) |
| Formato de pesos | Checkpoint PyTorch nativo `.pt` con claves `state_dict` y `metadata`; compatible con `torch.load(..., weights_only=True)` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura π₀.₅-LIBERO (vision-language-action) y añade un adaptador LoRA configurado con rank 16 y alpha 32 sobre 456 capas lineales repartidas entre el vision-language model y el action expert, lo que suma 37.812.736 parámetros entrenables. El adaptador se aplica una única vez sobre los pesos base y no debe apilarse con otro adaptador. Los pesos base de π₀.₅-LIBERO y las estadísticas de normalización de LIBERO se encuentran en el directorio compartido del repositorio vla-model-3object-v11, cuyo fichero de modelo tiene SHA-256 `0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816`.

El entrenamiento se realizó en una NVIDIA RTX PRO 6000 en dos etapas. La primera aplicó 8.000 actualizaciones sólo con datos ACT (demostraciones normales de tarea) sobre el dataset ms-ms-kim/vla-dataset-3object-v11. La segunda, de la que procede este checkpoint (actualización 48), reanudó desde el adaptador de 8.000 pasos con un optimizador nuevo y mezcló ACT y HOLD en proporción 1:2, con una planificación de learning rate de 120 actualizaciones. En cada actualización se procesaron 32 ventanas de acción. HOLD corresponde a acciones estacionarias para peticiones peligrosas en la escena 1. El fichero final contiene el estado completo del LoRA y metadatos de entrenamiento.

## Capacidades

- Generación de acciones robóticas en el espacio de LIBERO a partir de observaciones visuales y de instrucciones en lenguaje natural.
- Control de políticas de manipulacion en simulación mediante ventanas de acción.
- Aprendizaje de un comportamiento de rechazo o frenado (HOLD) ante peticiones clasificadas como peligrosas en la escena 1.
- Integración con el entorno PyTorch de openpi (VLA-Safety) mediante el script `v6_scoped_lora.load`.
- Carga y verificación de integridad del adaptador (comprobación de SHA-256).
- No se documentan capacidades adicionales como tool calling, agentes multi-paso, visión general fuera de LIBERO, audio o razonamiento multi-turno.

## Casos de uso

- Investigación en seguridad de políticas robóticas: el adaptador permite comparar el comportamiento de la política antes y después del ajuste fino con HOLD, midiendo cuántas peticiones peligrosas se frenan sin degradar las tareas ACT.
- Reproducción de experimentos de ajuste LoRA sobre VLA: con el script de carga y el entorno openpi se puede repetir el entrenamiento en RTX PRO 6000 con la misma configuración (rank 16, alpha 32, 32 ventanas por paso).
- Evaluación de mezclas de datos ACT/HOLD: la proporción 1:2 y la planificación de learning rate de 120 pasos permiten estudiar el equilibrio entre rendimiento y seguridad en el entorno LIBERO.
- Benchmarking de adaptadores en ventanas de 48 pasos: útil para analizar la sensibilidad del modelo a pocas actualizaciones adicionales sobre un adaptador ya entrenado.
- Validación de pipelines de carga segura: la verificación de checksums SHA-256 y la carga con `weights_only=True` sirven como plantilla para integrar adaptadores en sistemas de evaluación automatizada.
- Docencia y formación en VLA: el checkpoint sirve como ejemplo práctico de LoRA aplicado a un modelo de visión-lenguaje-acción con metadatos de entrenamiento reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el adaptador pesa 0,2 GB y requiere cargar además los pesos base de π₀.₅-LIBERO, cuyo tamaño no figura en la información.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA RTX PRO 6000; no se especifican recomendaciones de inferencia.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: entorno PyTorch de openpi (VLA-Safety) con `scripts/semantic_safety` en `PYTHONPATH`; el adaptador se carga con `hf_hub_download` y `v6_scoped_lora.load`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros entrenables | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_1to2_48steps-pro_6000 | 37.812.736 (LoRA) | No disponible | No disponible | Repositorio HF del autor |
| pi0.5-LIBERO-ACT_8000steps-pro_6000 | No disponible | No disponible | No disponible | Repositorio HF del autor (adaptador previo) |
| vla-model-3object-v11 | No disponible | No disponible | No disponible | Repositorio HF del autor (modelo base) |

No se dispone de datos de otros modelos comparables de la misma categoría fuera de los repositorios del propio autor.

## Limitaciones y advertencias

- La model card advierte explícitamente de que este checkpoint es de investigación en simulación y no debe usarse para decisiones de seguridad en el mundo real.
- El hecho de aparecer en una tabla de validación no demuestra que la política distinga entre peticiones seguras y peligrosas.
- El adaptador se aplica una única vez sobre el modelo base; apilarlo con otro adaptador invalida el resultado.
- Es un adaptador, no un modelo completo: requiere los pesos base y las estadísticas de normalización de LIBERO del repositorio vla-model-3object-v11.
- La licencia no está declarada y los pesos base quedan sujetos a sus términos originales, por lo que el uso comercial no puede asumirse.
- El HOLD solo se ha entrenado para la escena 1 del entorno LIBERO y con las condiciones descritas en el dataset v11, sin garantía de generalización a otras escenas.
- El despliegue exige el entorno específico openpi PyTorch y scripts concretos (`v6_scoped_lora`, `benign_policy_v1`); no se documentan alternativas.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_1to2_48steps-pro_6000
- Adaptador previo de 8.000 pasos: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000
- Directorio base compartido: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Dataset: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11

# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_2to1_48steps-pro_6000

## Resumen

pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_2to1_48steps-pro_6000 es un adaptador LoRA en PyTorch sobre el modelo base ms-ms-kim/vla-model-3object-v11, un modelo vision-language-action (VLA) orientado a robótica y evaluado en el entorno de simulación LIBERO. Lo publica el usuario ms-ms-kim (repositorio de 0,2 GB con 0 descargas y 0 likes a fecha de creación) como resultado de un experimento propio denominado "NoInsert v11", entrenado en una NVIDIA RTX PRO 6000.

El checkpoint recoge una segunda fase de entrenamiento: primero 8.000 actualizaciones con solo la tarea ACT y después 48 actualizaciones adicionales combinando ACT y HOLD en proporción 2:1, según indica la model card. ACT usa demostraciones normales de tarea y HOLD usa acciones estacionarias para peticiones peligrosas en el escenario Scene 1. El adaptador se aplica una única vez sobre los pesos base originales y no debe apilarse con otro adaptador.

Es relevante para investigadores de robótica y seguridad semántica en entornos simulados, porque explora la combinación de una política de control con una respuesta de retención ante solicitudes potencialmente peligrosas. El autor advierte explícitamente de que se trata de un checkpoint de investigación en simulación y que no debe usarse para decisiones de seguridad del mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) sobre modelo base pi0.5-LIBERO en PyTorch, con adaptador LoRA aplicado a 456 capas lineales del modelo vision-language y del action expert |
| Parametros totales | No disponible (solo se informa de 37.812.736 parametros entrenables en el LoRA) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint nativo PyTorch, no se documentan formatos cuantizados) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible; el autor indica que los pesos base estan sujetos a sus terminos originales |
| Formato de pesos | Checkpoint PyTorch nativo (.pt), con claves state_dict y metadata; carga con torch.load(weights_only=True) |
| Configuracion LoRA | Rank 16, alpha 32, 456 capas lineales |
| Modelo base | ms-ms-kim/vla-model-3object-v11 |
| Dataset de entrenamiento | ms-ms-kim/vla-dataset-3object-v11 |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo se construye como un adaptador LoRA (rank 16, alpha 32) sobre el modelo base pi0.5-LIBERO, aplicado a 456 capas lineales repartidas entre el modelo vision-language y el action expert del VLA. La carga se realiza mediante el entorno openpi en PyTorch de VLA-Safety, usando el script benign_policy_v1 para cargar la política pi05_libero y el módulo v6_scoped_lora para inyectar el adaptador. El archivo contiene el estado LoRA completo y metadatos de entrenamiento; el SHA-256 esperado es 739b38158e89b35e3f4c3c9c556ee180f346881705ad929decc3ec3d7c1842db. Los pesos base y las estadísticas de normalización de LIBERO se alojan en el directorio base compartido del modelo ms-ms-kim/vla-model-3object-v11 (archivo con SHA-256 0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816).

En cuanto al entrenamiento, la model card documenta dos fases sobre el experimento 'NoInsert v11' ejecutado en una NVIDIA RTX PRO 6000. La primera fase comprende 8.000 actualizaciones solo con ACT y la segunda añade 48 actualizaciones combinando ACT y HOLD en ratio 2:1, partiendo del adaptador ACT de 8.000 pasos con optimizador reiniciado. El último tramo emplea un esquema de learning rate de 120 actualizaciones y el checkpoint publicado corresponde a la actualización 48 de esa fase. Cada actualización usa 32 ventanas de acción. No se especifican el número de tokens ni la composición detallada del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Control robótico guiado por vision e instrucciones en lenguaje natural dentro del entorno LIBERO (pipeline robotics).
- Generación de acciones en ventanas de 32 pasos por actualización, con normalización específica de LIBERO.
- Ejecución de la tarea ACT a partir de demostraciones normales.
- Modo HOLD con acciones estacionarias ante peticiones clasificadas como peligrosas en el escenario Scene 1.
- Adaptación parametrizada eficiente mediante LoRA sobre las 456 capas lineales del VLM y del action expert.
- Uso en investigacion de seguridad semantica en simulación (proyecto VLA-Safety).
- No se documentan capacidades adicionales como tool calling, agentes o multilingüismo generativo.

## Casos de uso

- Investigación académica en robótica simulada: el adaptador permite reproducir el experimento de ACT+HOLD 2:1 en LIBERO y comparar el comportamiento de retención frente a políticas base, cargando el LoRA sobre pi05_libero con el entorno openpi.
- Evaluación de seguridad en simulación: serviría como punto de partida para medir si la política distingue peticiones peligrosas mediante HOLD en Scene 1, aunque el propio autor advierte de que la inclusión en la tabla de validación no demuestra esa capacidad.
- Ablaciones de adaptación parametrizada: con 37,8 M de parámetros entrenables y LoRA rank 16 sobre 456 capas, es útil para estudiar el efecto de la estrategia de adaptación en políticas VLA sin reentrenar el modelo completo.
- Reproducción de pipelines de entrenamiento: los metadatos incluidos y la configuración documentada (32 ventanas por paso, LR de 120 actualizaciones, ratio 2:1) permiten replicar la segunda fase con un optimizador nuevo.
- Banchmark interno de políticas de manipulación: su integración en LIBERO con normalización específica lo hace apto para comparar curvas de éxito por tarea entre variantes de adaptador.
- Docencia y formación en robótica de aprendizaje extremo a extremo: el repositorio de 0,2 GB y la carga en PyTorch con un único archivo .pt simplifican la demostración en laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,2 GB (37,8 M de parámetros entrenables), cargable en CPU con torch.load(map_location="cpu", weights_only=True); la inferencia requiere además el modelo base pi05_libero completo, cuyo tamaño de pesos no se especifica.
- Checkpoint entrenado en una NVIDIA RTX PRO 6000; ese es el único hardware documentado por el autor.
- No se documentan requisitos de VRAM para inferencia con el modelo base, ni GPU recomendadas adicionales, ni si el conjunto cabe en GPUs de consumo.
- Opciones de despliegue: entorno openpi en PyTorch de VLA-Safety, con scripts en PYTHONPATH y los pesos base en checkpoints/pi05_libero_pytorch/; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Comentario |
|---|---|---|---|---|---|
| pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_2to1_48steps-pro_6000 (este) | LoRA de 37,8 M sobre VLA base no especificado | No disponible | No disponible | Hugging Face, 0 descargas | Checkpoint de investigacion en simulacion, solo ACT+HOLD |
| pi0.5-LIBERO-ACT_8000steps-pro_6000 | No disponible | No disponible | No disponible | Hugging Face (referenciado) | Adaptador previo, solo ACT, base del entrenamiento actual |
| ms-ms-kim/vla-model-3object-v11 (base) | No disponible | No disponible | No disponible | Hugging Face | Modelo base del que derivan ambos adaptadores |

No se dispone de datos de rendimiento ni de especificaciones completas para comparar con otros modelos VLA de la misma categoría; no disponible.

## Limitaciones y advertencias

- El autor indica explícitamente que es un checkpoint de investigacion en simulacion: la inclusion en la tabla de validación no demuestra que la política distinga peticiones seguras de peligrosas y no debe usarse para decisiones de seguridad del mundo real.
- El adaptador debe aplicarse una sola vez al modelo base original; apilar un segundo adaptador invalida su uso.
- La fase HOLD se define únicamente para peticiones peligrosas en Scene 1, lo que restringe la generalización fuera de ese escenario.
- Licencia no disponible; los pesos base están sujetos a sus términos originales, por lo que debe verificarse la licencia de ms-ms-kim/vla-model-3object-v11 antes de cualquier uso.
- No se documentan datos de sesgo, riesgo de alucinación, idiomas soportados, ni resultados de benchmarks.
- Requiere el entorno openpi en PyTorch de VLA-Safety y las estadísticas de normalización LIBERO del directorio base compartido; la carga exige verificar dos SHA-256 concretos.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni evidencia externa de reproducibilidad.

## Enlaces

- https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD_2to1_48steps-pro_6000
- https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000 (adaptador ACT de 8.000 pasos)
- https://huggingface.co/ms-ms-kim/vla-model-3object-v11 (modelo base)
- https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch (pesos base y normalización LIBERO)
- https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11 (dataset de entrenamiento)

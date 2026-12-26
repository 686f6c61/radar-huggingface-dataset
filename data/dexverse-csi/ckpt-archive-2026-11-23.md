# Dexverse-CSI/ckpt-archive-2026-11-23

## Resumen
Dexverse-CSI/ckpt-archive-2026-11-23 es un repositorio de archivo de checkpoints publicado por Dexverse-CSI en Hugging Face, no un modelo individual. Contiene 11 carpetas con los pesos de políticas de robótica entrenadas o adaptadas entre el 23 y el 29 de noviembre de 2026 (hora coreana), agrupadas bajo los proyectos DexJoCo-X y DexVerse. El repositorio ocupa 40,9 GB en disco y usa safetensors como formato de pesos.

La mayor parte de las carpetas corresponde a políticas basadas en los backbones pi05 (relacionado con pi0.5) y SmolVLA, orientadas a manipulación robótica de un solo brazo sobre el benchmark DexJoCo-X. También incluye cinco checkpoints base de pi05 con dimensiones de entrada y salida adaptadas a distintos espacios de acción (espacio articular de un brazo, espacio articular combinado de uno y dos brazos, y espacios latentes XL-VLA), además de una carpeta llamada `crosshand_dp` con checkpoints de Diffusion Policy para el benchmark DexVerse.

Es relevante como archivo de trazabilidad experimental: documenta fechas de guardado, identificadores de ejecuciones de entrenamiento, configuraciones de batch y semilla, y archivos auxiliares de evaluación. Ninguna carpeta incluye resultados de evaluación, y la propia model card advierte de que al menos uno de los entrenamientos es una prueba corta de humo no apta para comparaciones de rendimiento.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Repositorio de checkpoints; incluye politicas sobre backbones pi05 (tipo pi0.5), SmolVLA y Diffusion Policy |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se indica formato safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (pesos bajo `<carpeta>/checkpoints/<step>/pretrained_model/`; modelos base directamente en la carpeta) |

## Arquitectura y entrenamiento
El repositorio agrupa checkpoints de políticas de robótica, no un único modelo de lenguaje. Las carpetas basadas en pi05 corresponden a políticas de un brazo para DexJoCo-X con espacio de acción en el espacio latente XL-VLA (latente de 32 dimensiones, ajustado sobre poses aleatorias) y cabeza de acción de un solo flujo. La carpeta `pi05-dexjoco-x-xlvla-single-diag-aff-b128-s0k` añade una pérdida auxiliar de affordance y se entrenó durante 20 pasos con batch global 128, semilla 42 y 18 celdas de entrenamiento (se excluyen hammer_nail:xhand, pick_bucket:allegro y single_hand_hanoi:wuji); la model card la describe como prueba corta de humo. La carpeta `pi05-dexjoco-x-xlvla-single3task-7hand-b128` se entrenó 5000 pasos con batch global 128 y semilla 42 sobre 21 celdas.

Las carpetas base de pi05 (`pi05_base`, `pi05_base_dxjx_w32s32t256`, `pi05_base_dxjx_w32s64t384`, `pi05_base_dxjx_xlvla_single`) son pesos iniciales con dimensiones de entrada y salida adaptadas, no políticas entrenadas: acción 32/estado 32 con 256 tokens, acción 32 intercalada/estado 64 con 384 tokens, y espacio latente de un brazo de 38 dimensiones (muñeca 6 + latente 32). Las carpetas SmolVLA cubren espacio articular sin latente y espacio latente XL-VLA de 32 dimensiones, con 18 celdas de entrenamiento y batch global 128. La carpeta `crosshand_dp` contiene checkpoints de Diffusion Policy para DexVerse en cinco espacios de acción (articular, XL-VLA, E-h, E2c y E-a) en los pasos 50k y 100k. No se dispone de información sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades
- Políticas de manipulación robótica de un solo brazo sobre el benchmark DexJoCo-X (backbones pi05 y SmolVLA).
- Políticas de Diffusion Policy para el benchmark DexVerse en cinco espacios de acción distintos.
- Pesos base de pi05 adaptados a distintos espacios de acción y dimensiones de estado para inicializar entrenamientos.
- Archivos auxiliares de evaluación incluidos en algunas carpetas: `valid_mask_by_task_index.json` y `latent_stats.json`.
- No se documentan capacidades de generación de texto, razonamiento, código, visión general, tool calling, agentes ni multilingüismo.
- Los decodificadores del espacio latente de la mano no están incluidos en el repositorio.

## Casos de uso
- Reentrenamiento de políticas robóticas de un brazo: usar los pesos base de pi05 (`pi05_base_dxjx_w32s32t256`, `pi05_base_dxjx_xlvla_single`) como inicialización para nuevos experimentos en el espacio articular o en el espacio latente XL-VLA.
- Investigación en espacios de acción latentes: comparar políticas entrenadas en espacio articular (SmolVLA joint) frente a espacio latente XL-VLA de 32 dimensiones sobre las mismas 18 celdas de DexJoCo-X.
- Reproducción de experimentos: los identificadores de ejecución de entrenamiento, las semillas (42) y los tamaños de batch (128) permiten reconstruir la configuración de cada checkpoint.
- Evaluación de políticas de manipulación: emplear los checkpoints junto con `valid_mask_by_task_index.json` para filtrar las tareas válidas durante la evaluación.
- Estudio de pérdidas auxiliares: la carpeta con pérdida auxiliar de affordance permite analizar el efecto de esta señal en políticas pi05.
- Benchmarking de Diffusion Policy en DexVerse: los checkpoints de 50k y 100k pasos de `crosshand_dp` sirven para comparar convergencia entre pasos y espacios de acción.
- Trazabilidad y auditoría de experimentos: el archivo documenta fechas de guardado (KST), origen de cada carpeta y qué resultados no se registraron.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente "기록 없음" / "record not available" para todas las carpetas, y señala que las evaluaciones de DexVerse del formato antiguo se omiten y que las ejecuciones de diagnóstico se excluyen.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa 40,9 GB y cada carpeta debe cargarse por separado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; los pesos están en safetensors y la model card menciona formato LeRobot para el modelo base pi0.5, pero no se documentan servidores de inferencia compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Dexverse-CSI/ckpt-archive-2026-11-23 | Archivo de checkpoints de políticas robóticas (pi05, SmolVLA, Diffusion Policy) | no disponible | no disponible | no disponible | no disponible | Hugging Face, 0 descargas, 0 likes |
| pi0.5 (modelo base referenciado) | Política robótica preentrenada | no disponible | no disponible | no disponible en esta ficha | no disponible | Referenciado como origen de `pi05_base` en formato LeRobot |
| SmolVLA (backbone referenciado) | Política robótica VLA | no disponible | no disponible | no disponible en esta ficha | no disponible | Referenciado como backbone de las carpetas SmolVLA |
| Diffusion Policy (backbone referenciado) | Política robótica basada en difusión | no disponible | no disponible | no disponible en esta ficha | no disponible | Referenciado como backbone de `crosshand_dp` |

## Limitaciones y advertencias
- No es un modelo desplegable: es un archivo de checkpoints experimentales sin model card de inferencia, sin pipeline definido y sin licencia declarada.
- Licencia no disponible: no se puede determinar si el uso comercial está permitido.
- Sin resultados de evaluación: todas las carpetas figuran con "record not available"; no hay base para afirmar rendimiento.
- Una de las carpetas (`pi05-dexjoco-x-xlvla-single-diag-aff-b128-s0k`) es una prueba de humo de 20 pasos y la model card advierte de que no debe usarse para comparaciones de rendimiento.
- Los modelos base de pi05 no son políticas entrenadas, sino pesos iniciales con dimensiones adaptadas.
- Los decodificadores del espacio latente de la mano no están incluidos, lo que impide reconstruir acciones desde el espacio latente sin componentes externos.
- El repositorio mezcla backbones y espacios de acción heterogéneos; cargar la carpeta equivocada produce incompatibilidades de dimensiones.
- Sin información sobre sesgos, alucinación o cobertura lingüística, dado que no se trata de un modelo de lenguaje.
- El tamaño del repositorio (40,9 GB) exige almacenamiento y ancho de banda considerables para su descarga completa.

## Enlaces
- Hugging Face: https://huggingface.co/Dexverse-CSI/ckpt-archive-2026-11-23

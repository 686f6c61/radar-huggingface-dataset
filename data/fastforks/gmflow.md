# fastforks/gmflow

## Resumen

GMFlow es un modelo de estimación de flujo óptico que aborda la correspondencia entre dos imágenes consecutivas como un problema de emparejamiento global. Desarrollado originalmente por Xu, Zhang, Cai, Rezatofighi y Tao (2022) y publicado aquí en su variante UniMatch (Xu et al., 2023), el repositorio `fastforks/gmflow` actúa como model card de referencia: no aloja pesos, sino que descarga los checkpoints originales de los autores y los verifica mediante SHA-256. Pertenece a la librería `fastforks` y su pipeline es `image-to-image`, con salida de flujo óptico por píxel (dx, dy en píxeles).

La arquitectura combina un extractor CNN que produce características a 1/8 de resolución con un Transformer de auto y cross-attention con ventanas desplazadas, de modo que las características de ambas imágenes se condicionan mutuamente. El flujo se obtiene como la posición esperada del mejor emparejamiento sobre toda la imagen, y una capa de self-attention posterior propaga el flujo hacia zonas ocluidas. Las variantes `scale2` repiten el proceso a 1/4 de resolución con emparejamiento local, y las variantes `regrefine6` añaden seis refinamientos locales de tipo RAFT. Es relevante por su enfoque global frente a los métodos iterativos locales clásicos y por ofrecer nueve variantes con licencia permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (características a 1/8) + Transformer con self-attention y cross-attention de ventanas desplazadas; variantes `scale2` añaden emparejamiento local a 1/4 y `regrefine6` seis refinamientos RAFT |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada: dos imágenes RGB; H y W >= 64, padding a múltiplo de 16 en `scale1` y de 32 en `scale2`) |
| Tipos de cuantizacion | fp16 (probado por el autor en RTX 5060 Ti 16 GB); no se indican otras |
| Idiomas soportados | no disponible (modelo de visión, no de texto) |
| Licencia | Código: MIT AND Apache-2.0 AND BSD-3-Clause; pesos: sin licencia separada declarada por los autores, uso comercial asumido por fastforks a partir de la licencia del código |
| Formato de pesos | ficheros `.pth` (PyTorch) de los autores, verificados por SHA-256 desde `card.toml` |

## Arquitectura y entrenamiento

GMFlow (Xu, Zhang, Cai, Rezatofighi y Tao, 2022) trata el flujo óptico como un emparejamiento global sobre toda la imagen en lugar de una búsqueda local iterativa. Un backbone CNN extrae características a 1/8 de resolución; un Transformer con self-attention y cross-attention usando ventanas desplazadas hace que las características de ambas imágenes sean conscientes una de la otra; el flujo se calcula como la posición esperada del mejor emparejamiento; y una capa de self-attention final propaga el flujo a áreas ocluidas. Las variantes `scale2` repiten el esquema a 1/4 de resolución con emparejamiento local para mejorar el detalle, mientras que las variantes `regrefine6` añaden seis refinamientos locales de tipo RAFT.

Los datos de entrenamiento citados en la model card son FlyingChairs (Freiburg) y Freiburg SceneFlow (FlyingThings3D, Driving y Monkaa), con secuencias de entrenamiento en el orden FlyingChairs y después FlyingThings3D. No se detalla el número de tokens, el número de pares de imágenes ni si se aplicó ajuste por RLHF/DPO (en este dominio no aplica); el ajuste fino específico se refleja en los nombres de las variantes (`kitti`, `sintel`, `sintelft`, `things`, `mixdata`). No se menciona decodificación especulativa ni otras innovaciones de inferencia en la información disponible.

## Capacidades

- Estimación de flujo óptico denso entre dos fotogramas RGB consecutivos, con salida por píxel de (dx, dy) en píxeles.
- Correspondencia global entre imágenes mediante Transformer con atención cruzada, con propagación a zonas ocluidas mediante self-attention.
- Refinamiento local opcional en las variantes `regrefine6` (seis iteraciones de tipo RAFT).
- Variantes de escala 1 (1/8 de resolución) y escala 2 (1/8 + 1/4 de resolución con emparejamiento local).
- Adaptación a dominio mediante variantes preentrenadas o ajustadas en KITTI, Sintel, Sintel final y FlyingThings3D, además de checkpoints `mixdata` entrenados con datos combinados.
- Ejecución en backends `portable` y `kernels` (el segundo con kernels propios publicados en `fastforks/kernel-libs`).
- No incluye generación de texto, tool calling, capacidades de agentes, razonamiento multi-paso ni capacidades multilingües al uso: es un modelo puramente visual de regresión densa de movimiento.

## Casos de uso

- Seguimiento visual de objetos entre fotogramas: el modelo estima el desplazamiento por píxel entre dos imágenes consecutivas, lo que permite propagar cajas u oclusiones a lo largo de vídeo sin reentrenar un detector en cada fotograma.
- Interpolación y estabilización de vídeo: los campos de flujo densos permiten sintetizar fotogramas intermedios y compensar el movimiento de cámara antes de estabilizar la secuencia.
- Odometría visual y estimación de movimiento ego en robótica: las variantes ajustadas a KITTI (`gmflow-scale2-regrefine6-kitti`) y `scale2-mixdata` producen flujo compatible con el cálculo de movimiento propio de vehículos y plataformas móviles.
- Pipelines de video compresión y análisis de movimiento: el flujo por píxel sirve para codificación predictiva, segmentación por movimiento y detección de objetos en movimiento en cámaras de vigilancia.
- Extracción de características para modelos posteriores: al ser un modelo de salida densa, el flujo puede alimentar tareas de segmentación de instancias, profundidad monocular o reconocimiento de acciones.
- Prototipado y validación en investigación: al estar disponible en cuantización fp16 con pico de 5,4–6,3 GiB en resolución 1024x2048 y permitir entradas desde H/W >= 64, es viable experimentar en una GPU de consumo con los checkpoints verificados por el propio repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Memoria VRAM estimada según el autor (portable, fp16, RTX 5060 Ti 16 GB): entre 5,4 GiB de pico asignado y 6,0 GiB reservados en las variantes `scale1` a 1024x2048; entre 6,3 GiB de pico asignado y 13,1 GiB reservados en las variantes `scale2` y `scale2-regrefine6` a 1024x2048.
- GPU recomendadas: no se especifican modelos; por memoria, cualquier GPU con >= 8 GB puede ejecutar `scale1` a resoluciones altas, y >= 16 GB es recomendable para `scale2` y `regrefine6` a 1024x2048.
- Cabe en GPU de consumo: sí, con el ejemplo del propio autor en una RTX 5060 Ti 16 GB; no hay datos para GPUs de 8 GB o inferiores más allá de que el pico asignado para `scale1` es 5,4 GiB.
- Opciones de despliegue: los backends `portable` y `kernels` de la librería `fastforks`, con kernels propios en `fastforks/kernel-libs`; no se mencionan vLLM, llama.cpp, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Resolucion | Licencia | Comercial | Disponibilidad |
|---|---|---|---|---|---|
| GMFlow (`fastforks/gmflow`) | CNN + Transformer global con cross-attention (variantes `scale2` y `regrefine6`) | H x W >= 64, padding a múltiplo de 16/32 | Código MIT AND Apache-2.0 AND BSD-3-Clause; pesos sin licencia separada | Asumida por fastforks a partir del código | Model card con descarga de los pesos originales verificados por SHA-256 |
| RAFT | CNN recurrente con refinamiento iterativo local | no disponible | no disponible | no disponible | Referenciado en la licencia del repositorio (`LICENSE-RAFT`) como componente de los refinamientos `regrefine6` |
| UniMatch | Extensión del repositorio original de GMFlow | no disponible | no disponible | no disponible | Repositorio de código `autonomousvision/unimatch` en commit `943a99006950` |

No se dispone de datos cuantitativos (parámetros, contexto, rendimiento) de RAFT ni de UniMatch en la información proporcionada; la comparativa se limita a la relación documentada en la model card.

## Limitaciones y advertencias

- El repositorio no contiene pesos: la model card solo aloja los enlaces de descarga a los ficheros originales, por lo que la inferencia depende de servicios externos (S3 de `avg-projects/unimatch`) y de la verificación SHA-256.
- La licencia de los pesos no está declarada de forma explícita por los autores; el propio autor de la card indica que la licencia del código es MIT AND Apache-2.0 AND BSD-3-Clause y que el uso comercial se asume a partir de ella. Es necesario revisar la evidencia enlazada antes de usar en producción.
- Se trata de un modelo de flujo óptico: únicamente acepta pares de imágenes RGB del mismo tamaño y devuelve un campo de movimiento. No admite texto, audio, tool calling ni multi-turno.
- Las variantes están especializadas en dominios (KITTI, Sintel, FlyingThings3D) y pueden degradarse en escenas fuera de esos dominios; las entradas deben rellenarse a múltiplos de 16 o 32 según la variante.
- El tamaño de entrada mínimo es 64x64 y el probado máximo es 1024x2048; no hay datos de comportamiento con resoluciones mayores ni de precisión en condiciones de baja textura u oclusiones severas.
- Tier experimental según la propia card; el último commit de actualización de la card es del 28 de diciembre de 2026 y las descargas son 23 en el momento de la consulta, por lo que el ecosistema de usuarios es reducido.
- Riesgo de alucinación no aplica en el sentido de generación de texto: el riesgo principal es de flujo incorrecto en regiones ocluidas o sin correspondencia real, compensado parcialmente por la self-attention final del modelo.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/gmflow
- Repositorio de código fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Código original UniMatch (commit 943a99006950): https://github.com/autonomousvision/unimatch
- Evidencia de licencia (MODEL_ZOO del repositorio original): https://github.com/autonomousvision/unimatch/blob/943a99006950ab6c84ea72a72beb147fdd03c19a/MODEL_ZOO.md
- Definición de variantes y SHA-256 completos (`card.toml`): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/flow/models/gmflow/card.toml
- Pesos `gmflow-scale1-mixdata`: https://s3.eu-central-1.amazonaws.com/avg-projects/unimatch/pretrained/gmflow-scale1-mixdata-train320x576-4c3a6e9a.pth
- Pesos `gmflow-scale1-things`: https://s3.eu-central-1.amazonaws.com/avg-projects/unimatch/pretrained/gmflow-scale1-things-e9887eda.pth
- Pesos `gmflow-scale2-mixdata`: https://s3.eu-central-1.amazonaws.com/avg-projects/unimatch/pretrained/gmflow-scale2-mixdata-train320x576-9ff1c094.pth
- Pesos `gmflow-scale2-regrefine6-kitti`: https://s3.eu-central-1.amazonaws.com/avg-projects/unimatch/pretrained/gmflow-scale2-regrefine6-kitti15-25b554d7.pth
- Pesos `gmflow-scale2-regrefine6-mixdata`: https://s3.eu-central-1.amazonaws.com/avg-projects/unimatch/pretrained/gmflow-scale2-regrefine6-mixdata-train320x576-4e7b215d.pth
- Pesos `gmflow-scale2-regrefine6-sintelft`: https://s3.eu-central-1.amazonaws.com/avg-projects/unimatch/pretrained/gmflow-scale2-regrefine6-sintelft-6e39e2b9.pth
- Pesos `gmflow-scale2-regrefine6-things`: https://s3.eu-central-1.amazonaws.com/avg-projects/unimatch/pretrained/gmflow-scale2-regrefine6-things-776ed612.pth
- Pesos `gmflow-scale2-sintel`: https://s3.eu-central-1.amazonaws.com/avg-projects/unimatch/pretrained/gmflow-scale2-sintel-3ed1cf48.pth
- Pesos `gmflow-scale2-things`: https://s3.eu-central-1.amazonaws.com/avg-projects/unimatch/pretrained/gmflow-scale2-things-36579974.pth

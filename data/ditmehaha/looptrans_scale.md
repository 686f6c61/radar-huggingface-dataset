# ditmehaha/looptrans_scale

## Resumen

`looptrans_scale` es un repositorio de artefactos de investigación publicado por el usuario `ditmehaha` que contiene la inicialización de un estudiante destilado y varios estados de entrenamiento guardados para experimentos con un transformer "en bucle" (looped transformer) derivado de Wan2.1-T2V-1.3B, el modelo de generación de vídeo texto-a-vídeo de Alibaba (Wan-AI). No es un modelo listo para inferencia en el sentido habitual: los pesos incluidos son estados intermedios de entrenamiento e inicializaciones, no checkpoints finales convertidos a formatos de despliegue.

El artefacto principal es `init/student_m1-14x20_step19000.pt`, un diccionario de PyTorch que contiene el state dict en fp32 de un `WanTransformer3DModel` reducido a 15 bloques (722 millones de parámetros) obtenido conservando los bloques 1-14 y 20 del profesor Wan2.1-T2V-1.3B (máscara `m1-14x20`) tras 19.000 pasos de destilación. Además se publican cinco carpetas de estados de entrenamiento (`loopstudy/...`) con pesos crudos y EMA, especificación del bucle y métricas, pensadas para reanudar ablaciones arquitectónicas.

La relevancia es académica: el repositorio documenta una línea de experimentos sobre destilación y reutilización iterativa de bloques (looping) en modelos de difusión para vídeo, con licencia Apache 2.0, pero con cero descargas y cero "likes" en el momento de la consulta, lo que indica que se trata de un artefacto de investigación recién publicado y sin validación externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer 3D de difusión (WanTransformer3DModel) reducido a 15 bloques y ejecutado en bucle ("looped transformer") |
| Parametros totales | 722 M en el estudiante (15 bloques, fp32); el profesor Wan2.1-T2V-1.3B tiene 1,3 B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no se especifica longitud de secuencia de vídeo/texto) |
| Tipos de cuantizacion | No disponible (los pesos incluidos son fp32 sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (diccionarios de `torch.save`) tanto para la inicialización como para los estados de entrenamiento; no se publican safetensors ni GGUF |

Otras características del repositorio: tamaño total de 89,6 GB, pipeline declarado `text-to-video`, modelo base `Wan-AI/Wan2.1-T2V-1.3B-Diffusers`, creado el 2026-12-22 y actualizado el mismo día.

## Arquitectura y entrenamiento

El estudiante inicial es un `WanTransformer3DModel` (arquitectura de transformer de difusión para vídeo de Wan2.1) al que se le han eliminado bloques: en concreto se conservan los bloques `[1, ..., 14, 20]` del profesor, es decir, 15 bloques frente a los 30 del Wan2.1-T2V-1.3B original. La inicialización se obtuvo mediante destilación durante 19.000 pasos, con la máscara de bloques `m1-14x20` y pesos crudos (sin EMA). El tamaño de 722 M parámetros en fp32 supone un fichero de 2,89 GB con SHA-256 `dc03f8122f7505267090bf0d7e80ac563c18a047e82995c96bf7e3d952d56f42`.

Los estados de entrenamiento guardados corresponden a cinco ablaciones sobre la forma en que se ejecuta el bucle y la "lectura de profundidad" (L3, presuntamente una lectura adicional de capas): `A0R·L3` (bucle A0 con lectura de profundidad, L3 completo, paso 1000), `A0F·L3` (bucle A0 con escrituras de las pasadas 2-4 congeladas, paso 2000), `A0F·L3−E₁` (variante sin el anclaje de la pasada 1, paso 3000), `A0K·X` (L3 solo en la salida, sobre una pasada de salida aleatoria 2-4 elegida en cada paso, paso 1000) y `A0K·4` (control de A0K·X con la salida fijada siempre en la pasada 4, paso 1000). Cada carpeta contiene `state/latest.pt`, pesos crudos y EMA del paso indicado, la especificación del bucle y métricas de entrenamiento, además de su propio README.

No se proporciona información sobre el dataset de entrenamiento, el número de tokens (ni de fragmentos de vídeo), el uso de RLHF/DPO ni innovaciones adicionales más allá del esquema de bucle con lecturas de profundidad y la congelación selectiva de escrituras por pasada.

## Capacidades

- Generación de vídeo a partir de texto (pipeline `text-to-video`), heredada de la arquitectura base Wan2.1-T2V-1.3B; el modelo es un artefacto de entrenamiento, no un checkpoint final validado.
- Destilación de un profesor de 1,3 B a un estudiante de 722 M con subconjunto de bloques, lo que reduce el coste de inferencia frente al modelo original.
- Reutilización iterativa de bloques mediante bucle, con variantes de control sobre qué pasadas escriben y qué lecturas se aplican.
- Reanudación de experimentos desde estados de entrenamiento intermedios, lo que permite reproducir las ablaciones `A0R`, `A0F`, `A0F·L3−E₁`, `A0K·X` y `A0K·4`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo ni modos de "thinking"; no procede, por ser un modelo de difusión de vídeo y un artefacto de investigación.

## Casos de uso

- Reproducción de experimentos académicos: cargar `init/student_m1-14x20_step19000.pt` y reanudar cualquiera de las cinco ablaciones con los scripts indicados (`scripts/arch_ablations/a0r_l3.sh`, etc.) para verificar los resultados del estudio sobre bucle y destilación.
- Investigación sobre eficiencia en difusión de vídeo: evaluar cuánto pierde un estudiante de 722 M frente al Wan2.1-T2V-1.3B de 1,3 B en calidad de generación de vídeo, usando este checkpoint como punto de partida.
- Ablaciones sobre reutilización de bloques: comparar `A0R·L3`, `A0F·L3` y `A0K·X` para medir el efecto de congelar escrituras o variar la pasada de salida en el coste de cómputo y en la calidad final.
- Base para destilación adicional: emplear los pesos crudos y EMA como punto de partida para un ajuste fino propio con mayor presupuesto de pasos, siempre con la arquitectura `WanTransformer3DModel` de 15 bloques.
- Estudio de inicialización de estudiantes: analizar el impacto de la máscara `m1-14x20` frente a otras selecciones de bloques del profesor, ya que la selección de bloques es una variable experimental explícita del repositorio.
- Integración en pipelines de investigación con `diffusers`/PyTorch: los pesos se cargan con `torch.load` y el dict incluye `model`, `ids`, `step` y `mask`, lo que facilita la trazabilidad y la reanudación desde scripts propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta el número de pasos de destilación y el tamaño del estado de entrenamiento; no incluye métricas de calidad (FVD, CLIP score, VBench), pérdida ni comparaciones numéricas con el profesor.

## Requisitos de hardware

- VRAM estimada para la inicialización del estudiante (722 M en fp32): del orden de 3 GB solo para pesos, más activaciones y memoria del codificador de texto y del VAE de vídeo del pipeline Wan2.1, no documentadas en la ficha.
- Repositorio completo: 89,6 GB de descarga, lo que exige almacenamiento local significativo.
- GPU recomendadas: no disponible; para un modelo de 722 M con VAE de vídeo se espera que quepa en GPUs de consumo con 16-24 GB (por ejemplo, RTX 4090), pero no hay verificación publicada ni requisitos declarados.
- Cabe en GPU de consumo: no disponible de forma explícita; la inicialización de 722 M sí es pequeña, pero la generación de vídeo requiere también los componentes de Wan2.1 y no se documenta el pico de memoria.
- Opciones de despliegue: no se publican conversiones a vLLM, TGI, llama.cpp, GGUF u Ollama; el formato `.pt` está orientado a entrenamiento con PyTorch y los scripts del repositorio.
- Latencia y throughput: no disponibles; el estado del repositorio (0 descargas, recién creado) impide confirmar que existan mediciones de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura | Contexto | Licencia | Estado de publicación |
|---|---|---|---|---|---|
| `ditmehaha/looptrans_scale` | 722 M (estudiante destilado, 15 bloques) | Transformer 3D de difusión en bucle | No disponible | Apache 2.0 | Artefacto de investigación (inicialización + estados), 0 descargas |
| `Wan-AI/Wan2.1-T2V-1.3B-Diffusers` | 1,3 B | Transformer 3D de difusión | No disponible | Apache 2.0 | Checkpoint completo listo para inferencia texto-a-vídeo |
| Wan2.1-T2V-14B | 14 B | Transformer 3D de difusión | No disponible | Apache 2.0 | Modelo mayor de la misma familia, mayor coste de inferencia |
| No disponible | - | - | - | - | No se identifican otras destilaciones por bucle de Wan2.1 en la información proporcionada |

## Limitaciones y advertencias

- No es un modelo utilizable directamente para generar vídeo: no hay pesos finales convertidos a `diffusers` ni a safetensors, solo estados de entrenamiento en `.pt` y una inicialización intermedia tras 19.000 pasos.
- El validador de la propia model card indica que `looptrans_scale` es un repositorio de "student initialisation and saved training states"; tratar los checkpoints como modelos finales sería un error de uso.
- Cero descargas y cero "likes": no existe evidencia externa de que los artefactos funcionen fuera del entorno de entrenamiento del autor.
- La model card no documenta el dataset de entrenamiento, la longitud de contexto, los idiomas, las métricas de calidad ni las condiciones de reproducibilidad del entorno.
- Riesgo de alucinación: no aplica en el sentido de un LLM, pero existe riesgo de interpretar incorrectamente la máscara `m1-14x20` o los nombres de ablaciones (`A0R`, `A0F`, `A0K`) sin consultar los scripts referenciados; la model card no define estos acrónimos.
- Licencia Apache 2.0: permisiva para uso comercial, pero el estado "en desarrollo" y la ausencia de validación desaconsejan su uso en producción.
- Tamaño del repositorio (89,6 GB) y de los ficheros (2,89 GB por la inicialización en fp32): la descarga y el almacenamiento pueden suponer un cuello de botella, y no se ofrecen formatos cuantizados.
- Todos los valores de hardware en esta ficha son estimaciones derivadas del tamaño del modelo; no hay mediciones publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/ditmehaha/looptrans_scale
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
- No se han encontrado en la información proporcionada papers, blogs, repositorios de código ni demos adicionales más allá del propio repositorio de Hugging Face.

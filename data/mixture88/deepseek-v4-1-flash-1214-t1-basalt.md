# mixture88/DeepSeek-V4.1-Flash-1214-T1-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-T1-Basalt es un adaptador LoRA de un solo pase (single-pass) publicado por el usuario de Hugging Face mixture88 sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. No es un modelo completo, sino un conjunto de pesos diferenciales de rango 16 que debe combinarse con los pesos base de Flash 1214 y con el worker de inferencia Basalt compilado específicamente para este checkpoint. El adaptador se construye a partir del paso 128 corregido de "Loop v2" y añade 32 pasos adicionales de ajuste de un solo pase sobre las capas 24 a 37, dejando las capas 38 y 39 congeladas.

El interés técnico del artefacto reside en su carácter experimental y en la documentación inusualmente detallada de su proceso de ajuste: se especifica el esquema de tres slots del exportador, el número exacto de tensores verificados (428 en FP32, de los cuales 420 matrices LoRA activas con 27.467.776 parámetros), la semilla, el learning rate, el calendario de decaimiento coseno y las métricas de validación sobre un conjunto de desarrollo de 98 tareas. Está pensado para el ecosistema Basalt, un motor de inferencia en C++/CUDA que requiere compilación propia y una toolchain CUDA 13.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de rango 16 con escala 2 sobre un modelo base transformer de 40 capas (DeepSeek-V4.1-Flash-1214) |
| Parámetros totales | 27.467.776 parámetros LoRA activos (420 matrices); los pesos base son independientes |
| Parámetros activos | no disponible (el modelo base es de tipo MoE con expertos compartidos, pero no se detalla el recuento en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP4 nativo en el modelo base; el adaptador se exporta en FP32 |
| Idiomas soportados | inglés (en), ruso (ru) |
| Licencia | MIT (con licencias adicionales para el motor, el trainer y MLX) |
| Formato de pesos | Exportación de seis ficheros con esquema de tres slots (`core/` y `coda/`), más `manifest.json`, `metrics.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 con escala 2 sobre cinco sitios de proyección de atención y tres sitios de proyección de expertos compartidos por capa, únicamente en las capas 24 a 37. Las capas 38 y 39 permanecen congeladas. No hay entrada recurrente, ni visita repetida de capas, ni contraste de estados ocultos: el worker visita cada capa una sola vez. El loader verifica los 428 tensores FP32, incluyendo ocho tensores de entrada no usados con puertas a cero, y la ruta GPU selecciona las 420 matrices LoRA.

El entrenamiento partió del paso 128 corregido de Loop v2 y ejecutó 32 pasos de ajuste de un solo pase con estado Adam reiniciado, semilla 1215, warmup de cuatro pasos, learning rate máximo de 3e-6 y decaimiento coseno en un calendario de 32 pasos. La ejecución seleccionada cubrió 224 ejemplos supervisados y 32 extracciones de retención. Se usó el trainer mlx-stq-trainer con la computación MXFP4 corregida descrita en la release v2. Los ejemplos de entrenamiento y los registros por tarea son privados, por lo que las puntuaciones agregadas no permiten reproducir el entrenamiento.

## Capacidades

- Generación de texto y modelado de lenguaje en inglés y ruso, heredadas del modelo base Flash 1214.
- Ajuste fino diferencial sobre proyecciones de atención y de expertos compartidos en las capas 24 a 37.
- No se documentan capacidades de tool calling, function calling ni razonamiento multi-paso en la información disponible.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.
- El artefacto no es autónomo: requiere el pack de modelo Basalt de Flash 1214 y el worker `bin/basalt` compilado con los parches incluidos.

## Casos de uso

- Investigación sobre ajuste eficiente de modelos: el adaptador sirve como caso de estudio reproducible de LoRA de un solo pase sobre un modelo MoE de 40 capas, con métricas de pérdida por tarea y comparación emparejada frente a un control.
- Evaluación de motores de inferencia alternativos: permite validar el motor Basalt (C++/CUDA) frente a otras rutas de despliegue, usando los checks de paridad `ds41_loop_math`, `ds41_attn_index_parity` y `ds41_prefill_index_parity`.
- Experimentación con cuantización MXFP4: el adaptador está entrenado y evaluado sobre la ruta MXFP4 nativa con backend MLX CUDA corregido, lo que lo hace adecuado para estudiar el impacto de la cuantización en el ajuste.
- Desarrollo de pipelines de ajuste diferencial: el esquema de tres slots y el manifiesto de procedencia sirven de plantilla para exportar adaptadores con trazabilidad de revisiones y digests de ficheros.
- Reproducción de experimentos de alineación ligera: los 32 pasos con learning rate 3e-6 y decaimiento coseno sobre 224 ejemplos supervisados son un punto de partida para estudiar la sensibilidad al calendario de ajuste.
- Validación de infraestructura GPU: las comprobaciones de paridad de índices y de replay de grafo en CUDA permiten verificar la corrección numérica del backend antes de desplegar modelos mayores.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de pérdida (negative log likelihood media) sobre un conjunto de desarrollo de 98 tareas y 19.481 posiciones supervisadas, con logs naturales sobre el modelo MXFP4 nativo y backend MLX CUDA corregido:

| Comparación emparejada | Resultado |
|---|---:|
| Pérdida NLL media del control LoRA de un pase (paso 128 corregido) | 0,21386084 |
| Pérdida NLL media del adaptador ajustado | 0,20864715 |
| Reducción media de pérdida por tarea | +0,00521369 |
| Reducción de pérdida ponderada por tokens | +0,00350572 |
| Tareas con menor pérdida | 93 |
| Tareas con mayor pérdida | 5 |
| Empates | 0 |

El conjunto de desarrollo se usó para seleccionar el checkpoint, por lo que estas puntuaciones son exploratorias y no establecen precisión en generación libre, éxito de herramientas, corrección de código, calidad visual, throughput ni rendimiento tras cuantización. No se reporta conjunto de test independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base Flash 1214, cuyos pesos son independientes del adaptador (el repo del adaptador ocupa 0,1 GB).
- GPU recomendadas: RTX 4090 (los comandos de compilación del README apuntan a arquitectura CUDA 89); se admite un segundo GPU en modo peer.
- Cabe en GPU consumer: sí, según el README el objetivo de compilación es RTX 4090, aunque el consumo real depende del modelo base.
- Opciones de despliegue: worker `bin/basalt` compilado con CMake, Ninja, Git y compilador C++20 sobre Linux con toolchain CUDA 13; se requieren los parches `basalt-1214-loop.patch`, `iq-tier.patch`, `control-t1.patch` y `fit-t1.patch`. El modo split-layer no está soportado. En contenedor, montar el snapshot en solo lectura.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-T1-Basalt | Adaptador LoRA (rango 16) | 27.467.776 (LoRA) | no disponible | MIT | Hugging Face, 0 descargas, 0 likes |
| DeepSeek-V4.1-Flash-1214-Loop (paso 128 corregido) | Checkpoint de referencia del mismo linaje | no disponible | no disponible | no disponible | Hugging Face (mixture88) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | Modelo base | no disponible | no disponible | no disponible | Hugging Face (deepseek-ai) |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: sin el pack Basalt de Flash 1214 y el worker compilado no puede ejecutarse.
- Las métricas publicadas son exploratorias y proceden del conjunto de desarrollo usado para seleccionar el checkpoint; no hay test independiente.
- No se han medido precisión en generación libre, éxito de tool calling, corrección de código, calidad visual, throughput ni rendimiento tras cuantización.
- Los ejemplos de entrenamiento y los registros por tarea son privados, lo que impide reproducir el entrenamiento.
- Solo se declaran inglés y ruso como idiomas soportados.
- El modo split-layer no está soportado y se requiere una toolchain CUDA 13 concreta y una revisión específica del repositorio Basalt-Ada.
- Existen licencias adicionales para el motor, el trainer y MLX que deben revisarse además de la licencia MIT del adaptador.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplican los del modelo base.
- El artefacto es un experimento comunitario independiente, no un lanzamiento oficial de DeepSeek.

## Enlaces

- Hugging Face: https://huggingface.co/mixture88/DeepSeek-V4.1-Flash-1214-T1-Basalt
- Checkpoint de origen (Loop v2 paso 128 corregido): https://huggingface.co/mixture88/DeepSeek-V4.1-Flash-1214-Loop/tree/5e234edc344766c26495f7d7dce4173c83219d79
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Trainer: https://github.com/jasontitus/mlx-stq-trainer/tree/96dfadf0a7ef28f210e78208d16bdef84bf63462
- Motor Basalt-Ada: https://github.com/KurrynDev13/Basalt-Ada (revisión b9ea827aa27ef32e034833e67e9360d228631195)

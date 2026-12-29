# DAVIAN-Robotics/PointmapVLA-Pretrained

## Resumen

PointmapVLA-Pretrained es el punto de partida (pretrained checkpoint) de la familia de modelos vision-language-action (VLA) PointmapVLA, desarrollados por DAVIAN-Robotics. Se trata de un modelo que combina el backbone vision-language Qwen3.5-4B con dos componentes propios: un codificador de pointmaps (una copia de la torre de visión que procesa pointmaps XYZ métricos en el marco base del robot) y un experto de acciones DiT de 32 capas con flow matching que lee los estados ocultos de cada capa del backbone y predice un bloque de acciones normalizadas. En total suma 6,08 B de parámetros en bf16.

El modelo no está pensado para ejecutarse directamente como política: es la inicialización para hacer fine-tuning sobre un robot y un layout de acciones concretos. Su relevancia ahora radica en que propone una forma explícita y métrica de inyectar información 3D (pointmaps) junto a los tokens RGB, algo poco habitual en modelos VLA de código abierto, y en que ofrece un proceso de preentrenamiento documentado sobre 76,3 M de frames de robot enriquecidos con pointmaps y 10,7 M de muestras de VQA espacial 3D, además de checkpoints derivados ya publicados para RoboCasa y LIBERO.

La disponibilidad es abierta: pesos en safetensors (~11 GB), licencia MIT (con pesos derivados de Qwen3.5-4B bajo Apache 2.0) y código de entrenamiento y evaluación en el repositorio de GitHub del proyecto.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM Qwen3.5-4B + codificador de pointmaps (copia de la torre de visión) + experto de acciones DiT de 32 capas con flow matching por capas (layer-wise) |
| Parametros totales | 6,08 B |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en bf16; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el backbone Qwen3.5-4B es multilingüe, pero no se detallan las lenguas evaluadas) |
| Licencia | MIT (código y pesos de esta release); pesos derivados de Qwen3.5-4B bajo Apache License 2.0 |
| Formato de pesos | safetensors (3 shards, índice `model.safetensors.index.json`, ~11 GB en bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B como backbone vision-language y le añade dos bloques. Por un lado, un codificador de pointmaps que es una copia de la torre de visión y consume pointmaps XYZ métricos en bruto en el marco base del robot (construidos a partir de profundidad, parámetros intrínsecos, extrínsecos cámara-mundo y la pose de la base); sus características se suman patch a patch a los tokens RGB. Por otro lado, un experto de acciones DiT de 32 capas con flow matching por capas que lee los estados ocultos del backbone en cada capa mediante proyecciones por capa (`project_layers.*`) y predice un bloque de acciones normalizadas, resueltas con 4 pasos Euler en inferencia. Las claves del state dict se agrupan en `qwen_vl_interface.model.*`, `pointmap_encoder.*`, `action_model.*` y `project_layers.*`; la cabeza del modelo de lenguaje está atada al embedding de tokens.

El preentrenamiento se realizó en dos etapas sobre 76,3 M de frames de robot enriquecidos con pointmaps y 10,7 M de muestras de VQA espacial 3D emparejadas con pointmaps, con batch global de 368. La etapa 1 (50.000 pasos) usó predicción de siguiente token sobre las muestras de VQA y predicción discreta (tokenizada) de acciones sobre los datos de robot. La etapa 2 (50.000 pasos) introdujo la predicción de acciones mediante flow matching con el experto DiT, co-entrenada con los datos de VQA. El checkpoint resultante incluye una cabeza de acciones genérica de 32-D (17 dimensiones reales: posición del efector final 3, rotación 6-D como las dos primeras filas de la matriz de rotación, gripper 1, articulaciones 7 y padding) y una cabeza de estado de 17-D. Los datos y el código de preentrenamiento no forman parte de esta release; `config.yaml` registra arquitectura y receta de datos, y `dataset_statistics.json` guarda estadísticas informativas de acciones y estado.

## Capacidades

- Generación de políticas de acción para manipulación robótica: predice bloques (chunks) de acciones normalizadas a partir de observaciones y una instrucción en lenguaje natural.
- Percepción 3D explícita: consume pointmaps XYZ métricos en el marco base del robot, añadidos a los tokens RGB.
- Razonamiento espacial 3D: preentrenado sobre 10,7 M de muestras de VQA espacial 3D, lo que aporta comprensión de relaciones espaciales en escenas.
- Entrada multimodal: vistas RGB, instrucción de lenguaje, estado propioceptivo del robot y pointmaps métricos.
- Predicción de estado (cabeza de 17-D) además de acciones.
- Modo de decodificación por flow matching con 4 pasos Euler (inferencia rápida en el experto de acciones).
- Transferencia de conocimiento entre layouts de acción: al cargar en fine-tuning, los canales compartidos (posición del efector, rotación r6, gripper) se copian y el resto se reinicializa.
- Integración con el framework starVLA / PointmapVLA (`from_pretrained`, configuración de entrenamiento).
- No dispone de tool calling, function calling ni capacidades de agente multi-paso documentadas.
- No tiene soporte de audio ni se documenta cuantización específica.

## Casos de uso

- Fine-tuning para manipulación doméstica en simulación: usar el checkpoint como `trainer.pretrained_checkpoint` en las recetas de RoboCasa kitchen-24 para obtener una política de cocina con 78,2 ± 0,9 % de éxito tras el ajuste.
- Fine-tuning para benchmarks de manipulación general: emplear las recetas de LIBERO y LIBERO-Plus para obtener políticas de 99,0 ± 0,1 % y 92,4 ± 0,3 % en los cuatro suites evaluados.
- Investigación en modelos VLA conscientes de 3D: base para experimentar con codificadores de pointmaps y comparar la ganancia frente a VLA puramente RGB.
- Transferencia a nuevos robots: iniciar el entrenamiento con un brazo distinto redefiniendo las dimensiones de la cabeza de acciones y el estado; los canales comunes (efector, rotación r6, gripper) ya vienen preentrenados.
- Desarrollo de pipelines de percepción 3D en robot: reutilizar el codificador de pointmaps como tower para tareas de VQA espacial 3D emparejadas con nubes de puntos métricas.
- Prototipado de políticas en píxeles con requisito de profundidad: escenarios donde existan cámaras RGB-D y calibration conocida (intrínsecos y extrínsecos), lo que permite construir pointmaps métricos sin sensores adicionales.
- Base para ablaciones sobre flow matching vs predicción discreta de acciones, aprovechando que el preentrenamiento documenta ambas fases y los mismos datos.

## Benchmarks y rendimiento

El checkpoint preentrenado no se evalúa directamente. Los datos disponibles corresponden a los fine-tunes derivados publicados:

| Fine-tune | Benchmark | Tasa de éxito (%) |
|---|---|---|
| PointmapVLA-RoboCasa | RoboCasa kitchen-24 | 78,2 ± 0,9 |
| PointmapVLA-LIBERO | LIBERO (4 suites) | 99,0 ± 0,1 |
| PointmapVLA-LIBERO | LIBERO-Plus | 92,4 ± 0,3 |

No se han publicado resultados de benchmarks para el checkpoint preentrenado en la información disponible.

## Requisitos de hardware

- VRAM para inferencia (estimación a partir de 6,08 B parámetros): ~12 GB en bf16, ~6-7 GB en FP8/INT8 si se cuantiza externamente; el experto DiT con 4 pasos Euler añade activaciones ligeras sobre el backbone.
- GPU recomendadas: A100/H100 para entrenamiento e inferencia de referencia; L40S/A6000 como alternativas de memoria similar; RTX 4090/5090 (24/32 GB) suficientes para inferencia bf16 de una sola instancia.
- Consumer GPU: cabe en RTX 4090/5090 en bf16 (~12 GB), así como en GPUs con 16 GB o más si se cuantiza a 8 bits o se reduce longitud de secuencia.
- Entrenamiento: el autor indica que cuatro GPUs es el mínimo para fine-tuning; las recetas se ejecutan en `scripts/train.sh` con configuración YAML.
- Despliegue: framework `pointmapvla`/`starVLA` (`PointmapVLA.from_pretrained`); no se documenta soporte para vLLM, TGI, llama.cpp ni Ollama, ni existen variantes GGUF publicadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entrada 3D | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PointmapVLA-Pretrained | 6,08 B | no disponible | Pointmaps XYZ métricos | MIT (pesos Apache 2.0 por Qwen3.5-4B) | Pesos safetensors + código en GitHub |
| PointmapVLA-RoboCasa | no disponible | no disponible | Pointmaps XYZ métricos | MIT | Checkpoint fine-tune publicado |
| PointmapVLA-LIBERO | no disponible | no disponible | Pointmaps XYZ métricos | MIT | Checkpoint fine-tune publicado |

No hay modelos comparables con datos de benchmark en la información proporcionada más allá de los propios fine-tunes de la familia.

## Limitaciones y advertencias

- Este checkpoint no es una política servible: el servidor de evaluación necesita el registro de datos de fine-tuning para desnormalizar acciones, y los embodimentes de preentrenamiento (`interndata_m1`, `droid`) no se incluyen en la release. Debe usarse únicamente como `trainer.pretrained_checkpoint`.
- La cabeza de acciones de 32-D (17-D real) y la de estado de 17-D son una conveniencia de preentrenamiento; hay que fine-tunear con el layout del robot objetivo antes de cualquier uso.
- Sin profundidad no hay pointmap: el modelo se entrenó con pointmaps presentes y requiere RGB-D, intrínsecos, extrínsecos y pose de la base para construir la entrada.
- Las acciones se predicen en espacio normalizado; la desnormalización debe hacerse con las estadísticas del conjunto de fine-tuning.
- Los fine-tunes publicados solo cubren benchmarks de simulación (RoboCasa, LIBERO, LIBERO-Plus); no se ha validado en robots físicos en esta release.
- La licencia MIT de la release convive con la Apache 2.0 de Qwen3.5-4B en la porción de pesos derivada; es necesario respetar el `NOTICE` del repositorio.
- No se detallan contextos máximos, idiomas evaluados ni sesgos de los datos de preentrenamiento, que no se liberan.
- El tamaño de contexto limitado del backbone y la ausencia de tool calling impiden usar este modelo como agente conversacional complejo.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/DAVIAN-Robotics/PointmapVLA-Pretrained)
- [Repositorio PointmapVLA (código, recetas de fine-tuning y arnés de evaluación)](https://github.com/DAVIAN-Robotics/PointmapVLA)
- [PointmapVLA-RoboCasa](https://huggingface.co/DAVIAN-Robotics/PointmapVLA-RoboCasa)
- [PointmapVLA-LIBERO](https://huggingface.co/DAVIAN-Robotics/PointmapVLA-LIBERO)

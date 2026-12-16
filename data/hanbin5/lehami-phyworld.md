# hanbin5/lehami-phyworld

## Resumen

LeHami-PhyWorld es un repositorio de investigación publicado por el usuario hanbin5 que contiene checkpoints, resultados de evaluación, informes y vídeos de rollouts de un experimento sobre predictores LeHami (dinámica latente con estructura hamiltoniana) aplicados al dataset PhyWorld parabola. El objetivo del experimento es comprobar si los predictores LeHami mantienen una velocidad fuera de rango (5,25 unidades/s frente a un rango de entrenamiento de 1,0 a 4,0 unidades/s), donde DINO-WM y LeWM tienden a atraerla hacia el rango visto durante el entrenamiento.

No es un modelo de lenguaje, sino un conjunto de world models (modelos del mundo) en el sentido de JEPA (Joint Embedding Predictive Architecture), con predictores que imponen una estructura hamiltoniana sobre la dinámica latente. El repositorio ocupa 11,5 GB repartidos en cuatro partes e incluye pesos en formato PyTorch (`.pt`), configuraciones, logs, arrays NumPy y vídeos de evaluación.

Su relevancia es metodológica: proporciona evidencia reproducible sobre generalización fuera de distribución (OOD) en modelos del mundo físicos, comparando tres arquitecturas de predictor (MLP, cuadrática y transformer) y varios esquemas de codificador (entrenado desde cero, inicializado desde LeWM, congelado, o DINOv2 congelado de DINO-WM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JEPA (world model) con predictor de dinámica latente y estructura hamiltoniana; brazos A (MLP), B (transformador cuadrático) y C (transformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada de frames de vídeo de 224 px; ventana de frames de contexto no especificada) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (el dataset PhyWorld de origen se cita como CC BY 4.0) |
| Formato de pesos | PyTorch `.pt` (state dict del módulo JEPA: encoder, projector, action encoder, predictor); arrays `.npz` para evaluaciones |

## Arquitectura y entrenamiento

El experimento se basa en la librería LeHami (repositorio `rominay/LeHami`), que implementa predictores de dinámica latente con estructura hamiltoniana dentro de un marco JEPA. Cada checkpoint almacena el state dict del módulo JEPA completo (encoder, projector, action encoder y predictor), salvo en el caso K6, donde el encoder no se incluye porque las características de DINOv2 se almacenan previamente y solo se entrenan projector, action encoder y predictor.

Se evalúan tres familias de predictor: brazo A (MLP para la transformación T), brazo B (T cuadrática) y brazo C (transformer). Los regímenes de entrenamiento son: LH-P (entrenado desde cero con el predictor), K2 (inicializado desde el encoder de LeWM run1 y entrenado con el predictor), K5 (encoder de LeWM run1 congelado), K6 (DINOv2 congelado de DINO-WM, con entrada CLS o media de tokens de patch) y una referencia con el predictor de LeWM sobre características DINOv2 CLS congeladas. Los checkpoints juzgados corresponden al paso 61.170 (el paso 30.000 se usa solo como tendencia). Los datos de entrenamiento son vídeos de PhyWorld parabola (1.056 vídeos de evaluación a 224 px, con acciones nulas y anotaciones de radio, velocidad y posición de la bola).

## Capacidades

- Predicción de dinámica latente en vídeo para escenas físicas del dataset PhyWorld (parábola).
- Rollouts multi-paso de trayectorias de una bola con velocidad inicial fuera del rango de entrenamiento.
- Evaluación de generalización fuera de distribución mediante una "puerta" (gate) de rango interno y una sonda (probe) que lee la velocidad de un paso rápido.
- Comparación controlada entre arquitecturas de predictor (MLP, cuadrática, transformer) y esquemas de encoder (desde cero, preentrenado, congelado, DINOv2).
- No soporta generación de texto, tool calling, agentes, capacidades multilingües ni visión en el sentido de un VLM: es un modelo del mundo para vídeo físico.

## Casos de uso

- Investigación en world models: reproducir el experimento de generalización OOD comparando LeHami con DINO-WM y LeWM usando los checkpoints e informes incluidos en el repositorio.
- Estudio de estructura hamiltoniana en dinámica latente: analizar si imponer una estructura hamiltoniana en el predictor (brazo B, cuadrático) preserva velocidades fuera de rango mejor que un MLP o un transformer.
- Evaluación de encoders congelados: usar los checkpoints K6 (DINOv2 congelado, entrada CLS o media de patches) para medir cuánto depende la extrapolación de la calidad del encoder frente al predictor.
- Reproducción de benchmarks de física: ejecutar los scripts del repositorio `jongmin-s-multicore/thread0` (rama `hanbin5/lehami-phyworld`, carpeta `lehami_phyworld/`) sobre los 1.056 vídeos de evaluación de PhyWorld parabola.
- Análisis de rollouts cualitativos: revisar los vídeos de siete paneles (GT, DINO-WM, DINOv2+LeHami A/B, LeWM, LeWM+LeHami A/B) para inspeccionar visualmente el comportamiento OOD.
- Docencia y divulgación sobre JEPA y modelos del mundo: los informes en `reports/` y los arrays de evaluación permiten ilustrar conceptos de latentes, sondas y puertas de rango con datos reales.

## Benchmarks y rendimiento

Los resultados publicados en la model card se refieren a la velocidad leída por la sonda en el paso rápido (valor real 5,25; rango de entrenamiento 1,0-4,0). Se muestran dos semillas cuando están disponibles.

| Setting | Encoder | Brazo A (MLP T) | Brazo B (cuadrática T) | Brazo C (transformer) |
|---|---|---|---|---|
| LH-P | desde cero con el predictor | gate fail (ambas semillas) | gate fail (ambas semillas) | gate fail (ambas semillas) |
| K2 | LeWM run1, entrenado con el predictor | follows (5,97; 5,21) | follows (6,16; 6,12) | gate fail (semilla 0) |
| K5 | LeWM run1, congelado | between (5,08; 4,69) | follows (5,82; 5,74) | gate fail (semilla 0) |
| K6 (CLS) | DINOv2 congelado de DINO-WM, entrada CLS | gate fail (ambas semillas) | between (4,49; 4,44) | no ejecutado |
| K6 (media de patches) | DINOv2 congelado, media de tokens de patch | pulled (3,38; 3,46) | between (4,69; 4,61) | no ejecutado |
| Referencia | DINO-WM 4,00 (pulled); LeWM runs 1-3: 3,05; 3,20; 3,39 (pulled); predictor LeWM sobre DINOv2 CLS congelado, semillas 0-2: 1,93; 1,68; 1,67 (semilla 1 pulled, semillas 0 y 2 gate fail) | | | |

En K5, el bootstrap emparejado del paso rápido, B − A, es 0,740 [0,589; 0,893] (semilla 0) y 1,053 [0,886; 1,228] (semilla 1). En K6, tres de los cuatro brazos pasan la puerta en ambas semillas y ambos brazos B quedan en "between". Los informes en `reports/` contienen todos los valores y definiciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio completo ocupa 11,5 GB, pero los checkpoints individuales son de tamaño no especificado.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: los pesos están en PyTorch `.pt`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un world model de este tipo). El código de referencia está en el repositorio `jongmin-s-multicore/thread0`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Encoder | Comportamiento OOD en PhyWorld (velocidad leída) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LeHami-PhyWorld (este repo) | JEPA + predictor hamiltoniano | LeWM run1, DINOv2 congelado o desde cero | "follows" en K2/K5 brazo B (5,82-6,16); "between" en K6 brazo B (4,44-4,69); "pulled" o gate fail en otros brazos | no disponible | Hugging Face (11,5 GB) |
| DINO-WM | World model con DINOv2 | DINOv2 | 4,00 (pulled) | no disponible | citado como referencia en el repo |
| LeWM (runs 1-3) | World model | encoder propio | 3,05; 3,20; 3,39 (pulled) | no disponible | checkpoints en el repo (10 épocas) |
| Predictor LeWM sobre DINOv2 CLS congelado | World model + predictor | DINOv2 congelado | 1,93; 1,68; 1,67 (semilla 1 pulled, semillas 0 y 2 gate fail) | no disponible | incluido en Parte 4 del repo |

## Limitaciones y advertencias

- Es un artefacto de investigación, no un modelo listo para producción: no hay pipeline, licencia ni idiomas declarados en la ficha de Hugging Face.
- El alcance es muy acotado: un único dataset (PhyWorld parabola) y una única tarea (mantener una velocidad fuera de rango en un rollout).
- Los resultados varían fuertemente entre semillas y entre brazos; varios brazos fallan la puerta de rango interno, por lo que las conclusiones deben leerse junto con los informes de `reports/`.
- El repositorio está dividido en cuatro partes con hashes (`SHA256SUMS*`) y rutas internas que hacen referencia a `$DINO_WORK/...`; es necesario reconstruir la estructura de directorios para reproducir.
- Los vídeos de entrenamiento no están incluidos en el repositorio.
- La licencia del modelo no está declarada; el dataset PhyWorld de origen se cita como CC BY 4.0, pero eso no implica que los pesos derivados compartan esa licencia.
- No hay información sobre sesgos, alucinación o comportamiento fuera del dominio PhyWorld.

## Enlaces

- Hugging Face: https://huggingface.co/hanbin5/lehami-phyworld
- Código y write-up: https://github.com/jongmin-s-multicore/thread0 (rama `hanbin5/lehami-phyworld`, carpeta `lehami_phyworld/`)
- Librería LeHami: https://github.com/rominay/LeHami
- Dataset de origen: magicr/phyworld (citado en los tags de la model card)

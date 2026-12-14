# fastforks/gmflow

## Resumen

GMFlow es un modelo de estimación de flujo óptico (optical flow) que reformula la tarea como un problema de *matching* global entre dos imágenes. Desarrollado originalmente por Xu, Zhang, Cai, Rezatofighi y Tao (2022), esta ficha corresponde al repositorio `fastforks/gmflow`, un paquete experimental que no aloja pesos propios: descarga los pesos de los autores originales (release de UniMatch, Xu et al. 2023) desde sus enlaces y los verifica mediante SHA-256.

El modelo recibe dos imágenes RGB consecutivas y devuelve, por píxel, el movimiento (dx, dy en píxeles) del primer fotograma al segundo. La arquitectura combina un extractor CNN de características a resolución 1/8, un Transformer con self-attention y cross-attention (ventanas desplazadas) que hace que las características de ambas imágenes se condicionen mutuamente, y una capa de self-attention final que propaga el flujo hacia zonas ocluidas. Existen variantes `scale2` que repiten el proceso a 1/4 con matching local y variantes `regrefine6` que añaden seis refinamientos locales tipo RAFT.

Su relevancia actual es doble: por un lado, ofrece una implementación de referencia de flujo óptico basada en matching global, útil para investigación en visión por computador; por otro, el wrapper `fastforks` añade verificación de integridad de pesos y dos backends (`portable` y `kernels`), lo que facilita su uso reproducible en pipelines de estimación de movimiento. Está marcado como *tier experimental* y el repositorio de Hugging Face contiene únicamente la model card, sin pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN (features a 1/8) + Transformer con self- y cross-attention (ventanas desplazadas) + self-attention de propagación; variantes con refinamiento local tipo RAFT |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: par de imágenes de cualquier H×W ≥ 64, con padding a múltiplo de 16 o 32 según variante) |
| Tipos de cuantización | fp16 (probado en el wrapper); no se documentan otras |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Código: MIT AND Apache-2.0 AND BSD-3-Clause; pesos: los autores no declaran licencia separada (ver "see-model-card"); uso comercial asumido como permitido |
| Formato de pesos | `.pth` (PyTorch); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

GMFlow trata el flujo óptico como un problema de *global matching*: un extractor CNN produce características a resolución 1/8 de cada imagen; un Transformer con self-attention y cross-attention (con ventanas desplazadas) hace que las características de ambas imágenes se condicionen mutuamente; el flujo se calcula como la posición esperada del mejor match sobre toda la imagen; y una capa de self-attention propaga ese flujo hacia las regiones ocluidas donde no hay correspondencia directa. Las variantes `scale2` repiten el proceso a resolución 1/4 con matching local, y las variantes `regrefine6` añaden seis refinamientos locales tipo RAFT sobre el resultado.

Los datos de entrenamiento documentados son FlyingChairs (Freiburg) y Freiburg SceneFlow (FlyingThings3D, Driving, Monkaa), en el orden FlyingChairs → FlyingThings3D. Las variantes `mixdata` combinan varios de estos conjuntos; las variantes `things`, `sintel` y `sintelft` se ajustan sobre los conjuntos correspondientes. No se documenta el número de tokens ni una fase de RLHF/DPO (no aplica a un modelo de visión). La innovación técnica principal es la formulación del flujo como matching global con atención, en contraste con los enfoques iterativos locales de RAFT.

## Capacidades

- Estimación de flujo óptico denso entre dos imágenes RGB consecutivas (píxel a píxel, dx/dy).
- Manejo de oclusiones mediante propagación con self-attention.
- Matching global, lo que permite capturar movimientos grandes sin búsqueda local iterativa.
- Variantes con refinamiento local (`regrefine6`) para mayor precisión en bordes y detalles finos.
- Entrada de tamaño flexible: cualquier H×W ≥ 64, con padding a múltiplo de 16 (scale1) o 32 (scale2).
- Dos backends de ejecución: `portable` y `kernels` (kernels CUDA en `fastforks/kernels`).
- Verificación de integridad de pesos mediante SHA-256.
- No soporta tool calling, agentes, generación de texto, visión semántica ni capacidades multilingües: es un modelo puramente de flujo óptico.

## Casos de uso

- Estimación de movimiento en vídeo: dado un par de fotogramas consecutivos, el modelo devuelve el campo de flujo denso, útil para seguimiento de objetos y análisis de movimiento en secuencias.
- Estabilización de vídeo: el flujo entre fotogramas permite calcular la transformación necesaria para compensar el movimiento de cámara y aplicar estabilización.
- Interpolación de fotogramas: el flujo directo e inverso entre dos fotogramas alimenta algoritmos de interpolación temporal para generar fotogramas intermedios en postproducción o *frame rate upsampling*.
- Vehículos autónomos y robótica: estimación de movimiento aparente entre capturas consecutivas de cámara para odometría visual, detección de obstáculos en movimiento y análisis de escena (variantes `kitti` ajustadas al dominio de conducción).
- Análisis de movimiento en vídeo científico o deportivo: cuantificación de desplazamientos de píxeles en secuencias de alta resolución, con soporte probado hasta 1024×2048.
- *Preprocesado* para otras tareas de visión: el flujo óptico sirve como entrada auxiliar para segmentación de vídeo, predicción de trayectorias o *optical flow-guided* superresolución.
- Investigación en visión por computador: referencia reproducible para comparar formulaciones de matching global frente a enfoques iterativos locales (RAFT y derivados), con pesos verificados por hash.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de métricas (EPE, Fl-all) ni comparaciones numéricas con otros modelos. Los únicos datos de rendimiento documentados son de memoria: en una RTX 5060 Ti de 16 GB, en backend `portable` y fp16, la entrada 1024×2048 consume 5,4 GiB de pico asignado (6,0 reservado) para `gmflow-scale1-mixdata` y `gmflow-scale1-things`, y 6,3 GiB de pico asignado (13,1 reservado) para las variantes `scale2` y `regrefine6`.

## Requisitos de hardware

- VRAM estimada: 5,4 GiB de pico asignado (6,0 reservado) para variantes `scale1` a 1024×2048 en fp16; 6,3 GiB de pico asignado (13,1 reservado) para variantes `scale2` y `regrefine6` a la misma resolución.
- GPU recomendadas: RTX 5060 Ti 16 GB es la única probada explícitamente en la model card; por consumo de memoria, cabría en GPUs consumer con ≥ 8 GB para resoluciones moderadas y en A100/H100 para lotes grandes o resoluciones muy altas.
- Cabe en GPU consumer: sí, con al menos 8-16 GB de VRAM según variante y resolución.
- Opciones de despliegue: backends `portable` y `kernels` del paquete `fastforks` (PyTorch + CUDA); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de flujo óptico).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GMFlow (este) | Matching global con Transformer | no disponible | Par de imágenes, H×W ≥ 64 | MIT/Apache-2.0/BSD-3-Clause (código); pesos sin licencia separada | Pesos en S3 de los autores; wrapper en HF |
| RAFT | Refinamiento iterativo local | no disponible | Par de imágenes | BSD-3-Clause (según LICENSE-RAFT referenciado) | Repo oficial de Princeton |
| UniMatch | Matching con atención y múltiples escalas | no disponible | Par de imágenes | Según repo `autonomousvision/unimatch` | Repo oficial |

No se dispone de datos de benchmarks para comparar numéricamente el rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El repositorio de Hugging Face no contiene pesos: solo la model card. Los pesos se descargan de enlaces externos (S3 de los autores) y se verifican por SHA-256.
- Marcado como *tier experimental*: no debe asumirse estabilidad de API ni de resultados en producción.
- La licencia de los pesos no está declarada explícitamente por los autores; el wrapper asume uso comercial permitido a partir de las licencias del código, lo que conviene verificar antes de un uso comercial.
- Modelo puramente de visión: no procesa texto, no tiene capacidades multilingües ni de razonamiento.
- La estimación de flujo puede degradarse en regiones con oclusiones severas, texturas repetitivas o movimientos muy grandes fuera del rango de matching.
- La resolución de entrada debe tener H y W ≥ 64 y padding a múltiplo de 16 o 32; resoluciones muy altas incrementan el consumo de memoria (hasta 13,1 GiB reservados en variantes `scale2`).
- No se documentan sesgos específicos ni tasas de alucinación (no aplica en el sentido habitual), pero el rendimiento depende del dominio de entrenamiento (FlyingChairs, FlyingThings3D, KITTI, Sintel).
- No hay datos publicados de latencia ni throughput, lo que dificulta planificar despliegues en tiempo real.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/gmflow
- Repositorio del wrapper: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Código original (UniMatch): https://github.com/autonomousvision/unimatch
- Commit de referencia del código original: https://github.com/autonomousvision/unimatch/tree/943a99006950
- Model Zoo y evidencia de licencia: https://github.com/autonomousvision/unimatch/blob/943a99006950ab6c84ea72a72beb147fdd03c19a/MODEL_ZOO.md
- Pesos `gmflow-scale1-mixdata`: https://s3.eu-central-1.amazonaws.com/avg-projects/unimatch/pretrained/gmflow-scale1-mixdata-train320x576-4c3a6e9a.pth
- Pesos `gmflow-scale1-things`: https://s3.eu-central-1.amazonaws.com/avg-projects/unimatch/pretrained/gmflow-scale1-things-e9887eda.pth
- Pesos `gmflow-scale2-mixdata`: https://s3.eu-central-1.amazonaws.com/avg-projects/unimatch/pretrained/gmflow-scale2-mixdata-train320x576-9ff1c094.pth
- Pesos `gmflow-scale2-regrefine6-kitti`: https://s3.eu-central-1.amazonaws.com/avg-projects/unimatch/pretrained/gmflow-scale2-regrefine6-kitti15-25b554d7.pth
- Pesos `gmflow-scale2-regrefine6-mixdata`: https://s3.eu-central-1.amazonaws.com/avg-projects/unimatch/pretrained/gmflow-scale2-regrefine6-mixdata-train320x576-4e7b215d.pth
- Pesos `gmflow-scale2-regrefine6-sintelft`: https://s3.eu-central-1.amazonaws.com/avg-projects/unimatch/pretrained/gmflow-scale2-regrefine6-sintelft-6e39e2b9.pth
- Pesos `gmflow-scale2-regrefine6-things`: https://s3.eu-central-1.amazonaws.com/avg-projects/unimatch/pretrained/gmflow-scale2-regrefine6-things-776ed612.pth
- Pesos `gmflow-scale2-sintel`: https://s3.eu-central-1.amazonaws.com/avg-projects/unimatch/pretrained/gmflow-scale2-sintel-3ed1cf48.pth
- Pesos `gmflow-scale2-things`: https://s3.eu-central-1.amazonaws.com/avg-projects/unimatch/pretrained/gmflow-scale2-things-36579974.pth

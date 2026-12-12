# fastforks/hitnet

## Resumen

HITNet es un modelo de estimación de disparidad estéreo (stereo matching) publicado originalmente por Tankovich et al. en 2021 dentro de Google Research. El repositorio `fastforks/hitnet` es una model card de redistribución: no aloja pesos propios, sino que documenta cómo el framework fastforks descarga los checkpoints originales de los autores desde un espejo de terceros (PINTO model-zoo) y los verifica mediante SHA-256. El modelo resuelve el problema de calcular un mapa de disparidad denso a partir de un par de imágenes rectificadas izquierda/derecha, lo que permite derivar profundidad y reconstrucción 3D.

La arquitectura se basa en hipótesis de teselas inclinadas (slanted tile hypotheses) que se propagan y refinan de grueso a fino, una formulación jerárquica que evita el coste cuadrático de los métodos de coste volumétrico clásicos. Se distribuyen dos variantes: `hitnet-eth3d` (gris, disparidad máxima 128, orientada a ETH3D) y `hitnet-middlebury-d400` (media resolución, disparidad máxima 400, orientada a Middlebury). El modelo es relevante para pipelines de visión por computador que necesitan disparidad de alta resolución en GPU consumer, con backend portable y kernels CUDA optimizados.

El repositorio tiene un uso muy reducido (15 descargas, 0 likes) y la licencia de los pesos no está declarada explícitamente por los autores, lo que introduce incertidumbre legal para uso comercial. La información disponible se limita a la model card y a los benchmarks de velocidad y memoria publicados por fastforks; no hay datos de accuracy completos ni de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HITNet: propagación y refinamiento jerárquico de hipótesis de teselas inclinadas (slanted tile hypotheses), coarse-to-fine |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto); entrada de cualquier H x W >= 8, redimensionada o con padding interno |
| Tipos de cuantizacion | fp16 (portable y kernels); fp32 en la implementación original; TensorRT en fp16 |
| Idiomas soportados | no aplica (modelo de visión estéreo) |
| Licencia | Código Apache-2.0; pesos sin licencia declarada por los autores (`see-model-card`); uso comercial asumido como permitido por fastforks |
| Formato de pesos | checkpoints `.pb` de los autores (`eth3d.pb`, `middlebury_d400.pb`), descargados desde espejo PINTO model-zoo y verificados por SHA-256 |
| Tarea | stereo matching / estimación de disparidad (pipeline `depth-estimation`) |
| Salida | mapa de disparidad en píxeles, vista izquierda |
| Backends | `portable`, `kernels` (CUDA) |
| Variantes | `hitnet-eth3d@1`, `hitnet-middlebury-d400@1` |

## Arquitectura y entrenamiento

HITNet (Hierarchical Iterative Tile Refinement Network) formula el stereo matching como un problema de refinamiento iterativo de hipótesis de teselas inclinadas. En lugar de construir un volumen de coste 4D completo, el modelo propaga hipótesis de disparidad y de inclinación de superficie desde resoluciones gruesas hacia finas, refinándolas en cada nivel. Esta estrategia reduce drásticamente el uso de memoria frente a los métodos volumétricos y permite procesar imágenes de alta resolución. La implementación de fastforks ofrece dos backends: uno portable (compatible con `torch.compile` y exportación a ONNX/TensorRT) y otro con kernels CUDA específicos.

No se dispone de información sobre el número de parámetros, el volumen de datos de entrenamiento ni la composición del dataset: la model card indica explícitamente que los autores no declaran los datos de entrenamiento. Tampoco se documenta si hubo etapas de RLHF/DPO (no aplica a un modelo de visión) ni innovaciones adicionales más allá de la propia formulación de teselas inclinadas. Los checkpoints distribuidos son los originales de los autores, no reentrenados por fastforks.

## Capacidades

- Estimación de disparidad estéreo densa a partir de un par de imágenes rectificadas izquierda/derecha.
- Generación de mapas de profundidad derivados de la disparidad (pipeline `depth-estimation`).
- Soporte de dos variantes especializadas: ETH3D (imágenes en gris, disparidad máxima 128) y Middlebury (media resolución, disparidad máxima 400).
- Procesamiento de entradas de cualquier tamaño H x W >= 8, con redimensionado o padding interno.
- Ejecución en fp16 con backend portable y con kernels CUDA optimizados.
- Compatibilidad con `torch.compile`, exportación ONNX y TensorRT para despliegue en producción.
- Verificación de integridad de pesos mediante SHA-256.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Reconstrucción 3D y fotogrametría: a partir de un par estéreo rectificado se obtiene un mapa de disparidad que, junto con los parámetros intrínsecos de la cámara, permite generar nubes de puntos y mallas 3D. La variante `hitnet-eth3d` es adecuada para escenas en gris de disparidad moderada.
- Robótica móvil y navegación: la baja latencia del backend `kernels` (5,2 ms a 480x640 con `hitnet-eth3d`) permite estimar profundidad en tiempo real para evitación de obstáculos en robots con GPU consumer.
- Vehículos autónomos y ADAS: la variante `hitnet-middlebury-d400` cubre disparidades grandes (hasta 400 píxeles), útil para escenas con objetos cercanos y cámaras de alta resolución; el soporte TensorRT (74,9 ms a 994x1482) facilita el despliegue en plataformas embebidas con GPU.
- Inspección industrial y metrología: la capacidad de procesar imágenes de hasta 12 MP (3000x4000) con 6,4 GiB de memoria permite medir distancias y volúmenes en piezas de gran tamaño con una sola captura.
- Realidad aumentada y captura volumétrica: la generación de mapas de disparidad de alta resolución a partir de pares estéreo alimenta pipelines de reconstrucción de escena para aplicaciones de AR y telepresencia.
- Procesamiento por lotes en servidores: el backend portable con `torch.compile` (27,7 ms a 994x1482 para `hitnet-eth3d`) permite procesar grandes volúmenes de pares estéreo en pipelines offline de cartografía o análisis de vídeo.
- Investigación en visión por computador: como implementación de referencia reproducible con hashes verificados y benchmarks detallados, sirve para comparar métodos de stereo matching en condiciones controladas.

## Benchmarks y rendimiento

Los benchmarks publicados por fastforks miden velocidad y memoria en una RTX 5060 Ti 16 GB (sm_120), no accuracy completa. Se presentan a continuación los datos de latencia y memoria disponibles.

### Stereo, Middlebury 2014 half, 994x1482

| Modelo | Tiempo original fp32 (ms) | Tiempo original (ms) | Memoria pico original (MiB, alloc) |
|---|---|---|---|
| `hitnet-eth3d` | 234 | 182 | 2433 |
| `hitnet-middlebury-d400` | 637 | 483 | 6831 |

### Stereo sintético, 994x1482

| Modelo | Portable (ms) | Kernels (ms) | Aceleración kernels vs portable | Memoria pico portable (MiB, alloc/reserved) | Memoria pico kernels (MiB, alloc/reserved) |
|---|---|---|---|---|---|
| `hitnet-eth3d` | 67,6 | 23,2 | 2,9x | 848 / 1068 | 623 / 770 |
| `hitnet-middlebury-d400` | 176 | 53,1 | 3,3x | 1701 / 2154 | 1207 / 1514 |

### Velocidad y memoria a tamaños fijos (tiempo ms / alloc / reserved MiB)

| Modelo | Modo | 480x640 | 720x1280 | 1080x1920 | 12 MP 3000x4000 |
|---|---|---|---|---|---|
| `hitnet-eth3d` | portable | 18,1 / 221 / 336 | 40,2 / 659 / 1004 | 92,6 / 1134 / 2438 | 579,4 / 6558 / 11110 |
| `hitnet-eth3d` | kernels | 5,2 / 140 / 470 | 14,5 / 392 / 482 | 30,8 / 836 / 1004 | 181,7 / 4814 / 5758 |
| `hitnet-middlebury-d400` | portable | 35,8 / 602 / 838 | 108,8 / 1067 / 2222 | 251,7 / 2392 / 3814 | OOM |
| `hitnet-middlebury-d400` | kernels | 11,7 / 266 / 966 | 33,1 / 759 / 978 | 74,2 / 1695 / 2248 | 426,2 / 9604 / 12664 |

### torch.compile y TensorRT (994x1482)

| Modelo | Portable | compile | TensorRT fp16 | kernels | Preparación compile (s) | Preparación ONNX+engine (s) |
|---|---|---|---|---|---|---|
| `hitnet-eth3d` | 67,6 ms | 27,7 ms | 31,1 ms | 23,2 ms | 39,1 | 136 |
| `hitnet-middlebury-d400` | 176 ms | 71,5 ms | 74,9 ms | 53,1 ms | 55,4 | 166 |

### Arranque y primera llamada

| Modelo | Carga original (s) | Carga portable (s) | Carga kernels (s) | Primera llamada original (s) | Primera llamada portable (s) | Primera llamada kernels (s) |
|---|---|---|---|---|---|---|
| `hitnet-eth3d` | 0,31 | 0,18 | 0,27 | 2,06 | 0,45 | 0,28 |
| `hitnet-middlebury-d400` | 0,57 | 0,18 | 0,36 | 3,51 | 0,48 | 0,23 |

Los datos de accuracy sobre datasets públicos están parcialmente truncados en la información disponible: la model card menciona una evaluación con recorte central de 416x704 en los 27 pares de entrenamiento, pero no se han proporcionado los valores numéricos finales. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~140 MiB (kernels, 480x640) hasta ~9,6 GiB (kernels, 12 MP con `middlebury-d400`); el backend portable requiere más memoria (hasta 11 GiB reservados en 12 MP con `eth3d`).
- GPU recomendadas: RTX 5060 Ti 16 GB (hardware de referencia de los benchmarks); cualquier GPU NVIDIA con soporte CUDA y al menos 8 GB de VRAM para resoluciones medias; A100/H100 para lotes grandes o resoluciones de 12 MP en producción.
- Cabe en GPU consumer: sí, con 8-16 GB de VRAM para resoluciones de hasta 1080p; para 12 MP se recomienda 16 GB o más (la variante `middlebury-d400` en modo portable agota la memoria a 12 MP).
- Opciones de despliegue: backend portable de fastforks (PyTorch), `torch.compile`, exportación ONNX + TensorRT, kernels CUDA propios. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput: 5,2 ms a 480x640 con kernels (`eth3d`); 23,2 ms a 994x1482 con kernels; 181,7 ms a 12 MP con kernels (`eth3d`). El backend kernels es entre 2,9x y 3,3x más rápido que el portable en 994x1482.

## Comparativa con modelos similares

No se dispone de datos de accuracy ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa rigurosa con alternativas como RAFT-Stereo, CREStereo o STTR. La model card solo compara HITNet consigo mismo (implementación original frente a portable y kernels). Se indica por tanto: no disponible.

## Limitaciones y advertencias

- La licencia de los pesos no está declarada por los autores; fastforks asume que la licencia Apache-2.0 del código los cubre, pero esta suposición no está confirmada legalmente. Verificar antes de cualquier uso comercial.
- Los checkpoints se descargan de un espejo de terceros (PINTO model-zoo), no de Google; la integridad se verifica por SHA-256, pero la procedencia no es oficial.
- No se declaran los datos de entrenamiento, lo que impide evaluar sesgos de dominio (iluminación, materiales, escenas) ni la generalización a condiciones no vistas.
- Requiere pares de imágenes rectificadas; no realiza rectificación ni calibración estéreo.
- La variante `middlebury-d400` agota la memoria (OOM) en modo portable a 12 MP y consume ~9,6 GiB con kernels a esa resolución.
- Los benchmarks de accuracy están incompletos en la información disponible; no se pueden extraer conclusiones cuantitativas de calidad.
- El repositorio tiene un uso muy bajo (15 descargas, 0 likes) y no hay evidencia de mantenimiento activo más allá de la actualización de diciembre de 2026.
- Riesgo de alucinación no aplica (modelo de visión), pero sí de disparidades erróneas en regiones ocluidas, texturas repetitivas o superficies sin textura.
- No soporta entrada de vídeo nativa ni procesamiento temporal; cada par se procesa de forma independiente.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/hitnet
- Repositorio de código fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original de Google Research (commit f200f2b89d29): https://github.com/google-research/google-research
- Licencia del código original: https://github.com/google-research/google-research/blob/f200f2b89d29484bf0dd0fef0c3979ac8bed9af4/LICENSE
- Documentación de benchmarks de fastforks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Fichero `card.toml` con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/stereo/models/hitnet/card.toml
- Pesos originales (espejo PINTO model-zoo): https://s3.ap-northeast-2.wasabisys.com/pinto-model-zoo/142_HITNET/resources.tar.gz

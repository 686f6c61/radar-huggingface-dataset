# fastforks/mocha-stereo

## Resumen

MoCha-Stereo es un modelo de estimación de disparidad estéreo (stereo matching) desarrollado por Chen et al. en 2024, empaquetado aquí por el proyecto fastforks como `fastforks/mocha-stereo`. Resuelve el problema de correspondencia densa entre un par de imágenes rectificadas (izquierda/derecha) y devuelve un mapa de disparidad en píxeles para la vista izquierda, que es la base para obtener profundidad en visión estéreo.

La arquitectura combina un backbone EfficientNetV2-L, un volumen de correlación por canales de tipo "motif" junto a un volumen geométrico al estilo IGEV, actualizaciones Mogrifier LSTM en tres niveles y un paso de refinamiento, con 32 iteraciones de actualización. El repositorio es únicamente una model card: no aloja pesos, sino que fastforks descarga los checkpoints originales y los verifica contra hashes SHA-256.

Es relevante ahora porque ofrece una implementación optimizada (backends `portable` y `kernels`, además de soporte para `torch.compile` y TensorRT) con aceleraciones de hasta 3,8x frente al código original en fp32, manteniendo métricas de precisión equivalentes, lo que facilita su uso en pipelines de producción con requisitos de latencia ajustados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNetV2-L + volumen de correlación por canales (motif) + volumen geométrico estilo IGEV + Mogrifier LSTM en 3 niveles + refinamiento, 32 iteraciones |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada H x W >= 32, múltiplo de 32) |
| Tipos de cuantizacion | fp32, fp16 (fp16 no soportado o no finito en algunos casos; TensorRT en fp16) |
| Idiomas soportados | no aplica (entrada de imágenes, salida numérica) |
| Licencia | Código MIT; licencia de pesos no declarada explícitamente por los autores; la model card indica "licencia asumida MIT procedente del código" y "ver model card" |
| Formato de pesos | Checkpoints PyTorch `.pth` (no alojados en el repo; descargados desde los releases originales) |

## Arquitectura y entrenamiento

MoCha-Stereo parte de un extractor de características EfficientNetV2-L que alimenta dos volúmenes de coste construidos en paralelo: un volumen de correlación por canales de tipo motif y un volumen geométrico al estilo IGEV. Sobre esos volúmenes se aplican actualizaciones recurrentes mediante Mogrifier LSTM en tres niveles, seguidas de un paso de refinamiento, con un total de 32 iteraciones. Existen dos variantes: `mocha-v1-sceneflow` (checkpoint `mocha-stereo.pth`) y `mocha-v2-sceneflow` (checkpoint `mocha-V2.pth`), esta última descrita como reconstrucción no oficial, ya que los autores no publicaron código de la V2.

Los datos de entrenamiento declarados son Freiburg SceneFlow (FlyingThings3D, Driving y Monkaa). No se indica en la información disponible el número de tokens ni el uso de RLHF/DPO (no aplica a este tipo de modelo). La principal innovación práctica del empaquetado fastforks es el backend `kernels`, con kernels personalizados optimizados para CUDA, que reduce latencia y memoria frente al código original.

## Capacidades

- Estimación densa de disparidad estéreo a partir de un par de imágenes rectificadas izquierda/derecha.
- Salida de un mapa de disparidad en píxeles para la vista izquierda, base para cálculo de profundidad.
- Soporte de resoluciones variables: cualquier H x W >= 32, con padding a múltiplo de 32.
- Funcionamiento en fp32 y fp16.
- Soporte de `torch.compile` y exportación a ONNX/TensorRT para despliegue optimizado.
- Dos backends de ejecución: `portable` (PyTorch estándar) y `kernels` (kernels CUDA personalizados).
- Dos variantes de modelo disponibles: `mocha-v1-sceneflow` y `mocha-v2-sceneflow`.
- No soporta generación de texto, tool calling, agentes ni capacidades lingüísticas.

## Casos de uso

- Reconstrucción 3D en robótica y automatización industrial: a partir de un par estéreo calibrado, el modelo genera mapas de disparidad densos que alimentan pipelines de reconstrucción de profundidad; es adecuado para escenas cercanas y de control en tiempo real con el backend `kernels`.
- Sistemas de visión en vehículos autónomos y ADAS: la estimación de disparidad a resoluciones de hasta 1080x1920 con latencias de ~700 ms en GPU consumer lo hace viable para módulos de percepción en pruebas y prototipos.
- Medición de distancia en cámaras de seguridad y conteo de objetos: permite transformar pares estéreo en mapas de profundidad para segmentar personas y objetos frente a fondo.
- Escaneado y modelado de interiores con drones o cámaras móviles: el soporte de resoluciones altas (12 MP, con ~4,3 s en el backend `kernels`) permite obtener nubes de puntos de alta densidad de escenas interiores.
- Análisis de movimiento y seguimiento en vídeo: aplicando el modelo por fotograma sobre pares estéreo sincronizados se obtiene profundidad temporal para aplicaciones de tracking y detección de obstáculos.
- Prototipado de gafas o visores AR/VR: la generación de mapas de profundidad a baja latencia (135 ms a 480x640 con `kernels`) encaja en bucles de renderizado de aplicaciones de baja carga.
- Investigación en visión por computador: modelo de referencia para comparar algoritmos de stereo matching en conjuntos como ETH3D y Middlebury.

## Benchmarks y rendimiento

### Exactitud en conjuntos públicos (disparidad)

| Variante | Dataset | Métrica | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|---|---|
| `mocha-v1-sceneflow` | ETH3D two-view train | bad > 1 px % / EPE | 4.35 / 1.087 | 4.35 / 1.084 | 4.35 / 1.085 | 4.35 / 1.087 | 4.35 / 1.088 |
| `mocha-v1-sceneflow` | Middlebury 2014 trainingH | bad > 2 px % / EPE | 9.56 / 2.584 | 9.57 / 2.582 | 9.57 / 2.588 | 9.57 / 2.586 | 9.56 / 2.588 |
| `mocha-v2-sceneflow` | ETH3D two-view train | bad > 1 px % / EPE | 3.84 / 0.892 | 3.83 / 0.885 | no disponible | no disponible | no disponible |

### Velocidad y memoria (Middlebury 2014 half, 994x1482, RTX 5060 Ti 16 GB)

| Variante | Tiempo original fp32 (ms) | Tiempo original (ms) | Portable (ms) | Kernels (ms) | Speed-up vs original | Speed-up vs portable | Memoria pico (MiB, alloc/reserved) portable | Kernels |
|---|---|---|---|---|---|---|---|---|
| `mocha-v1-sceneflow` | 2148 | 1456 | 1057 | 382 | 3.8x | 2.8x | 1630 / 1888 | 1355 / 1462 |
| `mocha-v2-sceneflow` | 2054 | 1295 | 1034 | 378 | 3.4x | 2.7x | 1629 / 1848 | 1355 / 1486 |

### Velocidad a resoluciones fijas (tiempo ms / pico allocated / pico reserved MiB)

| Variante | Modo | 480x640 | 720x1280 | 1080x1920 | 12 MP 3000x4000 |
|---|---|---|---|---|---|
| `mocha-v1-sceneflow` | portable | 231.1 / 500 / 662 | 628.3 / 1078 / 1438 | 1484.8 / 2164 / 2688 | 10361.4 (n=3) / 12466 / 15520 |
| `mocha-v1-sceneflow` | kernels | 135.4 / 495 / 694 | 317.0 / 1055 / 1338 | 718.5 / 2092 / 2484 | 4396.8 (n=3) / 11664 / 14958 |
| `mocha-v2-sceneflow` | portable | 227.0 / 500 / 662 | 613.9 / 1078 / 1438 | 1451.9 / 2164 / 2688 | 10135.5 (n=3) / 12464 / 15164 |
| `mocha-v2-sceneflow` | kernels | 133.6 / 494 / 654 | 312.9 / 1054 / 1456 | 709.3 / 2091 / 2482 | 4316.6 (n=3) / 11664 / 14404 |

### Comparativa con `torch.compile` y TensorRT (994x1482)

| Variante | Portable | Compile | TensorRT fp16 | Kernels | Preparación compile | ONNX + engine |
|---|---|---|---|---|---|---|
| `mocha-v1-sceneflow` | 1057 ms | 735 ms | 447 ms | 382 ms | 154 s | 371 s |
| `mocha-v2-sceneflow` | 1034 ms | 713 ms | 437 ms | 378 ms | 148 s | 361 s |

## Requisitos de hardware

- VRAM estimada (memoria pico asignada): ~500 MiB a 480x640, ~1,1 GiB a 720x1280, ~2,2 GiB a 1080x1920 y ~12,5 GiB a 12 MP (3000x4000), en modo `portable` o `kernels`.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y fp16. Las pruebas oficiales se realizaron en una RTX 5060 Ti de 16 GB (sm_120). Para 12 MP conviene una GPU de 16 GB o superior (por ejemplo, RTX 4090, RTX 5080/5090, A100, H100). Para 1080x1920 basta una GPU de 8 GB en adelante; para resoluciones menores, una GPU consumer de 6-8 GB es suficiente.
- Cabe en GPU consumer: sí, sin problemas hasta 1080x1920 en GPUs de 8 GB; para 12 MP se recomienda 16 GB.
- Opciones de despliegue: PyTorch con backend `portable`, backend `kernels` de fastforks, `torch.compile`, exportación ONNX + TensorRT. No se indica soporte para llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 135 ms a 480x640 y 382 ms a 994x1482 con el backend `kernels` en RTX 5060 Ti 16 GB; el código original fp32 tarda 2148 ms en 994x1482. No se proporcionan cifras de throughput (imágenes por segundo) explícitas, pero pueden derivarse de la inversa de los tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / resolución | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| MoCha-Stereo (este) | Stereo matching denso (CNN + Mogrifier LSTM) | no disponible | Cualquier H x W >= 32, hasta 12 MP probado | Código MIT, pesos no declarados | PyTorch, fastforks | 32 iteraciones, volúmenes motif + IGEV |
| IGEV-Stereo | Stereo matching denso | no disponible | no disponible | MIT (según código original) | Repositorios públicos (referencia arquitectónica) | Base del volumen geométrico |
| RAFT-Stereo | Stereo matching denso (recurrente) | no disponible | no disponible | BSD-3 (según código habitual) | Repositorios públicos (princeton-vl) | Baseline común en benchmarks estéreo |
| Selective-Stereo | Stereo matching denso | no disponible | no disponible | MIT (según código habitual) | Repositorios públicos | Competidor reciente en Middlebury/ETH3D |

Los datos de los modelos comparables no están en la información proporcionada; se incluyen solo como referencia cualitativa y no se deben tomar como cifras verificadas.

## Limitaciones y advertencias

- La licencia de los pesos no está declarada explícitamente por los autores. La model card indica "MIT asumido del código" y "ver model card"; verificar antes de un uso comercial.
- `mocha-v2-sceneflow` es una reconstrucción no oficial; los autores publicaron el checkpoint pero no el código de la V2, lo que puede afectar a la reproducibilidad.
- El modelo asume pares de imágenes rectificadas y calibradas; sin rectificación correcta, la disparidad no será fiable.
- Requiere imágenes con H y W múltiplos de 32 (o padding); resoluciones muy grandes elevan el consumo de memoria (hasta ~12,5 GiB para 12 MP).
- No es un modelo generativo ni lingüístico: no tiene capacidades de texto, agentes ni tool calling; no se le pueden atribuir esas funciones.
- Las métricas de precisión de la variante `mocha-v2-sceneflow` en Middlebury y ETH3D solo están disponibles parcialmente (ETH3D sí; no se muestran filas para Middlebury en la información aportada).
- Tiempos medidos en una RTX 5060 Ti 16 GB (sm_120); en otras GPUs el rendimiento relativo puede variar.
- El repositorio no aloja los pesos; depende de la disponibilidad de los enlaces de releases originales y de la verificación SHA-256.
- Riesgo de artefactos en zonas de oclusión, texturas repetitivas o cambios de iluminación entre vistas, como es habitual en stereo matching denso.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/mocha-stereo
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernel-libs
- Código original MoCha-Stereo: https://github.com/ZYangChen/MoCha-Stereo (commit `78c5889c467f`)
- Evidencia de licencia: https://github.com/ZYangChen/MoCha-Stereo/blob/78c5889c467fe31414c9425f1280afc0a8f6c1a0/README.md#L69
- Checkpoint V1: https://github.com/ZYangChen/MoCha-Stereo/releases/download/MoCha-Stereo-V1/mocha-stereo.pth
- Checkpoint V2: https://github.com/ZYangChen/MoCha-Stereo/releases/download/MoCha-V2/mocha-V2.pth
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- `card.toml` con hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/stereo/models/mocha_stereo/card.toml

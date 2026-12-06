# Friday937/DepthPro2-MXFP8-Blackwell

## Resumen

DepthPro2-MXFP8-Blackwell es un conjunto de checkpoints pre-cuantizados en MXFP8 (formato FP8 de OCP) de la familia Depth Pro 2 de Apple, empaquetados para inferencia nativa en GPUs Blackwell (arquitectura `sm_120a`) sin dependencia de PyTorch. El autor, Friday937, no desarrolla el modelo original: deriva los pesos de los checkpoints oficiales `apple/DepthPro2-H`, `apple/DepthPro2-L`, `apple/DepthPro2-B` y `apple/DepthPro2-focal`, y los adapta para su uso con el motor `mc070309/depthpro2-cuda`.

El modelo resuelve estimacion de profundidad metrica monocular y de video, es decir, predice mapas de profundidad en unidades fisicas a partir de una sola imagen o secuencia, con un estimador de campo de vision (FoV) auxiliar. La relevancia de esta version concreta reside en la compresion: reduce el peso total de 5.304,3 MB en FP32 a 1.466,6 MB (factor 3,62x), manteniendo una fidelidad de coseno de 0,999531 frente a BF16 en la variante H+ y una coincidencia bit-exacta con la cuantizacion MXFP8 en vivo.

La familia cubre tres tamanos de backbone ViT (872M, 326M y 108M parametros) mas un estimador focal de 23,5M. La licencia es Apple AMLR, restringida a investigacion no comercial, lo que limita su uso en produccion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ViT (DINOv3) con decodificador DPT y cabeza de profundidad inversa; estimador FoV separado |
| Parametros totales | H+: 872M; L: 326M; B: 108M; focal: 23,5M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | MXFP8 (F8_E4M3 con escalas E8M0 de bloque 32), BF16 y FP32 segun capa |
| Idiomas soportados | no disponible (no aplica, modelo de vision) |
| Licencia | Apple AMLR (solo investigacion no comercial) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Depth Pro 2: un backbone ViT basado en DINOv3 que extrae caracteristicas, un decodificador DPT con ResBlocks 3x3 que reconstruye la piramide de profundidad y una `InverseDepthHead` que produce profundidad inversa metrica. Un checkpoint `focal` independiente estima el campo de vision para calibrar la escala metrica. La cuantizacion aplicada por Friday937 afecta solo a las proyecciones lineales del ViT (`attn.qkv`, `attn.proj`, `mlp.fc1`, `mlp.fc2`), que pasan a MXFP8; las capas sensibles (`patch_embed`, LayerNorm, LayerScale, decodificador DPT y `focal`) se convierten a BF16, y la cabeza de profundidad se mantiene en FP32 exacto.

No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o ajuste por preferencias, ya que la model card del derivado no los detalla. La innovacion tecnica destacable es el empaquetado de pesos MXFP8 con escalas pre-swizzled en formato `128x4` para carga DMA sin sobrecarga en Tensor Cores de Blackwell, junto con atencion FlashAttention FP8 (`m16n8k32`) y una cache KV en anillo FIFO para flujo de video.

## Capacidades

- Estimacion de profundidad metrica monocular a partir de una sola imagen, con salida en unidades fisicas.
- Estimacion de profundidad en video mediante cache KV en anillo FIFO, que mantiene coherencia temporal entre fotogramas.
- Estimacion de campo de vision (FoV) mediante el checkpoint `focal`, necesaria para la calibracion metrica.
- Generacion de nubes de puntos 3D (`save_point_cloud_ply`) a partir de la imagen y la profundidad estimada.
- Colorizacion de mapas de profundidad inversa para visualizacion.
- Inferencia nativa sin PyTorch, con carga directa de pesos MXFP8 en GPUs Blackwell.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades de texto: es un modelo puramente de vision.

## Casos de uso

- Reconstruccion 3D de escenas: a partir de una foto se obtiene profundidad metrica y una nube de puntos PLY, util para escaneo de entornos con una sola camara.
- Robotica y navegacion: la variante B a 50,7 FPS en VGA permite estimacion de profundidad en tiempo real para evitacion de obstaculos en robots con GPU integrada.
- Realidad aumentada: la profundidad metrica calibrada con FoV permite colocar objetos virtuales a escala fisica correcta sobre la imagen de camara.
- Procesamiento de video: la cache KV en anillo (40,6 FPS en VGA con w=8) mantiene coherencia temporal para segmentacion o seguimiento en secuencias.
- Generacion de efectos de desenfoque de profundidad (bokeh) en postproduccion, usando el mapa de profundidad para separar planos.
- Digitalizacion de interiores: la variante H+ a 4K nativo (6,11 s por fotograma) ofrece la mayor fidelidad para levantamientos arquitectonicos no comerciales.
- Investigacion en vision por computador: el checkpoint pre-cuantizado permite reproducir experimentos de profundidad en hardware Blackwell sin recompilar el modelo original.

## Benchmarks y rendimiento

Rendimiento medido en una RTX 5060 Laptop GPU (26 SMs, 8 GB GDDR7) con `depthpro2-cuda`:

| Tier | VRAM pesos | VGA (640x480) | 720p | 1080p | 2.5K | 4K nativo | Stream KV (VGA, w=8) |
|---|---|---|---|---|---|---|---|
| B | 150,6 MB | 19,7 ms (50,7 FPS) | 68,1 ms | 181,0 ms | 399,2 ms | 1,44 s | 24,6 ms (40,6 FPS), 60 MB KV |
| L | 403,5 MB | 52,7 ms (19,0 FPS) | 164,0 ms | 471,2 ms | 1,04 s | 3,84 s | 58,8 ms (17,0 FPS), 160 MB KV |
| H+ | 933,9 MB | 72,9 ms (13,7 FPS) | 246,4 ms | 722,2 ms | 1,64 s | 6,11 s | 85,4 ms (11,7 FPS), 275 MB KV |

No se han publicado resultados de benchmarks de calidad (como MMLU, HumanEval o GSM8K, no aplicables aqui) en la informacion disponible. La unica metrica de fidelidad reportada es CosSim = 0,999531 frente a BF16 en H+ y MaxAbsDiff = 0,00e+00 frente a la cuantizacion MXFP8 en vivo.

## Requisitos de hardware

- VRAM de pesos: 150,6 MB (B), 403,5 MB (L) y 933,9 MB (H+); el estimador focal anade 46,9 MB en BF16.
- GPU recomendadas: cualquier GPU Blackwell con soporte `sm_120a` (serie RTX 50, B200). El motor esta especializado en Tensor Cores MXFP8 de esta arquitectura.
- Cabe en GPU de consumo: si, la RTX 5060 Laptop con 8 GB es suficiente para los tres tamanos; el H+ usa menos de 1 GB de pesos.
- Opciones de despliegue: exclusivamente `mc070309/depthpro2-cuda` segun la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision).
- Latencia: desde 19,7 ms por fotograma VGA en B hasta 6,11 s por fotograma 4K en H+.
- Throughput en video: hasta 50,7 FPS (B, VGA) y 40,6 FPS con flujo KV en anillo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| DepthPro2-MXFP8-Blackwell (este) | 108M-872M | imagen/video hasta 4K | Apple AMLR (no comercial) | Hugging Face, motor depthpro2-cuda |
| apple/DepthPro2 (original) | 108M-872M | imagen/video hasta 4K | Apple AMLR | Hugging Face, FP32 |
| Otros estimadores de profundidad monocular | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas como Depth Anything o MiDaS en la informacion proporcionada, por lo que no se puede establecer una comparacion de rendimiento fiable.

## Limitaciones y advertencias

- Licencia Apple AMLR: uso estrictamente limitado a investigacion no comercial. Apple no avala ni patrocina estos checkpoints derivados.
- Dependencia de hardware: el motor `depthpro2-cuda` requiere GPU Blackwell (`sm_120a`); no funciona en arquitecturas anteriores sin recompilar o reconvertir.
- La cuantizacion MXFP8 introduce una desviacion minima (CosSim 0,999531 en H+) pero no es bit-exacta frente a FP32 en la variante H+.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes; cualquier caso de uso conversacional queda fuera de su alcance.
- Riesgo de alucinacion en regiones ambiguas o sin textura: la profundidad metrica puede ser imprecisa en superficies reflectantes, transparentes o con poca iluminacion.
- Sin datos publicados sobre sesgos del dataset de entrenamiento ni sobre el rendimiento en dominios especificos (medico, aereo, submarino).
- El repositorio tiene 0 descargas y 0 likes, y fue creado en 2026: no hay validacion comunitaria independiente de los resultados reportados.
- La fecha de creacion y actualizacion (diciembre de 2026) debe tratarse con cautela si se usa como referencia temporal.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Friday937/DepthPro2-MXFP8-Blackwell
- Modelo base H: https://huggingface.co/apple/DepthPro2-H
- Modelo base L: https://huggingface.co/apple/DepthPro2-L
- Modelo base B: https://huggingface.co/apple/DepthPro2-B
- Estimador focal: https://huggingface.co/apple/DepthPro2-focal
- Motor de inferencia: https://github.com/mc070309/depthpro2-cuda

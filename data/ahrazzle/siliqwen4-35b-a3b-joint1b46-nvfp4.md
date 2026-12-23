# ahrazzle/SiliQwen4-35B-A3B-Joint1b46-NVFP4

## Resumen

SiliQwen4-35B-A3B-Joint1b46-NVFP4 es una release cuantizada del modelo Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) multimodal que procesa texto e imágenes y genera respuestas. Lo publica el usuario ahrazzle bajo el paraguas de "moissanite-labs" y no es un modelo nuevo, sino un empaquetado de bajo bit de los pesos originales de Qwen.

La propuesta técnica es un formato propietario denominado "Joint1b x 4/6 NVFP4" que comprime las proyecciones de los expertos enrutados a 5,5625 bits por peso mediante bloques de micro-bloque de 16 pesos, manteniendo en BF16 los routers, el codificador de visión, los embeddings y la cabeza de salida. El resultado es una reducción de 2,45x en la memoria GPU residente (de 66,094 GiB a 26,954 GiB), pensada para ejecutar el modelo en GPUs de estación de trabajo con al menos 32 GiB de VRAM y 48 GB de memoria de sistema.

Su relevancia actual radica en que demuestra una cuantización de expertos MoE con pérdida de calidad muy contenida (perplejidad WikiText-2 de 9,3132 frente a 9,2252 del original en 16 bits) e incluye un monitor de incertidumbre a tiempo de inferencia llamado TubeGuard, que señala los tokens donde la diferencia entre los dos candidatos más probables es pequeña.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal texto-imagen, con atencion Gated DeltaNet y QSA y tabla PLE de n-gramas con hash |
| Parametros totales | 32.212.254.720 en las 10.240 proyecciones de expertos enrutados (40 capas x 256 expertos); total del modelo base no disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Joint1b x 4/6 NVFP4 (5,5625 bits por peso, micro-bloque b=16), con rama FWHT-16 centrada en la media; routers, atencion, vision, embeddings y LM head en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (17 shards, maximo 4,497 GB por shard) |
| Tamano del repositorio | 69,9 GB |
| VRAM en GPU (carga en frio) | 26,954 GiB |
| Memoria de sistema | ~40,96 GB para la tabla PLE en BF16 fijada en CPU |
| Tiempo de carga en frio | 23,07 s en H200 |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con 40 capas y 256 expertos por capa, que combina proyecciones de atención Gated DeltaNet y QSA con una tabla de embeddings PLE de n-gramas con hash de 160M x 128 (40,960 GB en BF16). Esta release no entrena el modelo: parte de los pesos de Qwen/Qwen4-35B-A3B y aplica una cuantización selectiva. Cada micro-bloque de 16 pesos evalúa dos codificaciones (NVFP4 adaptativo de 4/6 bits y una versión rotada mediante transformada rápida de Walsh-Hadamard con la media restada) y conserva la de menor error, registrando la elección en una máscara de 1 bit. Cada experto recibe además su propia escala global calculada a partir de su valor máximo. Los routers (41,943 MB), los bloques shared_expert, el codificador de visión, las normas, los embeddings y la cabeza LM permanecen idénticos en BF16.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base, ya que la model card de esta release no los incluye. La innovación destacable es el monitor TubeGuard, que observa el margen entre los dos logits superiores y marca los pasos de baja confianza (tau_cal = 0,50), con un AUROC de 0,9423 [0,9349, 0,9497]. El kernel CUDA fusionado para Blackwell se publica por separado.

## Capacidades

- Generación de texto e imagen-texto (pipeline image-text-to-text).
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de imágenes mediante codificador de visión en BF16.
- Extracción de características (feature-extraction).
- Enrutamiento MoE con 256 expertos por capa, activando un subconjunto por token.
- Monitor de incertidumbre TubeGuard a tiempo de inferencia para señalizar tokens dudosos.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Investigación en cuantización de bajo bit para MoE: el formato Joint1b x 4/6 y la máscara de selección por bloque permiten reproducir y comparar estrategias de cuantización de expertos con métricas publicadas (SQNR de 22,2630 dB, 88,75% de coincidencia top-1).
- Despliegue en estación de trabajo con GPU de 32 GiB: al reducir la VRAM residente a 26,954 GiB, el modelo cabe en GPUs de gama profesional donde la versión BF16 (66,094 GiB) no entra.
- Inferencia multimodal con control de confianza: TubeGuard permite que el sistema cliente ralentice o solicite más cómputo en los pasos donde el margen top-2 es bajo, útil en pipelines de respuesta a preguntas sobre imágenes.
- Evaluación de robustez de routers: la métrica de router flips (47,50% en 40 capas) sirve para estudiar cómo la cuantización afecta la selección de expertos antes de desplegar variantes propias.
- Prototipado de asistentes visuales en inglés: con carga mediante transformers y trust_remote_code=True, se puede integrar en cuadernos de investigación para tareas de descripción de imágenes y diálogo.
- Benchmarking de kernels Blackwell: al publicarse el kernel CUDA fusionado por separado, el checkpoint sirve como banco de pruebas para medir latencia y throughput en H200 y GPUs Blackwell.
- Análisis de compromiso calidad-memoria: la comparativa de perplejidad (9,3132 frente a 9,2252) permite decidir si la compresión es aceptable para una aplicación concreta antes de migrar a producción.

## Benchmarks y rendimiento

| Metrica | Joint1b x 4/6 NVFP4 | Qwen4-35B-A3B BF16 |
|---|---|---|
| Perplejidad WikiText-2 | 9,3132 | 9,2252 |
| SQNR | 22,2630 dB | no aplica |
| Coincidencia top-1 | 88,75% | 100% (referencia) |
| Router flips (40 capas) | 47,50% | no aplica |
| TubeGuard AUROC | 0,9423 [0,9349, 0,9497] | no aplica |
| VRAM residente | 26,954 GiB | 66,094 GiB |
| Tamano del backbone en GPU | 28,942 GB | 70,968 GB |
| Carga en frio (H200) | 23,07 s | no disponible |

No se han publicado resultados de benchmarks de visión ni de OCR en la información disponible; la model card indica que quedan para un seguimiento posterior.

## Requisitos de hardware

- VRAM estimada para inferencia: 26,954 GiB residentes en GPU en carga en frío, más unos 40,96 GB de memoria de sistema para la tabla PLE en BF16 fijada en CPU.
- Memoria de sistema recomendada: al menos 48 GB.
- GPU recomendadas: H200 (medición de carga en frío de 23,07 s) y GPUs Blackwell para el kernel CUDA fusionado publicado por separado; el autor indica estación de trabajo con al menos 32 GiB de VRAM.
- Cabe en GPU de consumo: no disponible; el requisito de 32 GiB de VRAM excluye las tarjetas de consumo habituales de 24 GiB.
- Opciones de despliegue: cargador PyTorch propio sin dependencias incluido en el repositorio, o transformers estándar con trust_remote_code=True. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput estimados: no disponible (solo se publica el tiempo de carga en frío).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliQwen4-35B-A3B-Joint1b46-NVFP4 (esta release) | 32.212.254.720 en expertos enrutados | no disponible | 26,954 GiB, Joint1b x 4/6 NVFP4 | Apache 2.0 | Hugging Face, 98 descargas |
| Qwen/Qwen4-35B-A3B (BF16) | mismo modelo base | no disponible | 66,094 GiB, BF16 | Apache 2.0 | Hugging Face (base) |
| ahrazzle/Qwen4-35B-A3B-OnlineFWHT-PCWSC-DRQ-4bit-mlabs (v3) | mismo modelo base | no disponible | 23,532 GiB, Online FWHT + 4-bit PC-WSC+DRQ | Apache 2.0 | Hugging Face |
| ahrazzle/Qwen4-35B-A3B-SLQW4PLE-8GB-B2-Pro-mlabs (v1) | mismo modelo base | no disponible | 8 GiB (orientado a GPU de consumo), .slqw v4 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La cuantización introduce pérdida de calidad medible: la perplejidad WikiText-2 sube de 9,2252 a 9,3132 y la coincidencia top-1 es del 88,75%.
- Los router flips alcanzan el 47,50% en 40 capas, lo que significa que casi la mitad de las decisiones de enrutamiento cambian respecto al modelo original; esto puede afectar tareas sensibles al experto seleccionado.
- No hay benchmarks de visión ni de OCR publicados, por lo que el impacto de la cuantización en tareas multimodales es desconocido.
- TubeGuard es una señal, no una corrección: marca tokens inciertos pero no mejora la respuesta por sí mismo.
- Solo se declara soporte de inglés; el rendimiento en otros idiomas no está verificado.
- Requiere trust_remote_code=True o el cargador propio, lo que implica ejecutar código del autor del repositorio.
- El recuento de parámetros no está verificado por la plataforma; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El kernel CUDA fusionado para Blackwell se publica por separado y no se incluye en el repositorio.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base pertenece a Qwen y conviene revisar su licencia original.
- La tabla PLE de 40,96 GB debe residir en CPU, lo que eleva el requisito de memoria de sistema y puede afectar la latencia en máquinas con memoria insuficiente.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SiliQwen4-35B-A3B-Joint1b46-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Paper referenciado (arXiv:2512.02010): https://arxiv.org/abs/2512.02010
- Release anterior v3: https://huggingface.co/ahrazzle/Qwen4-35B-A3B-OnlineFWHT-PCWSC-DRQ-4bit-mlabs
- Release anterior v2: https://huggingface.co/ahrazzle/Qwen4-35B-A3B-SLQW-v5-8GB-B2-Pro-mlabs
- Release anterior v1: https://huggingface.co/ahrazzle/Qwen4-35B-A3B-SLQW4PLE-8GB-B2-Pro-mlabs

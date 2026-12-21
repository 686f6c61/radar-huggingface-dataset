# Atlas3D/Inkling-2-Mini-atlas-12g-ingine

## Resumen

Inkling-2-Mini `atlas-12g-ingine` es un checkpoint cuantizado de forma elástica del modelo base `thinkingmachines/Inkling-2-Mini`, un MoE con bucle (looped MoE) de 26,07B de parámetros publicado bajo licencia Apache-2.0. Lo distribuye Atlas3D para su uso con el motor de inferencia propio `Atlas3DSS/atlas-ingine`, sobre CUDA y Linux, con un tamaño total de descarga de 14,71 GB (13,70 GiB) repartidos en 25 shards `model-*.safetensors`, un drafter especulativo `mtp.safetensors` (0,64 GB) y 0,03 GB de tokenizador y metadatos.

El checkpoint aplica una cuantización por niveles: `ATLAS2` (2,5 bits por peso) en las capas L00–05 y L18–19, `ATLAS3` (3,5 b/w) en el núcleo con bucle triple L06–17 y `NVFP4` (4,5 b/w) en L20–23, además de incluir el codificador de visión (0,64 GB) y decodificación especulativa DSpark. Su relevancia práctica es que permite ejecutar un MoE de 26,07B con visión y contexto de 64K en GPUs NVIDIA de 24 GB (RTX 3090 y RTX 4090), con velocidades reportadas de 132,4–411,0 tok/s en chat y 161,2–519,9 tok/s en código.

La contrapartida es que no es compatible con `transformers`, `vLLM`, `SGLang`, `llama.cpp` ni ModelOpt estándar: exige compilar `atlas-ingine` desde su rama `main`. Tampoco incluye evaluaciones de calidad, perplejidad, KLD, needle ni aceptación del drafter MTP en este repositorio.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucle (looped MoE), derivada de `thinkingmachines/Inkling-2-Mini`; capas L06–17 con bucle triple |
| Parametros totales | 26,07B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens configurados con `--max-ctx 65536`; 128K en RTX 4090 con `--no-vision` (17,78 GB de VRAM) |
| Tipos de cuantizacion | Cuantización elástica por niveles: `ATLAS2` (2,5 b/w) en L00–05 y L18–19, `ATLAS3` (3,5 b/w) en L06–17, `NVFP4` (4,5 b/w) en L20–23; escalas de bloque `U8` + `F8_E4M3`; `--dense-fp8` y `--kv-fp8` en tiempo de ejecución |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (25 shards `model-*.safetensors`, 14,05 GB) + `mtp.safetensors` (0,64 GB) para el drafter DSpark |

## Arquitectura y entrenamiento

El modelo base es un MoE con bucle de 26,07B de parámetros, en el que el núcleo L06–17 se ejecuta tres veces. Sobre esa base, el checkpoint `atlas-12g` redistribuye la precisión de forma no uniforme: las capas periféricas usan `ATLAS2` a 2,5 bits por peso, el núcleo con bucle usa `ATLAS3` a 3,5 b/w y las capas finales L20–23 mantienen `NVFP4` nativo a 4,5 b/w. Los tensores `atlas2`/`atlas3` se almacenan como `U8` con escalas de bloque `F8_E4M3` y se describen en `hf_quant_config.json`.

El pack incluye 422 tensores de visión (`model.visual.*`, 636.512.256 B en el shard 1) y un drafter especulativo DSpark en `mtp.safetensors` (635.801.416 B), que se activa con `--spec --spec-threshold 0.8`. La derivación parte de la versión no abliterada de `thinkingmachines/Inkling-2-Mini`; el parche opcional de abliteración del upstream queda excluido. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 65.536 tokens (128K sin visión en RTX 4090).
- Entrada de imagen y texto (`pipeline_tag: image-text-to-text`), con codificador de visión incluido de 0,64 GB; se puede desactivar con `--no-vision`.
- Decodificación especulativa mediante drafter DSpark (`mtp.safetensors`), con umbral configurable (`--spec-threshold 0.8`).
- Inferencia en FP8 para capas densas y KV cache (`--dense-fp8`, `--kv-fp8`).
- Servidor compatible con la API de OpenAI a través de `ingine-serve`, con `--host`, `--port` y `--max-ctx`.
- Razonamiento y generación de código: el autor reporta velocidades específicas para cargas de chat y de código, aunque sin evaluaciones de calidad asociadas.
- Soporte de agentes y tool calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Servidor conversacional local en GPU de 24 GB: con `ingine-serve` y `--max-ctx 65536 --dense-fp8 --kv-fp8 --spec`, el modelo ocupa 16,36–16,37 GB de VRAM en RTX 4090 y RTX 3090, lo que permite desplegar un MoE de 26,07B con API compatible OpenAI en una estación de trabajo.
- Asistente de código en IDE o pipeline: el autor reporta 278,3 tok/s en código sobre RTX 4090 y 519,9 tok/s en RTX PRO 6000 Blackwell, velocidades adecuadas para autocompletado y generación de parches en flujos interactivos.
- Procesamiento de documentos largos con contexto de 64K: la ventana de 65.536 tokens permite resumir contratos, informes o expedientes completos en una sola pasada, con prefill medido de 7.031 tokens/s en RTX 4090.
- Análisis de imagen y texto combinados: el pipeline `image-text-to-text` con 422 tensores de visión permite describir capturas, extraer texto de imágenes o responder preguntas sobre diagramas; en RTX 4090 se puede liberar el codificador con `--no-vision` para ganar 0,64 GB y ampliar el contexto a 128K.
- Despliegue en estaciones con RTX PRO 6000 Blackwell (96 GB): con 16,26 GB de VRAM y 11.728 tokens/s de prefill a 64K, es adecuado para servir a varios usuarios concurrentes con latencias bajas.
- Evaluación comparativa de cuantización elástica: al exponer tres niveles de precisión (`ATLAS2`, `ATLAS3`, `NVFP4`) en el mismo checkpoint, sirve para estudiar el compromiso entre bits por peso y calidad en capas concretas de un MoE con bucle.
- Integración en entornos con verificación de integridad: el repositorio incluye `SHA256SUMS` para los 38 ficheros no-README, lo que facilita auditar la descarga antes de montar el servidor en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (perplejidad, KLD, MMLU, HumanEval, GSM8K, needle, visión-QA ni aceptación del drafter MTP) en la información disponible. El `model-index` del repositorio está vacío y el autor indica explícitamente que el resultado de `9/9 needles` de la tabla de la colección corresponde a `atlas-exl3-9g`, no a `atlas-12g`.

Los únicos datos de rendimiento disponibles son medidas puntuales de velocidad y VRAM con `--max-ctx 65536 --dense-fp8 --kv-fp8 --spec`:

| GPU | VRAM medida | Chat (tok/s) | Código (tok/s) | Prefill 64K (tok/s) |
|---|---|---|---|---|
| RTX 3090 (24 GB, `sm_86`) | 16,37 GB | 132,4 | 161,2 | 2.970 |
| RTX 4090 (24 GB, `sm_89`) | 16,36 GB | 236,7 | 278,3 | 7.031 |
| RTX PRO 6000 Blackwell (96 GB, `sm_120a`) | 16,26 GB | 411,0 | 519,9 | 11.728 |

Estas cifras son resúmenes puntuales sin logs en bruto, sin SHA del commit de `atlas-ingine` fijado, sin versiones de CUDA o driver y sin varianza de latencia de cola. Las comparativas entre motores abarcan GPUs y ajustes distintos.

## Requisitos de hardware

- VRAM estimada: 16,26–16,37 GB medidos con contexto de 64K, `--dense-fp8`, `--kv-fp8` y `--spec`. No cabe en 16 GB de VRAM a 64K sin reducir contexto o eliminar componentes.
- GPU recomendadas: RTX 3090 (24 GB, `sm_86`), RTX 4090 (24 GB, `sm_89`) y RTX PRO 6000 Blackwell (96 GB, `sm_120a`), que son las tres arquitecturas compiladas en las instrucciones (`-DCMAKE_CUDA_ARCHITECTURES="86;89;120a"`).
- GPUs no probadas para `atlas-12g`: Pascal (P100), Volta (V100), Turing (T4, Quadro RTX 6000), A100 (`sm_80`) y H100 (`sm_90a`).
- Cabe en GPU de consumo: sí, en RTX 3090 y RTX 4090 de 24 GB; no en tarjetas de 16 GB a contexto completo.
- Almacenamiento: 14,71 GB (13,70 GiB) de descarga completa; 14,05 GB en los 25 shards de pesos, 0,64 GB de drafter MTP y 0,03 GB de tokenizador y configuración.
- Opciones de despliegue: exclusivamente `Atlas3DSS/atlas-ingine` (rama `main`, compilación con CMake + Ninja, objetivos `ingine-serve` e `ingine-bench`). No es compatible con `transformers`, `vLLM`, `SGLang`, `llama.cpp` ni ModelOpt estándar. Requiere Linux, NVIDIA CUDA y `--engine` en el arranque del servidor.
- Latencia y throughput: 132,4–411,0 tok/s en chat y 161,2–519,9 tok/s en código según GPU; prefill de 64K entre 2.970 y 11.728 tok/s.
- Ahorro de VRAM: `--no-vision` libera aproximadamente 0,64 GB; en RTX 4090 permite 128K de contexto en 17,78 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini `atlas-12g-ingine` (este) | 26,07B (base), cuantización elástica 2,5/3,5/4,5 b/w | 64K (128K sin visión en RTX 4090) | 132,4–411,0 tok/s chat; 161,2–519,9 tok/s código; sin benchmarks de calidad | Apache-2.0 | Hugging Face + motor `atlas-ingine` |
| Inkling-2-Mini `atlas-10g` | 26,07B (base), menor precisión de expertos MoE | no disponible | no disponible | Apache-2.0 | Hugging Face, misma colección |
| Inkling-2-Mini `atlas-exl3-9g` | 26,07B (base), formato EXL3 | no disponible | `9/9 needles` reportado en la tabla de la colección | Apache-2.0 | Hugging Face, misma colección |
| `thinkingmachines/Inkling-2-Mini` (base) | 26,07B, looped MoE | no disponible | no disponible | Apache-2.0 | Hugging Face |

La colección del autor cubre desde 6 GB hasta 96 GB de huella; `atlas-12g` se sitúa por encima de `atlas-10g` y `atlas-exl3-9g` en precisión de expertos MoE (2,5/3,5/4,5 b/w frente a las variantes de menor tamaño). No se dispone de datos de calidad que permitan ordenar las variantes por rendimiento más allá de las cifras de velocidad citadas.

## Limitaciones y advertencias

- Compatibilidad restringida: los tensores `atlas2`/`atlas3` no se pueden cargar con `transformers`, `vLLM`, `SGLang`, `llama.cpp` ni ModelOpt estándar; solo funcionan con `Atlas3DSS/atlas-ingine` en la rama `main`.
- Ausencia total de evaluaciones de calidad: no hay perplejidad, KLD, benchmarks de código o razonamiento, needle de contexto largo, visión-QA ni tasa de aceptación del drafter MTP para este checkpoint.
- Riesgo de alucinación: no cuantificado en el repositorio; al no haber evaluaciones publicadas, no hay evidencia empírica de la degradación introducida por la cuantización a 2,5 b/w en L00–05 y L18–19.
- Metadatos inconsistentes: `config.json` hereda `"quant_method": "modelopt"` y `"quant_algo": "NVFP4"`, lo que no refleja la cuantización elástica real; el fichero `NOTICE` se hereda literalmente de `satellitedown/Inkling-2-Mini-abliterated-ingine`; `SHA256SUMS` contiene el digest del `README.md` previo a la edición (los hashes de pesos y configuración no cambian).
- Cifras de rendimiento sin trazabilidad: las filas de velocidad y VRAM son resúmenes puntuales sin logs de harness, sin SHA del commit de `atlas-ingine`, sin versiones de CUDA o driver y sin varianza de latencia de cola.
- Cobertura de hardware limitada: no hay ejecuciones de `atlas-12g` en Pascal, Volta, Turing, A100 ni H100; las arquitecturas compiladas por defecto son `86;89;120a`.
- Restricción de memoria: no cabe en 16 GB de VRAM con contexto de 64K (16,26–16,37 GB medidos) salvo que se reduzca el contexto o se elimine el codificador de visión.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingüe más allá de la del modelo base, cuyo detalle tampoco está disponible.
- Licencia: Apache-2.0 permite uso comercial, pero el `NOTICE` heredado debe revisarse antes de redistribuir.
- Emparejamientos no probados: las integraciones con Omni Plato's Keys y el SDK Verified Ledger se declaran no testeadas en este repositorio.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/Atlas3D/Inkling-2-Mini-atlas-12g-ingine
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Colección Inkling-2-Mini de Atlas3D (6 GB a 96 GB): https://huggingface.co/collections/Atlas3D/inkling-2-mini-atlas-3d-6-gb-to-96-gb-6b054702b9c8001bb2b06675
- Motor de inferencia `atlas-ingine`: https://github.com/Atlas3DSS/atlas-ingine
- Repositorio de referencia del `NOTICE` heredado: https://huggingface.co/satellitedown/Inkling-2-Mini-abliterated-ingine

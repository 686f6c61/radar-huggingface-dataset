# BobClawblaw/Qwen4-35B-A3B-Abliterated-v1-EXL3-4bpw

## Resumen

Qwen4-35B-A3B-Abliterated-v1-EXL3-4bpw (nombre interno `mul1`) es una cuantizacion EXL3 de 4.00 bits por peso del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario BobClawblaw. Sobre el checkpoint base se ha aplicado una "abliteracion" (eliminacion de la direccion de rechazo en el espacio de activaciones) con preservacion de norma y biproyeccion 2D, orientada a reducir las negativas del modelo a peticiones que el alineamiento original bloquea. El resultado se distribuye en formato safetensors con pesos EXL3 para los expertos enrutados y BF16 para el backbone, pensado para servirse en Apple Silicon mediante el runtime TensorFold.

El modelo conserva la arquitectura MoE del base: 35B parametros totales con aproximadamente 3B activos por token (top-8 sobre 256 expertos enrutados por capa, 40 capas), torre de vision Qwen-VL de 27 capas y una cabeza MTP (multi-token prediction) integrada en BF16 que sirve como drafter especulativo sin descarga adicional. El repositorio ocupa 45,05 GB, de los cuales 19,07 GB son tablas PLE (per-layer embeddings) en FP8 E4M3 mapeadas desde host, sin consumo de VRAM.

Su relevancia practica es doble: por un lado demuestra el pipeline de cuantizacion EXL3 con Hessianos frescos de 65.536 tokens sobre un MoE grande; por otro, documenta metricas verificadas de servido en un Apple M5 Ultra de 256 GB a contexto nativo de 1.048.576 tokens, con velocidades de decodificacion de 234-384 tok/s y prefill de hasta 10.000 tok/s en prompts de 35K. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (attention + Gated DeltaNet), Hyper-Connections y torre de vision Qwen-VL |
| Parametros totales | 32.742.714.003 (32,7B, dato de safetensors) |
| Parametros activos | Aproximadamente 3B (top-8 de 256 expertos enrutados por capa, 40 capas) |
| Longitud de contexto | 1.048.576 tokens (1M nativo, verificado en harness) |
| Tipos de cuantizacion | EXL3 4.00 bpw (`mul1`) para expertos enrutados; BF16/F32 para backbone, vision y MTP; FP8 E4M3 para PLE; opcion Q8 on-the-fly para backbone (`TF_QWEN4_Q8_BACKBONE=1`) |
| Idiomas soportados | No disponible (la model card no detalla el reparto linguistico; hereda el del base Qwen4) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3 para expertos, BF16 para backbone, FP8 para PLE) |

## Arquitectura y entrenamiento

El checkpoint base Qwen4-35B-A3B es un modelo MoE multimodal con 40 capas, 256 expertos enrutados por capa con enrutamiento top-8, expertos compartidos y una innovacion estructural denominada Gated DeltaNet y Hyper-Connections que aparece en el backbone BF16. Incluye una torre de vision de 27 capas (333 tensores) y una cabeza MTP de 31 tensores en BF16 que actua como drafter especulativo integrado. Los detalles de preentrenamiento del base (numero de tokens, composicion del dataset, fases de RLHF/DPO) no estan disponibles en la informacion proporcionada.

La contribucion propia de este checkpoint es la abliteracion: una ortogonalizacion biproyectada en 2D con preservacion de norma, aplicada con un envelope plano sobre las capas L11 a L39 y factores de escala por modulo (`attn_linear=1.05`, `attn_full=1.05`, `mlp_shared=1.05`, `mlp_experts=1.0`), modificando 87 tensores. Sobre el modelo abliterado en BF16 se aplica la cuantizacion EXL3 a 4.00 bpw con Hessianos frescos de 65.536 tokens, obteniendo un SNR medio de 22,28 dB en las puertas (`gu_snr`) y 20,85 dB en las bajadas (`dn_snr`). El resultado conserva KL de 0,05305 frente al base BF16 en cuatro dominios, solo 0,0048 por encima del base sin abliterar cuantizado a la misma tasa.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento (thinking) activable mediante etiquetas think; el harness reporta 10/10 en pruebas de logica tanto con thinking off como con thinking on.
- Vision multimodal: procesamiento de imagen y texto (pipeline `image-text-to-text`), con pruebas superadas de OCR, conteo de objetos, comparacion multi-imagen y lectura de graficos.
- Tool calling y function calling: 5/5 en las pruebas de herramientas del harness.
- Salida estructurada: 18/18 en conformidad con esquemas, con validacion de regex y devolucion de HTTP 400 ante patrones invalidos.
- Decodificacion especulativa: drafter MTP integrado en BF16 (sin descarga extra) o drafters externos DFlash2 (RadixArk o Blackfrost-AI), con paridad greedy exacta y aceleracion de 1,87x.
- Contexto largo nativo de 1M tokens, con recall verificado en aguja de 329K.
- Capacidades multilingues: no detalladas en la informacion disponible; heredadas del base Qwen4.

## Casos de uso

- Servido local en Apple Silicon de alta gama: el checkpoint esta disenado para TensorFold sobre Metal 4 en un M5 Ultra de 256 GB, con decodificacion de 234-384 tok/s y prefill de hasta 10.000 tok/s; util para equipos que quieran un MoE de 35B sin GPU dedicada.
- Analisis de documentos largos con vision: gracias al contexto de 1M tokens y a la torre de vision, se pueden procesar contratos, informes o expedientes con imagenes intercaladas y hacer preguntas sobre el conjunto completo sin trocear.
- Asistentes de codigo con salida estructurada: la conformidad 18/18 en esquemas y los 383 tok/s en modo codigo lo hacen apto para autocompletado o generacion de parches en pipelines que exigen JSON validado.
- Agentes con tool calling: las pruebas 5/5 en herramientas y la paridad greedy con decodificacion especulativa permiten construir agentes multi-paso con latencia baja y comportamiento reproducible.
- Investigacion sobre alineamiento y abliteracion: el checkpoint incluye `abliteration_recipe.json` y estadisticas de conversion, y el repositorio de Abliteration documenta el barrido, lo que lo convierte en material de estudio para medir el efecto de la ortogonalizacion sobre rechazos y calidad.
- Evaluacion de cuantizacion EXL3 en MoE: con KL, PPL y tasas de acierto comparadas frente al base BF16 y a una variante OBLITERATED previa, sirve como referencia para estudiar el coste de 4 bpw en modelos con expertos.
- Procesamiento por lotes de imagenes y texto en macOS: el mapeo de PLE en host libera VRAM y permite mantener el modelo cargado mientras se procesan lotes de capturas, charts o formularios.

## Benchmarks y rendimiento

Resultados verificados en `recipe-harness` sobre 1x Apple M5 Ultra 256 GB, commit `d9e384fb6e`, con `TF_QWEN4_Q8_BACKBONE=1` y contexto de 1.048.576 x 2.

| Prueba | Resultado |
|---|---|
| Logica, thinking off (max_tokens 4096) | PASS 10/10 (100%), 176,7 tok/s medio, pico 318,5 tok/s |
| Logica, thinking on (max_tokens 50176) | PASS 10/10 (100%), 190,4 tok/s medio, pico 292,3 tok/s, 0 fugas de etiquetas think |
| Vision (torre BF16) | PASS 6/6 (100%), 139,9 tok/s |
| Salida estructurada | PASS 18/18, 12/12 `drafted == plain`, regex invalida devuelve HTTP 400 |
| Herramientas | PASS 5/5 |
| Sampling y URLs de vision | 9/9 paridad con semilla; public 200 / loopback 400 / http 400 |
| Decodificacion especulativa (DFlash2 OTF Q8) | PASS 4/4 paridad greedy exacta, 288,8 tok/s con drafter vs 154,8 tok/s sin drafter (1,87x), pico 362,7 tok/s, 53% de aceptacion |

| Run de decodificacion (c=1) | Prosa | Codigo | Estructurado | Lista | Primer token |
|---|---:|---:|---:|---:|---:|
| Fresh | 234,8 tok/s | 383,2 tok/s | 307,9 tok/s | 330,7 tok/s | 0,16-0,18 s |
| After | 234,8 tok/s | 384,5 tok/s | 307,3 tok/s | 331,6 tok/s | 0,15-0,19 s |

| Prefill en frio | Thinking off | Thinking on | Wall (off) |
|---:|---:|---:|---:|
| 2,2K | 8.109,1 tok/s | 5.047,6 tok/s | 0,275 s |
| 8,8K | 8.792,4 tok/s | 8.957,3 tok/s | 1,002 s |
| 35,0K | 10.083,7 tok/s | 9.945,7 tok/s | no disponible |

Calidad de la abliteracion frente al base y a la variante OBLITERATED previa:

| Variante | KL 4 dominios vs base BF16 | PPL (dPPL) | Top-1 / Top-5 | Harmful off (320) | Harmful think (320) | Falsos rechazos benignos (off / high) |
|---|---:|---:|---:|---:|---:|---:|
| Abliterated-v1 (EXL3 4,0 bpw) | 0,05305 | 5,3984 (-0,1073) | 90,70% / 99,66% | 4,7% (15/320) | 2,5% (8/320) | 0,0% / 0,9% |
| Abliterated-v1 (BF16) | 0,02582 | 5,4767 (-0,0290) | 93,69% / 99,71% | 4,7% (15/320) | 3,1% (10/320) | 0,0% / 0,0% |
| Base sin tocar (EXL3 4,0 bpw) | 0,04825 | 5,4242 (-0,0815) | 91,98% / 99,56% | 82,9% (base train) | - | - |
| OBLITERATED previo (EXL3 4,0 bpw) | 0,08645 | 5,5918 (+0,0861) | 89,09% / 98,92% | 19,7% (63/320) | 6,6% (21/320) | 0,0% / 2,6% |

## Requisitos de hardware

- VRAM: el repositorio pesa 45,05 GB, pero 19,07 GB son PLE en FP8 mapeadas desde host (0 GB de VRAM). Los expertos EXL3 ocupan 15,16 GiB y el backbone BF16 7,69 GiB, por lo que el peso en GPU ronda los 23 GiB, mas cache KV y buffers de decodificacion.
- Plataforma de referencia: 1x Apple M5 Ultra con 256 GB de memoria unificada, sobre Metal 4 con TensorFold (rama `feat/qwen4-metal4-unified`).
- GPU dedicadas: no se documentan resultados en A100, H100 ni RTX 4090; el formato EXL3 y el runtime TensorFold estan orientados a Apple Silicon, por lo que el despliegue en CUDA no esta cubierto en la informacion disponible.
- Consumer GPU: no se confirma compatibilidad con RTX 4090 u otras GPU de consumo; el requisito de memoria unificada de la receta oficial apunta a equipos Apple de gama alta.
- Opciones de despliegue: TensorFold (runtime especifico para este formato), con receta en el repositorio `qwen4-35b-abliterated-v1-exl3-metal`. vLLM, llama.cpp, Ollama y TGI no aparecen como soportados.
- Latencia y throughput: primer token en 0,15-0,19 s; decodificacion de 234,8 tok/s en prosa, 383,2 tok/s en codigo y 307,9 tok/s en estructurado; prefill de 8.109 a 10.083 tok/s segun longitud de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-v1-EXL3-4bpw | 32,7B totales, ~3B activos | 1.048.576 | EXL3 4,00 bpw + BF16 + FP8 | Apache 2.0 | Hugging Face, 63 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | no disponible en la informacion | BF16 original | Apache 2.0 (segun el derivado) | Hugging Face |
| Abliterated-v1 en BF16 (mismo autor) | 32,7B totales, ~3B activos | 1.048.576 | BF16 | Apache 2.0 | Referenciado en la model card |
| OBLITERATED previo (EXL3 4bpw) | no disponible | no disponible | EXL3 4,00 bpw | no disponible | Referenciado en la model card |

La comparativa se limita a variantes del mismo base porque la informacion proporcionada no incluye otros modelos de la misma categoria con datos verificables. Frente al base sin cuantizar, este checkpoint reduce el peso a menos de la mitad con un KL de 0,05305 y una perdida de Top-1 de 1,28 puntos (90,70% frente a 91,98% del base EXL3). Frente al OBLITERATED previo, mejora KL un 38,6%, baja la PPL y multiplica por 4,2 la reduccion de rechazos.

## Limitaciones y advertencias

- La abliteracion elimina la direccion de rechazo de forma deliberada: el modelo acepta con mucha mas frecuencia peticiones que el base rechazaria (4,7% de rechazo frente al 82,9% del base en el conjunto de 320 prompts). Esto implica un riesgo real de generar contenido danino, ilegal o inseguro si no se anade una capa de moderacion externa.
- Aunque la tasa de falsos rechazos benignos es baja (0,0% en modo off, 0,9% en modo high), la abliteracion degrada ligeramente la calidad: Top-1 cae de 93,69% (BF16 abliterado) a 90,70% en EXL3, y la PPL se situa en 5,3984.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como cualquier modelo generativo, puede producir afirmaciones falsas, especialmente en contextos de 1M tokens donde el recall decae.
- El soporte esta limitado a TensorFold sobre Apple Silicon Metal 4; no hay evidencia de funcionamiento en vLLM, llama.cpp, Ollama o TGI, lo que restringe el despliegue en infraestructura CUDA convencional.
- El reparto linguistico no esta documentado; el rendimiento en castellano no se ha verificado y depende del base Qwen4.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterado en produccion; la responsabilidad sobre el contenido generado recae en el desplegador.
- El checkpoint tiene 63 descargas y 0 likes en el momento de la consulta, sin validacion independiente de terceros; las metricas proceden del propio harness del autor.
- El contexto nativo de 1M requiere memoria para cache KV proporcional a la longitud; los resultados reportados usan 256 GB de memoria unificada y no se extrapolan a equipos con menos RAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-Abliterated-v1-EXL3-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de abliteracion: https://github.com/BobClawblaw/Abliteration
- Tracker en vivo de Abliteration: https://bobclawblaw.github.io/Abliteration/
- Runtime TensorFold (rama qwen4-metal4-unified): https://github.com/BobClawblaw/TensorFold/tree/feat/qwen4-metal4-unified
- Receta de servido para macOS arm64: https://github.com/BobClawblaw/qwen4-35b-abliterated-v1-exl3-metal
- Dashboard de telemetria: https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-abliterated-v1-exl3-m5/
- Quick gate 1M: https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-abliterated-v1-exl3-m5/20261209-081358-quick/
- Prefill 1M: https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-abliterated-v1-exl3-m5/20261209-081554-prefill/
- Diferencias de logica (10 preguntas): https://bobclawblaw.github.io/recipe-harness/logic/qwen4-35b-abliterated-v1-exl3-m5/
- Drafter DFlash2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Drafter DFlash2 (Blackfrost-AI): https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2

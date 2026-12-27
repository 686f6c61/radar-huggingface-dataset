# Cheblan/Qwen4-35B-A3B-faf

## Resumen

Qwen4-35B-A3B-faf es una cuantización pre-empaquetada del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario Cheblan en formato binario `.faf` v6 y pensada específicamente para el motor de inferencia faf sobre memoria unificada AMD Strix Halo (`gfx1151`, Ryzen AI Max+ 395). El modelo base es un transformer MoE híbrido de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos, 40 capas híbridas (30 GDN y 10 QSA), 256 expertos enrutados con top-8 más un experto compartido, y una ventana de contexto nativa de 1M de tokens.

La relevancia de esta release radica en que ofrece dos paquetes de pesos estandarizados (uno "speedy" de 24,22 GiB y otro "near_native" de 36,05 GiB) cuantizados con GPTQ ActOrder en precisión FP64 sobre un corpus de calibración de 258.048 tokens en 8 dominios, con métricas de divergencia KL frente a la referencia BF16 y datos de rendimiento medidos en hardware real. Está orientada a despliegues de agentes y razonamiento multi-paso en equipos con memoria unificada AMD, donde el formato `.faf`, el decodificado especulativo MTP-7 y el suffix-draft permiten alcanzar entre 102 y 177 tok/s en generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (30 capas GDN + 10 capas QSA, 40 capas totales) |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | ~3B (MoE top-8 de 256 expertos enrutados + 1 experto compartido) |
| Longitud de contexto | 1M nativo |
| Tipos de cuantizacion | GPTQ ActOrder FP64 (q5g64, q6g64, q8g32, q8g64) + embeddings BF16 |
| Idiomas soportados | no disponible (el corpus de calibración incluye inglés, ruso, CJK y datos estructurados) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.faf` v6 (formato binario propio del motor faf); safetensors en el repo base |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B utiliza una arquitectura MoE híbrida con 40 capas, de las cuales 30 son GDN (atención lineal) y 10 son QSA (atención cuadrática estándar). El bloque MoE dispone de 256 expertos enrutados con selección top-8 y un experto compartido adicional. Incluye una capa MTP (`mtp.layers.0`) para decodificado especulativo y una ventana de contexto nativa de 1M de tokens. Los detalles del entrenamiento original (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

La cuantización de esta release se realizó con GPTQ ActOrder acumulando Hessians estrictamente en FP64 (`.double()`, `damp = 0.05`, `static_groups=True`, layout `Panel16` en carga) sobre un corpus de calibración de 258.048 tokens repartidos en 8 dominios: código, razonamiento agéntico con herramientas, matemáticas/STEM, prosa/wiki, ruso, ficción, multilingüe CJK y datos estructurados. Para `exp_down` se aplica un shrinkage de Empirical Bayes normalizado combinando la covarianza SwiGLU por token de cada experto con la covarianza media del chunk de capa (`tau = 384.0`, `damp = 0.05`). El paquete "speedy" usa `q5g64` en `exp_gu`/`exp_down`, `q6g64` en `gdn_in`/`gdn_out`/`attn_o`, `q8g32` en proyecciones densas y `q8g64` en `hc_down`/`hc_up`/`lm_head`; el paquete "near_native" usa `q8g64` por defecto con `q8g32` en `gdn_in`, `attn_qkv` y `sh_gu`. Ambos incluyen los pesos MTP actualizados (`1207`) del checkpoint upstream.

## Capacidades

- Generación de texto y razonamiento multi-paso en modo agéntico.
- Procesamiento de imagen y texto (`image-text-to-text` según el pipeline declarado).
- Soporte de tool calling y function calling (etiqueta `agentic` en el modelo).
- Decodificado especulativo mediante MTP-7 y suffix-draft, con coincidencia exacta greedy verificada (`AR == MTP-7 == suffix-draft`, 18/18).
- Capacidades multilingües parciales: el corpus de calibración cubre inglés, ruso y CJK, aunque no se declara la lista oficial de idiomas soportados.
- Modo de razonamiento extendido mediante etiquetas think (heredado del modelo base).
- Contexto largo de hasta 1M de tokens nativo.

## Casos de uso

- Agentes autónomos con herramientas: el modelo puede orquestar llamadas a funciones en cadenas multi-paso gracias a su entrenamiento agéntico y al soporte de tool calling, con contexto de 1M tokens para mantener el estado de la tarea.
- Asistentes de código en IDE: la cuantización GPTQ con calibración en código y sistemas mantiene una divergencia KL de 0,025 en OOD-8K, suficiente para autocompletado y refactorización en local sobre Strix Halo.
- Razonamiento matemático y STEM offline: el paquete "near_native" preserva Top-1 del 97,12% frente a BF16, adecuado para resolución de problemas paso a paso sin conexión a la nube.
- Procesamiento de documentos largos con imagen: el pipeline `image-text-to-text` y el contexto de 1M tokens permiten analizar informes extensos con figuras y tablas en una sola pasada.
- Inferencia en estaciones de trabajo AMD sin GPU dedicada: el formato `.faf` está optimizado para memoria unificada LPDDR5X-8533 (273 GB/s), lo que permite ejecutar el modelo en un Ryzen AI Max+ 395 con 128 GB sin tarjeta gráfica discreta.
- Servicio de chat multi-turno de baja latencia: con MTP-7 y suffix-draft se alcanzan 119,45 tok/s en el paquete "speedy" y 177,37 tok/s en el escenario E1..E11, apto para atención al cliente automatizada con contexto largo.
- Evaluación comparativa de cuantizaciones: los scripts y telemetría en `calibration/` permiten reproducir el análisis Pareto entre precisión y rendimiento para otros modelos MoE.

## Benchmarks y rendimiento

Evaluación de calidad frente a la referencia BF16 del propio checkpoint, sobre dos slices estériles sin solapamiento de 50 caracteres con el corpus de calibración:

| Pack | Tamano | Slice | Mean KLD | Median KLD | p95 KLD | Top-1 | Top-5 | PPL (BF16) | ΔPPL |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `weights_speedy.faf` | 24,22 GiB | WT2-4K | 0,030283 | 0,009744 | 0,115025 | 92,67% | 99,78% | 6,182 (6,138) | +0,044 |
| `weights_speedy.faf` | 24,22 GiB | OOD-8K | 0,025093 | 0,000287 | 0,113571 | 96,61% | 99,88% | 2,056 (2,052) | +0,004 |
| `weights_near_native.faf` | 36,05 GiB | WT2-4K | 0,015861 | 0,005764 | 0,061551 | 94,60% | 99,98% | 6,163 (6,138) | +0,025 |
| `weights_near_native.faf` | 36,05 GiB | OOD-8K | 0,015957 | 0,000189 | 0,072300 | 97,12% | 99,91% | 2,052 (2,052) | +0,000 |

Rendimiento medido en AMD Ryzen AI Max+ 395 (40 CUs RDNA 3.5 `gfx1151`, 128 GB LPDDR5X-8533 a 273 GB/s), con `prompt-cache = off`, `prefix-index = off`, `chunk = 8192`, `gdn-precision = half-u`, `attention-precision = fast`, `kv-cache = q8`, `T = 0.0`:

| Pack | AR (P1..P6) | MTP-7 (P1..P6) | MTP-7 + SFX (P1..P6) | E1..E11 (srv tok/s) | Prefill 16K | Prefill 32K |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `weights_speedy.faf` | no disponible | no disponible | 119,45 tok/s | 177,37 tok/s | 3855,8 tok/s | 3846,7 tok/s |
| `weights_near_native.faf` | no disponible | no disponible | 102,21 tok/s | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 24,22 GiB para `weights_speedy.faf` y 36,05 GiB para `weights_near_native.faf`, más overhead de KV cache (q8) y buffers de inferencia.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (Strix Halo, `gfx1151`, RDNA 3.5, 128 GB LPDDR5X-8533). No se han publicado datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no hay datos publicados para tarjetas consumer NVIDIA; el formato `.faf` está orientado a memoria unificada AMD y no se indica compatibilidad con CUDA.
- Opciones de despliegue: motor faf (repositorio `github.com/Cheblan/faf`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: 119,45 tok/s (speedy) y 102,21 tok/s (near_native) en MTP-7 + suffix-draft; 177,37 tok/s en el escenario E1..E11 para speedy; prefill de 3855,8 tok/s a 16K y 3846,7 tok/s a 32K.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos de la misma categoría en la información proporcionada. Los únicos puntos de comparación internos son los dos paquetes de la propia release:

| Aspecto | `weights_speedy.faf` | `weights_near_native.faf` |
|---|---|---|
| Tamano | 24,22 GiB | 36,05 GiB |
| Mean KLD OOD-8K | 0,025093 | 0,015957 |
| Top-1 OOD-8K | 96,61% | 97,12% |
| Generación MTP-7 + SFX | 119,45 tok/s | 102,21 tok/s |
| Uso previsto | Máxima velocidad con pérdida mínima | Máxima fidelidad frente a BF16 |

## Limitaciones y advertencias

- Formato propietario `.faf` v6: solo es utilizable con el motor faf; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- Hardware específico: las métricas de rendimiento se han medido exclusivamente en AMD Strix Halo; el comportamiento en otras plataformas no está caracterizado.
- Sesgos conocidos: no disponibles en la información proporcionada; el modelo hereda los sesgos del checkpoint base Qwen4-35B-A3B.
- Riesgo de alucinación: inherente a los modelos de lenguaje; la cuantización introduce una divergencia KL adicional (0,0159–0,0303 en OOD-8K) que puede aumentar errores en tareas sensibles.
- Idiomas: la lista oficial de idiomas soportados no está disponible; el corpus de calibración cubre inglés, ruso y CJK, pero no garantiza cobertura completa.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de producción.
- Contexto de 1M tokens: el rendimiento de prefill medido solo llega a 32K; el comportamiento a contextos muy largos no está documentado.
- Tamaño del repo (164,4 GB): incluye ambos paquetes y telemetría; el despliegue real solo requiere el archivo `.faf` elegido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cheblan/Qwen4-35B-A3B-faf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del motor faf: https://github.com/Cheblan/faf
- Colección de cuantizaciones faf: https://huggingface.co/collections/Cheblan/faf-quantizations

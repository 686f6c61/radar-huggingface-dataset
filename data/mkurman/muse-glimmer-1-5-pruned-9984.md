# mkurman/muse-glimmer-1.5-pruned-9984

## Resumen

Muse-Glimmer-1.5-Pruned-9984 es una versión comprimida del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B-NVFP4` (aproximadamente 29,6B de parámetros, 17,40 GB en NVFP4), publicada por el usuario `mkurman`. El proceso elimina el 50 % de la anchura intermedia de las capas feed-forward del decodificador (de 19.968 a 9.984 neuronas), suprime el codificador de visión y deja el modelo en 17,49B de parámetros en NVFP4 (11,77 GB en disco, 9,08 GB de cuerpo NVFP4). El objetivo es liberar VRAM en GPU de consumo para poder servir contexto largo.

Es relevante porque conserva intacta la columna vertebral de atención de 52 capas (6.656 de dimensión oculta, GQA 32Q/2KV, head_dim 128), incluyendo la arquitectura híbrida de ventana deslizante (`SWA-2048`, 39 capas) y atención global sin codificación posicional (NoPE, 13 capas), con `max_position_embeddings` de 1.048.576. También mantiene sin cambios la plantilla de chat nativa del modelo original (respuestas directas, razonamiento interno con etiquetas think y llamada a funciones mediante `<atem:invoke>`).

El modelo es solo de texto, está licenciado como Apache 2.0 y soporta únicamente inglés. Su pipeline de construcción es público y reproducible por fases (rama `stage0-pruned` hasta la rama `main` `bc2-Sky-1M`), lo que permite auditar cada paso de poda, destilación y RL verifiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 52 capas de atención (39 con ventana deslizante SWA-2048 + 13 globales NoPE), FFN SwiGLU con anchura intermedia podada a 9.984; `hidden_size` 6.656; GQA 32Q / 2KV; `head_dim` 128 |
| Parametros totales | 17,49B |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1.048.576 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | ModelOpt NVFP4 (formato nativo, W4A16); GGUF NVFP4 sin pérdida en el repositorio hermano |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ModelOpt NVFP4); GGUF en `mkurman/muse-glimmer-1.5-pruned-9984-GGUF` |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso con 52 capas de atención y FFN SwiGLU. Las capas de atención no se han modificado respecto al modelo base: 39 capas aplican ventana deslizante de 2.048 tokens y 13 aplican atención global position-invariant (NoPE), combinación que habilita el régimen de contexto de 1.048.576 tokens con coste de atención acotado. La poda estructural se realiza únicamente sobre las FFN: `19.968 → 9.984` neuronas por capa, eliminando ~10,4B de parámetros FFN, más ~1,8B del codificador de visión. Los embeddings se mantienen en BF16 para compatibilidad directa con vLLM.

El entrenamiento sigue un proceso por fases documentado en ramas separadas. En la fase 0 (`stage0-pruned`) se aplica poda estructurada con `llama-pruning` (selección activation-aware `swiglu_output` y `block_obs` iterativo calibrado sobre secuencias nativas con plantilla de chat, recorte de filas NVFP4 byte-exacto en `gate_proj`/`up_proj`, `--strip_vision`, `--dequant_embed_bf16`) seguida de una restauración sin retropropagación (sin gradientes ni estados de optimizador). La fase 1 (`stage1-kd-1m`) destila logits top-K del 30B sobre 1,05M tokens nativos a 512 de contexto (PPL SFT-100M: 17,20 → 11,85; KL frente al 30B: 1,0024 → 0,7278). La fase 4 (`main`, `bc2-Sky-1M`) combina rollouts on-policy en vLLM colocados, distilación de conocimiento generalizada (GKD) del `Muse-Glimmer-1.5-30B-NVFP4` bajo QAT-STE NVFP4 con deriva de exportación 0.0, y RL con recompensa verificable (RLVR) sobre 7 pilares evaluados con verificadores deterministas de reglas, código y AST. No se especifican los volúmenes de tokens del resto de fases.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Razonamiento interno en franjas de profundidad configurable (`Reasoning strength: 8 / 32 / 256 / 512`) mediante la plantilla de chat nativa `chat_template.jinja`, con etiquetas think delimitando el razonamiento.
- Llamada a funciones / tool calling nativo mediante el protocolo `<atem:invoke>` con destino `to=<tool>` y esquemas `<atem:tools>` en la plantilla del modelo.
- Respuestas directas con destino `to=user` y razonamiento intermedio `to=self → to=user`.
- Razonamiento multi-paso y uso de herramientas en escenarios agenticos, reforzado en la fase 4 con RL verifiable.
- Contexto largo hasta 1.048.576 tokens gracias a la combinación SWA + NoPE.
- Capacidades de código y verificación de código (los pilares RLVR incluyen verificadores de código y AST).
- No soporta visión (codificador visual eliminado en esta variante) ni audio.

## Casos de uso

- Servicio de chat de contexto largo en GPU de 24 GB: el modelo libera más de 10 GB de VRAM frente al 30B NVFP4, lo que permite sostener decenas de miles de tokens en KV cache en FP8 sobre una RTX 3090 Ti o 4090.
- Asistentes de código con llamada a funciones: la plantilla nativa `<atem:invoke>` permite invocar herramientas de forma estructurada sin envoltorios sintéticos desde vLLM (`W4A16_NVFP4` Marlin), integrándose en pipelines de CI/CD o agentes de repositorio.
- Análisis de documentos extensos en inglés: con 1M de contexto, permite resumir, extraer campos y responder preguntas sobre manuales, contratos o registros largos sin troceado previo obligatorio.
- Agentes multi-paso con verificación: la fase RLVR con verificadores de reglas, código y AST está orientada a tareas donde la respuesta es comprobable automáticamente (transformación de datos, generación de código con tests).
- Atención al cliente automatizada en inglés: conversaciones multi-turno con contexto largo y opción de razonamiento configurable (bajo para latencia, alto para consultas complejas).
- Despliegue local/edge en 16-24 GB: mediante el GGUF NVFP4 sin pérdida (11,79 GB) en `llama.cpp` o LM Studio, para entornos sin GPU de centro de datos.
- Evaluación y experimentación en destilación: la linealidad por ramas (`stage0` a `stage4`) permite reproducir y medir el efecto de cada etapa de poda y entrenamiento.

## Benchmarks y rendimiento

Datos publicados en la información disponible (fases iniciales del pipeline):

| Metrica | stage0-pruned | stage1-kd-1m | Referencia 30B NVFP4 |
|---|---|---|---|
| PPL asistente (SFT-100M) | 13,39 | 11,85 | no disponible |
| KL frente al 30B | 1,0024 | 0,7278 | — |
| Knowledge-4 | 43,73 % | 48,61 % | no disponible |
| IFEval prompt strict | 45,31 % | no disponible | no disponible |
| BFCL AST | 68,75 % | no disponible | no disponible |

No se han publicado en la información disponible los resultados de la fase final `main` (`bc2-Sky-1M`) ni benchmarks estándar tipo MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- Huella en disco: 11,77 GB en ModelOpt NVFP4 (cuerpo NVFP4 de 9,08 GB); el repositorio completo ocupa 58,9 GB por incluir todas las ramas.
- La poda se realizó en menos de 6 GB de VRAM, pero la inferencia del modelo final requiere más.
- GPU de consumo: cabe en tarjetas de 16-24 GB (RTX 3090 Ti, 4090 y similares); el autor indica ejecución nativa en vLLM ≥ 0.35.0 con kernels Marlin `W4A16_NVFP4` y throughput de ~298 tok/s por lote en una única RTX 3090 Ti de 24 GB.
- GPU de centro de datos (A100, H100): compatibles por VRAM, aunque no se han publicado cifras de rendimiento en estas tarjetas.
- Opciones de despliegue: vLLM (recomendado por el autor, para safetensors NVFP4) y `llama.cpp`/LM Studio mediante el repositorio GGUF (`mkurman/muse-glimmer-1.5-pruned-9984-GGUF`, 11,79 GB).
- Latencia y throughput por petición individual: no disponibles más allá del dato de batch de ~298 tok/s.
- El ahorro de VRAM respecto al 30B permite reservar más de 10 GB para KV cache en FP8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| mkurman/muse-glimmer-1.5-pruned-9984 (este) | 17,49B | 1.048.576 | No | Apache 2.0 | KL 0,7278 vs 30B; Knowledge-4 48,61 % (stage1) |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 (base) | ~29,6B | 1.048.576 | Si (original) | no disponible | Referencia del pipeline; 17,40 GB NVFP4 |
| mkurman/muse-glimmer-1.5-pruned-14336 | 22,0B (variante text-only 22,0B) | 1.048.576 | Parcial (23,9B con visión) | Apache 2.0 | Poda del 28 %, 14,73 GB NVFP4 |

No se dispone de datos de benchmarks comparables con otros modelos de la misma categoría (familias de ~17B con contexto de 1M) en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no hay soporte multilingüe declarado.
- Variante text-only: el codificador de visión está eliminado; no hay capacidades de imagen.
- La poda del 50 % de las FFN degrada la perplejidad y la precisión factual en la fase 0 (PPL 13,39; KL 1,0024 frente al 30B); aunque la destilación lo recupera parcialmente, la línea base de pérdida de capacidad es estructural.
- Todos los valores de benchmarks publicados provienen de fases iniciales; no constan resultados validados de la fase final `main`.
- Riesgo de alucinación no medido en la información disponible; el autor no publica tasas de alucinación ni evaluaciones de seguridad.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial con obligación de conservar avisos de licencia y atribución; el modelo base se distribuye por `meta-models` y hay que revisar sus términos adicionales.
- El repo ocupa 58,9 GB por las múltiples ramas de fases intermedias; descargar solo la rama `main` o el GGUF para evitar consumo innecesario.
- Tags de cuantización: se marca como "8-bit" en los metadatos de Hugging Face pese a la nomenclatura NVFP4; verificar el formato efectivo de los pesos antes de integrar en producción.
- El modelo usa un protocolo de chat propio (`<atem:invoke>`, etiquetas think); las herramientas compatibles deben respetar `chat_template.jinja` o los resultados de tool calling pueden degradarse.

## Enlaces

- Hugging Face: https://huggingface.co/mkurman/muse-glimmer-1.5-pruned-9984
- Repositorio GGUF: https://huggingface.co/mkurman/muse-glimmer-1.5-pruned-9984-GGUF
- Variante 28 % podada: https://huggingface.co/mkurman/muse-glimmer-1.5-pruned-14336
- Variante 28 % podada text-only: https://huggingface.co/mkurman/muse-glimmer-1.5-pruned-14336-text-only
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Herramienta de poda `llama-pruning`: https://github.com/MedITSolutionsKurman/llama-pruning

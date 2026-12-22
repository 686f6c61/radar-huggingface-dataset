# eugene-kamenev/NemoChonk-Nano-95B-A7B-DFlash2-Infernix

## Resumen

NemoChonk-Nano-95B-A7B-DFlash2-Infernix es un artefacto complementario de decodificación especulativa (drafter) en formato Infernix v3, derivado de `TensorFold/NemoChonk-Nano-95B-A7B-DFlash2`. No es un modelo autónomo: se carga junto a un artefacto objetivo `mistralai/NemoChonk-Nano-95B-A7B-Preview` (arquitectura `NemoChonkForCausalLM`) mediante `--spec dflash2 --draft-model`, compartiendo el embedding de tokens y la cabeza de salida de 262.144 tokens del modelo objetivo.

El drafter emplea arquitectura `DFlash2DraftModel` de 5 capas (4 con ventana deslizante de 4096 y 1 de atención completa con NoPE) y `block_size=16`, con 921.720.064 parámetros en BF16. Se ha cuantizado con la receta `nemochonk_dflash2_nvfp4` (NVFP4+Q8), reduciendo el peso de 1,72 GiB a 717,4 MiB (2,45× menor), y está optimizado para inferencia en una sola GPU NVIDIA Blackwell / DGX Spark GB10 (`sm_121a`).

Su relevancia radica en que la verificación en el modelo objetivo es 100 % sin pérdida (greedy exacto y rechazo especulativo exacto bajo la receta recomendada de Mistral 5: `temperature=1.0, top_p=1.0, min_p=0.005`), por lo que acelerar la generación no altera la distribución de salida. Soporta tanto cadena lineal adaptativa DFlash2 como Tree-DFlash2 sin pase extra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel (drafter de difusión por bloques, 5 capas: 4× sliding window 4096 + 1× full attention NoPE) |
| Parametros totales | 921.720.064 (BF16, 81 tensores) |
| Parametros activos | no disponible (no es MoE; el sufijo A7B corresponde al modelo objetivo) |
| Longitud de contexto | max_position_embeddings = 1.048.576 (comparte contexto con el objetivo) |
| Tipos de cuantizacion | NVFP4 (`nvfp4_mse`, 26 objetos) + Q8 (`q8_g32_fp16`, 5 objetos) + BF16 (35 objetos) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | `.infernix` (Infernix v3, 717,4 MiB) + `conversion.json` + `config.json` |

## Arquitectura y entrenamiento

El artefacto es un drafter de decodificación especulativa de 5 capas con `hidden_size=3072`, `intermediate_size=12288`, 24 cabezas Q y 8 KV (`head_dim=128`), `block_size=16`, `mask_token_id=999`, `conv_kernel_size=4`, `conv_group_size=16`, `selector_rank=256`, `tap_mode="block_readout"` y `target_layer_ids=[0, 10, 19, 29, 39]`. Las capas 0 a 3 usan atención de ventana deslizante de 4096 y la capa 4 atención completa sin codificación posicional (NoPE).

La cuantización `nemochonk_dflash2_nvfp4` aplica NVFP4 a la proyección de características (`[3072, 15360]`), MLP fusionado gate/up/down, salida de atención y proyecciones de convolución agrupada dinámica; Q8 a las proyecciones fusionadas Q/K/V (`[5120, 3072]`), compartiendo las palabras K/V con `context_kv_materialize`; y mantiene en BF16 el selector de candidatos, los codebooks de predecesor y sucesor (`[262144, 256]`), los kernels base de convolución y todos los pesos RMSNorm. No se dispone de información sobre el entrenamiento del drafter original (tokens, composición del dataset ni si hubo RLHF/DPO) en la información proporcionada.

## Capacidades

- Propuesta de tokens candidatos para decodificación especulativa en bloques de 16 (`block_size=16`) sobre el modelo objetivo NemoChonk-Nano-95B-A7B.
- Decodificación especulativa en cadena lineal adaptativa DFlash2 y en modo Tree-DFlash2 sin pase adicional.
- Verificación sin pérdida en el objetivo: greedy exacto y rechazo especulativo exacto bajo `temperature=1.0, top_p=1.0, min_p=0.005`.
- Filtrado automático de `min_p`, `top_p` y `top_k` dentro de `candidate_selector_{path,tree}` para alinear las propuestas con la receta de Mistral 5.
- Shortlist de LM head de 64K entradas (por defecto `INFERNIX_DFLASH_DRAFT_SHORTLIST=65536`) con 0 VRAM adicional para las propuestas del drafter; el objetivo siempre verifica con la cabeza exacta `Q2_G64_FP16`.
- Soporte de contexto largo heredado del objetivo: hasta 1.048.576 posiciones.
- No es un modelo de generación autónoma: no realiza tool calling, agentes ni razonamiento por sí mismo; esas capacidades dependen del modelo objetivo.

## Casos de uso

- Aceleración de inferencia en DGX Spark GB10: cargar el drafter con `--spec dflash2 --draft-model` junto al objetivo NVFP4 para reducir la latencia de generación en un único dispositivo Blackwell (`sm_121a`) sin alterar la distribución de salida.
- Servicio de chat de baja latencia: desplegar `infernix-serve` con `recipes/nemochonk-nano-fastest.toml` y el drafter adjunto para servir conversaciones multi-turno con contexto de hasta 1.048.576 tokens manteniendo verificación exacta.
- Generación de código en pipelines internos: aprovechar la decodificación especulativa para reducir el tiempo por token en tareas de autocompletado y generación de fragmentos largos, con salida idéntica a la del objetivo en modo greedy.
- Evaluación comparativa de recetas de cuantización: usar el artefacto como referencia de la receta `nemochonk_dflash2_nvfp4` para medir el impacto de NVFP4/Q8 en el drafter frente a BF16 (1,72 GiB) en términos de tamaño y ancho de banda.
- Experimentación con Tree-DFlash2: validar propuestas en árbol sin pase extra en cargas de trabajo donde la cadena lineal adaptativa no satura la verificación del objetivo.
- Integración en entornos de investigación con presupuesto de VRAM ajustado: el drafter ocupa 717,4 MiB frente a 1,72 GiB en BF16, liberando memoria para el objetivo cuantizado en la misma GPU.
- Reproducibilidad de artefactos: el `conversion.json` (31,5 KiB) y los hashes SHA-256 permiten auditar la procedencia y verificar la integridad del artefacto en despliegues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el drafter: 717,4 MiB en el artefacto `.infernix` (NVFP4+Q8); 1,72 GiB si se usa el drafter BF16 original. La VRAM total depende del modelo objetivo NemoChonk-Nano-95B-A7B cuantizado que se cargue en paralelo.
- GPU recomendadas: NVIDIA Blackwell / DGX Spark GB10 (`sm_121a`) es el objetivo declarado; el artefacto está tuneado para inferencia en una sola GPU de esa familia.
- Cabe en GPU consumer: no disponible; el requisito de arquitectura `sm_121a` (Blackwell) y el motor Infernix limitan el despliegue a builds compatibles.
- Opciones de despliegue: `infernix-serve` del repositorio `Infernix-dgx-spark-gb10` con soporte NemoChonk DFlash2 (`block_readout` taps, convolución agrupada dinámica de 4 taps, capas DFlash2 híbridas sliding-window + NoPE y rutas lineales `nvfp4`). Builds antiguos de Infernix rechazan el artefacto al arrancar. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-DFlash2-Infernix | Drafter especulativo (DFlash2, NVFP4+Q8) | 921.720.064 | 1.048.576 | mistral-5-ecosystem-open-weight-license | Hugging Face (0 descargas, 0 likes) |
| TensorFold/NemoChonk-Nano-95B-A7B-DFlash2 | Drafter especulativo (DFlash2, BF16) | 921.720.064 | 1.048.576 | no disponible | Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | Modelo objetivo (NemoChonkForCausalLM) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de otros drafters comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin un artefacto objetivo NemoChonk-Nano-95B-A7B cargado junto a él, el drafter no genera texto por sí mismo.
- Requiere una build específica de Infernix-dgx-spark-gb10 con soporte NemoChonk DFlash2; versiones anteriores lo rechazan al inicio.
- La cuantización NVFP4/Q8 del drafter solo es admisible porque el objetivo verifica de forma exacta; usar el drafter sin verificación exacta invalidaría la garantía de distribución.
- El shortlist de 64K por defecto (`INFERNIX_DFLASH_DRAFT_SHORTLIST=65536`) restringe las propuestas del drafter a un subconjunto del vocabulario de 262.144 tokens; poner `0` activa el vocabulario completo con mayor coste.
- Licencia `mistral-5-ecosystem-open-weight-license`: es necesario revisar `LICENSE.md` para uso comercial y obligaciones de atribución.
- Idiomas soportados no disponibles; las capacidades multilingües dependen del modelo objetivo.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; heredados del modelo objetivo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/eugene-kamenev/NemoChonk-Nano-95B-A7B-DFlash2-Infernix
- Modelo base (drafter BF16): https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- Modelo objetivo: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio del motor: https://github.com/eugene-kamenev/Infernix-dgx-spark-gb10
- Licencia: LICENSE.md en el repositorio de Hugging Face

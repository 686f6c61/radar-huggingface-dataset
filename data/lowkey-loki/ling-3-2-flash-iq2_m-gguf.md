# Lowkey-Loki/Ling-3.2-flash-IQ2_M-GGUF

## Resumen

Ling-3.2-flash es un modelo de lenguaje multimodal desarrollado por inclusionAI (equipo vinculado a Ant Group) que emplea una arquitectura MoE híbrida con atención lineal. Con 572.120.680.768 parámetros totales y 25.000 millones activos por token, está diseñado para tareas de razonamiento, generación de código y comprensión de imagen y texto. Su ventana de contexto nativa es de 256K tokens, ampliable a 1M mediante YaRN 4×.

La ficha que nos ocupa no documenta el modelo original, sino una cuantización GGUF del mismo: `Lowkey-Loki/Ling-3.2-flash-IQ2_M-GGUF`, publicada por el usuario Lowkey-Loki. Se trata de una conversión en 6 shards con cuantización IQ2_M del backbone de texto, más el encoder visual en BF16 sin pérdida y una importance matrix calibrada en FP8. El objetivo es hacer viable la inferencia de un MoE de 572B en hardware de consumo mediante streaming desde RAM y NVMe, a través del runtime Strata-X.

El interés de esta publicación radica en que permite ejecutar un modelo multimodal de escala frontera en GPUs consumer, a costa de una compresión agresiva (IQ2_M) que degrada la calidad respecto a los pesos originales en FP8. La licencia es MIT tanto en el modelo base como en la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida con atención lineal: 72 capas de tronco (63 KDA + 9 MLA con gating), 4 capas densas + 68 capas MoE, más 1 capa NextN MTP (`blk.72`) y vision tower `qwen3_moe_vit` de 27 capas + `linear_proj` de 2 capas |
| Parametros totales | 572.120.680.768 |
| Parametros activos | 25.000 millones por token (512 expertos enrutados + 1 compartido, 8 activos por token) |
| Longitud de contexto | 262.144 tokens nativos; 1.048.576 con YaRN 4× (opt-in) |
| Tipos de cuantizacion | IQ2_M en esta publicación (mezcla de IQ2_S, IQ3_S, IQ4_XS, Q4_0, Q8_0 y F32 según tensor); el modelo base se distribuye en block-FP8 (128×128 E4M3FN) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (6 shards, 4096-byte alignment, tokenizer embebido) + safetensors BF16 para el encoder visual |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con atención híbrida: 63 capas usan KDA (atención lineal) y 9 usan MLA (Multi-head Latent Attention) con gating. El tronco consta de 4 capas densas seguidas de 68 capas MoE con 512 expertos enrutados y 1 experto compartido, activando 8 por token. Incluye una capa NextN de multi-token prediction (`blk.72`) que actúa como drafter para decodificación especulativa. El encoder visual es un `qwen3_moe_vit` de 27 capas con un `linear_proj` de 2 capas, y el modelo soporta posiciones M-RoPE.

La información disponible no detalla la composición del dataset de entrenamiento ni si hubo RLHF o DPO. Sí se documenta el proceso de cuantización: la conversión se hizo directamente desde los pesos block-FP8 del release en una sola pasada de streaming, con una importance matrix calibrada en FP8 sobre 32.768 tokens (64 × 512) y verificación FNV-1a de los 1.626 tensores. La comprobación de sanidad del tronco FP8 sobre 2.044 tokens de calibración arrojó NLL = 1,3948, PPL = 4,034 y top-1 = 63,8%. No se ha registrado paridad end-to-end ni KLD frente a llama.cpp.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento detallado (`detailed thinking on`, `preserve_thinking: true`).
- Comprensión de imagen y texto (pipeline `image-text-to-text`) mediante el vision tower BF16 incluido.
- Generación de código y matemáticas, aunque no se documentan benchmarks específicos en la información disponible.
- Decodificación especulativa nativa mediante la capa NextN MTP incluida en el GGUF.
- Soporte multilingüe limitado a inglés y chino.
- Endpoints compatibles con OpenAI y Anthropic (`/v1/chat/completions`, `/v1/messages`, `/v1/responses`) a través de Strata-X.
- No se documenta soporte explícito de tool calling ni de function calling en la información proporcionada.

## Casos de uso

- Inferencia de un MoE de 572B en estaciones de trabajo con varias GPUs consumer: Strata-X distribuye expertos entre VRAM, RAM del sistema y NVMe, permitiendo servir el modelo sin un clúster de datacenter.
- Análisis de documentos largos en chino e inglés: la ventana nativa de 256K tokens permite procesar informes extensos o bases de código completas en una sola pasada, y el modo YaRN 4× habilita casos de hasta 1M tokens.
- Asistentes conversacionales con contexto prolongado: el formato GGUF incluye tokenizer y chat template, y los endpoints compatibles con OpenAI facilitan integrarlo en aplicaciones existentes sin reescribir el cliente.
- Procesamiento de imagen y texto combinados: el vision tower BF16 se mantiene en RAM fijada y solo ocupa workspace temporal de GPU durante la codificación, lo que permite clasificar o describir imágenes en entornos con VRAM muy limitada.
- Experimentación e investigación en cuantización extrema: la publicación incluye la importance matrix FP8 y los scripts de conversión, útil para estudiar el impacto de IQ2_M en la calidad frente a FP8.
- Despliegue en entornos con presupuesto de VRAM ajustado: con `STRATA_SSD_KV_GROW=1` el KV de arranque se mantiene en 0,81 GiB y no se pierden slots de expertos en VRAM.
- Evaluación comparativa de runtimes: sirve como banco de pruebas para medir throughput de streaming O_DIRECT frente a llama.cpp u otras implementaciones, aunque la paridad aún no está registrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos numéricos documentados corresponden a la comprobación de sanidad del tronco FP8 durante la calibración: NLL = 1,3948, PPL = 4,034 y top-1 = 63,8% sobre 2.044 tokens. No son comparables con MMLU, HumanEval o GSM8K y no deben presentarse como tales.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. El peso de los 6 shards GGUF es de 213,07 GB (198,44 GiB); Strata-X está diseñado para mantener solo una fracción en VRAM y transmitir el resto desde RAM y SSD.
- Almacenamiento: se requiere espacio para los 213,07 GB de shards GGUF, más 904 MB del vision encoder y 1,59 GB de la importance matrix. El streaming O_DIRECT exige un disco con sectores lógicos de 512 bytes.
- GPU recomendadas: no especificadas en la información disponible. El diseño de Strata-X apunta a GPUs consumer, pero no se enumeran modelos concretos ni cantidades.
- Visión: el encoder ocupa unos 870,5 MiB en RAM fijada y solo toma workspace temporal de GPU durante la codificación (0 VRAM ociosa). Con visión activada, la tabla de posiciones M-RoPE retiene unos 3 MiB por GPU a 256K y unos 12 MiB por GPU a 1M.
- Opciones de despliegue: runtime Strata-X (fork de Strata) con endpoints compatibles con OpenAI y Anthropic. No se documenta compatibilidad verificada con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. La paridad end-to-end y el KLD frente a llama.cpp no se han registrado.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-flash (base, FP8) | 572B | 25B | 256K (1M con YaRN) | MIT | Hugging Face (inclusionAI) |
| Ling-3.2-flash IQ2_M (esta publicacion) | 572B | 25B | 256K (1M con YaRN) | MIT | Hugging Face (Lowkey-Loki) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre el modelo base y esta cuantización, ni con otros MoE de escala similar, en la información proporcionada.

## Limitaciones y advertencias

- La cuantización IQ2_M es agresiva: los expertos enrutados usan mayoritariamente IQ2_S, lo que degrada la calidad frente a los pesos FP8 originales. No se ha medido la pérdida de forma estandarizada (sin KLD ni benchmarks).
- No hay paridad end-to-end ni KLD registrados frente a llama.cpp, por lo que el comportamiento puede diferir del esperado en el modelo base.
- Idiomas limitados a inglés y chino; no se documenta soporte de castellano.
- Riesgo de alucinación inherente al modelo base; la compresión extrema puede agravarlo en dominios especializados.
- La decodificación especulativa depende de la capa NextN MTP, cuyos expertos se compactan de Q4_0 a `iq2_xxs` al cargar (de 4,22 a aproximadamente 1,5 GB), lo que puede afectar a la tasa de aceptación del drafter.
- El streaming O_DIRECT requiere discos con sectores lógicos de 512 bytes; en otros discos hay que renunciar a `--ssd-cache-gib`.
- El binding a interfaces no loopback exige `STRATA_API_KEY` o `--api-key`; sin ello, el servidor solo escucha en 127.0.0.1.
- Restricciones de licencia: MIT permite uso comercial, pero conviene verificar las condiciones del modelo base en inclusionAI/Ling-3.2-flash.
- La publicación tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria registrada.
- No se documenta soporte de tool calling, lo que limita su uso en pipelines de agentes que dependan de function calling.

## Enlaces

- Cuantización GGUF: https://huggingface.co/Lowkey-Loki/Ling-3.2-flash-IQ2_M-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Runtime Strata-X: https://github.com/Lowkey-Loki-SN/Strata-X
- Documentación de cuantizaciones de Strata-X: `moex/docs/QUANTS.md` (dentro del repositorio anterior)
- Configuración de referencia: `moex/configs/strata-ling32-iq2m.json` (dentro del repositorio anterior)

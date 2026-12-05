# CanadaApollo6/Ornith-1.5-397B-M3TiS-v2

## Resumen

Ornith-1.5-397B-M3TiS-v2 es un checkpoint cuantizado en formato EXL3 (ExLlamaV3) del modelo Ornith-1.5-397B, un Mixture-of-Experts de 397.000 millones de parametros orientado a razonamiento y agentes de codigo, publicado bajo licencia MIT y post-entrenado sobre Qwen 3.5 y Gemma 4. El modelo original lo desarrolla ornith-ai; esta version concreta la publica el usuario CanadaApollo6 como espejo inalterado del cuantizado de emwesoft, con el objetivo de centralizar las descargas del catalogo M3TiS en una unica cuenta. La cuantizacion emplea el encoder EXL3 `--hq` en modo de precision mixta, con una tasa media de 3,51 bits por peso y preservando los 512 expertos.

El checkpoint parte directamente de los pesos BF16 originales (740 GB, 122 ficheros), no de un cuantizado previo, por lo que se trata de una unica pasada con perdida desde la precision de origen. El resultado ocupa aproximadamente 166 GiB repartidos en 26 shards de safetensors y mantiene una ventana de contexto de 262.144 tokens. La arquitectura es Qwen3_5MoeForConditionalGeneration, con 60 capas, atencion hibrida (lineal y completa cada cuatro capas), GQA con 32 cabezas de atencion y 2 de KV, y un vocabulario de 248.320 tokens.

La relevancia de esta ficha radica en que permite ejecutar un MoE de casi 400.000 millones de parametros en dos GPUs de 96 GB, algo imposible con los pesos BF16 completos. El autor reporta una validacion estructural exhaustiva (sin tensores NaN/Inf, 60/60 capas y 512/512 expertos presentes, tokenizer identico byte a byte al original), aunque no se han medido perplejidad, divergencia KL ni benchmarks frente a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5MoeForConditionalGeneration (transformer MoE hibrido con atencion lineal y completa) |
| Parametros totales | 397B (modelo base); 89.143.061.488 en el checkpoint safetensors publicado |
| Parametros activos | 10 expertos de 512 por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | EXL3 v1.4.2 `--hq` mixed precision, 3,51 bpw de media (expertos 3 bpw; atencion, atencion lineal y experto compartido 5 bpw; lm_head 8 bpw; vision tower, embeddings y norms sin cuantizar) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors EXL3 (26 shards, ~166 GiB) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 60 capas con hidden size 4096, 32 cabezas de atencion y 2 cabezas KV (GQA), 512 expertos con 10 activos por token, intermediate MoE de 1024, vocabulario de 248.320 tokens y RoPE theta de 10M. La atencion es hibrida: cada cuarta capa es atencion completa y el resto atencion lineal, lo que reduce el coste de contexto largo. El modelo incorpora ademas una torre de vision, de ahi la tarea image-text-to-text.

Sobre el entrenamiento del modelo original no se aportan detalles en la informacion disponible (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se documenta es el proceso de cuantizacion: el encoder EXL3 `--hq` calibra contra los tensores BF16 y asigna a cada capa la tasa de bits que minimiza su error de cuantizacion. Los expertos, que suponen aproximadamente el 99 % de los parametros y solo se activan 10 de 512 por token, absorben casi toda la compresion a 3 bpw; las rutas densas sensibles al error (atencion, atencion lineal, experto compartido) suben a 5 bpw, y el lm_head se mantiene a 8 bpw para no distorsionar la distribucion de logits sobre el vocabulario de 248K. La calibracion uso 250 filas x 2048 columnas, codebook `mul1` y output scales en modo `always`.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso (el modelo base esta etiquetado como reasoning).
- Agentes de codigo (coding-agents): resolucion de tareas de programacion con tool calling y planificacion.
- Procesamiento image-text-to-text gracias a la torre de vision, que se conserva sin cuantizar en BF16.
- Soporte de tool calling y function calling, segun las etiquetas del modelo base.
- Contexto largo de hasta 262.144 tokens, adecuado para repositorios completos o documentos extensos.
- Capacidades multilingues limitadas al ingles segun el campo `language` de la model card.
- Compatible con text-generation-inference y con endpoints compatibles.

## Casos de uso

- Agentes de codigo autonomos: el modelo puede operar sobre repositorios completos dentro de su ventana de 262K tokens, planificar cambios multi-fichero y ejecutar tool calling contra terminal o APIs, aprovechando su post-entrenamiento especifico para coding-agents.
- Revision de codigo en pipelines de CI/CD: con tool calling y contexto largo, puede analizar diffs y ficheros relacionados en una sola pasada e integrarse como paso de validacion automatizada.
- Asistente de razonamiento sobre documentacion tecnica extensa: la ventana de 262K permite cargar manuales o especificaciones enteras y hacer preguntas con trazabilidad, sin trocear el contenido.
- Analisis de imagenes tecnicas combinado con texto: la torre de vision en BF16 permite procesar capturas de pantalla, diagramas o figuras y razonar sobre ellas junto al codigo o la documentacion asociada.
- Servicio de inferencia multi-sesion en produccion: el pool de KV de 1.048.576 tokens en FP8 permite cuatro sesiones concurrentes a contexto completo de 262K sobre dos GPUs de 96 GB, util para atencion a clientes tecnicos o entornos de desarrollo asistido.
- Generacion de codigo en produccion con despliegue ExLlamaV3 y TabbyAPI: el formato EXL3 y el soporte de tensor parallel facilitan servir el modelo como backend compatible con APIs de chat.
- Experimentacion e investigacion sobre cuantizacion de MoE: al ser un checkpoint espejo con validacion estructural documentada, sirve como referencia para estudiar el impacto de la asignacion de bits por capa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K ni otros) en la informacion disponible. El autor indica explicitamente que no se calculo perplejidad, divergencia KL ni error frente a BF16; la validacion cubrio solo integridad estructural (sin NaN/Inf, 60/60 capas, 512/512 expertos, tokenizer identico y valores de configuracion preservados).

Los unicos datos de rendimiento disponibles son de inferencia, medidos con ExLlamaV3 en tensor parallel sobre 2 x NVIDIA RTX PRO 6000 Blackwell:

| Metrica | Valor |
|---|---|
| Throughput de decodificacion | ~52 tok/s (batch size 1) |
| Time to first token | 0,16 - 0,23 s |
| Pool de KV cache | 1.048.576 tokens en FP8 (E4M3), cache_mode 8,8 |
| Sesiones concurrentes a contexto completo | 4 (262K cada una) |
| Interconexion | PCIe gen4 x16, sin NVLink |
| Driver / CUDA / PyTorch | 610.57.04 / 13.0 / 2.13.0+cu130 |

## Requisitos de hardware

- VRAM estimada: el checkpoint completo mas el pool KV de 1.048.576 tokens en FP8 ocupa aproximadamente 95 GB + 94 GB, con unos 1-2 GB libres en cada tarjeta. No cabe en una sola GPU de 96 GB con ese pool KV.
- GPUs recomendadas: 2 x NVIDIA RTX PRO 6000 Blackwell Workstation (96 GB cada una), configuracion medida por el autor. Otras opciones de 96 GB o superiores en par (por ejemplo H100 80 GB x2 quedaria por debajo del envelope documentado, por lo que no esta verificado).
- GPU de consumo: no cabe en ninguna GPU consumer actual; el modelo cuantizado a 3,51 bpw sigue ocupando ~166 GiB.
- Opciones de despliegue: ExLlamaV3 (medido, con tensor parallel), TabbyAPI como servidor compatible con API de chat, y text-generation-inference segun las etiquetas. llama.cpp y Ollama no estan documentados para este formato EXL3.
- Latencia y throughput: ~52 tok/s en decodificacion con batch 1 y TTFT de 0,16-0,23 s en la configuracion de dos RTX PRO 6000 descrita.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-397B-M3TiS-v2 (esta ficha) | 397B MoE | 262.144 | EXL3 3,51 bpw | MIT | Hugging Face (espejo) |
| ornith-ai/Ornith-1.5-397B (base BF16) | 397B MoE | 262.144 | BF16, ~740 GB | MIT | Hugging Face |
| emwesoft/Ornith-1.5-397B-EXL3-HQ-35bpw | 397B MoE | 262.144 | EXL3 3,5 bpw | MIT | Hugging Face |
| gigascake/Ornith-397B-EXL3-HQ-35bpw (Ornith-1.0) | 397B MoE | no disponible | EXL3 3,5 bpw | no disponible | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar calidad frente a estos u otros modelos de la misma categoria; la comparativa se limita a parametros, contexto, formato y licencia.

## Limitaciones y advertencias

- No se ha medido la perdida de calidad de la cuantizacion: no hay perplejidad, KL ni benchmarks frente a BF16, por lo que el impacto real de los 3,51 bpw es desconocido.
- Modelo solo en ingles segun la model card; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion inherente a los modelos de razonamiento y agentes de codigo, agravado por la ausencia de evaluaciones de calidad tras la cuantizacion.
- Sesgos conocidos del modelo base no documentados en la informacion disponible.
- El checkpoint es un espejo inalterado de emwesoft/Ornith-1.5-397B-EXL3-HQ-35bpw; cualquier problema debe atribuirse al cuantizado original, no a este repositorio.
- Requiere hardware especializado (dos GPUs de 96 GB) y el stack ExLlamaV3; no es desplegable en entornos consumer.
- La licencia MIT permite uso comercial, pero al ser un derivado conviene verificar las condiciones del modelo base y de los modelos sobre los que se post-entreno (Qwen 3.5 y Gemma 4), cuyas licencias no se detallan en la informacion disponible.
- El campo de parametros totales del checkpoint safetensors (89.143.061.488) no coincide con los 397B nominales del modelo base, lo que refleja el empaquetado cuantizado; conviene tenerlo en cuenta al planificar recursos.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/CanadaApollo6/Ornith-1.5-397B-M3TiS-v2
- Cuantizado original: https://huggingface.co/emwesoft/Ornith-1.5-397B-EXL3-HQ-35bpw
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-397B
- Cuantizado previo de Ornith-1.0: https://huggingface.co/gigascake/Ornith-397B-EXL3-HQ-35bpw
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Tabla de rendimiento completa: https://github.com/emwesoft/llm_commands/blob/main/ornith15-exl3-modelcard-perf.md

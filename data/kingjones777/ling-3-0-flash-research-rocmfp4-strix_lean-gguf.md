# kingjones777/Ling-3.0-flash-Research-ROCmFP4-STRIX_LEAN-GGUF

## Resumen

Ling-3.0-flash-Research-ROCmFP4-STRIX_LEAN-GGUF es una cuantización GGUF en 4 bits del checkpoint `inclusionAI/Ling-3.0-flash`, publicada por el usuario `kingjones777` como parte de una familia de builds de investigación orientados a GPUs AMD Strix Halo (Ryzen AI Max+ 395, gfx1151). No es un modelo distinto: los pesos y el alineamiento son los del checkpoint original; lo único que cambia es la receta de cuantización.

El modelo base es un MoE de arquitectura `bailingmoe3` con 127.486.405.600 parámetros totales, 43 bloques, 938 tensores y una longitud de contexto nativa de 262.144 tokens, con una cabeza MTP (`nextn_predict_layers = 1`) en `blk.42`. Esta build concreta ocupa 68.020.249.248 bytes (≈63,4 GiB, 4,27 BPW) y emplea tipos de tensor ROCmFP4 (`Q4_0_ROCMFP4_FAST`, ftype 106) que no están en llama.cpp mainline.

Su relevancia es metodológica: el autor publica esta variante "Research" para medir el coste de no proteger la LM head (`output.weight` en 4 bits en lugar de Q6_K), comparándola con su build de servicio. Es, por tanto, una herramienta de estudio de cuantización, no un artefacto recomendado para servir en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailingmoe3` (MoE, 43 bloques, 938 tensores, cabeza MTP en `blk.42`) |
| Parametros totales | 127.486.405.600 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (nativo); 131.072 cargados en la medición del autor |
| Tipos de cuantizacion | GGUF ftype 106 (`Q4_0_ROCMFP4_STRIX_LEAN`); `output.weight` en `Q4_0_ROCMFP4_FAST` (101), `token_embd.weight` en `Q5_K` (13); 4,27 BPW |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (generado desde un GGUF BF16 de 255.091.083.232 bytes) |
| Tamano del repo | 68,0 GB |
| Tamano del archivo | 68.020.249.248 bytes |
| SHA-256 | `f7eff54932de653b7ac2b1ee04d0f5d0d9c26a94b484bbcea07a110fef6588e8` |
| Modelo base | `inclusionAI/Ling-3.0-flash` (commit `42766a814ab117e75e2e61465d5e131b72d931a3`) |
| Libreria / runtime | gguf, llama.cpp con soporte ROCmFPX, Super Roc 0.20.0 |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos del GGUF es `bailingmoe3`, un transformer de mezcla de expertos con 43 bloques y 938 tensores. Incluye una cabeza de predicción multi-token (`nextn_predict_layers = 1`, alojada en `blk.42`), lo que habilita decodificación especulativa nativa; en las mediciones del autor el drafter estaba desactivado. El contexto nativo declarado es de 262.144 tokens.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO: esos datos corresponden a la model card de `inclusionAI/Ling-3.0-flash` y no están incluidos en la información proporcionada. Respecto a esta build, la única intervención es la cuantización: se ejecutó `llama-quantize` con el ftype `Q4_0_ROCMFP4_STRIX_LEAN 16` y sin `--output-tensor-type`, de modo que la LM head quedó en 4 bits. El autor documenta que esa omisión es deliberada y constituye el experimento: proteger la head con Q6_K cuesta aproximadamente 1,3 tok/s y 116 MB en su build de servicio.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Modo de razonamiento conmutables mediante etiquetas think: desactivado por defecto en el comando de ejemplo (`--think off`) y activable por petición con `chat_template_kwargs.enable_thinking`.
- Soporte de tool calling / function calling: el autor reporta 7/8 en llamadas requeridas y 7/8 en modo automático.
- Caché de prompt: en el segundo turno se reutilizaron 6.972 de 6.996 tokens de prompt.
- Generación de código: medida específica de 41,6 tok/s (media de dos prompts de código).
- Contexto largo: carga verificada de 131.072 tokens.
- Capacidades multilingües: no disponible (el Hub no declara idiomas para este repo).
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Estudio del impacto de la cuantización de la LM head: comparar esta build (head en `Q4_0_ROCMFP4_FAST`) con la build de servicio del mismo autor (head en `Q6_K`) sobre el mismo conjunto de evaluaciones, para cuantificar la pérdida de calidad asociada a no proteger la head. El propio autor advierte de que ha visto cabezas sin proteger degradar un modelo de 4/5 a 1/5 en sus evaluaciones.
- Investigación de formatos ROCmFP4 en llama.cpp: sirve como caso reproducible (hash, ftype, nombres exactos de tensor y comando de cuantización documentados) para validar implementaciones de tipos de tensor ROCmFP4 en builds experimentales.
- Benchmarking de motores de inferencia en Strix Halo: con métricas publicadas de prompt processing (453,3 tok/s a p1k, 203,8 tok/s a p8k) y generación (44,99 tok/s a p1k, 40,0 tok/s a p8k) en Ryzen AI Max+ 395 con 128 GB, es una referencia útil para comparar versiones de Super Roc, llama.cpp ROCm u otros runtimes.
- Evaluación de tool calling en local: los ratios 7/8 en llamadas requeridas y automáticas permiten validar pipelines de function calling sobre hardware de consumo con memoria unificada, aunque con la cautela de la head en 4 bits.
- Pruebas de contexto largo en memoria unificada: la carga de 131.072 tokens y la reutilización de caché de prompt (6.972/6.996 tokens en el segundo turno) permiten estudiar el comportamiento de la caché y el consumo de memoria en configuraciones de 128 GB.
- Integración con Lemonade para experimentación: el flujo documentado (`lemonade config set llamacpp.rocm_bin=/opt/superroc/lemonade`, `lemonade pull`, `lemonade chat`) facilita desplegar la build en entornos de laboratorio con GPUs AMD RDNA 3, 3.5 y 4 en modo preview.
- Validación de recetas de cuantización reproducibles: el par de builds permite derivar reglas sobre qué tensores deben protegerse en arquitecturas MoE con cabeza MTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las únicas métricas publicadas son de rendimiento de inferencia y de fiabilidad de tool calling, medidas por el autor en Ryzen AI Max+ 395 (128 GB) con Super Roc 0.20.0, una petición a la vez, el 23-11-2026:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 124 s |
| Prompt processing (p1k) | 453,3 tok/s |
| Prompt processing (p8k) | 203,8 tok/s |
| Generacion (p1k) | 44,99 tok/s |
| Generacion (p8k) | 40,0 tok/s |
| Generacion de codigo | 41,6 tok/s (media de 2 prompts) |
| Tool calls (requeridas / automaticas) | 7/8 / 7/8 |
| Cache de prompt, turno 2 | 6.972 / 6.996 tokens |
| Contexto cargado | 131.072 tokens |
| Drafter | desactivado |
| Decode en la tabla de "receipts" | 32,0 tok/s (prompt 103,4 tok/s) |

Comparación interna del par de builds del autor:

| Metrica | Esta build (Research) | Build de servicio |
|---|---|---|
| `output.weight` | Q4_0_ROCMFP4_FAST (101), 4 bits | Q6_K (14), protegida |
| `token_embd.weight` | Q5_K (13) | Q5_K (13) |
| Decode | 32,0 tok/s | 30,7 tok/s |
| Bytes | 68.020.249.248 | 68.136.565.408 |

## Requisitos de hardware

- VRAM/memoria: el archivo pesa 68.020.249.248 bytes (≈63,4 GiB). En Strix Halo con 128 GB de memoria unificada se carga completo con contexto de 131.072 tokens.
- GPU objetivo: Ryzen AI Max+ 395 (gfx1151, Strix Halo), el chip para el que está ajustado Super Roc. Build preview para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas.
- GPUs con menos memoria que el modelo: el motor puede mantener algunas capas en memoria de sistema, a menor velocidad.
- No cabe en GPUs de consumo con 24 GB o menos (RTX 4090, etc.) en esta cuantización; requeriría offload parcial a RAM del sistema.
- Runtime obligatorio: build de llama.cpp con soporte ROCmFPX. llama.cpp mainline, Ollama y LM Studio no pueden cargar estos tipos de tensor. También funciona con Super Roc 0.20.0 y con Lemonade configurado contra el binario ROCm de Super Roc.
- Latencia y throughput: ver la tabla de benchmarks (44,99 tok/s de generación a p1k; 32,0 tok/s de decode en la medición de receipts; carga de 124 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Esta build (`kingjones777/Ling-3.0-flash-Research-ROCmFP4-STRIX_LEAN-GGUF`) | 127,49 B (MoE) | 262.144 nativo | GGUF ftype 106, 4,27 BPW, head en 4 bits | MIT | Requiere llama.cpp con ROCmFPX; build de investigación |
| `kingjones777/Ling-3.0-flash-ROCmFP4-STRIX_LEAN-GGUF` (build de servicio del mismo autor) | 127,49 B (MoE) | 262.144 nativo | GGUF, head en Q6_K | MIT | 30,7 tok/s de decode; recomendada para ejecutar el modelo |
| `inclusionAI/Ling-3.0-flash` (modelo base) | 127,49 B (MoE) | 262.144 | BF16 (GGUF de 255.091.083.232 bytes) | no disponible en la informacion proporcionada | Checkpoint original alineado; pesos de referencia |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento de esta build frente a otras cuantizaciones o frente a modelos de la misma categoría.

## Limitaciones y advertencias

- La LM head está en 4 bits (`Q4_0_ROCMFP4_FAST`). El autor califica explícitamente este hecho como un riesgo real de calidad en esta arquitectura y recomienda usar la build solo para estudiar el efecto, no para servir a usuarios.
- No es un modelo sin censura, ni ablated, ni una variante distinta: "Research" se refiere únicamente a la receta de cuantización. El alineamiento y el comportamiento son los del checkpoint `inclusionAI/Ling-3.0-flash`.
- Requiere una build de llama.cpp con soporte ROCmFPX; los tipos de tensor no están en mainline, por lo que llama.cpp estándar, Ollama y LM Studio fallarán al cargarlo.
- Las velocidades publicadas corresponden exclusivamente a Strix Halo (gfx1151) con Super Roc 0.20.0; no hay datos para RDNA 3, RDNA 3.5 ni RDNA 4, donde el soporte es preview.
- Las métricas de tool calling (7/8) y de generación proceden de mediciones del autor con dos prompts de código y un conjunto reducido de pruebas; no constituyen una evaluación exhaustiva.
- Sesgos conocidos, riesgo de alucinación e idiomas soportados: no disponible en la información proporcionada.
- Licencia MIT en este repo; las condiciones de uso del checkpoint base no están detalladas en la información disponible y conviene verificarlas antes de un uso comercial.
- El tamaño de 68 GB implica que el despliegue completo exige memoria unificada grande o offload parcial a RAM del sistema, con la penalización de velocidad correspondiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Ling-3.0-flash-Research-ROCmFP4-STRIX_LEAN-GGUF
- Build de servicio del mismo autor: https://huggingface.co/kingjones777/Ling-3.0-flash-ROCmFP4-STRIX_LEAN-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-flash
- Motor Super Roc: https://github.com/kingjones30/superroc
- Build preview para otras GPUs AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de compatibilidad: https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX

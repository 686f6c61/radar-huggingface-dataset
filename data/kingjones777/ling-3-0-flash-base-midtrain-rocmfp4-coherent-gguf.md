# kingjones777/Ling-3.0-flash-base-midtrain-ROCmFP4-COHERENT-GGUF

## Resumen

Ling-3.0-flash-base-midtrain-ROCmFP4-COHERENT-GGUF es una cuantización en formato GGUF de 4 bits (ROCmFP4) del checkpoint base pretrained `inclusionAI/Ling-3.0-flash-base-midtrain`, publicada por el usuario `kingjones777` para GPUs AMD con arquitectura gfx1151 (familia AMD Strix Halo: Ryzen AI Max+ 395 y Radeon 8060S). El modelo original tiene 127,49 mil millones de parámetros y una arquitectura híbrida `bailing-hybrid` que intercala atención lineal KDA con MLA (multi-head latent attention), con una capa MLA cada seis capas.

Se trata de un checkpoint de mid-training, es decir, posterior a los 30 billones de tokens de preentrenamiento y a la extensión de contexto largo, pero anterior al ajuste por instrucciones. No es un modelo conversacional: debe usarse como modelo de continuación de texto o como base para fine-tuning. Su relevancia actual radica en que es la primera cuantización ROCmFP4 disponible para este checkpoint, conserva la cabeza de predicción multi-token (MTP) para decodificación especulativa y mantiene el contexto completo de 262.144 tokens con `rope_theta` de 6.000.000.

El archivo ocupa 72,12 GB (67,17 GiB) con una media de 4,53 bits por peso, e incluye protección de cabezas (embeddings y output en Q6_K) auditada en el tensor final. Requiere un fork específico de llama.cpp que combine la arquitectura `bailing-hybrid` con los tipos de tensor ROCmFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailing-hybrid`: híbrida de atención lineal KDA y MLA (1 capa MLA cada 6 capas) |
| Parametros totales | 127,49 B (512 expertos de 3,9 B, 8 activos) |
| Parametros activos | no disponible (el número de parámetros activos no se declara; la model card indica 8 expertos activos) |
| Longitud de contexto | 262.144 tokens (`rope_theta` = 6.000.000) |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits/peso en expertos, capa draft, atención y FFN), Q6_K en output y token embedding, FP32 en routers/recurrentes/capa draft, Q8_0 en capa draft; ftype 102 `Q4_0_ROCMFP4_COHERENT`; media 4,53 bits por peso |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (938 tensores, 43 bloques: 42 capas + 1 capa MTP) |

## Arquitectura y entrenamiento

La arquitectura `bailing-hybrid` combina dos mecanismos de atención intercalados: capas de atención lineal KDA (identificadas en el array `head_count_kv` con valor 0) y capas MLA completas (valor 1), con una capa MLA por cada seis capas. MLA emplea una ruta comprimida de KV (`kv_lora_rank` = 512) con proyección de query ancha sin LoRA (`q_lora_rank: null`). La capa 42 (`blk.42`) es la cabeza MTP, conservada íntegra con `nextn.eh_proj`, `nextn.enorm`, `nextn.hnorm` y `nextn.shared_head_norm`, y con la forma sin fusionar de `attn_k_b` y `attn_v_b` que requiere la ruta MTP. `tie_word_embeddings` es `false`, lo que permite tratar `output.weight` de forma independiente en la cuantización.

El checkpoint es la fase de mid-training de Ling-3.0-flash-base: tras 30 billones de tokens de preentrenamiento y la extensión a contexto largo, antes de cualquier ajuste por instrucciones. No hubo RLHF ni DPO en esta fase. La cuantización ROCmFP4 es un formato de 4 bits para GPUs AMD con dos escalas por cada 32 pesos. En el archivo final, `output.weight` y `token_embd.weight` se fijaron a Q6_K y se auditaron por nombre exacto de tensor; el histograma final contiene 545 tensores ROCmFP4 (tipo 100), 390 F32, 2 Q6_K y 1 Q8_0.

## Capacidades

- Generación de texto por continuación: es un modelo base pretrained, no instruction-tuned, por lo que su uso natural es la continuación de texto y el few-shot prompting.
- Razonamiento, código y matemáticas: no hay benchmarks publicados en la información disponible, pero el checkpoint conserva las capacidades de la línea Ling-3.0-flash tras 30T tokens de preentrenamiento.
- Decodificación especulativa con MTP: la cabeza MTP está conservada y permite usar `--spec-type draft-mtp` en llama.cpp.
- Ventana de contexto larga de 262.144 tokens, útil para documentos extensos y tareas de contexto largo.
- No es un modelo conversacional: aunque incluya `chat_template.jinja`, ese es un activo del tokenizador y no convierte los pesos en un modelo de chat. Para chat debe usarse `inclusionAI/Ling-3.0-flash`.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (al ser un checkpoint base, no se declara entrenamiento para herramientas).
- Capacidades de visión o audio: no disponibles.
- Idiomas: no disponibles (la model card no declara idiomas soportados).

## Casos de uso

- Continuación de texto y experimentación con modelos base: el checkpoint puede usarse en llama-cli o llama-server con prompts de continuación para evaluar la calidad del preentrenamiento antes de decidir si se hace fine-tuning.
- Fine-tuning con adaptación de dominio: al ser un checkpoint de mid-training con licencia MIT, sirve como base para SFT o LoRA en dominios específicos (legal, médico, técnico) antes de desplegarlo en producción.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite resumir, extraer información o clasificar documentos de gran extensión en una sola pasada sin troceado agresivo.
- Generación de código asistida como base: tras un SFT específico de código, puede integrarse en pipelines de CI/CD para revisión o generación de fragmentos; como base no está optimizado para seguir instrucciones.
- Experimentación en hardware AMD gfx1151: diseñado para Ryzen AI Max+ 395 y Radeon 8060S, permite probar modelos de ~127 B en memoria unificada de 128 GB con ROCm 7.2.4 y el fork ROCmFPX de llama.cpp.
- Decodificación especulativa en producción: la MTP integrada da un +17,5 % de velocidad de generación frente a la generación sin drafter en el hardware medido (36,6 t/s frente a 43,0 t/s), útil para reducir latencia en servicios de texto.
- Investigación en cuantización de 4 bits: el formato ROCmFP4 con dos escalas por 32 pesos y la protección de cabezas en Q6_K pueden analizarse como referencia para estudiar el impacto de la cuantización en pérdida de coherencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card proporciona únicamente mediciones de throughput en AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151, ROCm 7.2.4, 128 GB de memoria unificada, `llama-cli`, `-dio -ngl 999 -st -c 2048 -n 512 --temp 0 --seed 1234`, tres repeticiones por configuración):

| Configuracion | Flags | Generacion (mediana) | Ejecuciones |
|---|---|---:|---|
| Sin drafter | `--spec-type none` | 36,6 t/s | 36,6 / 36,6 / 36,6 |
| MTP n-max 3 | `--spec-type draft-mtp --spec-draft-ngl 999 --spec-draft-n-max 3` | 43,0 t/s | 43,2 / 43,0 / 43,0 |

El efecto de MTP es de +17,5 % sobre esta cuantización. Como referencia cruzada, los otros checkpoints base de Ling-3.0-flash miden la misma línea base sin drafter (36,6 t/s) en el mismo hardware y flags, con efectos MTP de +15,6 % en `Ling-3.0-flash-base`.

## Requisitos de hardware

- VRAM o memoria unificada: el archivo pesa 72,12 GB (67,17 GiB), por lo que se necesita al menos ~72 GB libres más overhead de contexto KV. Con 128 GB de memoria unificada en Ryzen AI Max+ 395 el modelo carga completa.
- GPU objetivo: AMD gfx1151 (Ryzen AI Max+ 395 / Radeon 8060S), verificada el 2026-08-27 con compilación limpia y 0 errores.
- Compatibilidad con GPUs consumer: no está pensado para GPUs NVIDIA; el formato ROCmFP4 solo existe en el fork ROCmFPX de llama.cpp y requiere compilación con `-DGGML_HIP=ON` para gfx1151.
- Despliegue: requiere el fork `kingjones30/ROCmFPX` (rama `main`), que añade la arquitectura `bailing-hybrid` a los tipos ROCmFP4 de `charlie12345/ROCmFPX`. llama.cpp estándar no carga el archivo. Compilación con `cmake -B build -DGGML_HIP=ON -DGPU_TARGETS=gfx1151 -DGGML_NATIVE=ON -DCMAKE_BUILD_TYPE=Release` y objetivos `llama-server` y `llama-quantize`.
- Latencia y throughput: 36,6 t/s sin drafter y 43,0 t/s con MTP n-max 3 en la configuración medida (`-c 2048 -n 512`, temperatura 0).
- Memoria de contexto: la ventana de 262.144 tokens multiplica el consumo de KV; con la arquitectura híbrida (MLA con `kv_lora_rank` 512), el coste por token es menor que en atención completa, pero no se dispone de cifras de memoria por contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-flash-base-midtrain-ROCmFP4-COHERENT-GGUF (este) | 127,49 B | 262.144 | ROCmFP4 4,53 bits/peso | MIT | GGUF en HF; requiere fork ROCmFPX |
| Ling-3.0-flash-base-midtrain (original) | 127,49 B | 262.144 | no cuantizado | MIT | HF (inclusionAI) |
| avar6/Ling-3.0-flash-base-midtrain-gguf | no disponible | no disponible | k-quant Q5_K_M | MIT (hereda) | GGUF en HF; llama.cpp estándar |
| inclusionAI/Ling-3.0-flash | no disponible en esta ficha | no disponible en esta ficha | instruct | MIT | HF (inclusionAI) |

El único otro GGUF público de este checkpoint, `avar6/Ling-3.0-flash-base-midtrain-gguf`, usa una sola cuantización k-quant estándar (Q5_K_M). El build ROCmFP4 es el primero de este checkpoint y solo es cargable en el fork ROCmFPX. No hay datos de calidad comparativa publicados entre ambos.

## Limitaciones y advertencias

- Es un checkpoint base, no un modelo de chat ni instruct: los prompts de chat pueden producir continuaciones incoherentes. Para conversación hay que usar `inclusionAI/Ling-3.0-flash` o hacer fine-tuning.
- Riesgo de alucinación y refusals inadecuados: al no estar alineado, no hay garantías de seguridad ni filtrado de contenido; puede continuar texto sesgado o dañino.
- Sesgos: no hay información sobre composición del dataset de entrenamiento ni sobre mitigación de sesgos.
- Contexto: la ventana declarada es de 262.144 tokens, pero el rendimiento en contextos muy largos no se ha medido en la información disponible.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución del copyright, pero no se detallan obligaciones adicionales en la información proporcionada.
- Hardware: solo funciona en GPUs AMD gfx1151 con el fork ROCmFPX; no es compatible con llama.cpp estándar, vLLM, TGI ni Ollama sin trabajo adicional. La cuantización ROCmFP4 está etiquetada por Hugging Face con otro número de bits, por lo que hay que fiarse de la cabecera del archivo (4,53 bits/peso).
- Memoria: 72 GB de peso más KV de contexto largo; no cabe en GPUs consumer convencionales de 24 GB, aunque sí en plataformas con 128 GB de memoria unificada.
- Etiquetas think: la información disponible no menciona etiquetas think ni modo de razonamiento explícito; no debe asumirse que el checkpoint las use.
- El repo tiene 313 descargas y 0 likes; no hay validación de terceros ni benchmarks independientes publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Ling-3.0-flash-base-midtrain-ROCmFP4-COHERENT-GGUF
- Modelo base: inclusionAI/Ling-3.0-flash-base-midtrain (ruta en Hugging Face, sin enlace directo en la información proporcionada)
- Fork ROCmFPX con `bailing-hybrid`: https://github.com/kingjones30/ROCmFPX
- ROCmFPX original: https://github.com/charlie12345/ROCmFPX
- GGUF alternativo del mismo checkpoint: avar6/Ling-3.0-flash-base-midtrain-gguf (ruta en Hugging Face, sin enlace directo en la información proporcionada)
- Otros resultados de búsqueda web: no relevantes (enlace de apuestas sin relación con el modelo).

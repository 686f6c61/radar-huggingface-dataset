# kingjones777/Ling-3.0-flash-base-30T-ROCmFP4-COHERENT-GGUF

## Resumen
Ling-3.0-flash-base-30T-ROCmFP4-COHERENT-GGUF es una cuantización en formato ROCmFP4 del checkpoint base Ling-3.0-flash-base-30T, publicado por inclusionAI y adaptado por el usuario kingjones777 para GPUs AMD con arquitectura gfx1151 (Ryzen AI Max+ 395 / Radeon 8060S / Strix Halo). Se trata de un modelo de lenguaje de 127.490 millones de parámetros totales con arquitectura híbrida `bailing-hybrid` que combina atención lineal KDA y MLA, con 512 expertos de los que 8 están activos. La cuantización ROCmFP4 emplea 4,53 bits por peso de media y ocupa 72,12 GB en disco.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 127B de parámetros en hardware AMD con memoria unificada de 128 GB, algo que no es posible con cuantizaciones estándar tipo k-quant de mayor tamaño. Además, preserva la cabeza de predicción multi-token (MTP) para decodificación especulativa, lo que ofrece una mejora medida de +13,1% en velocidad de generación.

Es importante señalar que se trata de un checkpoint base preentrenado, no de un modelo instruido, y que su longitud de contexto es de 8.192 tokens, ya que esta versión antecede a la extensión de contexto largo de otros checkpoints de la familia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | bailing-hybrid (atención lineal KDA + MLA, MoE) |
| Parámetros totales | 127.486.405.600 (127,49 B) |
| Parámetros activos | 8 expertos activos de 512 |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantización | ROCmFP4 (4,5 bits/peso), Q6_K, FP32, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (ftype 102, Q4_0_ROCMFP4_COHERENT) |

## Arquitectura y entrenamiento
Ling-3.0-flash emplea la arquitectura `bailing-hybrid`, que intercala dos tipos de atención por capa: capas de atención lineal KDA (marcadas con `head_count_kv = 0`) y capas de atención MLA (marcadas con `head_count_kv = 1`), con una proporción de 1 capa MLA por cada 6 capas. El camino MLA emplea KV comprimida con `kv_lora_rank = 512` y una proyección de query ancha sin compresión (`q_lora_rank: null`). El modelo tiene 43 bloques en total (42 capas más 1 capa MTP en `blk.42`), que conserva los componentes `nextn.eh_proj`, `nextn.enorm`, `nextn.hnorm` y `nextn.shared_head_norm` en forma no fusionada, necesaria para el camino MTP.

El checkpoint "30T" corresponde a los 30 billones de tokens de preentrenamiento, siendo el más temprano de los tres checkpoints base públicos y previo a la extensión de contexto largo (de ahí su contexto de 8.192 tokens con `rope_theta = 10000`, frente a los 262.144 tokens de versiones posteriores). No se dispone de información sobre la composición del dataset de entrenamiento, uso de RLHF/DPO ni innovaciones técnicas adicionales en la información proporcionada. La cuantización ROCmFP4 aplicada utiliza dos escalas por cada 32 pesos y protege tanto la cabeza de salida (`output.weight`) como los embeddings de entrada (`token_embd.weight`) en Q6_K.

## Capacidades
- Generación de texto por continuación (modelo base, no instruido; debe usarse como modelo de continuación de texto).
- Razonamiento y generación de código heredados de las capacidades del modelo base preentrenado.
- Decodificación especulativa mediante cabeza MTP (multi-token prediction) preservada.
- Soporte de cuantización específica para hardware AMD gfx1151.
- Capacidades multilingües: no disponible.
- Capacidades de visión, audio, tool calling o agentes: no disponible (es un modelo base sin instruir).

## Casos de uso
- Experimentación en hardware AMD Strix Halo: permite ejecutar un modelo de 127B en Ryzen AI Max+ 395 con 128 GB de memoria unificada, siendo la única cuantización ROCmFP4 disponible para este checkpoint.
- Continuación de texto y generación de documentos largos: al ser un modelo base, es adecuado para completar textos técnicos, artículos o documentación con el contexto de 8.192 tokens.
- Fine-tuning posterior: como checkpoint base preentrenado, sirve como punto de partida para ajuste fino en dominios específicos mediante LoRA/QLoRA sobre los pesos cuantizados.
- Investigación sobre decodificación especulativa: la cabeza MTP preservada permite medir y reproducir curvas de velocidad con `--spec-type draft-mtp`, con mejora medida de +13,1% frente a inferencia sin drafter.
- Evaluación de formatos de cuantización ROCmFP4 frente a k-quant estándar (Q5_K_M) para comparar calidad y rendimiento en gfx1151.
- Desarrollo de pipelines de inferencia para AMD: permite integrar el modelo en llama-server con la fornación ROCmFPX para aplicaciones de generación de texto en CPU/GPU integrada.
- Benchmarking de throughput en hardware consumer AMD: obtener métricas de 36,6 t/s sin drafter y 41,4 t/s con MTP n-max 3 en Radeon 8060S.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento medidos son de velocidad en AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151, ROCm 7.2.4, 128 GB):

| Configuración | Flags | Generación (mediana) | Ejecuciones |
|---|---|---:|---|
| Sin drafter | `--spec-type none` | 36,6 t/s | 36,6 / 36,5 / 36,6 |
| MTP n-max 3 | `--spec-type draft-mtp --spec-draft-ngl 999 --spec-draft-n-max 3` | 41,4 t/s | 41,4 / 41,3 / 41,4 |

La mejora de MTP es de +13,1% sobre la línea base, medida con `llama-cli`, `-dio -ngl 999 -st -c 2048 -n 512 --temp 0 --seed 1234`, tres repeticiones por configuración.

## Requisitos de hardware
- VRAM/ memoria unificada: 72,12 GB (67,17 GiB) para el archivo GGUF completo. En AMD Ryzen AI Max+ 395 con 128 GB de memoria unificada cabe holgadamente.
- GPU objetivo: AMD Ryzen AI Max+ 395 / Radeon 8060S con arquitectura gfx1151 (Strix Halo / Ryzen AI Max).
- GPUs consumer NVIDIA: no disponible; el formato ROCmFP4 solo se carga con el fork ROCmFPX y tipos de tensor ROCmFP4, que no están en llama.cpp estándar.
- Opciones de despliegue: requiere el fork `kingjones30/ROCmFPX` de llama.cpp (derivado de `charlie12345/ROCmFPX`) con las ramas `bailing-hybrid` y ROCmFP4; compilación con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`. Stock llama.cpp no carga el archivo.
- Latencia y throughput estimados: 36,6 t/s sin drafter y 41,4 t/s con MTP n-max 3 en Ryzen AI Max+ 395 (medido, 3 repeticiones).
- Tamaño de bloque: 43 bloques (42 capas + 1 capa MTP), 938 tensores.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-flash-base-30T-ROCmFP4-COHERENT-GGUF | 127,49 B | 8.192 | ROCmFP4 (4,53 bits/peso) | MIT | GGUF para ROCmFPX/AMD gfx1151 |
| avar6/Ling-3.0-flash-base-30T-gguf | 127,49 B | no disponible | Q5_K_M | no disponible en la información | GGUF estándar llama.cpp |
| inclusionAI/Ling-3.0-flash-base-30T | 127,49 B | 8.192 | pesos originales | MIT (según heredada) | Modelo base original en HF |
| inclusionAI/Ling-3.0-flash | no disponible | 262.144 (según referencia a otros checkpoints) | pesos originales | no disponible | Modelo instruido en HF |

No se dispone de datos de rendimiento comparativo entre estas variantes para poder establecer diferencias de calidad.

## Limitaciones y advertencias
- Es un checkpoint base, no instruido: no responde instrucciones ni mantiene conversaciones de forma nativa aunque incluya `chat_template.jinja`; debe usarse como modelo de continuación de texto.
- Contexto limitado a 8.192 tokens (con `rope_theta = 10000`), inferior a los 262.144 tokens de otros checkpoints de la familia; no asumir capacidades de contexto largo.
- Requiere un fork específico de llama.cpp (ROCmFPX con arquitectura `bailing-hybrid` y tipos ROCmFP4); el llama.cpp estándar no puede cargar el archivo.
- Formato ROCmFP4 no reconocido por Hugging Face, por lo que las etiquetas de precisión del Hub pueden mostrar valores incorrectos.
- Riesgo de alucinación inherente a los modelos base preentrenados; no hay datos de calibración o evaluaciones de seguridad publicados en la información disponible.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible.
- Restricciones de licencia: MIT, permite uso comercial, aunque el autor no proporciona garantías adicionales.
- La cuantización de 4 bits puede degradar ligeramente la calidad frente a pesos originales; no se han publicado evaluaciones comparativas de calidad para esta cuantización concreta.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/kingjones777/Ling-3.0-flash-base-30T-ROCmFP4-COHERENT-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-flash-base-30T
- Fork ROCmFPX de kingjones30: https://github.com/kingjones30/ROCmFPX
- ROCmFPX original de charlie12345: https://github.com/charlie12345/ROCmFPX
- GGUF alternativo (Q5_K_M): https://huggingface.co/avar6/Ling-3.0-flash-base-30T-gguf

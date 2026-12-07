# MisterAI/Ptit_SLM_Poc03

## Resumen

Ptit_SLM_Poc03, también conocido como CARLOS_IWEN_PREMIER, es un modelo de lenguaje de pequeno tamano (~63 millones de parametros) desarrollado por MisterAI, entrenado integramente desde cero (from-scratch) y orientado al idioma frances. Se trata de una prueba de concepto experimental de investigacion personal, no de un modelo destinado a produccion. Su relevancia radica en su caracter didactico: demuestra como construir un transformer decoder completo sin partir de arquitecturas existentes como GPT-2, Llama o Mistral.

La arquitectura es un transformer decoder post-norm escrito a mano, con 8 capas, dimension de modelo 512, 8 cabezas de atencion, FFN de 2048 con activacion GELU, vocabulario BPE personalizado de 32.768 tokens y una longitud de contexto de 1.024 tokens. Emplea embeddings posicionales aprendidos (8192 filas) y una cabeza de salida con sesgo, lo que lo aleja de los estandares actuales (pre-norm, RMSNorm, RoPE, SwiGLU).

El modelo se distribuye en formato safetensors en float32 (~241 MB) con codigo personalizado para transformers, lo que obliga a usar `trust_remote_code=True`. No dispone de version GGUF ni de cuantizaciones estandar, y su autor advierte explicitamente de que se repite, inventa hechos y no comprende realmente las preguntas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder post-norm, escrito a mano |
| Parametros totales | 63.001.600 (~63 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (entrenado; embeddings posicionales de 8.192 filas) |
| Tipos de cuantizacion | no disponible (solo pesos float32; sin version GGUF) |
| Idiomas soportados | frances (fr) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (float32, ~241 MB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder post-norm con la siguiente estructura: `x = embed(ids) + pos_embed(positions)` seguido de dropout; en cada bloque se aplica `x = norm1(x + dropout(attention(x)))` y `x = norm2(x + dropout(ffn(x)))`; finalmente `x = ln_f(x)` y `logits = head(x)`. Cuenta con 8 capas, `d_model` de 512, 8 cabezas de atencion, FFN de 2.048 con GELU, dropout de 0,1 en entrenamiento, LayerNorm con eps de 1e-5, atencion mediante `nn.MultiheadAttention` con mascara causal y sesgo, y cabeza de salida `Linear(512, 32768)` con sesgo y embeddings no compartidos. No implementa cache KV: la generacion recalcula todo el contexto en cada token, lo que penaliza el rendimiento en secuencias largas.

El vocabulario es un BPE personalizado de 32.768 tokens sin tokens especiales anadidos automaticamente; los identificadores 0 a 4 corresponden a `[UNK]`, `[CLS]`, `[SEP]`, `[PAD]` y `[MASK]`, y los identificadores 5 a 12 a roles como `[SYSTEM]`, `[USER]`, `[ASSISTANT]`, `[TOOL]`, `[FUNCTION]`, `[RAG]`, `[CODE]` y `[THINK]`. El formato de conversacion esperado es `[CLS][USER] mensaje [ASSISTANT] respuesta [SEP]`.

El entrenamiento se realizo integramente desde cero sobre un conjunto de datasets en frances y multilingues, entre ellos fineweb-2, french_books_summaries, finepdfs-edu, OpenCodeInstruct, bash-datasets, french_hh_rlhf, Luciole-Training-Dataset, CFP, NanoSCIDOCS-fr, NanoSciFact-fr, NanoHotpotQA-fr, NanoNFCorpus-fr, frenchQA, french_orca_dpo_pairs, ultrafrench, WM-ORG-XML-DUMP_FR_2026.08 y DATAGOUV.FR_JADE_2026.09. No se especifica el numero total de tokens de entrenamiento ni la composicion exacta del dataset. La presencia de datasets de preferencias (french_hh_rlhf, french_orca_dpo_pairs) sugiere un posible ajuste con DPO, aunque el autor no lo detalla. No se documentan innovaciones tecnicas destacables; el interes del modelo es precisamente su caracter from-scratch y su arquitectura post-norm poco habitual.

## Capacidades

- Generacion de texto en frances con coherencia general, aunque con tendencia a la repeticion.
- Completado de texto simple cuando `MODE_CONVERSATION` se desactiva en los scripts de inferencia.
- Conversacion multi-turno mediante el formato de roles `[CLS][USER]...[ASSISTANT]...`, con contexto acumulado hasta 1.024 tokens.
- Soporte de etiquetas de rol para tool calling, funciones, RAG, codigo y razonamiento (`[TOOL]`, `[FUNCTION]`, `[RAG]`, `[CODE]`, `[THINK]`), aunque el autor no garantiza que el modelo las utilice correctamente.
- Capacidades multilingues: no disponibles; el modelo esta orientado exclusivamente al frances.
- No se documentan capacidades de vision, audio ni modo thinking funcional.

## Casos de uso

- Experimentacion educativa en construccion de transformers: el modelo sirve como referencia completa y autocontenida (codigo, tokenizer, scripts de entrenamiento e inferencia) para estudiar el pipeline from-scratch de un SLM.
- Pruebas de arquitecturas post-norm: util para comparar el comportamiento de post-norm frente a pre-norm en modelos pequenos, evaluando estabilidad de entrenamiento y calidad de generacion.
- Prototipado de tokenizers BPE personalizados: el tokenizer de 32.768 tokens con roles especiales permite experimentar con esquemas de conversacion alternativos.
- Investigacion sobre repeticion y alucinacion en modelos pequenos: el modelo exhibe estos comportamientos de forma documentada, lo que lo convierte en un caso de estudio controlado.
- Docencia y talleres de NLP en frances: su tamano (~63 M) permite ejecutarlo en CPU o GPU consumer y explicar cada componente del transformer en clase.
- Generacion de texto creativo de baja exigencia en frances: con temperatura ajustable y penalizacion de repeticion, puede producir borradores o completados para demostraciones, nunca para produccion.
- Base para futuros POC: el autor anuncia un POC04 con arquitectura estandar (pre-norm, RMSNorm, RoPE, SwiGLU, cabeza sin sesgo) convertible a GGUF, lo que situa a este modelo como punto de partida de una linea de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (~241 MB de pesos mas activaciones y contexto), ya que el modelo tiene 63 M de parametros.
- GPU recomendadas: cualquier GPU con CUDA, incluidas GTX 1060, RTX 2060, RTX 3060, RTX 4090, A100 o H100; el modelo es sobradamente pequeno para todas ellas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: scripts propios incluidos en el repositorio (solo requieren torch, safetensors y tokenizers) o transformers con `trust_remote_code=True`. No hay soporte de vLLM, llama.cpp, Ollama ni TGI, ya que no existe version GGUF y la arquitectura post-norm con cabeza sesgada no es convertible a los formatos estandar.
- Latencia y throughput: no disponibles. La ausencia de cache KV implica que la generacion recalcula todo el contexto en cada token, lo que reduce el throughput de forma significativa a medida que crece la secuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Formato |
|---|---|---|---|---|---|
| Ptit_SLM_Poc03 | ~63 M | 1.024 | Transformer post-norm from-scratch | AGPL-3.0 | safetensors (float32) |
| SmolLM-135M | 135 M | 2.048 | Transformer pre-norm, RoPE | Apache-2.0 | safetensors, GGUF |
| Qwen2.5-0.5B | 494 M | 32.768 | Transformer pre-norm, RoPE, SwiGLU | Apache-2.0 | safetensors, GGUF |
| GPT-2 small | 124 M | 1.024 | Transformer pre-norm | MIT | safetensors, GGUF |

La comparativa se limita a parametros, contexto, arquitectura, licencia y formato, ya que no hay datos de benchmarks publicados para Ptit_SLM_Poc03. Frente a SmolLM-135M o Qwen2.5-0.5B, el modelo de MisterAI es mas pequeno, tiene un contexto mucho mas reducido, carece de cuantizaciones estandar y su licencia AGPL-3.0 es mas restrictiva para uso comercial que Apache-2.0. Su ventaja es el caracter from-scratch y el valor didactico, no el rendimiento.

## Limitaciones y advertencias

- Modelo explicitamente experimental y no destinado a produccion, segun el propio autor.
- Tiende a repetirse e inventa hechos; no comprende realmente las preguntas.
- Contexto muy limitado (1.024 tokens), insuficiente para documentos largos o conversaciones extensas.
- Sin cache KV: la generacion es lenta en secuencias largas porque recalcula todo el contexto en cada token.
- Solo soporta frances; no se documentan capacidades multilingues.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre obras derivadas y puede ser incompatible con uso comercial propietario sin revision legal.
- Requiere `trust_remote_code=True` en transformers, lo que implica ejecutar codigo del autor; conviene auditar `modeling_ptit_slm.py` y `configuration_ptit_slm.py` antes de usarlo.
- No hay version GGUF ni cuantizaciones, lo que limita el despliegue en entornos estandar (llama.cpp, Ollama, vLLM, TGI).
- Los tokens especiales no se anaden automaticamente; es necesario escribir el formato de conversacion manualmente, lo que facilita errores de integracion.
- Riesgo de alucinacion elevado por el reducido tamano y la calidad del entrenamiento; no debe usarse para tareas factuales.
- Sesgos conocidos: no documentados, pero previsibles en un modelo entrenado sobre datos web en frances (fineweb-2, finepdfs-edu) sin filtrado especifico declarado.

## Enlaces

- Hugging Face: https://huggingface.co/MisterAI/Ptit_SLM_Poc03
- Dataset WM-ORG-XML-DUMP_FR_2026.08: https://huggingface.co/datasets/MisterAI/WM-ORG-XML-DUMP_FR_2026.08
- Dataset DATAGOUV.FR_JADE_2026.09: https://huggingface.co/datasets/MisterAI/DATAGOUV.FR_JADE_2026.09
- Dataset fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset finepdfs-edu: https://huggingface.co/datasets/HuggingFaceFW/finepdfs-edu
- Dataset french_books_summaries: https://huggingface.co/datasets/CATIE-AQ/french_books_summaries
- Dataset OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Dataset bash-datasets: https://huggingface.co/datasets/rivoluzione-informatica/bash-datasets
- Dataset french_hh_rlhf: https://huggingface.co/datasets/AIffl/french_hh_rlhf
- Dataset Luciole-Training-Dataset: https://huggingface.co/datasets/OpenLLM-France/Luciole-Training-Dataset
- Dataset CFP: https://huggingface.co/datasets/CATIE-AQ/CFP
- Dataset NanoSCIDOCS-fr: https://huggingface.co/datasets/CATIE-AQ/NanoSCIDOCS-fr
- Dataset NanoSciFact-fr: https://huggingface.co/datasets/CATIE-AQ/NanoSciFact-fr
- Dataset NanoHotpotQA-fr: https://huggingface.co/datasets/CATIE-AQ/NanoHotpotQA-fr
- Dataset NanoNFCorpus-fr: https://huggingface.co/datasets/CATIE-AQ/NanoNFCorpus-fr
- Dataset frenchQA: https://huggingface.co/datasets/CATIE-AQ/frenchQA
- Dataset french_orca_dpo_pairs: https://huggingface.co/datasets/AIffl/french_orca_dpo_pairs
- Dataset ultrafrench: https://huggingface.co/datasets/AIffl/ultrafrench

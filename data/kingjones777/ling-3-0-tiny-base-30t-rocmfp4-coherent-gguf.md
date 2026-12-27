# kingjones777/Ling-3.0-tiny-base-30T-ROCmFP4-COHERENT-GGUF

## Resumen

Ling-3.0-tiny-base-30T-ROCmFP4-COHERENT-GGUF es una cuantizacion en formato RGUF de 4 bits (ROCmFP4) del checkpoint base Ling-3.0-tiny-base-30T, publicado por inclusionAI el 20 de agosto de 2026. La ficha corresponde al repositorio de cuantizacion gestionado por el usuario kingjones777, que prepara el modelo para ejecutarse en GPUs AMD mediante llama.cpp con soporte ROCm/HIP.

El modelo base tiene 8.209.997.600 parametros y una arquitectura `bailing-hybrid`, que combina atencion lineal KDA (Kernel-based Linear Attention) con MLA (Multi-head Latent Attention). El repositorio ocupa 4,8 GB y esta verificado con cuantizacion ROCmFP4 (4,64 bits por peso de media), con cabezales de salida y embeddings protegidos en Q6_K.

Es relevante ahora porque permite ejecutar un modelo de 8,2 mil millones de parametros con ventana de contexto de 262.144 tokens en hardware AMD Strix Halo (gfx1151), de forma local y sin GPU de alta gama, aunque requiere un fork especifico de llama.cpp que anada la arquitectura `bailing-hybrid` y los tipos de tensor ROCmFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailing-hybrid` — atencion lineal KDA + MLA, 25 bloques (24 capas + 1 capa MTP) |
| Parametros totales | 8.209.997.600 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits/peso), Q6_K (6,56 bits/peso), Q8_0 (8,5 bits/peso), FP32 (32 bits/peso) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (ftype 102, Q4_0_ROCMFP4_COHERENT), tamaño 4.769.674.624 bytes |
| Tamano del repositorio | 4,8 GB |
| `q_lora_rank` | 256 |
| `tie_word_embeddings` | `false` |
| Cabezal MTP | incluido (capa 25) |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido de arquitectura `bailing-hybrid`. Las capas de atencion lineal (KDA) se combinan con capas de MLA (Multi-head Latent Attention), lo que reduce el coste de atencion a secuencias largas y permite alcanzar un contexto de 262.144 tokens. La implementacion de MLA en el modelo tiny utiliza `q_lora_rank: 256`, lo que implica una ruta de consulta comprimida en dos etapas (`q_a_proj` → RMS norm → `q_b_proj`) y difiere de la arquitectura flash, que usa `q_lora_rank: null` con una `q_proj` ancha.

El checkpoint incluye un cabezal de prediccion multi-token (MTP) en la capa 25, que puede usarse para decodificacion especulativa. El modelo base ha sido preentrenado por inclusionAI hasta 30 billones de tokens (segun la nomenclatura del nombre `30T`). No hay informacion disponible sobre la composicion del dataset, el uso de RLHF o DPO, ni sobre el proceso de entrenamiento concreto.

## Capacidades

- Generacion de texto autoregresiva mediante continuacion de prompt (modelo base, no instruct).
- Razonamiento y generacion de codigo como capacidades derivadas del preentrenamiento generalista (no verificadas en la ficha).
- Soporte de contexto largo: 262.144 tokens, adecuado para tareas con documentos extensos o repositorios de codigo.
- Capacidad de decodificacion especulativa mediante el cabezal MTP incluido en el checkpoint (aunque en este checkpoint concreto su activacion empeora el rendimiento medido en un 4,4%).
- Compatible con `chat_template.jinja` en el tokenizer, pero los pesos no estan ajustados para conversacion.
- No se dispone de informacion sobre tool calling, function calling, uso de agentes, capacidades multilingues ni vision.

## Casos de uso

- Continuacion de texto en dominios tecnicos: al ser un modelo base, puede adaptarse mediante fine-tuning a conjuntos de datos especificos (documentacion, codigo, informes) y usarse para generacion de texto autoregresiva.
- Investigacion en modelos hibridos de atencion lineal: el checkpoint permite experimentar con la combinacion KDA + MLA y medir su comportamiento frente a transformers puros en tareas de contexto largo.
- Evaluacion en hardware AMD Strix Halo: el formato ROCmFP4 y el tamaño de 4,8 GB permiten ejecutar un modelo de 8,2 mil millones de parametros en un Ryzen AI Max+ 395 con 128 GB de memoria unificada, con velocidades informadas de 107,6 tokens por segundo (medido con llama-cli, 3 repeticiones).
- Punto de partida para fine-tuning: al ser un checkpoint base con licencia MIT, puede servir como base para adaptacion a dominios concretos mediante entrenamiento continuo o LoRA.
- Generacion de codigo tras fine-tuning supervisado: el modelo base puede ajustarse sobre datasets de codigo para tareas de autocompletado o generacion de funciones.
- Prototipado de pipelines de decodificacion especulativa: el cabezal MTP incluido permite estudiar el comportamiento de la decodificacion especulativa, aunque en este checkpoint el rendimiento medido es negativo (-4,4%).
- Aplicaciones de procesamiento de documentos extensos: el contexto de 262.144 tokens facilita el analisis de libros tecnicos, expedientes o bases de codigo completas sin fragmentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

Si se dispone de datos de rendimiento de generacion medidos en hardware AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), ROCm 7.2.4 y llama-cli (`-dio -ngl 999 -st -c 2048 -n 512 --temp 0 --seed 1234`, 3 repeticiones):

| Configuracion | Flags | Velocidad de generacion (mediana) | Ejecuciones |
|---|---|---:|---|
| Sin drafter | `--spec-type none` | 107,6 t/s | 107,4 / 107,6 / 107,6 |
| MTP con n-max 3 | `--spec-type draft-mtp --spec-draft-ngl 999 --spec-draft-n-max 3` | 102,9 t/s | 102,9 / 103,2 / 102,4 |

Se recomienda no activar MTP en este checkpoint: supone una perdida medida del 4,4%.

## Requisitos de hardware

- VRAM estimada para inferencia: 4,8 GB para el fichero ROCmFP4 completo (4,64 bits por peso de media).
- GPU recomendadas: AMD Radeon 8060S (gfx1151) en Ryzen AI Max+ 395, con ROCm 7.2.4 y 128 GB de memoria unificada; otros modelos AMD con soporte ROCm no estan documentados en la informacion disponible.
- Cabe en GPU de consumo: si, al menos en el ecosistema AMD Strix Halo; no se han verificado otras GPU.
- Opciones de despliegue: llama.cpp con un fork especifico que soporte `bailing-hybrid` y tipos ROCmFP4 (`kingjones30/ROCmFPX`, compilado con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`). No es compatible con llama.cpp estandar.
- Latencia y throughput estimados: 107,6 t/s de generacion sin decodificacion especulativa (medido en Ryzen AI Max+ 395); latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| Ling-3.0-tiny-base-30T-ROCmFP4-COHERENT-GGUF | 8,2 M | 262.144 | GGUF ROCmFP4 | MIT | 107,6 t/s en Ryzen AI Max+ 395 | Hugging Face, requiere fork de llama.cpp |
| Ling-3.0-tiny-base-30T (original) | 8,2 M | 262.144 | safetensors (probable) | no disponible en la ficha | no disponible | Hugging Face (inclusionAI) |
| Ling-3.0-tiny (instruct) | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face (inclusionAI) |
| Ling-3.0-flash | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face (inclusionAI) |

## Limitaciones y advertencias

- Es un checkpoint base, no un modelo instruct: no responde bien a instrucciones ni a formato conversacional; debe usarse como continuacion de texto.
- El `chat_template.jinja` incluido en el tokenizer no convierte los pesos en un modelo conversacional.
- No funciona con llama.cpp estandar: requiere el fork `kingjones30/ROCmFPX` compilado con `GGML_HIP=ON` y objetivo `gfx1151` (u otra arquitectura AMD compatible).
- La implementacion de `bailing-hybrid` en el fork debe incluir la ruta de consulta comprimida de MLA (q_lora_rank=256) para el modelo tiny; las implementaciones escritas para Ling-3.0-flash no cargan este modelo.
- Activar la decodificacion especulativa MTP en este checkpoint provoca una perdida medida del 4,4% en velocidad: no se recomienda.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo base sin alineacion, la generacion puede producir textos plausibles pero incorrectos.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero solo con la version cuantizada y el modelo base original; conviene verificar las condiciones de inclusionAI para el modelo base.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Enlaces

- Repo en Hugging Face: https://huggingface.co/kingjones777/Ling-3.0-tiny-base-30T-ROCmFP4-COHERENT-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny-base-30T
- Fork de llama.cpp requerido: https://github.com/kingjones30/ROCmFPX
- Upstream ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Modelo instruct de la familia: https://huggingface.co/inclusionAI/Ling-3.0-tiny

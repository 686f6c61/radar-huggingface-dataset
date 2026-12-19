# abayb/afield-31b-v1

## Resumen

Afield 31B v1 es un checkpoint de la etapa 1 publicado por el usuario abayb, derivado del modelo base pretreinado `google/gemma-4-31B` (30.700 millones de parámetros, `bfloat16`, sin torre de visión y sin RLHF instruct heredado). El objetivo declarado del autor es alejar el modelo de la "media estadística" de los modelos post-entrenados (respuestas evasivas y complacientes) entrenando exclusivamente con material humano primario sin editar y sin texto sintético de LLM.

El modelo se distribuye en formato GGUF cuantizado con `imatrix` (`Q4_K_M`, 18,39 GiB, 5,14 BPW) y como una pila de deltas aplicables sobre el backbone de Gemma 4: LoRA de mid-training, un desplazamiento de pesos con OFTv2, siete filas de embeddings personalizadas y dos etapas adicionales de SFT y DPO con OFTv2. No está pensado para sustituir a modelos frontera en tareas rutinarias de código o ingeniería, sino como "compañero de pensamiento" y base para generar datos de etapa 2.

Su relevancia ahora es metodológica: documenta con métricas de perplejidad la separación entre prosa humana y prosa "AI-slop" a lo largo de las etapas de entrenamiento, e introduce un protocolo de delimitadores de turno con tokens de vocabulario sin usar para no reactivar los priors instruct de Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Gemma4ForCausalLM`), con 60 capas, 50 de ellas con ventana deslizante de 1024 tokens y 10 capas globales con `head_dim = 512` |
| Parametros totales | 30,7 mil millones (backbone de texto de `google/gemma-4-31B`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; el autor documenta el uso de KV en `f16` a 8K de contexto (~1,1 GiB) |
| Tipos de cuantizacion | GGUF `Q4_K_M` con `imatrix` (5,14 BPW); grupos internos en `Q6_K`, `Q5_K` y `Q4_K` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`g4-31b-v1-Q4_K_M-imatrix.gguf`, 18,39 GiB) y safetensors/deltas PEFT (`LoRA`, `OFTv2`, embeddings `.pt`) |

## Arquitectura y entrenamiento

El backbone es el de Gemma 4 de 31B en `bfloat16`, con los pesos originales de `Gemma4RMSNorm` preservados y la torre de visión eliminada. La arquitectura combina 50 capas con atención de ventana deslizante de 1024 tokens y 10 capas globales con `head_dim = 512`, lo que reduce el coste de KV en contextos largos.

El entrenamiento se organiza en cinco pasos aplicables en orden estricto sobre el modelo base, con digests SHA-256 en `delta/delta_manifest.json`:

1. LoRA (`r=64`) sobre 73,5 millones de tokens humanos brutos, con planificador WSD y 2.250 pasos.
2. Desplazamiento de pesos con OFTv2 para "des-AI" (KL = 0,012 respecto al mid-train).
3. Reemplazo de siete filas de `embed_tokens` (IDs 256912 a 256918) como delimitadores de turno personalizados.
4. SFT con OFTv2 (`bs=32`) sobre 3.729 diálogos humanos reales, 2 épocas, 70 pasos, `val NLL = 2,156`.
5. DPO on-policy con OFTv2 (`bs=32`) sobre 216 pares de mismo prompt frente a respuestas AI del base bruto, 27 pasos, `margin = +0,344`.

La innovación destacable es el protocolo de delimitadores de turno con tokens sin usar del vocabulario (`<unused1000>` a `<unused1003>`, IDs 256912 a 256915) en lugar de la plantilla `<|turn>` de Gemma, para no despertar los priors instruct pretreinados. El cierre de turno se marca como `tokenizer.ggml.eot_token_id`. El autor indica que debe usarse `chat.py` con `/tokenize` y `/completion` con enteros crudos, no una UI de plantilla de chat.

## Capacidades

- Generación de texto en inglés con foco en claridad directa y razonamiento en preguntas de tipo QA.
- Diálogo multi-turno mediante el protocolo de delimitadores personalizado.
- Escritura estratégica y conversaciones de tipo fundador o atleta, según la composición del dataset de entrenamiento.
- Razonamiento de sentido común y preguntas duras de QA simple (7/15 en el conjunto `plain-QA hard reasoning` tras SFT y DPO).
- No incluye visión: la torre de visión fue eliminada del backbone.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés declarado.

## Casos de uso

- Compañero de razonamiento para análisis estratégico: el modelo está entrenado con diálogos contemplativos y conversaciones de fundadores, por lo que encaja en sesiones de exploración de decisiones donde se busca claridad directa en lugar de respuestas complacientes.
- Generación de datos de etapa 2: el autor lo plantea explícitamente como base de trabajo para producir datos más limpios mediante uso real, aprovechando su menor deriva hacia prosa "AI-slop" (PPL de 39,96 en `deai_val` frente a 6,07 del base).
- Evaluación de metodologías de des-AI: sirve como referencia reproducible para investigar desplazamientos de pesos con OFTv2 y su efecto sobre perplejidad en prosa humana frente a prosa corporativa.
- Investigación sobre protocolos de plantilla: el esquema de tokens delimitadores sin usar es un caso de estudio para evitar la reactivación de priors instruct en modelos base.
- Despliegue local en hardware mixto GPU/RAM: la cuantización `Q4_K_M` con `imatrix` y el reparto por bandas de FFN (capas 15 a 44 en CPU) permiten ejecución híbrida en equipos de 16 GB de VRAM.
- Fine-tuning posterior sobre el backbone: al conservar los pesos originales de `Gemma4RMSNorm` y publicar los deltas por separado, es posible aplicar solo un subconjunto de etapas para experimentos controlados.
- No es adecuado para código o ingeniería rutinaria: el propio autor recomienda emparejarlo con un modelo frontera para esas tareas.

## Benchmarks y rendimiento

Evaluación por etapas sobre splits held-out idénticos (`stage1_val` prosa humana, `deai_val` prosa AI corporativa, 15 ítems de QA de razonamiento duro y sondas zero-shot de tokens personalizados):

| Etapa | PPL val humana (↓) | PPL val AI-slop (↑) | Razonamiento duro | FP AI zero-shot (↓) |
|---|---|---|---|---|
| 0. Base (`gemma-4-31B`) | 8,02 | 6,07 | 6/15 | n/a |
| 1. + Mid-train (LoRA) | 7,76 | 6,70 | 9/15 | 0,12 |
| 2. + Gentle Unlearn | 7,83 | 65,74 | n/a | 0,00 |
| 3. + Dialogue SFT | 7,78 | 30,79 | 7/15 | 0,30 |
| 4. + On-Policy DPO (v1) | 7,98 | 39,96 | 7/15 | 0,00 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas anteriores son internas del autor y no comparables con evaluaciones públicas.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF `Q4_K_M` ocupa 18,39 GiB en disco; el reparto documentado indica 6,65 GiB de tensores no-FFN (embeddings en `Q6_K` 1,08 GiB más atención y normas 5,57 GiB), 6,28 GiB de FFN exterior (capas 0-14 y 45-59) y 5,45 GiB de FFN intermedio (capas 15-44).
- Ejecución híbrida en GPU de 16 GB: el autor propone volcar la banda de FFN intermedio a RAM mediante `-ot` y usar `tune_local.py` (que lee `tensor_sizes.json`) para calcular el reparto exacto sin spill y el número de hilos de núcleos P.
- GPU recomendadas: no disponibles de forma explícita; el diseño asume una GPU de 16 GB más RAM del sistema. No se documentan pruebas en A100, H100 ni RTX 4090.
- Opciones de despliegue: `llama.cpp` versión b13468 o superior, con los parámetros `-ctk f16 -ctv f16 -np 1 --flash-attn on -fit off`.
- Advertencia de rendimiento: en `llama.cpp b13468`, `-ctk q8_0` desactiva CUDA Flash Attention en las 10 capas globales de Gemma 4 con `head_dim = 512`, cayendo por debajo de 1 tok/s en prompt frente a unos 680 tok/s con `f16`.
- KV cache: con `-np 1`, el KV en `f16` sin pérdida ocupa aproximadamente 1,1 GiB a 8K de contexto, gracias a que 50 de 60 capas usan ventanas deslizantes de 1024 tokens y las 10 globales comparten K/V.
- Latencia y throughput: no se publican cifras de generación; solo el dato de prompt de ~680 tok/s en `f16`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| afield-31b-v1 | 30,7B | No disponible (uso documentado a 8K) | PPL humana 7,98; PPL AI-slop 39,96; 7/15 razonamiento duro | Apache 2.0 | GGUF y deltas en Hugging Face |
| google/gemma-4-31B (base) | 30,7B | No disponible | PPL humana 8,02; PPL AI-slop 6,07; 6/15 razonamiento duro | Apache 2.0 (según la ficha) | Hugging Face |
| Modelos instruct de 30B de la misma familia | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa con alternativas de la misma categoría (modelos instruct de ~30B) no está disponible en la información proporcionada. El único punto de referencia documentado es el propio backbone `google/gemma-4-31B`.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; el entrenamiento con material humano primario sin editar puede heredar los sesgos de esas fuentes.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; el autor advierte explícitamente de que no debe usarse como sustituto de modelos frontera en código o ingeniería.
- Limitaciones de idioma: solo inglés declarado.
- Restricciones de licencia: Apache 2.0, sin restricciones comerciales documentadas en la ficha; conviene verificar las condiciones del modelo base `google/gemma-4-31B`.
- Protocolo de plantilla no estándar: requiere aplicar los tokens delimitadores 256912 a 256915 en el orden exacto y usar `/tokenize` más `/completion` con enteros crudos; una UI de plantilla de chat producirá resultados incorrectos.
- Orden de aplicación de deltas: los cinco artefactos de `delta/` deben aplicarse estrictamente en orden y verificarse con los digests SHA-256 del manifiesto.
- Cuantización sensible: `-ctk q8_0` degrada el rendimiento de forma severa en las capas globales; es obligatorio usar `f16` en KV.
- Estado del modelo: es un checkpoint de etapa 1, no un modelo instruct final; el autor lo describe como base de trabajo para etapa 2.
- Recuento de parámetros sin verificar: la ficha de Hugging Face advierte de que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Popularidad nula en el momento de la consulta: 0 descargas y 0 likes, sin validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/abayb/afield-31b-v1
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Repositorio `llama.cpp`: no disponible en la información proporcionada
- Paper, blog o demo: no disponible en la información proporcionada

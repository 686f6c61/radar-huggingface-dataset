# Atlas3D/Inkling-2-Mini-Atlas-Elastic-GGUF

## Resumen

Inkling-2-Mini-Atlas-Elastic-GGUF es una colección de cuantizaciones GGUF del modelo base thinkingmachines/Inkling-2-Mini, un transformer de tipo MoE con 26.070.385.152 parámetros totales. El trabajo lo publica Atlas3D bajo el paraguas de su "Atlas Engine v7", una herramienta propia de cuantización que introduce la técnica que denominan "elastic quantization" con asignación "loop-tiered" (por niveles o "rungs") de precisión por capa y por experto. El repositorio contiene siete variantes GGUF cuantizadas, una importance matrix BF16 y sumas de verificación SHA-256, todo bajo licencia Apache 2.0.

El interés del artefacto no reside tanto en el modelo en sí (que es un derivado del Inkling-2-Mini de Thinking Machines) como en la metodología de cuantización: Atlas3D publica una model card inusualmente honesta y escéptica, con secciones "What We Cannot Say" y "What We Can Falsify", en la que documenta explícitamente qué mediciones ha hecho y cuáles no. Las evaluaciones empíricas se limitan a perplejidad/KLD sobre WikiText-2 (64 chunks), divergencia de enrutamiento de expertos frente a Q8_0 sobre 200 prompts y una partición DEV de CL-Bench `database_exploration`, todas ejecutadas en una única GPU RTX PRO 6000 Blackwell.

El modelo está pensado para servir como base de generación de texto conversacional en llama.cpp y en el motor propietario Atlas Engine, con objetivos de encaje en GPUs de consumo de 12 GB a 24 GB (aunque esas cifras son extrapolaciones, no mediciones reales). Es relevante ahora porque ejemplifica una tendencia creciente: publicar artefactos de cuantización agresiva (1–3 bits) con trazabilidad criptográfica y declaraciones falsables, algo poco habitual en el ecosistema GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), segun tags del repositorio (`moe`, `inkling2_loop`) |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens en las pruebas publicadas (sweep de 64K); no se documenta el maximo del modelo base |
| Tipos de cuantizacion | GGUF elasticas "loop-tiered" en 7 variantes (rungs): Atlas-12G, Atlas-11G, Atlas-10G, Atlas-9G, Atlas-9G-Q20Down, Atlas-8G, Atlas-8G-Q20Down; incluye uso de Q2_0 en `ffn_down_exps` para las variantes Q20Down; importance matrix BF16 propia |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); importance matrix en GGUF; sin `mmproj` (solo texto) |

## Arquitectura y entrenamiento

La model card del repositorio no detalla la arquitectura interna del modelo base más allá de las etiquetas `moe` e `inkling2_loop`, ni ofrece información sobre el dataset de entrenamiento, el número de tokens vistos o si hubo fases de RLHF/DPO. Lo que sí documenta con precisión es el proceso de cuantización: Atlas3D aplica una asignación "loop-tiered" de precisión por capa y por experto, con una importance matrix BF16 (`atlas-inkling2-bf16-imatrix.gguf`) calculada específicamente para este modelo. Las variantes `Q20Down` rebajan a Q2_0 los tensores `ffn_down_exps` de los niveles (tiers) A y B, lo que explica el salto de KLD observado.

La innovación técnica destacable no es de arquitectura del modelo, sino del pipeline de cuantización: el autor publica comparaciones "exact-byte" entre su asignación loop-tiered (`Atlas-9G`) y una asignación de referencia (`RevLoop-9G`) al mismo tamaño de 11.230.604.832 bytes, reportando una mejora del 20,1% en KLD frente a BF16 (0,05668 ± 0,00104 frente a 0,07092 ± 0,00109, 9,45σ). También documenta la divergencia de enrutamiento de expertos (drift) frente a Q8_0, con medias de 13,41% para Atlas-9G y 13,30% para RevLoop-9G. El autor advierte explícitamente de un sesgo de procedencia: la comparación frente a `Uniform_IQ1S_8G` está confundida porque esa referencia se obtuvo por recuantización en dos pasos desde Q8_0, mientras que Atlas-8G-Q20Down se obtiene en un solo paso desde BF16.

## Capacidades

- Generación de texto conversacional: el pipeline declarado es `text-generation` y las etiquetas incluyen `conversational`.
- Razonamiento y generación de código y matemáticas: no evaluado en este repositorio; la model card indica que no se han ejecutado benchmarks de razonamiento, código o matemáticas.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; CL-Bench `database_exploration` es lo más cercano evaluado, pero con un harness externo (`+Verified Ledger`).
- Capacidades multilingües: no disponible.
- Capacidades especiales: el modelo base upstream está etiquetado `image-text-to-text`, pero este repositorio contiene únicamente GGUFs de texto sin proyector de visión (`mmproj`), por lo que la entrada de imagen no está soportada en estos artefactos.
- Modo "thinking": la información disponible no confirma ni descarta etiquetas think en el modelo base.

## Casos de uso

- Despliegue en GPU de consumo con llama.cpp: las variantes Atlas-8G y Atlas-8G-Q20Down están pensadas para encajar en GPUs de 12 GB a 64K de contexto (11,33 GiB estimados para Q20Down), lo que permite ejecutar un MoE de 26B en hardware de gama alta de consumo.
- Servicio conversacional de bajo coste: al reducir el peso a 8,5–13,5 GB por artefacto, se puede servir en una sola GPU para chat multi-turno con contexto de hasta 64K tokens, útil en prototipos y demos.
- Investigación en cuantización: el repositorio sirve como caso de estudio reproducible para comparar asignaciones loop-tiered frente a uniformes, con checksums SHA-256 y JSON de resultados incluidos.
- Experimentación con MoE y enrutamiento de expertos: los datos de drift de enrutamiento frente a Q8_0 permiten estudiar cómo la cuantización agresiva afecta a la selección de expertos en un MoE real.
- Evaluación de pipelines de cuantización propia: el autor incluye recetas de `llama-quantize` (aunque no empaquetadas) y una importance matrix BF16 reutilizable para quien quiera reproducir o extender el trabajo.
- Despliegue en entornos con restricciones de memoria: las variantes Q20Down permiten bajar a 9–8 GB de peso a costa de un KLD mayor (0,27367 y 0,32172), adecuado para tareas donde la perplejidad no es crítica.
- Integración con Atlas Engine v7: el repositorio está etiquetado `atlas-engine` y `endpoints_compatible`, lo que sugiere su uso previsto con el motor propietario de Atlas3D además de llama.cpp.

## Benchmarks y rendimiento

Los únicos datos publicados son de perplejidad/KLD sobre WikiText-2 (64 chunks, `c=512`, 32.768 tokens) frente a BF16, y de drift de enrutamiento frente a Q8_0.

| Variante | Tamano (bytes) | KLD vs BF16 | PPL | Notas |
|---|---|---|---|---|
| Atlas-12G | no disponible | 0,01989 ± 0,00036 | 6,9860 | Rung superior |
| Atlas-11G | no disponible | no disponible | no disponible | Sin fila de VRAM/throughput en `solo_vram_speed_20261123.json` |
| Atlas-10G | no disponible | no disponible | no disponible | Sin baseline Bare en CL-Bench |
| Atlas-9G | 11.230.604.832 | 0,05668 ± 0,00104 | no disponible | Comparado con RevLoop-9G (0,07092 ± 0,00109) |
| Atlas-9G-Q20Down | no disponible | 0,27367 | no disponible | `ffn_down_exps` A+B en Q2_0; sin fila de VRAM ni de enrutamiento |
| Atlas-8G | no disponible | no disponible | no disponible | CL-Bench 0,2877 (5-run std 0,1337) |
| Atlas-8G-Q20Down | no disponible | 0,32172 | no disponible | 11,33 GiB estimados en GPU de 12 GB a 64K |
| Uniform_IQ1S_8G (ref) | no disponible | 0,40856 | no disponible | Referencia confundida (recuantización en dos pasos) |

Resultados de CL-Bench `database_exploration` (DEV, 40 items): puntuaciones de 0,1793–0,3210 con el harness `+Verified Ledger`; sin harness, 0,0203–0,0650 (19,0%–35,5% de precisión). La desviación estándar a 5 ejecuciones llega a 0,1337 en Atlas-8G y los estimadores puntuales no son monótonos entre rungs adyacentes (Atlas-8G 0,2877 > Atlas-9G 0,2397). No hay benchmarks de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: 11,33 GiB para Atlas-8G-Q20Down en GPU de 12 GB a 64K; 12 GB a ≤16K para Atlas-8G; ~15,2 GiB para Atlas-11G y ~12,1 GiB para Atlas-9G-Q20Down (todas extrapolaciones, no mediciones).
- GPU recomendadas: RTX PRO 6000 Blackwell es la única GPU en la que se han ejecutado mediciones reales. No hay ejecuciones en GPUs de consumo de 12, 16 o 24 GB, ni en arquitecturas Pascal–Ada sin paridad FP8 KV/FlashAttention, ni en Windows WDDM, CPU-only o Apple Silicon/Metal.
- Cabe en GPU de consumo: sí, según las extrapolaciones del autor para 12 GB, pero sin validación empírica en esas tarjetas.
- Opciones de despliegue: llama.cpp (etiqueta `llama.cpp`, formato GGUF) y Atlas Engine v7 (build-v7-multi), el motor propietario del autor. No se documenta compatibilidad con vLLM, TGI u Ollama.
- Latencia y throughput: no disponible; el sweep de 64K midió 65.000 tokens de prompt más 128 de decodificación sin publicar cifras de velocidad en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Atlas-Elastic-GGUF | 26,07B (MoE, activos no disponibles) | 65.536 en pruebas | GGUF | Apache 2.0 | Cuantizaciones loop-tiered de 8,5–13,5 GB |
| thinkingmachines/Inkling-2-Mini (base) | 26,07B | no disponible | safetensors (presumible) | no disponible en esta ficha | Modelo upstream; etiquetado `image-text-to-text` |
| RevLoop-9G | no disponible | no disponible | GGUF | no disponible | Referencia de cuantización a mismo tamano exacto; KLD 0,07092 |
| Q8_0 (referencia) | 26,07B | no disponible | GGUF | no disponible | Baseline de enrutamiento y KLD; drift medio 13,30% en RevLoop |

No se dispone de comparaciones con otros modelos MoE de tamano similar (por ejemplo, familias tipo Mixtral o Qwen-MoE) en la información proporcionada.

## Limitaciones y advertencias

- La model card declara explícitamente `certifies_zero_unknowns: false`: no certifica capacidad general, seguridad ni compatibilidad de hardware más allá de los logs incluidos.
- Todas las mediciones se hicieron en una sola RTX PRO 6000 Blackwell con Atlas Engine v7; no hay validación en GPUs de consumo, Windows, CPU-only ni Apple Silicon.
- El alcance de evaluación es muy estrecho: solo WikiText-2 (64 chunks), drift de enrutamiento sobre 200 prompts de un manifiesto no publicado y la partición DEV de CL-Bench `database_exploration`. No hay test splits held-out ni benchmarks de razonamiento, código o matemáticas.
- No se evalúa la retención de contexto largo (64K–1M) ni los cambios de seguridad/alineación bajo cuantización de 1–3 bits.
- Los pesos son solo texto: no hay `mmproj`, por lo que la entrada de imagen del modelo base no está disponible.
- La comparación frente a `Uniform_IQ1S_8G` está confundida por procedencia de cuantización (dos pasos desde Q8_0 frente a un paso desde BF16).
- Faltan artefactos de control (`RevLoop-9G`, `Q8_0_ref`, `IQ4_NL_ref`, `Uniform_IQ2XXS_9G`, `Uniform_IQ1S_8G`), el manifiesto de 200 prompts, las recetas exactas de `llama-quantize` y el SHA del commit de Atlas Engine v7.
- Las puntuaciones de CL-Bench requieren el harness externo `+Verified Ledger`; sin él caen a 0,0203–0,0650. La varianza es alta (std de 0,1337 a 5 ejecuciones) y los resultados no son monótonos entre rungs.
- Riesgo de alucinación y sesgos: no evaluados en este repositorio; se heredan del modelo base, sobre el que no se aporta información.
- Licencia Apache 2.0 permite uso comercial, pero el autor no certifica calidad ni seguridad para producción.
- La compatibilidad con `Atlas3D/Inkling-2-Mini-Omni-Platos-Keys` no está benchmarkeada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Atlas3D/Inkling-2-Mini-Atlas-Elastic-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio relacionado: https://huggingface.co/Atlas3D/Inkling-2-Mini-Omni-Platos-Keys
- Sumas de verificacion: SHA256SUMS.txt (incluido en el repositorio)
- Resultados: carpeta `results/` del repositorio (`kld_64chunks_summary.json`, `routing_fidelity_summary.json`, `solo_vram_speed_20261123.json`, `block1_block2_pooled_summary_20261123.json`)
- Paper, blog o demo oficiales: no disponible en la informacion proporcionada.

# infosave/Hy-MT2-cmf

## Resumen

Hy-MT2-cmf es un paquete de modelos de traduccion cuantizados de la familia Tencent Hy-MT2, publicado por el usuario infosave en formato CMF (un unico fichero con memoria mapeada por modelo, que incluye pesos, tokenizador del fabricante, plantilla de chat exacta y hashes por tensor). Cubre tres variantes: Hy-MT2-1.8B (dense), Hy-MT2-7B (dense) y Hy-MT2-30B-A3B (MoE con 30 000 millones totales y 3 000 millones activos).

El problema que resuelve es disponer de traduccion de 33 idiomas con seguimiento de instrucciones (terminologia, estilo, marcadores de posicion, datos estructurados) sin necesidad de Python, PyTorch ni CUDA: el runtime cortiq (Rust) ejecuta el mismo fichero en CPU, Vulkan (NVIDIA/AMD/Intel), DX12 y Apple Metal. Es relevante porque reduce una familia de modelos de traduccion de nivel produccion a ficheros de entre 695 MB y 15,83 GB que corren en hardware muy modesto.

La cuantizacion es de 4,17 bits (q4tp) para las tres variantes, mas una variante ternaria q1t de 2,25 bits para el 1.8B. La licencia es Apache 2.0 y la ventana de contexto nativa de la arquitectura es de 262 144 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer HunYuan: `hunyuan_v1_dense` (1.8B y 7B) y `hy_v3` MoE (30B-A3B) |
| Parametros totales | 1.8B / 7B / 30B (30B-A3B) |
| Parametros activos | 3B en la variante 30B-A3B (top-8 de 128 expertos + 1 experto compartido) |
| Longitud de contexto | 262 144 tokens nativos |
| Tipos de cuantizacion | q4tp (4,17 bits) y q1t (2,25 bits, ternaria STQ de Tencent) |
| Idiomas soportados | 33: zh, en, fr, pt, es, ja, tr, ru, ar, ko, th, it, de, vi, ms, id, tl, hi, pl, cs, nl, km, my, fa, gu, ur, te, mr, he, bn, ta, uk, bo, kk, mn, ug |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (fichero unico con memoria mapeada; runtime cortiq >= 0.7.0) |

## Arquitectura y entrenamiento

Las variantes dense (1.8B y 7B) usan el bloque HunYuan `hunyuan_v1_dense`, que se distingue del bloque Qwen/Llama en que aplica la RMSNorm por cabeza de q/k *despues* de RoPE (`query_layernorm` / `key_layernorm` sobre los vectores rotados). Ese orden no puede plegarse en los pesos, por lo que el runtime lleva un flag explicito `qk_norm_after_rope` en los kernels de RoPE de CPU, Metal y WGSL. El RoPE dinamico NTK-alpha (`alpha = 1000`) se convierte en una base reescalada de 11 158 840, de modo que la ventana de 262 144 tokens es nativa y no se reescala por posicion. La variante 30B-A3B (`hy_v3`) tiene 48 capas, con la capa 0 dense de 6 912 de ancho y 47 capas dispersas de 128 expertos, top-8 por puntuacion sigmoide mas un sesgo de seleccion (`expert_bias`, estilo DeepSeek-V3), renormalizado y multiplicado por `router_scaling_factor = 2.826`, mas un experto compartido siempre activo de 768.

El 7B emplea el tokenizador antiguo de HunYuan (vocabulario de 128 167, segmentacion estilo GPT-4, marcado de chat `<|startoftext|>` ... `<|extra_0|>`) y es sensible a ejecutarse sin su BOS en medio de un corpus. Todos los ficheros q4tp se cuantizaron directamente desde los safetensors bf16, en streaming shard a shard, sin recuantizar ficheros de menor precision; el `lm_head` atado de los modelos dense no se duplica. El fichero q1t del 1.8B es el checkpoint de cuantizacion consciente de 1,25 bits de Tencent (STQ, AngelSlim) trasladado tal cual. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Traduccion entre 33 idiomas, incluidos pares poco frecuentes (bo, kk, mn, ug, km, my, gu, ur, te, mr).
- Traduccion con seguimiento de instrucciones: terminologia, estilo, preservacion de marcadores de posicion y datos estructurados.
- Generacion de texto en el formato de chat del modelo, con plantilla de chat incluida en el fichero CMF.
- Ejecucion sin dependencias de Python, PyTorch ni CUDA toolkit, en CPU, Vulkan, DX12 y Metal.
- Verificacion de integridad por tensor mediante `cortiq verify` (hashes incluidos en el fichero).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion masiva de documentacion tecnica: el modelo acepta instrucciones de terminologia, por lo que se puede fijar un glosario por dominio y traducir lotes de markdown o HTML preservando placeholders y etiquetas.
- Localizacion de interfaces y ficheros de recursos: al soportar datos estructurados y marcadores de posicion, encaja en pipelines que traducen JSON, YAML o cadenas con variables interpoladas sin romper el formato.
- Traduccion en el borde (edge) sin GPU: la variante 1.8B q1t ocupa 694,9 MB y corre en CPU via cortiq, adecuada para dispositivos con poca memoria o entornos sin CUDA.
- Atencion multilingue en soporte al cliente: con 33 idiomas y 262 144 tokens de contexto nativo, puede traducir hilos largos de conversacion manteniendo contexto entre turnos.
- Traduccion de contenido editorial y prensa: la variante 7B obtiene las mejores traducciones de los tres ficheros dense segun la model card, apropiada para textos largos donde la fidelidad pesa mas que la latencia.
- Procesamiento de corpus multilingues en servidor: la variante 30B-A3B q4tp (15,83 GB) activa solo 3B parametros por token, lo que permite servir traduccion de alta calidad con coste de computo de un modelo mucho menor.
- Traduccion de idiomas de bajos recursos (tibetano, mongol, uigur, jemer, birmano) en proyectos de preservacion documental, donde otras familias no cubren esos pares.

## Benchmarks y rendimiento

Los datos publicados en la model card son de perplejidad, no de BLEU/COMET ni de benchmarks academicos:

| Modelo | Fichero | Bits | Tamano | wikitext-2 ppl | MT ppl |
|---|---|---:|---:|---:|---:|
| Hy-MT2-1.8B | `hy-mt2-1.8b-q4tp.cmf` | 4,17 | 950,5 MB | 27,13 | 14,02 |
| Hy-MT2-1.8B | `hy-mt2-1.8b-q1t.cmf` | 2,25 | 694,9 MB | 4 460 | 27,88 |
| Hy-MT2-7B | `hy-mt2-7b-q4tp.cmf` | 4,17 | 3,93 GB | 90,3 | 98,6 |
| Hy-MT2-30B-A3B | `hy-mt2-30b-a3b-q4tp.cmf` | 4,17 | 15,83 GB | 9,88 | 18,12 |

Notas de la model card: la referencia bf16 del 1.8B (`q8_2f`, no publicada) obtiene 24,77 en wikitext-2, de modo que el fichero de 4 bits queda dentro del 10 % (27,13 frente a 24,77). La perplejidad de wikitext-2 se mide sobre doce ventanas de 512 tokens de wikitext-2 test con atencion exacta; la columna MT ppl usa dieciseis pares de frases en formato chat (RU/EN/ZH/DE/FR/ES/JA/IT/UK/PT, 1 073 tokens) en el formato de prompt del propio modelo. El 7B usa el tokenizador antiguo y es sensible a la ausencia de BOS, por lo que sus cifras de perplejidad no son comparables con las de los otros dos. El fichero q1t es un especialista solo de traduccion: su perplejidad en prosa inglesa no es significativa, pero traduce correctamente en todos los backends. En el mismo Xeon, llama.cpp con el kernel STQ1_0 decodifica el q1t a 2,2 tok/s frente a 21,9 tok/s de los kernels `q1t` de cortiq.

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, BLEU, COMET) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 695 MB (1.8B q1t), 950,5 MB (1.8B q4tp), 3,93 GB (7B q4tp), 15,83 GB (30B-A3B q4tp).
- Cabe en GPU de consumo: las tres variantes q4tp caben en tarjetas de 8 GB salvo la 30B-A3B, que requiere 16 GB o mas (por ejemplo RTX 4080/4090 de 16-24 GB) o descarga a memoria del sistema.
- GPU recomendadas: no se especifican modelos concretos; el runtime soporta Vulkan (NVIDIA, AMD, Intel), DX12 y Apple Metal, ademas de CPU.
- Opciones de despliegue: cortiq (CLI `cortiq run`, runtime Rust con `cortiq-core` en crates.io, version 0.7.0 o superior), con backends CPU, Vulkan, DX12 y Metal. No se distribuyen pesos en GGUF ni safetensors para este repositorio; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI con estos ficheros.
- Latencia y throughput: unica medida publicada, en un Xeon con llama.cpp y el kernel STQ1_0, el q1t del 1.8B decodifica a 2,2 tok/s; los kernels `q1t` de cortiq alcanzan 21,9 tok/s en la misma CPU. No hay datos de throughput en GPU.
- Requisito de runtime: cortiq 0.7.0 o superior; versiones anteriores no conocen las arquitecturas `hunyuan_v1_dense` / `hy_v3` y la 0.6.9 falla con cualquier embedding de 4 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hy-MT2-1.8B (q4tp) | 1,8B dense | 262 144 | Apache 2.0 | CMF | MT ppl 14,02; 950,5 MB |
| Hy-MT2-7B (q4tp) | 7B dense | 262 144 | Apache 2.0 | CMF | MT ppl 98,6 (tokenizador antiguo); 3,93 GB |
| Hy-MT2-30B-A3B (q4tp) | 30B totales / 3B activos | 262 144 | Apache 2.0 | CMF | MT ppl 18,12; 15,83 GB |
| tencent/Hy-MT2-1.8B (bf16) | 1,8B dense | 262 144 | Apache 2.0 | safetensors | Referencia sin cuantizar; wikitext-2 ppl 24,77 en `q8_2f` |

No se dispone de datos de modelos de traduccion de otras familias (por ejemplo NLLB o M2M-100) en la informacion proporcionada, por lo que la comparativa se limita a las variantes de la propia familia Hy-MT2.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: al ser modelos de traduccion, la perplejidad en prosa general no es representativa; no hay evaluaciones de fidelidad traduccion publicadas (BLEU, COMET o revision humana).
- El fichero q1t del 1.8B es un especialista solo de traduccion: su perplejidad en texto general es muy alta (4 460 en wikitext-2) y no debe usarse para generacion libre.
- El 7B es sensible a ejecutarse sin su token BOS en medio de un corpus, lo que puede degradar la salida en pipelines por lotes.
- Dependencia fuerte del runtime: los ficheros CMF solo se ejecutan con cortiq 0.7.0 o superior; no hay conversion documentada a GGUF ni a safetensors, lo que limita la portabilidad a ecosistemas Python.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los modelos base de Tencent y de la cuantizacion STQ (AngelSlim) para el fichero q1t.
- Los datos de rendimiento publicados son escasos (perplejidad y un unico dato de throughput en CPU); no hay mediciones en GPU ni de latencia en produccion.
- El repositorio ocupa 21,4 GB en total, por lo que la descarga completa de todas las variantes exige espacio y ancho de banda considerables.

## Enlaces

- Hugging Face: https://huggingface.co/infosave/Hy-MT2-cmf
- Coleccion Hy-MT2 de Tencent: https://huggingface.co/collections/tencent/hy-mt2
- Repositorio CMF: https://github.com/infosave2007/cmf
- Perfil del autor: https://huggingface.co/infosave
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Modelo base 1.8B: https://huggingface.co/tencent/Hy-MT2-1.8B
- Modelo base 7B: https://huggingface.co/tencent/Hy-MT2-7B
- Modelo base 30B-A3B: https://huggingface.co/tencent/Hy-MT2-30B-A3B

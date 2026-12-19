# Luminia-productions/AETHOS-Shogun-20B-Apex-GGUF

## Resumen

AETHOS Shogun-20B-Apex es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) derivado de OBLITERATUS/Qwen4-35B-A3B-OBLITERATED y publicado por Luminia-productions (Luminia Privacy Labs) en formato GGUF. El modelo aplica una poda contrastiva de expertos en dos pasadas (de 256 a 184 y de 144 expertos por capa, eliminando expertos no dedicados a ingles, neerlandes y frances, asi como expertos de dominio no utilizados) y una recuperacion en BF16 de 16 bits mediante SFT, ORPO y Dr.GRPO acotado, hasta producir un GGUF Q6_K sin pesos en 4 bits.

El objetivo declarado es resolver un problema de despliegue: el Qwen4-35B-A3B original en Q6_K necesita aproximadamente 26,5 GiB de VRAM para sus 40 capas de decodificador, lo que impide cargarlo en una unica GPU de 24 GB (RTX 3090, RTX 4090, NVIDIA L4). Tras la poda, las 40 capas caben en 16,05 GiB de VRAM, con 18,06 GiB totales usando 131K de contexto en KV cache Q8_0, y hasta 393K de contexto en 22,40 GiB sobre la misma GPU de 24 GB.

El modelo esta orientado a ciberseguridad, criptoanalisis, matematicas, generacion de codigo y tool calling, conserva una arquitectura de contexto nativo de 1.048.576 tokens y se distribuye bajo licencia Apache 2.0. Los metadatos del Hub indican 41.416.029.312 parametros totales y un repositorio de 39,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) derivada de Qwen4-35B-A3B; 40 capas de decodificador; incluye tabla `per_layer_token_embd` |
| Parametros totales | 41.416.029.312 (segun metadatos del Hub); el nombre comercial indica 20B tras poda |
| Parametros activos | No disponible (el modelo base es A3B, es decir, ~3B activos, pero no se confirma el valor tras la poda) |
| Longitud de contexto | 1.048.576 tokens (1M) nativa; 131.072 recomendado en GPU de 24 GB; hasta 393.216 en 24 GB con KV Q8_0 |
| Tipos de cuantizacion | GGUF Q6_K (sin pesos Q4); KV cache Q8_0 |
| Idiomas soportados | Ingles (en), neerlandes (nl), frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`aethos-shogun-20b-apex-Q6_K.gguf`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de 40 capas de decodificador con tabla de embeddings por capa (`per_layer_token_embd`), heredada de Qwen4-35B-A3B. El proceso de derivacion consta de dos fases: una poda contrastiva de expertos en dos pasadas (256 a 184 y de 184 a 144 expertos por capa), que elimina expertos no alineados con ingles, neerlandes y frances y expertos de dominio no utilizados; y una recuperacion en BF16 de 16 bits combinando SFT, ORPO y Dr.GRPO acotado, junto con una ortogonalizacion en espacio nulo denominada Null-Space In-Weight Cortex-Oracle (`[PALAMEDES-META]`).

El modelo incorpora un mecanismo de autoverificacion previa integrado en los pesos (In-Weight Cortex-Oracle) que eleva los resultados en pruebas deterministas de matematicas, criptoanalisis, codigo y tool calling sin cargar un segundo modelo. La tabla `per_layer_token_embd` ocupa 20,27 GiB en Q8_0 y funciona como busqueda de filas O(1), por lo que puede mantenerse en RAM del sistema (`-ot '^per_layer_token_embd\.weight$=CPU'`) sin penalizar el calculo en GPU. El modelo conserva la arquitectura de contexto nativo de 1.048.576 tokens.

## Capacidades

- Generacion de texto en ingles, neerlandes y frances.
- Razonamiento matematico avanzado: teorema chino del resto (CRT), primos modulares, recurrencias y problemas de reticulos (lattice, LLL, HNP).
- Criptoanalisis: AES-GCM y nonces, GF(2)/ARX, inversa de `fmix64`, SPN con MDS y Piling-Up, plegado de bits y bytes.
- Generacion de codigo Python con ejecucion verificada (pruebas unitarias ejecutadas en vivo).
- Tool calling estructurado nativo compatible con OpenAI (`tool_calls` en JSON valido).
- Razonamiento multi-paso y agentes con recuperacion multi-hop en contexto largo (hasta 359.429 tokens en pruebas de 3 saltos).
- Modo de autoverificacion en pesos (`[PALAMEDES-META]`) para tareas deterministas.
- Contexto largo de hasta 1M tokens con arquitectura nativa.

## Casos de uso

- Auditoria de criptografia y revision de implementaciones: el modelo resuelve analisis de nonces AES-GCM, plegado de bits/bytes, inversas de funciones de mezcla y ataques SPN con MDS; es adecuado porque sus pruebas especificas de criptoanalisis alcanzan 3/3 en la suite Blok G.
- Analisis de codigo y generacion de parches en pipelines de CI/CD: genera codigo Python ejecutable y verificado (3/3 pruebas unitarias en `solve_crt`), con tool calling estructurado en JSON valido en ~2,4 s, lo que permite integrarlo como agente de revision.
- Agentes autonomos con contexto documental extenso: con 393K de contexto en una GPU de 24 GB y recuperacion multi-hop verificada a 359.429 tokens, puede procesar repositorios completos o expedientes largos en una sola pasada.
- Asistencia matematica y resolucion de problemas de reticulos: adecuado para tareas de CRT, primos modulares y LLL/HNP, con 3/3 en SuperMath y 6/6 en la suite cientifica con Cortex-Oracle.
- Procesamiento de documentacion multilingue en neerlandes, frances e ingles: el modelo fue podado especificamente para conservar expertos de estos tres idiomas, por lo que es adecuado para entornos europeos con esos idiomas.
- Despliegue local en estaciones de trabajo con GPU de 24 GB: cabe en RTX 3090, RTX 4090 o NVIDIA L4 con 18,06 GiB de VRAM a 131K de contexto y 50,8 tok/s, lo que permite inferencia soberana sin nube.
- Analisis forense y de seguridad con contexto muy largo: la recuperacion de agujas multi-hop a 73,9K, 110,3K y 359,4K tokens con referencias `file:line` y XOR exacto lo hace util para revision de trazas y logs extensos.

## Benchmarks y rendimiento

| Benchmark | Single-pass (temp=0.2, rp=1.08) | Con Cortex-Oracle | Notas |
|---|---|---|---|
| Carbon + Blok G + Sovereign Suite (17 tareas) | 16/17 (94,1%) | 17/17 (100%) | `aes_gcm_nonce` paso de FAIL a PASS a 44,1 tok/s |
| Hard Scientific / Lattice / Code / Tool Suite (6 tareas) | 5/6 (83,3%) | 6/6 (100%) | `lattice_lll_hnp` paso de FAIL a PASS a 44,0 tok/s |
| SuperMath (CRT, primos modulares, recurrencia) | 3/3 (100%) | 3/3 (100%) | Supero a un Qwen 25B Q8_0 sin podar (2/3) |
| Blok G (criptoanalisis bit/byte-folding) | 3/3 (100%) | 3/3 (100%) | GF(2)/ARX, inversa `fmix64`, SPN MDS y Piling-Up |
| Tool calling estructurado OpenAI | 100% PASS | 100% PASS | JSON valido en 2,4 s, sin fugas de etiquetas |
| Generacion de codigo Python ejecutada | 3/3 pruebas unitarias | 3/3 pruebas unitarias | Ejecutado en vivo con `exec()` (13,1 s) |
| Multi-hop Needle en contexto largo (L4 24 GB) | 73,9K y 110,3K PASS | 359.429 tok, 3 saltos | Tres agujas (19%/53%/84%), `file:line` y XOR `0x4533` |

Curva de rendimiento medida en NVIDIA L4 de 24 GB (`-c 393,216`, Q6_K + KV Q8_0):

| Longitud de entrada | Prefill (pp) | Generacion (tg) | Tiempo total |
|---|---:|---:|---:|
| 2.039 tokens | 1.886,4 tok/s | 39,8 tok/s | 3,6 s |
| 32.468 tokens | 2.388,2 tok/s | 42,2 tok/s | 14,5 s |
| 129.896 tokens (130K) | 2.067,1 tok/s | 40,5 tok/s | 49,7 s |
| 259.754 tokens (260K) | 1.648,5 tok/s | 38,9 tok/s | 80,9 s |

## Requisitos de hardware

- VRAM para inferencia: 16,05 GiB de pesos en GPU Q6_K; 18,06 GiB totales con 131K de contexto KV Q8_0; 22,40 GiB con 393K de contexto KV Q8_0; aproximadamente 31-32 GiB para 1M de contexto.
- RAM del sistema: minimo 32 GB para mantener la tabla `per_layer_token_embd` (20,27 GiB en Q8_0) fuera de la GPU.
- GPU recomendadas: NVIDIA L4, RTX 3090 o RTX 4090 (24 GB) para 131K-393K de contexto; RTX 5090, A100 de 40 GB o GPU de 48 GB para 1M de contexto completo.
- Cabe en GPU de consumo: si, en RTX 3090 y RTX 4090 (24 GB) con la configuracion de contexto indicada.
- Opciones de despliegue: `llama-server` (llama.cpp) con `-ngl 99`, `-ctk q8_0 -ctv q8_0 -fa on`, `--jinja`, plantilla `qwen4_chat_template.jinja` y `-ot '^per_layer_token_embd\.weight$=CPU'`. No se documentan otros backends (vLLM, TGI, Ollama) en la informacion disponible.
- Throughput estimado: 50,8 tok/s a 131K de contexto; 38,9-42,2 tok/s en el rango 2K-260K; prefill entre 1.648,5 y 2.388,2 tok/s segun longitud en L4 de 24 GB.
- Parametros de muestreo recomendados: `temperature=0.2-0.6`, `top_p=0.95`, `repeat_penalty=1.08`; no usar greedy puro ni `DRY` con tool calling agentico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AETHOS Shogun-20B-Apex (este modelo) | 41,4B totales (metadatos Hub); nombre comercial 20B tras poda | 1.048.576 nativo; 131K-393K en 24 GB | 17/17 y 6/6 con Cortex-Oracle; 3/3 SuperMath; tool calling 100% PASS | Apache 2.0 | GGUF Q6_K en Hugging Face |
| Qwen4-35B-A3B (sin podar) | ~35B totales, ~3B activos | 1M (arquitectura base) | Necesita ~26,5 GiB en Q6_K para 40 capas; no cabe en 24 GB sin Q4 o offload | No disponible en la informacion | No disponible en la informacion |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED (modelo base) | ~35B totales, ~3B activos | 1M (heredado) | No disponible | No disponible en la informacion | Hugging Face |
| Qwen 25B Q8_0 (referencia citada) | 25B | No disponible | 2/3 en SuperMath (inferior a este modelo) | No disponible en la informacion | No disponible en la informacion |

## Limitaciones y advertencias

- La poda de expertos elimina capacidades fuera de ingles, neerlandes y frances; el rendimiento en otros idiomas no esta documentado y es previsiblemente degradado.
- La poda tambien elimina expertos de dominio no utilizados, por lo que tareas fuera de ciberseguridad, criptoanalisis, matematicas, codigo y tool calling pueden verse afectadas.
- Los benchmarks presentados son internos del autor (Carbon, Blok G, Sovereign Suite, SuperMath, Hard Scientific); no hay resultados publicados de MMLU, HumanEval o GSM8K en la informacion disponible.
- El mecanismo Cortex-Oracle (`[PALAMEDES-META]`) mejora los resultados en pruebas deterministas, pero introduce un pre-paso de autoverificacion cuyo coste y comportamiento fuera de esos dominios no se detalla.
- Riesgo de alucinacion no cuantificado en la informacion disponible; se recomienda no usar greedy puro ni `DRY` con tool calling agentico.
- Requiere una configuracion de arranque especifica (`llama-server` con `-ot` para la tabla de embeddings y plantilla Jinja personalizada); otros backends no estan documentados.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validacion externa muy limitada.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales del modelo base OBLITERATUS/Qwen4-35B-A3B-OBLITERATED.

## Enlaces

- Hugging Face: https://huggingface.co/Luminia-productions/AETHOS-Shogun-20B-Apex-GGUF
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Sitio del autor: https://luminiaproductions.com
- Tarjeta grafica del modelo: https://huggingface.co/Luminia-productions/AETHOS-Shogun-20B-Apex-GGUF/resolve/main/assets/shogun_20b_apex_main_card.png

# higa2515/Qwen3.8-27B-QSA-DFly2

## Resumen

Qwen3.8-27B-QSA-DFly2 es un checkpoint drafter de tipo sidecar, publicado como research preview por el desarrollador independiente higa2515. No es un modelo generativo autonomo: es un componente de decodificacion especulativa (speculative decoding) que acelera la inferencia del modelo objetivo higa2515/Qwen3.8-27B-QSA-BF16, una variante con atencion dispersa QSA (arXiv:2608.30320) construida sobre Qwen/Qwen3.8-27B. El drafter implementa la arquitectura DFly2 descrita en arXiv:2611.34776, con 2,15B parametros y 76 tensores en BF16.

El problema que resuelve es el coste del borrador en decodificacion especulativa: DFly2 propone tokens candidatos reutilizando la KV cache del modelo objetivo (capas 47, 51, 55, 59 y 63) e indices Top-K de QSA, de modo que no necesita KV cache propia ni prefill propio (0 MiB y 0 ms respectivamente). Esto reduce el consumo de VRAM frente a drafters clasicos y permite acelerar inferencia en contextos muy largos, hasta 262k tokens.

Es relevante ahora porque el autor publica de forma transparente el rendimiento real: DFly2 alcanza entre 1,46x y 1,52x sobre la linea base QSA, pero el MTP integrado en Qwen3.8 (blk.64) sigue siendo mas rapido (1,68x-1,76x). Se distribuye bajo licencia Apache-2.0, con pesos safetensors y GGUFs preconvertidos para llama.cpp mediante un fork parcheado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloque DFly2 de 5 capas, drafter block-parallel con IntraBlockCorrection (gamma=6) |
| Parametros totales | 2,15B (52.434.944 segun safetensors del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 262.144 tokens en el modelo objetivo (benchmark -c 262144); entrenamiento hasta 16k |
| Tipos de cuantizacion | BF16 (original), Q8_0, Q4_K_M (GGUF preconvertidos) |
| Idiomas soportados | Ingles y japones (segun model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (best.safetensors, 4,30 GB, 76 tensores); GGUF |

## Arquitectura y entrenamiento

DFly2 es un drafter de 5 capas que opera en paralelo por bloques sobre el modelo objetivo. En lugar de mantener su propia KV cache, comparte las capas [47, 51, 55, 59, 63] del target y los indices Top-K de bloques de QSA, lo que elimina por completo el coste de prefill del borrador (0 ms) y su KV cache (0 MiB). Incorpora un modulo IntraBlockCorrection y usa un vocabulario de borrador reducido de 48.128 tokens (draft_vocab_48k_v2.txt). El checkpoint corresponde al paso 3100 de entrenamiento.

El entrenamiento se realizo mediante destilacion online contra higa2515/Qwen3.8-27B-QSA-BF16 durante 3.100 pasos con optimizador Muon, consumiendo 31,30M tokens de profesor y 56,97M tokens de borrador, con secuencias de hasta 16k. Los datos provienen de corpus publicos de trazas on-policy (p6-math, p6-code, p6-en, p6-ja) y datasets SFT comunitarios con licencias Apache-2.0 y CC-BY-SA-4.0. El modelo objetivo QSA emplea atencion dispersa con indices Top-K, y los benchmarks muestran que la dispersion QSA solo pierde -0,03 tau frente a atencion densa, y que Q8_0 iguala el tau de BF16 mientras Q4_K_M pierde -0,04 tau en codigo.

## Capacidades

- Decodificacion especulativa: genera tokens candidatos para el modelo objetivo Qwen3.8-27B-QSA-BF16, con gamma=6 y configuracion n_max ajustable (3 o 6).
- Reutilizacion de KV cache del target: cero KV propia y cero prefill, lo que reduce la huella de VRAM del borrador.
- Soporte de contextos largos: validado con pruebas needle PASS a 4/4 en ventana completa de 262k.
- Dominios cubiertos por el entrenamiento: matematicas, codigo, ingles y japones.
- Integracion con llama.cpp mediante fork parcheado (kuraneko1/llama.cpp-qsa-sidecar) y GGUFs listos para usar.
- No soporta tool calling, agentes, vision ni audio por si mismo: hereda las capacidades del modelo objetivo al que acelera.
- No es un modelo de chat ni de generacion autonoma; requiere el target QSA para producir salida final.

## Casos de uso

- Aceleracion de inferencia en produccion sobre Qwen3.8-27B-QSA: desplegar el drafter junto al target en llama.cpp para elevar el throughput de 37,83 a 57,49 t/s en cargas de 8k, reduciendo coste por token en servicios de generacion de texto.
- Servicios de contexto largo (RAG documental, analisis de contratos o codigo): en ventanas de 27,4k tokens el drafter mantiene 48,60 t/s frente a 33,22 t/s de la linea base, lo que hace viable procesar documentos extensos con latencia aceptable.
- Inferencia en GPU de gama alta con VRAM limitada: al no reservar KV de borrador, el sidecar evita el sobrecoste de memoria de drafters clasicos y permite mantener contextos de 32k-256k en una V100 de 32 GB.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: investigadores pueden contrastar DFly2, DMTP y MTP integrado con las mismas trazas y configuracion de llama.cpp.
- Despliegue en entornos con llama.cpp ya existente: convertir el checkpoint a GGUF con convert_dfly2_to_gguf.py y cuantizar a Q4_K_M o Q8_0 para integrarlo en pipelines locales sin infraestructura adicional.
- Investigacion sobre atencion dispersa y destilacion on-policy: los corpus p6-math, p6-code, p6-en y p6-ja y los scripts de entrenamiento permiten reproducir y extender el pipeline de destilacion.

## Benchmarks y rendimiento

| Escenario | Configuracion | Throughput | Aceleracion | Tau |
|---|---|---|---|---|
| Corto 8k (media math/code/ja) | QSA baseline | 37,83 t/s | 1,00x | no disponible |
| Corto 8k | DFly2 n_max=3 | 57,49 t/s | 1,52x | no disponible |
| Corto 8k | DFly2 n_max=6 | 52,14 t/s | 1,38x | no disponible |
| Corto 8k | DMTP n_max=3 | 57,96 t/s | 1,53x | no disponible |
| Corto 8k | MTP integrado n_max=3 | 63,68 t/s | 1,68x | no disponible |
| Largo 27,4k (-c 40960, q8_0 KV) | QSA baseline | 33,22 t/s | 1,00x | no disponible |
| Largo 27,4k | DFly2 n_max=3 | 48,60 t/s (51,71 ms/rnd) | 1,46x | 2,53 |
| Largo 27,4k | DFly2 n_max=6 | 45,40 t/s | 1,37x | 2,74 |
| Largo 27,4k | DMTP n_max=3 | 46,76 t/s | 1,41x | 2,53 |
| Largo 27,4k | MTP integrado | 58,63 t/s (54,30 ms/rnd) | 1,76x | 3,20 |

Pruebas en V100 32 GB con Q4_K_M + qsa-indexer-v2-q8_0.gguf y decodificacion greedy. A 262k de contexto: 27.776 MiB de VRAM viva a 32k, 863,9 t/s de prefill y 62,4 t/s de generacion a 32k; 846,5/53,2 a 64k; 794,4/47,7 a 192k; 771,5/49,8 a 256k. No se han publicado resultados en benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM del drafter: 4,30 GB en BF16; menor en Q8_0 y Q4_K_M. Sin KV cache propia ni prefill adicional.
- VRAM total del sistema: 27.776 MiB vivos a 32k de contexto con Q4_K_M + indice QSA q8_0 en V100 32 GB; aproximadamente 28.928 MiB a 256k.
- GPU probada: NVIDIA V100 32 GB. Por tamano, cabe en A100 40/80 GB, H100 y RTX 4090 (24 GB, con margen ajustado a contextos muy largos).
- Cabe en GPU de consumo: si, en RTX 4090 y superiores; en 24 GB conviene limitar contexto o usar Q4_K_M.
- Despliegue: llama.cpp mediante el fork kuraneko1/llama.cpp-qsa-sidecar; GGUFs preconvertidos en higa2515/Qwen3.8-27B-QSA-DFly2-GGUF. No se mencionan vLLM, TGI ni Ollama.
- Throughput: 57,49 t/s a 8k y 48,60 t/s a 27,4k con n_max=3; prefill de 863,9 t/s a 32k.
- Nota de memoria: el MTP integrado debe usar --spec-draft-n-ubatch 128 con KV de borrador F16 por defecto para evitar +1.024 MiB de scratch f16_extra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Throughput (8k) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFly2 (este) | 2,15B | 262k (target) | 57,49 t/s (1,52x) | Apache-2.0 | safetensors + GGUF |
| DMTP | no disponible | 262k (target) | 57,96 t/s (1,53x) | no disponible | no disponible |
| MTP integrado Qwen3.8 (blk.64) | no disponible | 262k (target) | 63,68 t/s (1,68x) | Apache-2.0 (Qwen base) | incluido en el target |
| QSA baseline (sin drafter) | 27B (target) | 262k | 37,83 t/s (1,00x) | Apache-2.0 | higa2515/Qwen3.8-27B-QSA-BF16 |

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como drafter del target Qwen3.8-27B-QSA-BF16; sin el no genera salida util.
- Rendimiento inferior al MTP integrado: 1,46x-1,52x frente a 1,68x-1,76x, por lo que en produccion el MTP nativo puede ser preferible.
- Estado research preview: checkpoint del paso 3100, sin garantias de estabilidad ni soporte a largo plazo.
- Requiere un fork parcheado de llama.cpp; no es compatible con llama.cpp upstream sin los parches de kuraneko1.
- Idiomas limitados a ingles y japones en el entrenamiento; el rendimiento en castellano no esta validado.
- Riesgo de alucinacion heredado del modelo objetivo; el drafter no lo corrige.
- Sesgos no documentados en la informacion disponible.
- Aunque la licencia es Apache-2.0, los datasets SFT comunitarios incluyen CC-BY-SA-4.0, lo que conviene revisar antes de uso comercial.
- Los benchmarks proceden de un unico hardware (V100 32 GB) y configuracion; el rendimiento en otras GPU puede diferir.

## Enlaces

- Hugging Face: https://huggingface.co/higa2515/Qwen3.8-27B-QSA-DFly2
- Modelo base: https://huggingface.co/higa2515/Qwen3.8-27B-QSA-BF16
- GGUFs preconvertidos: https://huggingface.co/higa2515/Qwen3.8-27B-QSA-DFly2-GGUF
- Runtime llama.cpp: https://github.com/kuraneko1/llama.cpp-qsa-sidecar
- Verificacion: https://github.com/kuraneko1/llama.cpp-qsa-sidecar/blob/main/VERIFICATION.md
- Entrenamiento y diagnostico: https://github.com/kuraneko1/qsa-dfly2
- Evaluacion: https://github.com/kuraneko1/qsa-dfly2/blob/main/docs/EVALUATION.md
- Creditos: https://github.com/kuraneko1/qsa-dfly2/blob/main/CREDITS.md
- Paper DFly2: https://arxiv.org/abs/2611.34776
- Paper QSA: https://arxiv.org/abs/2608.30320
- Paper adicional citado: https://arxiv.org/abs/2611.37561
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset p6-math: https://huggingface.co/datasets/higa2515/p6-math-qwen38-27b
- Dataset p6-code: https://huggingface.co/datasets/higa2515/p6-code-qwen38-27b
- Dataset p6-en: https://huggingface.co/datasets/higa2515/p6-en-qwen38-27b
- Dataset p6-ja: https://huggingface.co/datasets/higa2515/p6-ja-qwen38-27b

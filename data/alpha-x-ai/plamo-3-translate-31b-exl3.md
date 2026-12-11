# alpha-x-ai/plamo-3-translate-31b-EXL3

## Resumen

PLaMo-3-Translate-31B-EXL3 es una cuantización comunitaria no oficial del modelo de traducción pfnet/plamo-3-translate-31b, desarrollado por Preferred Networks (PFN). La publica el usuario alpha-x-ai en formato EXL3 (ExLlamaV3), con el objetivo de reducir el peso del modelo original en BF16 (59,15 GiB) hasta rangos de 11,94 GiB a 30,10 GiB sin degradar de forma apreciable la calidad de traducción. El modelo base es un transformer de 31.000 millones de parámetros especializado en traducción multilingüe entre 53 idiomas, con licencia PLaMo Community License.

La relevancia de esta ficha radica en que el autor documenta con detalle una metodología de cuantización de precisión mixta guiada por sensibilidad (MCKP sobre sensibilidades Fisher KL), que supera en fidelidad BF16 a las cuantizaciones oficiales FP8, W4A16 y NVFP4 del modelo base, incluso con menor tamaño. Cada tasa de bits se distribuye en una rama (branch) independiente del repositorio, de modo que el usuario descarga solo la revisión que necesita.

El repositorio tiene 237,3 GB porque acumula todas las ramas; no debe clonarse completo. La librería de inferencia es exllamav3 y el pipeline declarado es translation. Se trata de un derivado comunitario sin afiliación ni soporte oficial de PFN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base PLaMo-3-Translate-31B); cuantización EXL3 sobre 256 módulos lineales (64 capas × qkv_proj, o_proj, gate_up_proj, down_proj) |
| Parametros totales | 31.000 millones (modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | EXL3 de precisión mixta: 3.0, 3.5, 4.0, 4.5, 5.0, 5.5, 6.0, 6.5, 7.0, 7.5 bpw (MCKP) y 8.0 bpw (uniforme); embeddings y lm_head atados y RMSNorm en BF16 sin cuantizar (head_bits = 16) |
| Idiomas soportados | 53 idiomas: ar, az, be, bg, bn, ca, ceb, de, en, es, et, eu, fa, fr, gu, he, hi, hr, hu, hy, id, it, ja, jv, ka, kk, km, ko, lt, lv, ml, mr, ms, my, ne, nl, pa, pl, ru, si, sk, sl, sr, sw, ta, te, th, tl, ur, uz, vi, zh |
| Licencia | PLaMo Community License (other) |
| Formato de pesos | safetensors en formato EXL3, librería exllamav3 |

## Arquitectura y entrenamiento

El modelo base es un transformer de 31.000 millones de parámetros de Preferred Networks especializado en traducción. Esta ficha describe la cuantización, no el entrenamiento original: no se dispone en la información proporcionada de datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

La innovación técnica está en el proceso de cuantización. Se usó ExLlamaV3 v1.7.0 con codebook `mul1`, LDLQ capa a capa con propagación de error y `allow_tf32=False`, sobre 131.072 tokens (64 × 2.048) de datos de calibración de traducción en formato PFML3 derivados de google/wmt24pp y disjuntos del conjunto de test. Para cada tasa de bits entre 3,0 y 7,5 bpw se optimizaron los anchos de bits por tensor de los 256 módulos lineales resolviendo un problema exacto de mochila de elección múltiple (MCKP) sobre sensibilidades Fisher KL con α=4 y máscara de tokens de salida. La sensibilidad se calculó como KL(P_BF16 ‖ P(W + αΔW))/α² sobre 32 pares de traducción disjuntos para cada proyección lineal de las capas 0 a 63. Los embeddings atados y lm_head, así como todos los RMSNorm, permanecen en BF16 sin cuantizar.

## Capacidades

- Traducción multilingüe entre 53 idiomas, incluidos pares con alfabetos no latinos (árabe, bengalí, chino, japonés, coreano, georgiano, jemer, tamil, tailandés, etc.).
- Generación de texto en el idioma de destino como tarea principal del pipeline de traducción.
- Manejo de pares de traducción bidireccionales; los benchmarks del autor miden En→Ja y Ja→En.
- Capacidad multilingüe amplia derivada del modelo base (53 idiomas declarados).
- No se documentan en la información proporcionada capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Traducción automática de documentación técnica: el modelo puede traducir manuales y guías entre los 53 idiomas soportados; la rama de 4,5 bpw (17,4 GiB) cabe en una GPU de 24 GB y mantiene chrF++ de 33,10 en En→Ja, prácticamente idéntico al BF16 (33,12).
- Localización de productos y webs: con contexto de conversación multi-turno y 53 idiomas, resulta adecuado para traducir cadenas de interfaz y textos de marketing manteniendo coherencia terminológica.
- Traducción de atención al cliente en tiempo real: la rama de 3,0 bpw (11,94 GiB) permite desplegar en GPUs de 16 GB para traducir tickets y conversaciones, aceptando una mayor degradación (ΔNLL +23,04%) a cambio de menor huella.
- Subtitulado y transcripción multilingüe: integrado en un pipeline que recibe texto ASR y lo traduce a varios idiomas destino, aprovechando el soporte de idiomas de bajos recursos como ceb, jv, sw o tl.
- Investigación en traducción automática: las once ramas con métricas de fidelidad BF16 documentadas permiten estudiar el compromiso tamaño-calidad y reproducir el análisis de sensibilidad por capa.
- Procesamiento por lotes en servidores con varias GPUs: las ramas de 6,0 bpw o superiores (22,8 GiB en adelante) ofrecen fidelidad prácticamente sin pérdida (ΔNLL ≤ +0,20%) para traducción de corpus a gran escala donde la calidad es crítica.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantización (chrF++ y BLEU sobre En→Ja y Ja→En; EM% = coincidencia exacta con BF16; ΔNLL relativo a BF16):

| Rama | Tamano (GiB) | En→Ja chrF++ | Ja→En chrF++ (BLEU) | En→Ja EM% | Ja→En EM% | ΔNLL vs BF16 | mean abs Δlogp (p99) | Top-1% |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 (ref) | 59,15 | 33,12 | 52,93 (26,35) | 100,0% | 100,0% | 0,00% | 0,0000 (0,000) | 100,00% |
| FP8 (oficial) | 30,09 | 33,58 | 52,71 (26,07) | 39,5% | 49,0% | +7,31% | 0,0307 (0,398) | 98,50% |
| W4A16 (oficial) | 16,01 | 33,14 | 52,84 (26,11) | 33,0% | 40,0% | +19,54% | 0,0542 (0,759) | 97,03% |
| NVFP4 (oficial) | 17,38 | 33,06 | 52,71 (26,07) | 21,5% | 25,0% | +49,51% | 0,0989 (1,434) | 94,70% |
| 8.0 bpw | 30,10 | 33,11 | 52,90 (26,32) | 86,0% | 83,0% | -0,01% | 0,0064 (0,103) | 99,82% |
| 7.5 bpw | 28,29 | 33,09 | 52,83 (26,23) | 82,5% | 81,0% | +0,05% | 0,0066 (0,114) | 99,82% |
| 7.0 bpw | 26,47 | 33,12 | 52,84 (26,24) | 79,5% | 81,0% | +0,06% | 0,0070 (0,117) | 99,80% |
| 6.5 bpw | 24,65 | 33,05 | 52,93 (26,37) | 79,5% | 79,0% | -0,12% | 0,0075 (0,117) | 99,76% |
| 6.0 bpw | 22,84 | 33,26 | 52,94 (26,23) | 76,0% | 77,5% | +0,20% | 0,0086 (0,121) | 99,69% |
| 5.5 bpw | 21,02 | 33,20 | 52,91 (26,31) | 72,0% | 73,0% | +1,01% | 0,0109 (0,137) | 99,50% |
| 5.0 bpw | 19,21 | 33,23 | 52,85 (26,19) | 69,0% | 67,0% | +0,71% | 0,0140 (0,174) | 99,43% |
| 4.5 bpw | 17,39 | 33,10 | 52,70 (25,88) | 57,5% | 64,5% | +2,24% | 0,0179 (0,249) | 99,08% |
| 4.0 bpw | 15,57 | 33,30 | 52,72 (26,03) | 48,0% | 54,0% | +5,32% | 0,0250 (0,329) | 98,76% |
| 3.5 bpw | 13,76 | 32,93 | 52,77 (26,22) | 40,5% | 47,0% | +11,69% | 0,0371 (0,517) | 97,91% |
| 3.0 bpw | 11,94 | 33,17 | 52,57 (25,74) | 33,0% | 32,5% | +23,04% | 0,0591 (0,873) | 96,60% |

No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K u otros) en la información disponible; los datos anteriores miden fidelidad frente a BF16 y calidad de traducción.

## Requisitos de hardware

- VRAM estimada: entre 11,94 GiB (3.0 bpw) y 30,10 GiB (8.0 bpw) solo de pesos, más espacio para caché KV (no cuantificada).
- GPU de 16 GB (ajustado): 3.0 bpw (11,94 GiB) o 3.5 bpw (13,76 GiB).
- GPU de 24 GB (una sola tarjeta con margen para KV): 4.5 bpw (17,39 GiB) o 5.0 bpw (19,21 GiB).
- GPU de 32 GB o más (RTX 5090, RTX PRO 6000, multi-GPU): 6.0 bpw (22,84 GiB) o 6.5 bpw (24,65 GiB) para fidelidad casi sin pérdida; 7.5 bpw / 8.0 bpw para máxima coincidencia con BF16.
- Cabe en GPU de consumo: sí, desde 3.0 bpw en tarjetas de 16 GB; las ramas de 4,5-5,0 bpw encajan en 24 GB.
- Despliegue: ExLlamaV3 (librería exllamav3), requisito por el formato EXL3; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano de pesos | Licencia | Notas |
|---|---|---|---|---|---|
| PLaMo-3-Translate-31B-EXL3 (esta ficha) | 31B | no disponible | 11,94-30,10 GiB según rama | PLaMo Community License | Cuantización comunitaria EXL3, solo exllamav3 |
| plamo-3-translate-31b (BF16) | 31B | no disponible | 59,15 GiB | PLaMo Community License | Modelo base oficial de PFN |
| plamo-3-translate-31b FP8 (oficial) | 31B | no disponible | 30,09 GiB | PLaMo Community License | ΔNLL +7,31%; superado por 4.0 bpw en fidelidad |
| plamo-3-translate-31b W4A16 (oficial) | 31B | no disponible | 16,01 GiB | PLaMo Community License | ΔNLL +19,54%; 4.5 bpw lo mejora 8,7× |
| plamo-3-translate-31b NVFP4 (oficial) | 31B | no disponible | 17,38 GiB | PLaMo Community License | ΔNLL +49,51%; 4.5 bpw lo mejora 22× |

No se dispone de datos de otros modelos de traducción de tamaño comparable en la información proporcionada.

## Limitaciones y advertencias

- Derivado comunitario no oficial: no está afiliado, respaldado ni soportado por Preferred Networks; los fallos de la cuantización no son responsabilidad de PFN.
- Licencia PLaMo Community License: no es una licencia de código abierto estándar; deben revisarse sus condiciones antes de cualquier uso comercial o redistribución.
- Solo funciona con exllamav3: el formato EXL3 no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita las opciones de despliegue.
- Riesgo de alucinación: no evaluado en la información proporcionada; las métricas publicadas miden fidelidad frente a BF16, no corrección factual.
- Degradación en tasas bajas: a 3,0 bpw el ΔNLL es +23,04% y la coincidencia exacta con BF16 cae al 33,0% en En→Ja; a 4,0 bpw el ΔNLL es +5,32%. Para producción sensible a calidad conviene usar 6,0 bpw o superior.
- Sesgos: no documentados en la información disponible; al ser un modelo multilingüe de 53 idiomas, es previsible un rendimiento desigual entre pares de idiomas, pero no hay datos.
- Longitud de contexto: no disponible; no debe asumirse una ventana concreta sin consultar la model card del modelo base.
- El repositorio ocupa 237,3 GB por acumular todas las ramas; hay que descargar una revisión concreta y no clonar el repositorio completo.
- Los benchmarks de fidelidad se limitan a En→Ja y Ja→En sobre wmt24pp; el comportamiento en otros pares de idiomas no está medido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alpha-x-ai/plamo-3-translate-31b-EXL3
- Modelo base: https://huggingface.co/pfnet/plamo-3-translate-31b
- Licencia PLaMo Community (EN): https://plamo.preferredai.jp/info/plamo-community-license-en
- Dataset de calibración: google/wmt24pp (referenciado en la model card)
- ExLlamaV3: no se proporciona enlace en la información disponible

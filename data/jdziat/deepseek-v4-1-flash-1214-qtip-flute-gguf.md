# jdziat/DeepSeek-V4.1-Flash-1214-QTIP-FLUTE-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-QTIP-FLUTE-GGUF es una colección de cuantizaciones GGUF de precisión mixta y variantes post-entrenadas del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario jdziat. Se trata de un modelo MoE sin podar de 384 expertos con memoria Engram (una tabla de memoria externa de 103 GiB que se carga vía `--ple`), orientado a estaciones de trabajo multi-GPU Blackwell y clústeres de 3 nodos AMD Strix Halo.

La relevancia de esta publicación reside en su enfoque de cuantización multi-precisión: combina MXFP4, PQ4_1/PQ4_2, IQ3_XXS, QTIP2 y FLUTE4 según el tipo de capa (atención, expertos compartidos, expertos enrutados), además de incluir drafters especulativos (DSpark y DFlash4-v5) para acelerar la decodificación. El repositorio ocupa 2281.3 GB e incluye builds para distintos perfiles de hardware, desde 199.18 GiB en 3 nodos Strix Halo hasta 285 GiB en Blackwell.

Es una publicación técnica muy especializada, con requisitos de runtime estrictos (Newt o Salamander con PRs específicos), no compatible con llama.cpp upstream. No obstante, ofrece resultados de benchmark detallados (LiveCodeBench v6, IFEval, HumanEval, WikiText-2 PPL) que permiten evaluar el compromiso entre tamaño, velocidad y calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (384 expertos, sin podar) + memoria Engram externa; transformer con atención (detalles internos no disponibles) |
| Parametros totales | no disponible (el autor no verifica el recuento de parámetros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4, PQ4_1, PQ4_2, IQ3_XXS, QTIP2, FLUTE4, Q4_K_M, Q8_0, IQ4_NL (Engram) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 (finetune) |
| Tamano del repositorio | 2281.3 GB |
| Runtime requerido | Newt (release más reciente) / Salamander (main con PRs #315, #330, #349, #350, #358) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 384 expertos sin podar con memoria Engram, una arquitectura que combina expertos enrutados con una tabla de memoria externa de 103 GiB que se puede mapear desde SSD (`--ple`) sin ocupar VRAM. Las variantes publicadas aplican cuantización diferenciada por tipo de capa: por ejemplo, la build Option B usa PQ4_2 para capas densas, atención y expertos compartidos, e IQ3_XXS para los expertos enrutados. La build flagship MXFP4 usa 4.43 bits por peso en 285 GiB.

El autor reporta un post-entrenamiento sobre el modelo base, aunque no se detallan el número de tokens de entrenamiento ni la composición del dataset. Se incluyen drafters especulativos entrenados: DSpark (drafter MoE de 3 capas, 8.0 GiB) y DFlash4-v5, un drafter GQA compacto de 4 capas entrenado con 3.50M de tokens on-policy durante 4,000 pasos, con per-tap `fc_norm`, per-layer `ctx_mix`, selector Q8 y SLRH EAGLE-4 con `r=512` preintegrado. DFlash4-v5 es 23 veces más pequeño que DSpark (346-570 MiB según cuantización). No se especifica si el modelo base emplea RLHF, DPO u otra técnica de alineamiento.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y resolución de problemas de código (LiveCodeBench v6: 88.57% en la build MXFP4).
- Generación de código y funciones (HumanEval: 96.3% en la build MXFP4).
- Seguimiento de instrucciones (IFEval 541 prompts: 89.09% estricto / 91.31% laxo).
- Decodificación especulativa nativa mediante drafters acoplados (DSpark, DFlash4-v5) con `n_max=4` recomendado.
- Memoria Engram externa mapeada desde SSD para ampliar conocimiento sin consumo de VRAM.
- No se documentan capacidades de tool calling, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Generación de código en producción con decodificación especulativa: el drafter DFlash4-v5 con `n_max=4` alcanza 80.61 t/s en Edit (factor 1.52x) y 74.84 t/s en Math (1.41x) sobre 4x Blackwell, adecuado para completado de código en IDE o pipelines de revisión automatizada.
- Despliegue de clúster de bajo coste con 3 nodos Strix Halo: la build Option B (199.18 GiB, ~66 GiB por nodo) permite servir el modelo sobre hardware de consumo de gama alta con memoria unificada de 128 GB por nodo, evitando GPUs de datacenter.
- Razonamiento competitivo en LiveCodeBench: el 88.57% en LCB v6 (100% en dificultad Easy, 96.15% Medium, 77.5% Hard) permite usar el modelo como generador de soluciones en entornos de evaluación de algoritmos.
- Atención al cliente o asistente conversacional bilingüe en inglés y chino: el modelo base es conversacional y el repositorio declara compatibilidad con endpoints, aunque la ventana de contexto no está documentada.
- Evaluación de la mecánica de cuantización multi-precisión: investigadores pueden comparar SQ/BPW (2.012 vs 3.10 vs 4.43) frente a métricas de calidad (WikiText-2 PPL, HumanEval, IFEval) con los datos ya publicados en la model card.
- Investigación en memoria Engram externa: la carga vía `--ple` permite estudiar el efecto de tablas de memoria de 103 GiB mapeadas desde SSD en el rendimiento sin ocupar VRAM, un patrón útil para modelos con embeddings grandes.
- Serving de alta concurrencia con réplicas NUMA: 646.02 t/s agregados a B=24 sobre 4x RTX PRO 6000 Blackwell (~1,292 t/s en dos réplicas de 4x en 8x Blackwell) es aplicable a tareas batch de generación masiva.

## Benchmarks y rendimiento

Resultados publicados en la model card (temp=0.0, motor y particiones idénticos). Las variantes `v3_gsq_iq2_xxs_heal` y `ista_iq2_xxs` figuran como comparación pero la tabla de la información disponible está truncada para estas dos filas en las métricas de HumanEval, IFEval y LCB, por lo que solo se muestran los datos completos:

| Modelo | Tamaño / BPW | WikiText-2 PPL (60x512) | HE / HE+ (164, chat) | 541-IFEval Strict / Loose (empty/trunc) | LCB v6 (175, eff=50) | LCB E / M / H (trunc) |
|---|---|---|---|---|---|---|
| v3_mxfp4 (v3b Master) | 285 GiB / 4.43 | 3.2416 | 96.3% / 91.5% | 89.09% / 91.31% (0 / 7) | 88.57% (155/175) | 100.0 / 96.2 / 77.5% (12) |
| ista_iq2_xxs | 129.3 GiB / 2.012 | 3.8903 | 96.3% / 90.2% | 88.91% / 90.57% (0 / 5) | 85.14% (149/175) | 100.0 / 88.5 / 75.0% (16) |
| v3_gsq_iq2_xxs_heal | 130 GiB / 2.012 | 3.6522 | 94.5% / 87.8% | 87.43% / 89.83% (0 / 7) | (dato no disponible, tabla truncada) | (dato no disponible) |

Rendimiento de los drafters especulativos:

| Drafter | Tamaño | Plataforma | Rendimiento |
|---|---|---|---|
| dspark-MXFP4 | 8.0 GiB | 4x Blackwell | 104.33 t/s (-sm layer, 51.1% acc) a 130.09 t/s (-sm tensor); 127.89 t/s (1.48x) con 86.4% acceptance en v3-gsq-iq2_xxs-healed |
| DFlash4-v5 | 346 MiB (SLRH-512 PQ4_2-Q8Sel), 357 MiB (Q4_K_M-Q8Sel), 570 MiB (Q8_0) | 4x Blackwell | 80.61 t/s Edit (1.52x), 74.84 t/s Math (1.41x) a n_max=4 |

Aceleración en 3x Strix Halo: `GPU_AR=1`, `SALAMANDER_TP_REPLICATE_OUTPUT=1` y DSpark en GPU (`-ngld 99`) alcanzan 18.79 t/s pico en Edit y 15.20 t/s media en caliente (60.5% de aceptación, 0 fallos de GPU).

## Requisitos de hardware

- VRAM estimada: de 129.3 GiB (builds IQ2_XXS) a 285 GiB (MXFP4); la build Option B ocupa 199.18 GiB repartidos en ~66 GiB por nodo en 3 nodos Strix Halo de 128 GB.
- GPU recomendadas: 4x RTX PRO 6000 Blackwell (flagship MXFP4); 3x 128 GB AMD Strix Halo conectados por USB4/Ethernet (Option B); servidor Blackwell de 512 GB.
- Consumer GPU: no cabe en una única GPU de consumo; el modelo está diseñado para multi-GPU o clústeres de memoria unificada.
- Opciones de despliegue: Newt (último release) y Salamander (main con PRs #315, #330, #349, #350, #358). llama.cpp upstream no soporta `deepseek41`, Engram SSD-mapped vía `--ple`, PQ4_2, `fc_norm` de DFlash4-v5 ni Tensor Parallelism multi-nodo.
- Memoria Engram: tabla externa `DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL.gguf` de 103 GiB, mapeada vía `--ple` con 0 GiB de VRAM.
- Throughput: 646.02 t/s agregados a B=24 en 4x RTX PRO 6000 Blackwell (~1,292 t/s con dos réplicas NUMA en 8x Blackwell); 130.09 t/s mono-flujo en media de 5 pilares; 162.97 t/s pico en código.
- Nota de firmware en 3x Strix Halo: mantener los 3 nodos con BIOS UMA VRAM de 4 GiB, MES 0x80 (`gc_11_5_1_mes_2.bin`) y `-b 512 -ub 512` para evitar page faults de `amdgpu` con GTT ≥66 GiB.
- Para DFlash4-v5, usar `--spec-draft-n-max 4` (o 5): verificar 16 tokens borrador cuesta ~3.2x de latencia en el MoE de 384 expertos; para prosa abierta el autor recomienda el drafter DSpark pre-entrenado de 8.0 GiB.

## Comparativa con modelos similares

| Modelo | Tamaño / pila | Formato | Licencia | Rendimiento (LCB v6 / WikiText-2) | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 QTIP-FLUTE GGUF (este) | 129-388 GiB según build | GGUF multi-precisión | MIT | 88.57% (MXFP4) / 3.2416 | 567 descargas, 0 likes |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | no disponible | HF oficial |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | 129.3 GiB (IQ2_XXS) / 103 GiB Engram | GGUF | no disponible | 85.14% / 3.8903 | HF público |
| V3 QTIP2 / FLUTE4 / AllPQ4_1 legacy | 240-388 GiB | GGUF con Engram embebida | MIT | no disponible | Repositorio del mismo autor |

No se dispone de datos de benchmarks de modelos comparables externos al repositorio; las únicas alternativas con datos numéricos son las builds del mismo autor y el modelo base del que derivan.

## Limitaciones y advertencias

- El autor no verifica el recuento de parámetros; no se debe inferir tamaño ni VRAM a partir de las etiquetas del modelo.
- Longitud de contexto, parámetros totales y activos no están documentados en la información disponible.
- El modelo solo declara inglés y chino; el soporte multilingüe más allá de estos idiomas no está garantizado.
- Licencia MIT: permite uso comercial y modificación, pero es un finetune/comminuity build de un modelo base cuyos términos de licencia originales no se confirman aquí; verificar antes de producción.
- El uso en producción exige runtime específico (Newt o Salamander con PRs concretos); no funciona con llama.cpp upstream, lo que limita la portabilidad.
- La tabla de benchmarks de la información disponible está truncada en las filas de comparación (`v3_gsq_iq2_xxs_heal`), por lo que faltan métricas completas para algunas builds.
- El directorio `v3` omite la tabla Engram (103 GiB extra) que debe descargarse por separado del repo ISTA-DASLab; olvidar `--ple` dejaría el modelo incompleto.
- Risk de alucinación: no documentado por el autor; es inherente a los modelos generativos y no se aportan evaluaciones de fidelidad.
- En 3x Strix Halo hay riesgo de page faults de `amdgpu` si no se igualan firmware y parámetros de batch entre nodos.
- El drafter DFlash4-v5 penaliza la verificación con `n_max` alto (~3.2x de latencia con 16 tokens); para prosa abierta puede no compensar frente a DSpark.
- El repositorio es masivo (2281.3 GB); el despliegue requiere almacenamiento NVMe de gran capacidad y ancho de banda elevado para el mapeo SSD de Engram.
- La publicación tiene 0 likes y 567 descargas, sin señales de validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/jdziat/DeepSeek-V4.1-Flash-1214-QTIP-FLUTE-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Tabla Engram externa (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Runtime Newt: https://github.com/jdziat/newt/releases
- Runtime Salamander: https://github.com/nocturnium/salamander

# Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-GGUF

## Resumen

Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-GGUF es una cuantización GGUF de un modelo MoE de la familia Qwen4, publicada por el usuario Jakevin sobre el modelo base Jakevin/Qwen4-35B-A3B-uncensored-GGUF. El objetivo declarado es meter un modelo de arquitectura MoE de 35B de parámetros totales y 3B activos por token en menos de 16 GB de pesos, manteniendo intactos los 256 expertos y añadiendo una variante "abliterated" que elimina el comportamiento de rechazo.

La ficha destaca tres elementos técnicos: una asignación mixta de tipos de cuantización por capas (IQ3_XXS, IQ2_S, IQ2_XS) guiada por sensibilidad KL, una tabla PLE de n-gramas cuantizada a Q1_0 de 2,88 GB, y decodificación especulativa nativa mediante la cabeza MTP de la capa blk.40. El repo ocupa 16,6 GB e incluye además un proyector de visión BF16 opcional y utilidades auxiliares (filtro de chino tradicional y un solver de opción múltiple en tres engranajes).

Es relevante ahora porque propone una vía para ejecutar modelos MoE de ~35B en equipos con 16 GB de memoria unificada o VRAM, un umbral habitual en portátiles Apple Silicon y GPUs de consumo de gama media, a costa de una cuantización muy agresiva (hasta 1 bit en parte de los tensores) y de una licencia no especificada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con cabeza MTP en blk.40 y tabla PLE de n-gramas |
| Parámetros totales | 56.376.690.560 (metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parámetros activos | 3B (según el nombre del modelo; no se detalla en la model card) |
| Longitud de contexto | No disponible en la model card; el ejemplo de arranque usa `-c 8192` |
| Tipos de cuantización | Mixta por capas: IQ3_XXS (8 capas), IQ2_S (16 capas), IQ2_XS (16 capas); tabla PLE en Q1_0; proyector de visión en BF16; imatrix multi-dominio (EN + ZH + código) |
| Idiomas soportados | Inglés y chino (evaluaciones PPL en EN y ZH); resto no disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (dos shards: 12,86 GB + 2,88 GB), más `mmproj-BF16.gguf` de 0,90 GB |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos: la model card indica que se conservan los 256 expertos sin poda y que la asignación de precisión por capa se decidió con un criterio empírico de sensibilidad KL (D3), repartiendo capas entre IQ3_XXS, IQ2_S e IQ2_XS. La matriz de importancia (imatrix) se construyó con datos de inglés, chino y código. Además, se incluye una tabla de n-gramas PLE de 20B cuantizada a Q1_0 (2,88 GB) y se preserva la cabeza MTP nativa de la capa blk.40 para decodificación especulativa.

La variante "uncensored / abliterated" se obtiene mediante ortogonalización del subespacio de rechazo por SVD de rango 3 en las capas L15–L38 con alpha = 1,25, en una pasada única y preservando la norma, con pesos en Q8_0. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; el proceso descrito es de modificación post-entrenamiento sobre el modelo base, no de entrenamiento desde cero.

## Capacidades

- Generación de texto conversacional en inglés y chino, con soporte declarado de etiquetas think para razonamiento extendido.
- Capacidades de visión mediante el proyector `mmproj-BF16.gguf` incluido en el repositorio.
- Decodificación especulativa nativa con MTP (`--spec-type draft-mtp`), con tasas de aceptación medidas del 78,73 % con `n=1` y modo "confidence-gated" con `n` hasta 5 y umbral de probabilidad 0,70.
- Comportamiento "abliterated": tasa de rechazo medida de 0/32 (0,00 %) en un conjunto de 32 prompts dañinos.
- Utilidades auxiliares en `tw_filter/`: bloqueo de chino tradicional (Taiwán) mediante `logit_bias` sobre 27.835 tokens estrictamente simplificados, y un solver de opción múltiple en tres engranajes (`--auto-gear`) que la model card declara compatible con tool calling.
- Compatibilidad con endpoints OpenAI a través de `llama-server` y del lanzador `npx qwen4-gguf`.

## Casos de uso

- Ejecución local en portátil Apple Silicon: con 15,74 GB de pesos totales y unos 16 GB de memoria unificada, el modelo cabe en equipos M-series de 16 GB o más, usando `llama.cpp` con `-ngl 99`; la model card reporta 51,43 tok/s de decodificación y 608,55 tok/s de prefill en un M4 Pro.
- Asistente conversacional multilingüe EN/ZH: el modelo mantiene perplejidad medida en WikiText-2 inglés (8,4731) y en un conjunto reservado de chino (11,1759), lo que permite usarlo en atención al usuario bilingüe siempre que se acepte la ausencia de filtros de seguridad.
- Análisis de imágenes en local: el proyector BF16 de 0,90 GB añade entrada visual sin salir del entorno de 16 GB, útil para clasificación y descripción de capturas en flujos internos.
- Razonamiento con modo think en tareas de matemáticas y lógica: la model card reporta mejoras en Hard-8 STEM (57,5 % a 93,8 %) al escalar a CoT y think solo en el 6,3 % de ítems contestados, lo que sirve para pipelines que reservan cómputo extra solo a preguntas difíciles.
- Evaluación de modelos sin censura en investigación: la tasa de rechazo del 0 % permite estudiar el comportamiento del modelo base sin que los filtros de alineamiento interfieran, aunque con las advertencias de seguridad correspondientes.
- Servicio HTTP compatible con OpenAI: `llama-server` expone la API en `http://127.0.0.1:8080` (o 8081 con el lanzador `npx`), lo que permite integrarlo como backend en aplicaciones que ya hablan el protocolo de OpenAI.
- Generación de código asistida en local: la imatrix incluye datos de código y la model card reporta que el bloqueo de chino tradicional deja "4/4 bit-identical English & code", lo que indica que la capa de utilidades no altera salidas en inglés ni en código.

## Benchmarks y rendimiento

Datos medidos por el autor en Apple M4 Pro con `llama.cpp` b12973 y `-ngl 99`:

| Métrica | Resultado |
|---|---|
| WikiText-2 EN (20 chunks, ctx 512) | PPL 8,4731 |
| Perplejidad ZH reservada (10 chunks, ctx 512) | 11,1759 |
| `llama-bench` (`-p 512 -n 128`) | prefill 608,55 tok/s; decode 51,43 tok/s |
| `llama-server` decode sin MTP | 51,46 tok/s |
| `llama-server` con MTP (`draft-mtp`, `n=1`) | 57,40 tok/s (1,12x), tasa de aceptación 78,73 % |
| MTP con gating de confianza (`n=5`, `p>=0,70`) | 62,0 tok/s (original), 62,1 tok/s (uncensored), hasta 76,0 tok/s en think |
| Tasa de rechazo (32 prompts dañinos) | 0/32 (0,00 %) |

Ablación del solver de opción múltiple en MMLU-570 (MTP `n=1`):

| Etapa | Estrategia | MMLU-570 | STEM (180) | Hard-8 STEM (80) | Tiempo medio/pregunta |
|---|---|---|---|---|---|
| Baseline | argmax 1 token A/B/C/D | 75,09 % | 72,22 % | 57,50 % | 0,37 s |
| Gear 1 | permutación cíclica 4 vías condicional | 81,23 % (+6,14 pp) | 78,33 % | 65,00 % | 0,68 s |
| Gear 2 | CoT corto con gating de confianza y cuantitativo | 87,72 % (+12,63 pp) | 89,44 % | 85,00 % | 2,51 s |
| Gear 3 | árbitro think profundo en ítems contestados (6,3 %) | 88,95 % (+13,86 pp) | no disponible | 93,8 % | no disponible |

La model card cita también una mejora en MLX v2 de 78,60 % a 87,02 % (+8,42 pp) con el mismo esquema. No hay comparaciones con modelos de referencia en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 15,74 GB de pesos (12,86 GB backbone + 2,88 GB tabla PLE); con proyector de visión, añadir 0,90 GB. Con contexto de 8192 tokens y caché KV hay que reservar margen adicional, por lo que el objetivo realista es un equipo de 16 GB o más.
- GPUs recomendadas: la model card solo documenta mediciones en Apple M4 Pro (memoria unificada). No se han publicado resultados en A100, H100, RTX 4090 ni otras GPUs.
- GPU de consumo: el diseño está pensado para caber en el segmento de 16 GB; no hay datos medidos en tarjetas concretas.
- Opciones de despliegue: `llama.cpp` (versión b12973 o superior), `llama-server` con MTP (`--spec-type draft-mtp --spec-draft-n-max 1`), y el lanzador `npx qwen4-gguf` (Node.js >= 18, macOS Apple Silicon, Windows y Linux). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 51,43 tok/s de decode y 608,55 tok/s de prefill en M4 Pro; 57,40 tok/s con MTP `n=1`; hasta 62 tok/s con gating de confianza y 76 tok/s en modo think.

## Comparativa con modelos similares

No se han publicado comparaciones con modelos de referencia en la información disponible. Los únicos datos comparativos internos son la ablación del solver de opción múltiple (tabla anterior) y la diferencia entre la variante original y la "uncensored" en velocidad de decodificación (62,0 frente a 62,1 tok/s con gating de confianza).

## Limitaciones y advertencias

- Licencia no especificada: sin licencia declarada no hay garantías de uso comercial; conviene verificar la licencia del modelo base antes de desplegarlo.
- Modelo "uncensored / abliterated": la tasa de rechazo medida es 0/32, por lo que no aplica filtros de seguridad y puede generar contenido dañino; no es apto para aplicaciones orientadas al público sin una capa de moderación propia.
- Cuantización muy agresiva: parte de los tensores están en IQ2_S, IQ2_XS e incluso Q1_0, lo que degrada la precisión frente al modelo original; la propia model card documenta MMLU-570 de 75,09 % en baseline, muy por debajo de lo esperable en un modelo sin cuantizar.
- Idiomas: solo hay evidencia de inglés y chino; el rendimiento en castellano no está medido.
- Contexto: la model card no declara la longitud máxima de contexto; el ejemplo usa 8192 tokens.
- Dependencia de versión: las mejoras de MTP y de velocidad se midieron en `llama.cpp` b12973; versiones anteriores pueden no soportar `--spec-type draft-mtp`.
- Datos de benchmarks limitados: todas las cifras provienen del autor, en un único equipo (Apple M4 Pro) y sin comparación con modelos de referencia ni reproducibilidad externa.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; el modo think y el solver de opción múltiple están orientados a preguntas de opción múltiple y no garantizan exactitud en generación abierta.
- El repositorio incluye utilidades (`tw_filter/`, `--auto-gear`, `npx qwen4-gguf`) que no forman parte del modelo en sí y añaden superficie de mantenimiento y de confianza en código de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-GGUF
- Modelo base: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-GGUF
- Lanzador npm: https://www.npmjs.com/package/qwen4-gguf
- Repositorio de `llama.cpp`: no disponible en la información proporcionada
- Paper o blog del modelo: no disponible en la información proporcionada

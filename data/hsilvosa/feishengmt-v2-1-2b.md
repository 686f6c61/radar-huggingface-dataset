# hsilvosa/feishengmt-v2-1.2B

## Resumen

feishengmt-v2-1.2B es un modelo de traducción automática chino-inglés especializado en ficción wuxia, xianxia y web-novel, desarrollado por el usuario hsilvosa. Se trata de una versión podada y destilada del modelo feishengmt v2.0 (1.8B), que a su vez deriva de tencent/Hy-MT2-1.8B. El objetivo es ofrecer una alternativa un 34,2% más pequeña (1.178,7M frente a 1.791,1M parámetros) y entre un 35% y un 52% más rápida en inferencia local, manteniendo una calidad de traducción competitiva en el dominio específico de la novela web china.

El modelo emplea la arquitectura HunYuanDenseV1 (transformer denso) con 24 capas y un tamaño intermedio de 4.608, resultado de un proceso de poda estructurada de capas (de 32 a 24) y de canales MLP SwiGLU (de 6.144 a 4.608), seguido de destilación de logits sobre el vocabulario completo y un ajuste DPO con tres profesores. Su relevancia radica en que permite desplegar traducción especializada de alta calidad en hardware modesto, incluyendo CPU y GPUs de consumo, con artefactos GGUF y ONNX WebGPU de menos de 800 MB.

La licencia Apache-2.0 facilita su uso comercial, aunque el autor advierte que para francés, español, portugués o indonesio conviene recurrir al modelo insignia de 1.8B, ya que la poda degrada notablemente el rendimiento en esos idiomas secundarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HunYuanDenseV1 (transformer denso), 24 capas, intermediate_size=4608 |
| Parametros totales | 1.178.677.248 (1,18B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (643–765 MB), ONNX q4f16 (614,61 MB); bf16 en safetensors |
| Idiomas soportados | zh, en, ja, ko, fr, pt, es, id |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF, ONNX |

## Arquitectura y entrenamiento

El modelo parte de tencent/Hy-MT2-1.8B y aplica una receta de compresión en cuatro fases. Primero, poda codiciosa de capas por entropía cruzada de 32 a 24 capas, protegiendo las capas {0, 1, 30, 31} y eliminando iterativamente las 8 menos sensibles ([13, 23, 27, 14, 5, 24, 15, 16]) medidas sobre un conjunto de calibración de 48 ventanas. Segundo, poda de canales MLP SwiGLU ponderada por activación de 6.144 a 4.608, clasificando canales por mean(|act|) * ||W_down||_2 sobre 128 ventanas, lo que elimina el 39,6% de los pesos del transformer no correspondientes a embeddings y conserva intactos los embeddings atados.

Tercero, destilación de logits sobre el vocabulario completo (146.844 filas) combinando KL directa (T=1,5) y entropía cruzada contra las etiquetas de feishengmt v2.0, sobre conjuntos de datos de entrenamiento (107.437), frases con flechas (4.403), presets de términos (5.004), oráculo de chino clásico (6.000) y oráculo multilingüe (24.000). Cuarto, DPO con tres profesores sobre 5.139 pares y 321 pasos, con criterios estructurales estrictos. El vocabulario (120.818 tokens) y la plantilla de chat se mantienen idénticos al modelo de 1.8B, lo que garantiza compatibilidad total con el pipeline original.

## Capacidades

- Traducción chino-inglés especializada en ficción wuxia, xianxia y web-novel, con manejo de terminología de cultivación, honoríficos y unidades temporales culturales.
- Traducción a idiomas secundarios (japonés y coreano con buen rendimiento; francés, portugués, español e indonesio con calidad degradada respecto al modelo de 1.8B).
- Traducción de documentos por ventanas mediante el pipeline `webnovel_mt.windows.translate_document_windows`.
- Soporte de glosarios de terminología (Glossary v2 `core` y `extra`) y anulaciones dinámicas.
- Procesamiento de párrafos de hasta aproximadamente 400 caracteres por prompt directo.
- Inferencia en CPU, GPU y WebGPU (ONNX) gracias a los artefactos cuantizados.
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Traducción de novelas web chinas al inglés en producción editorial: el modelo mantiene el 99,2% de párrafos exactos y solo 2 caracteres CJK residuales en 563 ventanas, lo que reduce la corrección manual frente a alternativas como Index-Translate-2B (85,0% y 54 caracteres).
- Despliegue en servidores sin GPU: con GGUF de 643–765 MB y 46,7 tok/s en CPU, permite traducir capítulos completos en hardware de bajo coste o entornos de CI.
- Traducción en el navegador mediante ONNX WebGPU (614,61 MB en q4f16), útil para aplicaciones de lectura de novelas con privacidad de datos.
- Localización de terminología de cultivación con glosario: alcanza el 95,7% de acierto en términos de cultivación y el 96,3% en honoríficos al aplicar Glossary v2 `core`, adecuado para mantener coherencia entre volúmenes.
- Traducción de chino clásico embebido en narrativa: obtiene -35,90 en QE clásico OOD, mejor que feishengmt v1.2 (-40,70) e Index-Translate-2B (-36,97).
- Traducción de manga o contenido japonés/coreano al inglés: con COMET-QE de 21,72 (ja) y 22,37 (ko), sirve para flujos ligeros donde prima la velocidad sobre la calidad máxima.
- Integración en pipelines de traducción por lotes con anulaciones dinámicas: logra el 100,0% de acierto en overrides dinámicos, útil para nombres propios y términos definidos por el editor.

## Benchmarks y rendimiento

Resultados en bf16, ejecución greedy única:

| Sistema | Parametros | Novelas no vistas (chrF / BLEU / COMET) | BWB externo (chrF / BLEU / COMET) | En dominio (chrF / BLEU / COMET) | QE clasico OOD | Paras (H/B/O) | Caracteres CJK |
|---|---:|---|---|---|---:|---|---:|
| feishengmt-v2-1.2B | 1,18B | 47,53 / 17,73 / 78,19 | 50,83 / 19,84 / 81,03 | 52,83 / 19,74 / 77,31 | -35,90 | 99,2 / 98,9 / 98,9% | 2 |
| feishengmt v2.0 | 1,79B | 48,32 / 18,08 / 78,43 | 52,03 / 21,16 / 81,48 | 53,93 / 20,23 / 77,76 | -35,48 | 99,2 / 98,1 / 99,4% | 2 |
| feishengmt v1.2 | 1,79B | 49,30 / 19,26 / 78,17 | 53,03 / 22,54 / 81,25 | 55,23 / 22,93 / 77,57 | -40,70 | 98,3 / 98,9 / 99,4% | 71 |
| Index-Translate-2B | 1,88B | 48,66 / 18,79 / 78,29 | 51,87 / 21,31 / 81,22 | 50,30 / 15,51 / 77,07 | -36,97 | 85,0 / 92,4 / 79,4% | 54 |
| Hy-MT3-1.8B | 1,79B | 47,68 / 16,40 / 77,37 | 50,91 / 18,92 / 80,51 | 48,26 / 12,82 / 76,04 | -39,20 | 95,0 / 95,1 / 90,0% | 5 |
| Hy-MT3-7B | 7,50B | 47,42 / 16,40 / 77,89 | 51,32 / 19,79 / 80,87 | 48,43 / 13,17 / 76,45 | -36,18 | 50,8 / 64,3 / 61,1% | 0 |

Terminología (TermEval v2, 265 segmentos, bf16):

| Bloque (n) | Sin glosario | Glossary v2 (core) | Glossary v2 + extra |
|---|---:|---:|---:|
| Cultivación y términos (140) | 70,0% | 95,7% | — |
| Honoríficos y títulos (54) | 63,0% | 96,3% | — |
| Unidades temporales culturales (24) | 50,0% | 83,3% | — |
| Trampas de falsos positivos (24, limpio %) | 87,5% | 91,7% | — |
| Anulaciones dinámicas (23) | 26,1% | 26,1% | 100,0% |

Idiomas secundarios (60 prompts, COMET-QE sin referencias):

| Modelo | Adherencia | fr | pt | es | id | ja | ko | Media QE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| feishengmt-v2-1.2B | 100,0% | -7,28 | 12,32 | 3,28 | 10,46 | 21,72 | 22,37 | 10,48 |
| feishengmt v2.0 | 100,0% | 7,87 | 18,48 | 12,42 | 21,29 | 30,84 | 28,20 | 19,85 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 1,18B parámetros en bf16 se sitúa en torno a 2,4 GB de pesos, y las versiones cuantizadas GGUF (643–765 MB) y ONNX q4f16 (614,61 MB) reducen el requisito por debajo de 1 GB.
- GPU recomendadas: no especificadas por el autor; el modelo cabe holgadamente en GPUs de consumo actuales y en aceleradores de datacenter (A100, H100) para despliegues de alto throughput.
- Cabe en GPU de consumo: sí, gracias a los artefactos GGUF y ONNX.
- Opciones de despliegue: transformers (>=5.6) con el pipeline `webnovel_mt`, llama.cpp (GGUF), ONNX WebGPU y endpoints compatibles.
- Rendimiento: 270,3 tok/s en GPU y 46,7 tok/s en CPU con GGUF, frente a 183–187 tok/s y 29–33 tok/s del modelo de 1.8B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | COMET novelas no vistas | QE clasico OOD | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| feishengmt-v2-1.2B | 1,18B | no disponible | 78,19 | -35,90 | apache-2.0 | HF (safetensors, GGUF, ONNX) |
| feishengmt v2.0 | 1,79B | no disponible | 78,43 | -35,48 | apache-2.0 | HF (safetensors, GGUF, ONNX) |
| Index-Translate-2B | 1,88B | no disponible | 78,29 | -36,97 | no disponible | HF |
| Hy-MT3-1.8B | 1,79B | no disponible | 77,37 | -39,20 | no disponible | HF |

El modelo de 1.2B sacrifica entre 0,2 y 0,5 puntos de COMET frente al de 1.8B en dominios principales, pero mejora a Index-Translate-2B en COMET en dominio (77,31 frente a 77,07) y en QE clásico, y supera a Hy-MT3-1.8B en todas las métricas principales mostradas.

## Limitaciones y advertencias

- Rendimiento notablemente inferior al modelo de 1.8B en idiomas secundarios: COMET-QE de -7,28 en francés y 3,28 en español, frente a 7,87 y 12,42 del modelo insignia; el autor recomienda usar feishengmt v2.0 para fr, es, pt e id.
- Es una versión modificada de tencent/Hy-MT2-1.8B no respaldada por Tencent.
- Vocabulario y plantilla de chat idénticos al modelo de 1.8B; cambios en el pipeline pueden romper la compatibilidad.
- Riesgo de alucinación y de traducción literal en textos fuera del dominio de ficción china; los benchmarks se centran en novelas web, wuxia y xianxia.
- Sin glosario, el acierto en unidades temporales culturales cae al 50,0% y en honoríficos al 63,0%.
- Longitud de contexto no documentada; los prompts directos se limitan a unos 400 caracteres por segmento.
- No se documentan capacidades de tool calling, agentes ni multimodalidad.
- Licencia Apache-2.0 permite uso comercial, pero debe conservarse la atribución correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hsilvosa/feishengmt-v2-1.2B
- GGUF: https://huggingface.co/hsilvosa/feishengmt-v2-1.2B-GGUF
- ONNX WebGPU: https://huggingface.co/hsilvosa/feishengmt-v2-1.2B-ONNX
- Modelo insignia v2.0 (1.8B): https://huggingface.co/hsilvosa/feishengmt
- GGUF del insignia: https://huggingface.co/hsilvosa/feishengmt-GGUF
- ONNX del insignia: https://huggingface.co/hsilvosa/feishengmt-ONNX
- Modelo base: https://huggingface.co/tencent/Hy-MT2-1.8B

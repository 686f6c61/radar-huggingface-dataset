# Anjielon/Thor-T-35B-A3B

## Resumen

Thor-T-35B-A3B es una familia de archivos GGUF ternarios del modelo Ornith-1.5-35B-A3B, un mixture-of-experts híbrido de 35B parámetros con unos 3B activos por token. El autor, Anjielon, ha aplicado una receta de cuantización ternaria post-entrenamiento en la que casi todos los pesos se reducen a −1, 0 o +1, almacenados en una a cuatro planos ternarios por tensor, e incorpora una cabeza de predicción multi-token (MTP) ternaria dentro de cada archivo. La forja utilizada es Fucina, una herramienta abierta del mismo autor, y todo el proceso se ejecutó en una única APU doméstica (AMD Ryzen AI Max+ 395 con 128 GB).

El resultado son cuatro checkpoints con distintos equilibrios entre tamaño y calidad: M (12,19 GiB, 2,949 bits/parámetro), S (8,82 GiB, 2,135 bits/parámetro), XS (8,04 GiB, 1,946 bits/parámetro) y un root de investigación (8,24 GiB, 1,993 bits/parámetro) del que derivan los tres anteriores. Según la model card, M alcanza el 99,34 % del MMLU completo de su profesor Q8_0 y S el 96,59 %, mientras que XS se queda en el 89,70 %.

La relevancia de esta ficha es doble: por un lado, demuestra que una cuantización ternaria bien diseñada puede acercarse a cuantizaciones de 4 bits con la mitad del espacio; por otro, requiere un fork específico de llama.cpp (etiqueta `thor-t-v1`) con soporte Vulkan, CUDA y CPU, por lo que no es un reemplazo directo de los archivos GGUF convencionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido mixture-of-experts (base Ornith-1.5-35B-A3B), cuantización ternaria multi-plano con cabeza MTP |
| Parámetros totales | 54.763.428.992 (dato real en safetensors del modelo base) |
| Parámetros activos | ~3B por token (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Ternaria (−1, 0, +1) en 1–4 planos por tensor; variantes M (2,949 bits/parámetro), S (2,135), XS (1,946) y root (1,993) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF (requiere fork `Anjielon/llama.cpp`, tag `thor-t-v1`) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido con mezcla de expertos de 35B parámetros totales y aproximadamente 3B activos por token. Sobre ese checkpoint, Thor-T aplica una cuantización ternaria post-entrenamiento: cada peso se aproxima a uno de los tres valores {−1, 0, +1}, codificados en uno a cuatro planos ternarios por tensor. La receta no es una cuantización ternaria ingenua de un solo plano (que en la comparativa rinde solo un 32,23 % del profesor en MMLU), sino una construcción multi-plano con matriz de importancia (imatrix) y una cabeza de predicción multi-token ternaria integrada en cada archivo para acelerar la decodificación.

El proceso se realizó con Fucina, una forja abierta del autor, sobre una AMD Ryzen AI Max+ 395 con 128 GB, y el método completo, junto con todos los números, se documenta en el paper adjunto. Los tres tamaños (M, S, XS) se derivan de un checkpoint root congelado (root.gguf) que también se publica como referencia de investigación. No se detalla en la información disponible el volumen de tokens de entrenamiento del modelo base ni la composición de su dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta zero-shot evaluados con MMLU completo (14.042 preguntas).
- Decodificación especulativa mediante la cabeza MTP ternaria incluida en cada archivo, con ganancias de velocidad medidas en APU y en GPU de portátil.
- Inferencia en Vulkan, CUDA y CPU a través del fork de llama.cpp.
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Despliegue en hardware de gama media: con 8,04–12,19 GiB por archivo, el modelo cabe en una GPU consumer de 8 GB usando `-ncmoe` para derivar parte de los expertos a RAM del sistema, como demuestra la propia model card con una RTX 4060 Laptop.
- Servicio de chat en inglés con latencia ajustada: la cabeza MTP ternaria permite decodificación especulativa integrada, con 39,2–66,1 tokens/s en una RTX 4060 Laptop según la variante, adecuado para asistentes conversacionales de un solo idioma.
- Investigación en cuantización extrema: los archivos root y las recetas de replay (`fucina replay examples/thor/recipe_c.yaml`) permiten reproducir y estudiar el efecto de los planos ternarios y la imatrix sobre la calidad.
- Evaluación comparativa de cuantizaciones: el conjunto Thor-T-bench y los resultados de MMLU permiten contrastar ternario multi-plano frente a Q2_K, Q4_K_M, IQ2_XXS, IQ1_M y TQ1_0 en igualdad de motor.
- Prototipado en APUs y equipos sin GPU dedicada: el motor Vulkan sobre AMD Ryzen AI Max+ 395 alcanza 77,53–95,42 tokens/s según variante, suficiente para demos interactivas locales.
- Fine-tuning o destilación sobre un profesor comprimido: la variante M conserva el 99,34 % del MMLU del Q8_0 con un 35 % de sus bytes, lo que la hace útil como profesor ligero en pipelines de destilación con restricciones de memoria.
- Experimentación con decodificación especulativa: la MTP ternaria incluida permite medir el impacto de draft heads de bajo coste en motores llama.cpp modificados.

## Benchmarks y rendimiento

MMLU completo (14.042 preguntas, zero-shot, puntuado por log-probabilidad) sobre el mismo build Vulkan del motor (commit `4ed3ec488`, AMD Ryzen AI Max+ 395 APU), expresado como porcentaje del profesor Q8_0:

| Archivo | GiB | bits/parámetro | MMLU completo | % del profesor | tokens/s APU (MTP on) | tokens/s RTX 4060 Laptop 8 GB (MTP on) |
|---|---:|---:|---:|---:|---:|---:|
| Profesor Q8_0 | 35,21 | — | 80,59 | 100 | — | — |
| Q4_K_M | 20,36 | — | 80,16 | 99,46 | — | — |
| **M** | 12,19 | 2,949 | **80,06** | **99,34** | 77,53 | 39,2 |
| Q2_K | 12,19 | — | 77,68 | 96,39 | — | — |
| IQ2_XXS | 9,55 | — | 71,76 | 89,03 | — | — |
| **S** | 8,82 | 2,135 | **77,85** | **96,59** | 84,41 | 53,7 |
| root | 8,24 | 1,993 | 74,53 | 92,47 | 87,78 | 61,3 |
| IQ1_M | 8,12 | — | 54,14 | 67,18 | — | — |
| **XS** | 8,04 | 1,946 | **72,29** | **89,70** | 95,42 | 66,1 |
| TQ1_0 naive (un plano) | 7,87 | — | 25,97 | 32,23 | — | — |

Comparaciones pareadas en el mismo motor (McNemar exacto): M frente a Q2_K +2,38 puntos (IC 95 % +1,77 a +2,98; p < 1e-10) y frente a Q4_K_M −0,10 puntos (p = 0,75); S frente a IQ2_XXS +6,09 puntos (p < 1e-10); XS frente a TQ1_0 naive, amplia ventaja (p < 1e-10). El autor advierte que el desarrollo de M y S utilizó el conjunto de test de MMLU, por lo que sus puntuaciones no son estimaciones independientes y los intervalos son nominales.

## Requisitos de hardware

- VRAM estimada: 8,04 GiB (XS), 8,24 GiB (root), 8,82 GiB (S) y 12,19 GiB (M) para los pesos; hay que sumar KV cache y buffers del motor.
- GPU recomendadas: RTX 4060 Laptop de 8 GB funciona con los tres tamaños usando `-ncmoe` (XS 14, S 18, M 22) para derivar parte de los expertos a RAM del sistema; para carga completa en VRAM hacen falta GPUs de 12–16 GB o superiores (RTX 4070/4080, A100, H100).
- Cabe en GPU consumer: sí, en 8 GB con offload parcial de expertos y en 12–16 GB con más margen; también en APUs con memoria unificada como la AMD Ryzen AI Max+ 395 (128 GB).
- Opciones de despliegue: exclusivamente el fork `Anjielon/llama.cpp` con la etiqueta `thor-t-v1` (Vulkan, CUDA, CPU); no carga en llama.cpp upstream todavía. No se documenta soporte para vLLM, TGI u Ollama.
- Rendimiento medido: 77,53–95,42 tokens/s en la APU de referencia y 39,2–66,1 tokens/s en una RTX 4060 Laptop de 8 GB, con MTP activada, greedy y 5 repeticiones (256 tokens por prompt).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU (% del profesor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thor-T-35B-A3B M/S/XS | 35B totales / ~3B activos | no disponible | 99,34 / 96,59 / 89,70 | CC BY 4.0 | GGUF en HF, fork de llama.cpp |
| Q4_K_M del mismo profesor | 35B totales / ~3B activos | no disponible | 99,46 | según modelo base | llama.cpp upstream |
| Q2_K del mismo profesor | 35B totales / ~3B activos | no disponible | 96,39 | según modelo base | llama.cpp upstream |
| IQ2_XXS / IQ1_M del mismo profesor | 35B totales / ~3B activos | no disponible | 89,03 / 67,18 | según modelo base | llama.cpp upstream |

La comparación directa con cuantizaciones estándar del mismo modelo base muestra que M iguala a Q4_K_M con un 60 % de sus bytes y que S supera a IQ2_XXS en 6,09 puntos con menos tamaño. No se dispone de datos frente a otros modelos de 35B de distintos autores en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el tag de idioma es `en` y no se documentan capacidades multilingües.
- Requiere un fork no upstream de llama.cpp (`thor-t-v1`); los archivos no cargan en llama.cpp estándar, lo que complica el despliegue en producción y la integración con otras herramientas.
- Las puntuaciones de M y S se obtuvieron usando el conjunto de test de MMLU durante el desarrollo, por lo que no son estimaciones independientes; los intervalos de confianza y p-valores son nominales y no hay reclamación de equivalencia con Q4_K_M.
- La cuantización ternaria degrada la calidad de forma apreciable en XS (89,70 % del profesor) y de forma severa en la variante naive de un solo plano (32,23 %), lo que evidencia sensibilidad a la receta.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo, toxicidad ni tasas de alucinación en la información disponible.
- Longitud de contexto no disponible, lo que impide planificar cargas de trabajo con ventanas largas.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero conviene verificar la licencia del modelo base Ornith-1.5-35B-A3B antes de desplegar en producción.
- El proceso de cuantización se ejecutó en una única APU doméstica; no hay validación independiente de los resultados publicada en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Anjielon/Thor-T-35B-A3B
- Paper (PDF): https://huggingface.co/Anjielon/Thor-T-35B-A3B/blob/main/Thor-T-35B-A3B-paper.pdf
- Forja Fucina: https://github.com/Anjielon/fucina
- Fork de llama.cpp (rama `thor-t-v1`): https://github.com/Anjielon/llama.cpp/tree/thor-t-v1
- Datos y logs de benchmark: https://huggingface.co/datasets/Anjielon/Thor-T-bench
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B

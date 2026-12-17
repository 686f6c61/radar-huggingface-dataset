# laion/clap2m-audiobox-aesthetics-distilled

## Resumen

`laion/clap2m-audiobox-aesthetics-distilled` es un conjunto de tres cabezales de regresion (MLP y LoRA) publicados por LAION que destilan las puntuaciones esteticas de Meta AudioBox sobre el codificador de audio congelado `laion/clap2-medium-audioxl-s1B` (CLAP2-M, embeddings de 640 dimensiones, 32 kHz NaFlexMel). El modelo predice cuatro ejes en escala 0-10: Production Quality (PQ), Content Enjoyment (CE), Content Usefulness (CU) y Production Complexity (PC).

La relevancia practica es que permite puntuar calidad tecnica y estetica de audio en una sola pasada del codificador CLAP2-M, compartida con el resto de la suite de comprension musical de LAION (subgenero, emociones, arousal/valencia), evitando cargar un segundo encoder tipo WavLM/AudioBox durante curacion de datasets o ranking de rollouts en RLHF/DPO. Los cabezales son muy pequenos (0,80 MB a 6,71 MB en bf16) y el mejor variante alcanza un Spearman medio de 0,9078 en validacion.

No es un modelo generativo ni un LLM: es un regresor de recompensa/estetica para pipeline de audio, con licencia CC-BY-4.0 y libreria `open_clip`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezales MLP sobre encoder CLAP2-M congelado (ViT de 12 bloques); variante LoRA r=64 en `attn.qkv/proj` |
| Parametros totales | 728K (per-axis 4x MLP), 396K (joint-4 MLP), 3,34M (LoRA r=64 + joint-4 MLP) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de audio, no texto) |
| Tipos de cuantizacion | Pesos en bf16; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (modelo de audio, sin idioma) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `.pt` (PyTorch), bf16 |

## Arquitectura y entrenamiento

El modelo no entrena el encoder: parte de `laion/clap2-medium-audioxl-s1B` congelado y anade cabezales ligeros. La variante recomendada (`per_axis_4x_22k_bf16.pt`) usa cuatro MLP independientes con topologia 640 -> 256 -> 64 -> 1, uno por eje (PQ, CE, CU, PC). La variante ultra-compacta (`joint4_22k_bf16.pt`) usa un unico MLP de cuatro salidas 640 -> 512 -> 128 -> 4. La tercera variante aplica LoRA r=64 sobre las capas de atencion de los 12 bloques del ViT mas el MLP joint-4, y se incluye como ablation de reproducibilidad.

El entrenamiento se realizo sobre un split estratificado de 22.000 canciones para las dos variantes congeladas y de 3.000 canciones para la variante LoRA. La conclusion del ablation es que los embeddings congelados de CLAP2-M ya codifican la calidad tecnica del audio con suficiente fuerza como para que escalar datos del MLP congelado (3k -> 22k) supere al ajuste end-to-end con LoRA sobre 3k, manteniendo el reparto de una sola pasada multi-cabeza. Se menciona tambien una calibracion en dos etapas balanceada por buckets para las colas raras de PQ bajo.

## Capacidades

- Regresion de cuatro ejes esteticos en escala 0-10: Production Quality (PQ), Content Enjoyment (CE), Content Usefulness (CU) y Production Complexity (PC).
- Puntuacion de calidad tecnica de audio: deteccion de clipping, mastering apagado, hiss de fondo y artefactos degenerados.
- Funciona como reward model para RLHF/DPO en generacion musical y curacion de datasets.
- Inferencia en una sola pasada del encoder CLAP2-M, compartida con otros cabezales de la suite LAION (subgenero, emociones, arousal/valencia).
- API `predict_from_embeddings(emb_640)` para reutilizar embeddings ya calculados.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Curacion de datasets musicales a gran escala: puntuar lotes de clips con PQ/CE/CU/PC en una sola pasada CLAP2-M a ~600 clips/s en una RTX 3090, filtrando por umbral (por ejemplo PQ < 6,4) antes de entrenar modelos generativos.
- Reward modeling en DPO offline para generacion musical: usar PQ como termino de guarda junto a esteticas condicionadas por subgenero; segun la model card, anadir PQ corrige puntos ciegos de claridad de mezcla (correlacion de -0,159 a +0,065 y Spearman combinado de 0,413 a 0,540).
- Ranking de rollouts en RLHF online: ordenar multiples candidatos generados por un modelo de musica sin cargar un segundo encoder, reduciendo decodificacion y computo GPU.
- Control de calidad en pipelines de produccion musical: detectar automaticamente masters con clipping o compresion excesiva antes de publicacion.
- Filtrado de audio de usuario en plataformas UGC: descartar grabaciones con hiss o artefactos degenerados mediante el umbral ROC-AUC de PQ.
- Investigacion en estetica computacional: replicar el ablation congelado vs LoRA y la calibracion por buckets usando los tres checkpoints publicados.
- Integracion en suites de analisis musical: combinar en una pasada los cuatro ejes con los 497 subgeneros y las 42 emociones del resto de repositorios LAION.

## Benchmarks y rendimiento

| Variante | Mean-4 Spearman | PQ rho | CE rho | CU rho | PC rho | Macro-MAE | PQ<6,4 ROC-AUC | PQ<6,4 PR-AUC |
|---|---|---|---|---|---|---|---|---|
| Per-axis 4x MLP (recomendada) | 0,9078 | 0,9005 | 0,9069 | 0,8809 | 0,9427 | 0,3366 | 0,9428 | 0,7990 |
| Joint-4 MLP (ultra-compacta) | 0,9066 | no disponible | 0,9084 | no disponible | no disponible | no disponible | 0,9438 | no disponible |
| LoRA r=64 + joint-4 MLP | 0,8858 | no disponible | no disponible | no disponible | no disponible | no disponible | 0,9421 | no disponible |

Resultados en validacion (held-out) segun la model card. En la evaluacion hibrida de generos, anadir el termino PQ elevo el Spearman combinado de autenticidad, voces y claridad de 0,413 a 0,540.

## Requisitos de hardware

- VRAM: los cabezales ocupan menos de 7 MB en bf16; el coste dominante es el encoder CLAP2-M congelado, que se carga aparte.
- GPU: la model card reporta ~600 clips/s en una RTX 3090 para la puntuacion multi-cabeza en una sola pasada. Cualquier GPU consumer con suficiente VRAM para CLAP2-M es valida.
- Cabe en GPU consumer: si, incluidas RTX 3090 y similares; no se especifica el minimo exacto de VRAM del encoder.
- Despliegue: carga via `open_clip` (libreria declarada) mas PyTorch para los `.pt`; no se documentan integraciones con vLLM, llama.cpp u Ollama (no aplica a un regresor de audio).
- Latencia y throughput: ~600 clips/s en RTX 3090 segun la model card; latencia individual no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Salidas | Rendimiento | Licencia |
|---|---|---|---|---|---|
| `laion/clap2m-audiobox-aesthetics-distilled` | Cabezales MLP/LoRA sobre CLAP2-M | 396K-3,34M | PQ, CE, CU, PC (0-10) | Mean-4 rho 0,9078 | CC-BY-4.0 |
| `laion/clap2m-497-subgenre-aesthetics` | Cabezales sobre CLAP2-M | 375 MB bf16 (MLP) + LoRA | 497 esteticas condicionadas por subgenero | Mediana val rho 0,700 | CC-BY-4.0 |
| `laion/clap2m-music-emotion40-arousal-valence` | Cabezales sobre CLAP2-M | 7,36 MB (MLP) | 42 emociones + arousal/valencia | Arousal rho 0,852, valencia 0,770 | CC-BY-4.0 |
| Meta AudioBox Aesthetics (original) | Encoder + regresores | No disponible | PQ, CE, CU, PC | No disponible | No disponible |

La ventaja frente a AudioBox original es evitar un segundo encoder en la misma pasada CLAP2-M; frente a los otros repositorios LAION, cubre calidad tecnica general en lugar de autenticidad de subgenero o emociones.

## Limitaciones y advertencias

- Es un regresor de estetica, no un generador: no produce audio ni texto.
- Los ejes PQ, CE, CU y PC son subjetivos y heredan los sesgos del modelo docente Meta AudioBox y del dataset de entrenamiento.
- Riesgo de sobreajuste a dominios musicales presentes en las 22.000 canciones; el rendimiento fuera de distribucion no esta documentado.
- La variante LoRA r=64 rinde peor (rho 0,8858) que las congeladas y solo se incluye por reproducibilidad; no se recomienda como default.
- La calibracion de colas bajas de PQ depende de un procedimiento en dos etapas descrito solo parcialmente en la model card.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; no hay restricciones adicionales documentadas.
- El repo figura con 0 descargas y 0 likes y tamano de repo 0,0 GB en el momento de la consulta; los pesos concretos deben verificarse antes de desplegar.
- No se documentan idiomas, contexto ni cuantizaciones alternativas; no asumir soporte fuera de bf16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/laion/clap2m-audiobox-aesthetics-distilled
- Encoder compartido CLAP2-M: https://huggingface.co/laion/clap2-medium-audioxl-s1B
- Suite 497 subgeneros (esteticas): https://huggingface.co/laion/clap2m-497-subgenre-aesthetics
- Suite 497 subgeneros (clasificador): https://huggingface.co/laion/clap2m-497-subgenre-classifier
- Suite emociones 40 + arousal/valencia: https://huggingface.co/laion/clap2m-music-emotion40-arousal-valence
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/

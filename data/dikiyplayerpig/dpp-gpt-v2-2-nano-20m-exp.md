# dikiyplayerpig/dpp-gpt-V2.2-nano-20m-EXP

## Resumen

dpp-gpt V2.2 nano es un modelo de lenguaje de 21,0 M de parámetros únicos (24,2 M contando el `lm_head` con pesos atados) desarrollado por el usuario de Hugging Face `dikiyplayerpig`. Se trata de un experimento de investigación entrenado desde cero con arquitectura tipo transformer de 14 capas, `d_model` de 384, 6 cabezas de atención y 2 de clave/valor, con FFN SwiGLU de 768 y vocabulario BPE de 8k. El repositorio no contiene un único modelo, sino cinco variantes (control, Muon, Engram, MoE y Looped) entrenadas sobre exactamente la misma mezcla de datos y un presupuesto idéntico de 10.000 millones de tokens en una única RTX 4060, lo que permite comparar el efecto de cada cambio arquitectónico sin variables de confusión.

El modelo resuelve el problema de generar texto conversacional y responder tareas básicas de razonamiento y matemáticas en un tamaño extremadamente reducido, pensado para ejecutarse en hardware de consumo. Su relevancia ahora es metodológica: demuestra que optimizadores como Muon y arquitecturas MoE de mezcla dispersa (`glm4moe`, 32 expertos de 256 con `top-2` más un experto compartido) mejoran de forma medible a un denso equivalente con el mismo presupuesto de cómputo, y que el modelo MoE alcanza 24,11 % de media en su suite de evaluación de 13 tareas con 21,1 M de parámetros activos.

El contexto no está indicado de forma explícita en la información disponible; el tokenizador declarado es BPE de 8k entradas, y el modelo se publica con pesos en `safetensors` y `gguf`, licencia Apache 2.0 y soporte para ruso, inglés y francés.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (metadatos `llama-3`; variantes densa, MoE, Engram y looped). 14 capas, `d_model` 384, 6 cabezas de atención / 2 KV |
| Parametros totales | 24.193.920 (metadatos del Hub, incluye `lm_head` atado); 21,0 M únicos en la variante de control; 38,0 M en Engram; 141,3 M en MoE |
| Parametros activos | 21,1 M en EXP3 MoE (32 expertos de 256 con `top-2` + 1 compartido de 256, capas L1..L13); 13,4 M únicos (16,5 M con `lm_head`) en EXP4 Looped |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `fp32` (SFT), `f16` y `Q8_0` en GGUF |
| Idiomas soportados | ru, en, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (`LlamaForCausalLM`), GGUF (`f16`/`Q8_0`, y `glm4moe` para la variante MoE), checkpoints PyTorch `.pth` solo pesos |

## Arquitectura y entrenamiento

La base es un transformer decoder-only con 14 capas, dimensión de modelo 384, 6 cabezas de consulta y 2 de clave/valor (GQA), FFN SwiGLU de 768 y tokenizador BPE de 8.000 entradas. El presupuesto de preentrenamiento es de exactamente 10.000 millones de tokens en 38.147 pasos sobre una única RTX 4060, con la misma mezcla de datos para las cinco variantes, seguidas de un SFT idéntico de 3.000 pasos con pesos maestros en `fp32`. Los datos de entrenamiento concretos, su composición y si hubo RLHF o DPO no están detallados.

Las innovaciones que se comparan son cuatro: el optimizador Muon aplicado a todas las matrices 2D (EXP1), tablas de n-gramas 2/3 de 65536×64 en las capas L2 y L6 como memoria Engram (EXP2), una mezcla de expertos con 32 expertos de 256 y enrutamiento `top-2` más un experto compartido (EXP3), y una arquitectura looped de 1 capa de entrada, 6 capas centrales ejecutadas dos veces con `loop_emb` y `loop_gate` aprendidos, y 1 capa de salida (EXP4), que mantiene los FLOPs pero reduce un 36 % los parámetros únicos. Muon reduce 0,022 BPB en `avg5` a igual velocidad (73k tok/s), pero muestra menor plasticidad en SFT con tasa de aprendizaje baja; subirla a 0,0012 recupera la calidad de formato manteniendo la ventaja en matemáticas.

## Capacidades

- Generación de texto conversacional con formato ChatML propio (`dpp-gpt`), con modo por defecto `[NOTHINK]` y prefijo `.` para activar el modo `[THINK]` en LM Studio.
- Razonamiento básico y aritmética: la variante MoE obtiene 58,5 % en la tarea `math` tras SFT.
- Evaluación en tareas de comprensión de sentido común y elección múltiple (HellaSwag, ARC-Easy, PIQA, BoolQ) presente en la suite comparativa.
- Soporte multilingüe limitado a ruso, inglés y francés.
- Capacidad de seguir instrucciones medida con IFEval (15,7 % en prompt, 28,1 % en instrucción en la variante MoE).
- Etiquetas `think` para razonamiento explícito, según la model card.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Evaluación comparativa de optimizadores: replicar el protocolo de presupuesto fijo (10B tokens, misma mezcla) para medir Muon frente a AdamW en un entorno de una sola GPU de consumo, usando los checkpoints base y SFT incluidos.
- Investigación de MoE a pequeña escala: estudiar enrutamiento `top-2` con experto compartido en 21,1 M de parámetros activos y 141,3 M totales sin infraestructura de clúster; la variante MoE es la de mejor media de la suite (24,11 %).
- Pruebas de memoria n-grama (Engram): analizar cómo tablas dispersas de 65536×64 en dos capas afectan el BPB y la adaptación a formatos `json` y `mcq` durante el SFT.
- Experimentos de profundidad efectiva con menos pesos: usar la variante Looped (13,4 M únicos, 14 capas efectivas) para estudiar si el cuello de botella a escala 13-21 M es la capacidad de pesos o la profundidad.
- Inferencia local en hardware muy modesto: la variante MoE en GGUF `Q8_0` ocupa 148 MB y corre a 754 tok/s en LM Studio sobre una RTX 4060, útil para prototipar interfaces conversacionales.
- Educación y divulgación: reproducción íntegra del pipeline desde cero (tokenizador 8k, preentrenamiento, SFT en `fp32`) como material docente en cursos de IA open source.
- Generación de texto corto en ruso, inglés y francés con temperatura baja (0,1-0,3) y `repeat penalty` 1,0, tal como recomienda el autor.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (10B tokens de preentrenamiento y 3.000 pasos de SFT en `fp32`):

| Modelo | BPB avg5 ↓ | BPB avg9 ↓ | HellaSwag | ARC-Easy | PIQA | BoolQ | math Base | math SFT | suite (12) | Avg (13) | IFEval (p / i) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| EXP3 MoE (Muon) | 0,862 | 0,834 | 28,97 | 37,46 | 60,23 | 61,96 | — | 58,5 % | 21,25 % | 24,11 % | 15,7 / 28,1 |
| EXP2 Engram (Muon) | 0,950 | 0,931 | — | — | — | — | 49,0 % | 46,9 % | 14,14 % | 16,66 % | — |
| EXP1 Muon | 0,975 | 0,961 | — | — | — | — | 40,8 % | 37,3 % | 15,97 % | 17,62 % | — |
| nano 2.2 (control, AdamW) | 0,997 | 0,983 | 27,85 | 33,04 | 57,45 | 38,04 | 34,6 % | 28,2 % | 16,81 % | 17,69 % | 13,5 / 27,1 |
| EXP4 Looped (AdamW) | 1,043 | 1,038 | 27,55 | 31,36 | 56,09 | 39,54 | 29,0 % | 24,6 % | 12,85 % | 13,75 % | — |
| Ref: 2.2 flash 140M (34B) | 0,903 | 0,877 | 27,50 | 35,94 | 58,22 | 56,57 | 57,6 % | 50,9 % | 19,61 % | 22,02 % | 13,1 / 23,6 |

Las marcas «—» indican valores no publicados. El modelo de referencia `2.2 flash 140M` se entrenó con 34B tokens, 3,4 veces el presupuesto de estas variantes.

## Requisitos de hardware

- VRAM estimada: la variante de control de 21 M en `f16` ronda los 45-50 MB de pesos; el GGUF `Q8_0` de la variante MoE ocupa 148 MB, según la model card.
- GPU recomendadas: el autor entrenó y evaluó en una RTX 4060; cualquier GPU consumer con 4 GB o más puede ejecutar los pesos en `f16` o `Q8_0` sin cuantización adicional.
- Cabe en GPU de consumo y en CPU; el GGUF está preparado para LM Studio.
- Opciones de despliegue: LM Studio con GGUF (`f16`/`Q8_0`, formato `glm4moe` para la variante MoE), `transformers` con los `safetensors` (`LlamaForCausalLM`) y checkpoints `.pth` para PyTorch. No se documentan recetas de vLLM, TGI, llama.cpp u Ollama concretas.
- Rendimiento: 73k tok/s de entrenamiento en RTX 4060 para las variantes densas, 67k tok/s para Engram y 30k tok/s para MoE; en inferencia, 754 tok/s con el GGUF `Q8_0` de MoE en LM Studio. La latencia no está publicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dpp-gpt V2.2 nano EXP3 MoE | 21,1 M activos / 141,3 M totales | no disponible | Avg (13) 24,11 %; math SFT 58,5 % | Apache 2.0 | Hugging Face, GGUF y `.pth` |
| dpp-gpt V2.2 nano (control) | 21,0 M | no disponible | Avg (13) 17,69 %; math SFT 28,2 % | Apache 2.0 | Hugging Face, GGUF y `.pth` |
| dpp-gpt 2.2 flash 140M | 140 M | no disponible | Avg (13) 22,02 %; math SFT 50,9 % (34B tokens) | no disponible en la información | Referencia citada por el autor |
| dpp-gpt 2.2 Pro 260M | 260 M | no disponible | Avg 24,22 % según la model card | no disponible en la información | Referencia citada por el autor |

## Limitaciones y advertencias

- Escala muy reducida (21 M de parámetros activos): la calidad conversacional y el seguimiento de instrucciones son bajos (IFEval 15,7 % en prompt y 28,1 % en instrucción en el mejor caso).
- Riesgo alto de alucinación y de incoherencia en respuestas largas; el contexto máximo no está documentado, por lo que no se debe asumir una ventana amplia.
- El soporte multilingüe se limita a ruso, inglés y francés según los metadatos; no hay evaluación por idioma publicada.
- La variante EXP2 Engram muestra peor adaptación de sus tablas dispersas a formatos `json` y `mcq` durante el SFT, y congelarlas empeora el SFT en 1,1 puntos.
- La variante EXP4 Looped es la peor en todas las métricas: reducir pesos únicos a 13-21 M perjudica el rendimiento, lo que sugiere que la capacidad de pesos es el cuello de botella.
- Los resultados de benchmarks provienen únicamente del autor, con 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo es un experimento de investigación sin garantías de robustez en producción.
- Recomendaciones del autor: temperatura 0,1-0,3 y `repeat penalty` 1,0; el formato de prompt es ChatML propio, no el estándar de otros modelos.

## Enlaces

- Hugging Face: https://huggingface.co/dikiyplayerpig/dpp-gpt-V2.2-nano-20m-EXP
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.

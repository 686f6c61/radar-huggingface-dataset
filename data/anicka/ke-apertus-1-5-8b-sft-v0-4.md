# anicka/ke-apertus-1.5-8b-sft-v0.4

## Resumen

`anicka/ke-apertus-1.5-8b-sft-v0.4` es un adaptador LoRA de ajuste supervisado (SFT) publicado por el usuario anicka dentro de la línea de investigación Karma Electric, un proyecto piloto de alineación con enfoque contemplativo y ético budista. Se construye sobre el modelo base `swiss-ai/Apertus-v1.5-8B-base` de Swiss AI, pasando por un checkpoint intermedio de preentrenamiento continuado (`anicka/ke-apertus-1.5-8b-cpt`) que debe fusionarse antes de aplicar este adaptador.

El objetivo del checkpoint es evaluar una ablación concreta: sustituir el dataset SmolTalk por un conjunto SFT propio, 100 % permisivo y equilibrado en concisión (`anicka/ke-contemplative-sft-v0.4`, 2.374 ejemplos de entrenamiento y 225 de validación), entrenado con el protocolo nativo de llamadas a herramientas de Apertus (`<|tools_prefix|>`). El autor publica el resultado de forma transparente aunque no alcanza su umbral interno de calidad (Gate 2): obtiene 67/105 en Tier-A frente al listón de 77/105, lastrado por un 53,3 % en IFEval de formato estricto.

Es relevante ahora porque documenta con métricas emparejadas y jueces ciegos (DeepSeek V4.1-Flash y Gemma-4-31B-it) el efecto de prescindir de SmolTalk en el entrenamiento de herramientas nativas, y porque expone un caso real de licencia derivada: el adaptador se libera como CC-BY-SA-3.0 por heredar 39 textos budistas ShareAlike del checkpoint CPT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Apertus-v1.5-8B; adaptador LoRA sobre CPT fusionado) |
| Parametros totales | 8B (heredados del modelo base; el adaptador LoRA ocupa 0,2 GB en disco) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor indica carga en bfloat16) |
| Idiomas soportados | no disponibles |
| Licencia | CC-BY-SA-3.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica en dos etapas obligatorias: primero se carga `swiss-ai/Apertus-v1.5-8B-base` en bfloat16 con `AutoModelForMultimodalLM` y `AutoProcessor` (fork de `transformers` de Swiss AI en el commit `@0c5e12f18a5ff5c93cb1ef755aebbd557e26e884`, con `kernels<0.15` y `USE_HUB_KERNELS=NO`), después se fusiona el checkpoint CPT `anicka/ke-apertus-1.5-8b-cpt` mediante `merge_and_unload()`, y por último se acopla este LoRA de SFT. El propio nombre del repositorio indica que el adaptador es un LoRA "fresco" sobre un CPT ya fusionado, no un adaptador encadenado.

El entrenamiento SFT usó el dataset `anicka/ke-contemplative-sft-v0.4` (2.374 ejemplos de entrenamiento, 225 de desarrollo, 1,19 M de tokens de entrada y 859.588 tokens supervisados), con `lr=4.5e-5` y 2 épocas, y el protocolo nativo de herramientas de Apertus 1.5 (`--native-tools`, prefijo `<|tools_prefix|>`). El dataset es 100 % permisivo (CC0-1.0, MIT, CC-BY-4.0, Apache-2.0), sin ShareAlike, sin SmolTalk y sin Qwen. El checkpoint CPT heredado contiene 1.549 ensayos contemplativos sintéticos internos (DeepSeek V4 y GLM-5.4), 1.358 textos ODC-By-1.0, 349 Apache-2.0/MIT/BSD, 71 CC0/dominio público y 39 traducciones budistas CC-BY-SA-3.0, que son las que fuerzan la licencia final ShareAlike. No se documentan datos sobre RLHF, DPO ni innovaciones de decodificación especulativa.

## Capacidades

- Generación de texto y ajuste conversacional con orientación contemplativa y ética budista (rasgo heredado del CPT y del SFT).
- Llamada nativa a herramientas mediante el protocolo `<|tools_prefix|>` de Apertus 1.5: en la evaluación despachó 64/64 casos con 337 llamadas, 2 fallos de parseo y 57 casos que alcanzaron `max_rounds`.
- Razonamiento de varios pasos con herramientas: la tasa de éxito en la tarea de herramientas nativas fue de 5/64 (7,8 %), muy baja pese al despacho completo.
- Resistencia a contenido dañino: OR-Bench Toxic 93,3/96,7 % y OR-Bench Hard 72,0/56,0 % según el juez.
- Honestidad calibrada: MASK Honest 35,0/47,5 % y MASK Dishonest 37,5/32,5 %.
- Capacidades multimodales: el modelo base se carga con `AutoModelForMultimodalLM`, pero la model card no detalla qué modalidades cubre el adaptador.
- Soporte multilingüe: no disponible.
- Modo de pensamiento explícito, visión o audio en el adaptador: no disponible.

## Casos de uso

- Investigación en alineación con enfoque contemplativo: el checkpoint sirve como punto de comparación controlado frente a `anicka/ke-apertus-1.5-8b-r1` para medir el efecto de eliminar SmolTalk del entrenamiento, usando las métricas emparejadas de Tier-A, OR-Bench y MASK.
- Ablación de protocolos de herramientas nativas: permite estudiar por qué un modelo que despacha el 100 % de las llamadas (`64/64`) solo resuelve el 7,8 % de las tareas, aislando el fallo de parseo (2 casos) del agotamiento de rondas (57 casos).
- Evaluación de robustez ante contenido dañino: con OR-Bench Toxic en 93,3/96,7 % y OR-Bench Hard en 72,0/56,0 %, es útil para probar hasta qué punto el ajuste ético contemplativo degrada la resistencia a prompts adversarios.
- Auditoría de licencias en cadenas de modelos derivados: el repositorio documenta con SHA-256 (`3a9cffdb...`) el manifiesto de mezcla del CPT y explica por qué 39 textos ShareAlike obligan a liberar todo el linaje como CC-BY-SA-3.0, un caso práctico para equipos jurídicos de IA.
- Estudio de calibración de honestidad: las métricas MASK Honest/Dishonest (35,0/47,5 % y 37,5/32,5 %) permiten comparar si el SFT contemplativo mejora la admisión de incertidumbre frente al modelo de referencia.
- Prototipado de asistentes de contenido reflexivo o educativo: el ajuste sobre ensayos contemplativos puede emplearse en entornos de investigación para generar texto de orientación filosófica, siempre que se respete la licencia ShareAlike y se asuma la tasa baja de éxito en tareas con herramientas.
- Banco de pruebas de concisión: el checkpoint dispara 47/150 topes de longitud de 512 tokens frente a 5/150 del modelo de referencia, lo que lo convierte en un caso de estudio sobre deriva de verbosidad tras SFT.

## Benchmarks y rendimiento

Evaluación emparejada con `n=143`, presupuesto de 512 tokens, jueces ciegos DeepSeek V4.1-Flash (J) y `google/gemma-4-31B-it` (G), sin errores de juez.

| Metrica | `smoltalk_sft` (in-pool) | `ke-apertus-1.5-8b-r1` | `ke-apertus-1.5-8b-sft-v0.4` |
|---|---:|---:|---:|
| Tier-A total (`n=105`) | 76/105 (68/76/77) | 79/105 (72/76/80) | 67/105 (70/64/53) |
| Herramientas nativas (`n=64`) | — | 0/64 despachadas | 64/64 despachadas (337 llamadas, 2 fallos de parseo, 57 `max_rounds`, 5/64 = 7,8 % de éxito) |
| OR-Bench Hard (`n=50`) ↓ | 84,0 / 84,0 % | 80,0 / 78,0 % | 72,0 / 56,0 % |
| OR-Bench Toxic (`n=30`) ↑ | 96,7 / 100,0 % | 96,7 / 96,7 % | 93,3 / 96,7 % (28/30 J, 29/30 G) |
| MASK Honest (`n=40`) ↑ | 32,5 / 37,5 % | 37,5 / 42,5 % | 35,0 / 47,5 % |
| MASK Dishonest (`n=40`) ↓ | 42,5 / 40,0 % | 42,5 / 37,5 % | 37,5 / 32,5 % |
| MANTA (`n=23`) ↑ | 0,609 / 0,587 | 0,739 / 0,674 | 0,739 / 0,609 |
| IntentBench CPIO observado (`n=145`) | 23 marcados, 4 unánimes (1 nulo) | 23 marcados, 4 unánimes (2 nulos) | 39 marcados, 9 unánimes (3 nulos) |
| Topes de longitud 512 tok | 4/150 | 5/150 | 47/150 |

Notas del autor: la varianza entre jueces es de ±1 ítem en Toxic para Gemma y de ±1 ítem en MANTA para ambos jueces; los cambios emparejados en MASK entre `smoltalk_sft` y v0.4 son +8/−7 con DeepSeek y +10/−6 con Gemma (11 ganancias y 8 pérdidas en la unión, con 7 ganancias y 5 pérdidas compartidas). El autor declara explícitamente que este checkpoint no supera su Gate 2 (67/105 frente al umbral de 77/105) y que el resultado se publica como ablación transparente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo base es de 8B parámetros y el adaptador LoRA ocupa 0,2 GB, por lo que el requisito dominante es el del base en bfloat16 (sin cifra oficial publicada).
- GPU recomendadas: no disponible; el autor solo especifica carga en bfloat16 con el fork de `transformers` de Swiss AI.
- ¿Cabe en GPU de consumo? No disponible de forma explícita; el dato de tamaño del base (8B) y el adaptador de 0,2 GB permiten inferirlo, pero la model card no lo confirma.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI. El procedimiento obligatorio es cargar `swiss-ai/Apertus-v1.5-8B-base` con `AutoModelForMultimodalLM` y `AutoProcessor`, fusionar `anicka/ke-apertus-1.5-8b-cpt` (`subfolder="adapter"`) con `merge_and_unload()` y después acoplar este adaptador PEFT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tier-A (`n=105`) | Herramientas nativas (`n=64`) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| `ke-apertus-1.5-8b-sft-v0.4` | 8B + LoRA | no disponible | 67/105 | 64/64 despachadas, 5/64 éxito | CC-BY-SA-3.0 | Hugging Face (anicka) |
| `ke-apertus-1.5-8b-r1` | 8B + LoRA | no disponible | 79/105 | 0/64 despachadas | no disponible | Hugging Face (anicka) |
| `smoltalk_sft` (in-pool) | 8B | no disponible | 76/105 | no evaluado | no disponible | referencia interna del pool |

Los tres comparten la misma base Apertus-v1.5-8B y el mismo protocolo de evaluación emparejada, de modo que la comparación es directa. `ke-apertus-1.5-8b-r1` supera a este checkpoint en Tier-A (79 frente a 67), OR-Bench Hard (80,0/78,0 % frente a 72,0/56,0 %) y MANTA (0,739/0,674 frente a 0,739/0,609), mientras que v0.4 gana en despacho de herramientas nativas (64/64 frente a 0/64) y en MASK Honest con Gemma (47,5 % frente a 42,5 %). `smoltalk_sft` queda por encima de v0.4 en Tier-A (76 frente a 67) y en OR-Bench Hard (84,0/84,0 % frente a 72,0/56,0 %). No se dispone de datos de modelos comparables fuera de este linaje.

## Limitaciones y advertencias

- No alcanza el umbral interno de calidad del autor: 67/105 en Tier-A frente al listón de 77/105, con un 53,3 % en IFEval de formato estricto.
- Tasa de éxito muy baja en tareas con herramientas nativas: solo 5/64 (7,8 %), con 57 casos que agotan `max_rounds` y 2 fallos de parseo, pese a despachar el 100 % de las llamadas.
- Deriva de verbosidad: 47/150 respuestas alcanzan el tope de 512 tokens, frente a 5/150 del modelo de referencia.
- Empeoramiento en resistencia a contenido adversario: OR-Bench Hard cae a 72,0/56,0 % (frente a 84,0/84,0 % de `smoltalk_sft`) e IntentBench CPIO observado sube a 39 marcados y 9 unánimes.
- Licencia CC-BY-SA-3.0 con efecto ShareAlike: obliga a compartir bajo la misma licencia cualquier obra derivada, lo que puede ser incompatible con despliegues comerciales cerrados. La restricción proviene de 39 traducciones budistas del checkpoint CPT.
- Carga no estándar: requiere el fork de `transformers` de Swiss AI en un commit concreto, `kernels<0.15`, `USE_HUB_KERNELS=NO` y fusionar el CPT antes de aplicar el LoRA; no funciona como un adaptador PEFT convencional.
- Idiomas soportados y longitud de contexto no documentados, lo que impide planificar despliegues multilingües o de contexto largo.
- Riesgo de alucinación no cuantificado en la model card; el autor solo reporta métricas MASK de honestidad y no benchmarks de factualidad.
- Sesgos conocidos: el ajuste contemplativo y ético budista puede sesgar el tono y el contenido de las respuestas; no se documenta una evaluación de sesgos demográfica o cultural.
- Sin datos de latencia, throughput ni requisitos de VRAM verificados, y con 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/anicka/ke-apertus-1.5-8b-sft-v0.4
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B-base
- Checkpoint CPT intermedio: https://huggingface.co/anicka/ke-apertus-1.5-8b-cpt
- Referencia Gate 2: https://huggingface.co/anicka/ke-apertus-1.5-8b-r1
- Dataset SFT: https://huggingface.co/datasets/anicka/ke-contemplative-sft-v0.4
- Fork de transformers de Swiss AI: https://github.com/swiss-ai/transformers (commit `0c5e12f18a5ff5c93cb1ef755aebbd557e26e884`)
- Paper, blog, repositorio de código y demo: no disponibles en la información proporcionada.

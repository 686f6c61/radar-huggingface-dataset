# MATLOWAI/platokey-qwen4-35b-to-h3

## Resumen

PlatoKey (`Qwen4-35B → H3`) es un adaptador de proyección publicado por MATLOWAI que permite reutilizar un `Qwen4-35B-A3B` ya cargado en memoria como codificador de texto para el modelo de generación de vídeo `MiniMax-H3`, eliminando la dependencia de un codificador externo independiente de 17,45 GiB (`Qwen3-VL-32B`). En lugar de entrenar un nuevo encoder, el proyecto entrena pesos de puente que proyectan las activaciones congeladas del modelo base hacia el manifold de condicionamiento de la capa 50 del DiT de MiniMax-H3. La versión recomendada, `PlatoKey-VL v4`, ocupa 84,59 MB en BF16 (211 veces menos que el encoder sustituido) e incluye un puente visual y un paso de refinado de las claves y valores (H3-KV) de 4,91 MB.

El modelo se apoya en la arquitectura MoE de Qwen4-35B-A3B y en su ViT nativo de 27 capas, y su entrenamiento emplea una métrica pullback riemanniana sobre el Jacobiano del DiT, además de un rebalanceo de dominio orientado a arte estilizado. No actualiza ningún peso ni del modelo base ni del DiT de MiniMax-H3.

Es relevante porque ataca un cuello de botella de memoria muy concreto en pipelines de vídeo generativo multimodal: mantener simultáneamente dos encoders de decenas de miles de millones de parámetros. Es un proyecto de investigación en estado alpha (`v0.4-alpha`), con muy poca adopción pública (52 descargas, 0 likes) y documentación limitada a la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de proyección sobre transformer MoE (Qwen4-35B-A3B) hacia el DiT de MiniMax-H3; incluye puente visual sobre ViT de 27 capas y refinado H3-KV |
| Parametros totales | No disponible para el adaptador (pesos de 84,59 MB en BF16); el modelo base `Qwen/Qwen4-35B-A3B` declara 35B en el identificador |
| Parametros activos | No disponible (el base es A3B, es decir, MoE con 3B activos segun su nomenclatura, no confirmado en la informacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (la model card menciona tambien MIT para componentes) |
| Formato de pesos | safetensors (repo de 0,2 GB) |

## Arquitectura y entrenamiento

PlatoKey es un puente de proyección: toma activaciones de capas concretas del `Qwen4-35B-A3B` congelado (capas de texto [10, 19, 27, 34, 38, 39]) y las mapea al manifold de condicionamiento de la capa 50 del DiT de MiniMax-H3, que tiene dimensión 5120. La variante multimodal añade una ruta visual: envía cuatro profundidades del ViT nativo (capas 20, 23, 25 y 26) más las capas 19 y 34 con normalización RMSNorm y posición 2D al puente visual (21,86 MB), aplica un paso de refinado H3-KV (4,91 MB) y una residua multimodal de sufijo post-`vision_end` (7,54 MB). El núcleo de texto puro (50,28 MB) se mantiene con un delta nulo respecto a la versión congelada.

El entrenamiento se describe como una métrica de pullback riemanniana sobre el DiT (`g_c = J_D(c)^T J_D(c)`), combinada con rebalanceo de dominio para arte estilizado y un pase de autocorrección de un paso sobre las claves y valores del DiT. No se indican cifras de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. Se declara explícitamente que no hay actualizaciones de pesos ni en Qwen4-35B ni en MiniMax-H3.

## Capacidades

- Proyección de representaciones de texto de Qwen4-35B-A3B al espacio de condicionamiento de MiniMax-H3 para generar vídeo.
- Proyección visual de un ViT nativo de 27 capas (variante `PlatoKey-VL`), con soporte de `Ref2VA` (referencia a vídeo y audio) en un único archivo de 84,59 MB.
- Generación de audio hablado sincronizado en el pipeline de salida (la model card reporta 12/12 y 13/13 de coincidencia literal en el dialogo de prueba `p302`).
- Previsualización temprana del paso 4 de 20 en el muestreo del DiT sin pasadas adicionales del DiT.
- Sondeo de calidad en vivo (`TAEH3` Step-4/20) mediante una rebanada de 8,73 ms más el ViT de Qwen4 de 19,33 ms (28,06 ms en total), con un ahorro declarado de 5,0x en cómputo y 12/12 (AUROC 1,000).
- Integración con nodos de ComfyUI-MAINodes v4 (`MAINodes_H3SurgicalRetake`) dentro del proyecto KVDeck.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni multilingüismo; el adaptador es un puente de condicionamiento, no un modelo conversacional.

## Casos de uso

- Generación de vídeo con diálogo hablado sincronizado: el puente condiciona el DiT de MiniMax-H3 a partir de un prompt de texto y produce vídeo de 864x480 x 141 fotogramas en 20 pasos junto con audio hablado, con coincidencia literal del guion en las pruebas del autor.
- Pipelines de vídeo en GPU con memoria limitada: al evitar cargar un encoder de 17,45 GiB, se liberan decenas de gibas de VRAM en el mismo nodo de inferencia, lo que permite encajar el DiT y el codificador en una sola GPU.
- Servicios que ya tienen Qwen4-35B-A3B desplegado: un backend de chat o de razonamiento puede reutilizar el mismo proceso y el mismo conjunto de pesos como codificador de su generación de vídeo, sin un segundo modelo grande.
- Retoques quirúrgicos sobre tomas generadas (`H3SurgicalRetake` en ComfyUI-MAINodes v4): se recondiciona una toma existente con nuevas instrucciones de texto o imagen de referencia sin regenerar desde cero.
- Investigación en destilación de codificadores: el repositorio sirve como referencia reproducible para estudiar si las representaciones de un LLM MoE congelado contienen la información que necesita el DiT de un modelo de difusión.
- Evaluación rápida de calidad antes de generar la secuencia completa: la sonda Step-4/20 y el sondeo del paso 4 permiten descartar prompts defectuosos en 28 ms por sondeo en lugar de ejecutar 20 pasos de DiT completos.
- Evaluación comparativa de fidelidad visual frente a un encoder nativo ya entrenado: la model card proporciona métricas reproducibles de DINOv2, CLIP, MSE de píxel y SSIM sobre sujetos no vistos.

## Benchmarks y rendimiento

Los datos publicados corresponden a métricas de calidad del condicionamiento sobre tres pruebas `Ref2VA` (864x480 x 141 fotogramas, 20 pasos), comparando la referencia nativa de 17,45 GiB, `PlatoKey-VL v3` y `PlatoKey-VL v4`. No hay resultados de benchmarks estandarizados como MMLU o HumanEval.

| Prueba | Metrica | Nativa 32B | PlatoKey-VL v4 |
|---|---|---|---|
| Archmage Penguin Observatory | DINOv2 vs Native | 0,6466 (v3) | 0,8344 (+18,78 pts) |
| Archmage Penguin Observatory | CLIP vs Ref | 0,7886 | 0,7939 |
| Archmage Penguin Observatory | Dialogo `p302` literal | — | 12/12 |
| Botanical Greenhouse (sujeto no visto) | DINOv2 vs Ref | 0,5909 | 0,6089 (+5,08 pts) |
| Botanical Greenhouse | SSIM | — | 0,290 (v3: 0,276) |
| Red Fox Explorer Study (sujeto no visto) | DINOv2 | — | 0,9368 |
| Red Fox Explorer Study | MSE de píxel vs nativa | linea base | -35,8% |
| Red Fox Explorer Study | Dialogo `p302` literal | — | 13/13 |
| Sonda `TAEH3` Step-4/20 | Aciertos (AUROC) | — | 12/12 (1,000) |

Además se declara una reducción del 17,1% en el MSE de (K_text, V_text) del DiT congelado y una reducción adicional del 6,0% al 7,0% del MSE de píxel frente a la referencia nativa en dos de las tres pruebas.

## Requisitos de hardware

- El adaptador en sí ocupa 84,59 MB en BF16 (50,28 MB en la versión de texto puro), por lo que su coste de VRAM es despreciable.
- Requiere tener cargado el `Qwen4-35B-A3B` (35B de parámetros totales, MoE) y también el DiT de `MiniMax-H3`, de ahí que el ahorro de los 17,45 GiB del encoder sea el factor determinante de la huella total.
- No se ofrecen cifras oficiales de VRAM para el pipeline completo; esta depende del DiT de MiniMax-H3 y de la cuantización elegida para el base, datos no disponibles en la información proporcionada.
- No se especifican GPU recomendadas ni si cabe en GPU de consumo.
- Integración documentada: ComfyUI mediante ComfyUI-MAINodes v4 (rama `kvdeck-text-bricks`) y el repositorio `matlowai/KVDeck` en el commit `a2a6e9f`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que en principio no aplican a un adaptador de condicionamiento de difusión.
- Tiempos declarados: 8,73 ms para la rebanada `TAEH3` de 5 filas y 19,33 ms para el ViT de Qwen4, es decir, 28,06 ms por sondeo en el paso 4/20.

## Comparativa con modelos similares

No se conocen porcentajes, pesos ni repositorios comparables publicados en la información disponible: la propuesta de reutilizar un LLM MoE congelado como codificador de texto de un DiT de vídeo no tiene una alternativa directa documentada. Como referencias funcionales de la misma tarea:

| Referencia | Encoder de texto | Tamano del encoder | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pipeline nativo de MiniMax-H3 | `Qwen3-VL-32B` | 17,45 GiB | no disponible | integrado en MiniMax-H3 |
| PlatoKey (texto puro) | `Qwen4-35B-A3B` congelado + puente | 50,28 MB de puente | Apache-2.0 | HF `MATLOWAI/platokey-qwen4-35b-to-h3` |
| PlatoKey-VL v4 | `Qwen4-35B-A3B` + ViT nativo + puente | 84,59 MB de puente | Apache-2.0 | HF `MATLOWAI/platokey-qwen4-35b-to-h3` |
| PlatoEar (`MOSS-0.6B → Qwen4-35B`) | alternativa para la ruta de audio | 52 MB de puente | no disponible | HF `MATLOWAI/platoear-moss-to-qwen4-35b` |

## Limitaciones y advertencias

- Estado `v0.4-alpha` de investigación: los pesos y las interfaces pueden cambiar sin aviso.
- Adopción muy limitada: 52 descargas y 0 likes en el momento de la ficha; no hay validación independiente de los resultados declarados.
- Todas las métricas proceden del propio autor; no hay evaluaciones de terceros ni comparaciones con pipelines ajenos.
- La model card reconoce defectos de pronunciación menores en el audio generado (por ejemplo, la vocal de una palabra en la prueba del invernadero).
- No se documentan sesgos, idiomas soportados ni comportamiento frente a prompts fuera de dominio; las pruebas usan arte estilizado y sujetos concretos.
- Riesgo de alucinación en el contenido generado: el modelo produce vídeo y voz, no texto verificable, por lo que las salidas deben revisarse en cualquier uso publicado.
- Restricciones de licencia: el adaptador es Apache-2.0 y se menciona también MIT, pero los modelos dependientes (`Qwen4-35B-A3B` y `MiniMax-H3`) tienen sus propias condiciones que deben verificarse antes de uso comercial.
- El adaptador no funciona de forma aislada: exige el modelo base exacto `Qwen/Qwen4-35B-A3B` y la versión compatible de MiniMax-H3.
- No hay contexto multilenguaje, tool calling ni soporte de agentes; su aplicación es exclusivamente de condicionamiento multimodal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MATLOWAI/platokey-qwen4-35b-to-h3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo relacionado PlatoEar: https://huggingface.co/MATLOWAI/platoear-moss-to-qwen4-35b
- Nodos ComfyUI (modelo): https://huggingface.co/MATLOWAI/kvdeck-world-memory-mainodes
- Repositorio ComfyUI-MAINodes: https://github.com/matlowai/ComfyUI-MAINodes/tree/kvdeck-text-bricks
- Repositorio KVDeck: https://github.com/matlowai/KVDeck
- Vídeo de prueba 1: https://huggingface.co/MATLOWAI/platokey-qwen4-35b-to-h3/resolve/main/assets/prompt1_observatory_native_v3_v4_1x3_discord20mb.mp4
- Vídeo de prueba 2: https://huggingface.co/MATLOWAI/platokey-qwen4-35b-to-h3/resolve/main/assets/prompt2_greenhouse_native_v3_v4_1x3_discord20mb.mp4
- Vídeo de prueba 3: https://huggingface.co/MATLOWAI/platokey-qwen4-35b-to-h3/resolve/main/assets/prompt3_fox_study_native_v3_v4_1x3_discord20mb.mp4

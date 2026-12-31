# Multiqueue/Choir-1.15b-XT

## Resumen

Choir-1.15b-XT es un modelo de lenguaje de 1.150 millones de parametros desarrollado por Multiqueue, presentado como la continuacion "Xeno-Trained" del checkpoint base `Multiqueue/choir-1.15b`. Su arquitectura es un Toroidal Multi-Strand Transformer: un tronco recurrente compartido de 520,2M de parametros con cuatro pasadas sobre el mismo bloque (Toroid Trunk) mas un overlay de 625,0M de parametros con nueve expertos SwiGLU ("Nine-Muse") comunicados mediante `MuseLink` de rango 512 y enrutados con `MuseMerge`.

Su relevancia radica en el metodo de entrenamiento, no en el tamano: en lugar de preentrenamiento continuado a ciegas o ajuste sobre plantillas de benchmark, se uso un Sparse Autoencoder (SAE) Top-K de `Qwen 4 35B-A3B` (capa 29, 16K, Top-48) como brujula representacional externa para auditar que circuitos conceptuales le faltaban al modelo base, y se destilo en linea con logits completos del vocabulario de `SmolLM2-1.7B` (vocabulario BPE identico de 49.152 tokens). Todo el entrenamiento se realizo localmente en una unica RTX 4090.

El modelo esta orientado a investigacion de interpretabilidad mecanica y a evaluacion de arquitecturas multi-experto con enrutado propio, con licencia Apache 2.0 y solo idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Toroidal Multi-Strand Transformer (tronco recurrente de 4 pasadas + overlay Nine-Muse SwiGLU con `MuseLink` rango 512 y `MuseMerge`) |
| Parametros totales | 1.145,2M (520,2M tronco compartido + 625,0M overlay) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors` y `overlay.safetensors`) |
| Tokenizador | BPE de 49.152 tokens (identico al de SmolLM2) |
| Tamano del repo | 2,3 GB |
| Modelo base | `Multiqueue/choir-1.15b` |

## Arquitectura y entrenamiento

La arquitectura combina un tronco recurrente de 520,2M de parametros que se aplica cuatro veces sobre la misma representacion (Toroid Trunk) con un overlay de nueve expertos SwiGLU que suman 625,0M de parametros. Los expertos se comunican entre si mediante `MuseLink v2`, una conexion de rango 512, y el enrutado se resuelve con `MuseMerge`, con anclaje de gauge. El modelo base se entreno con 11,4B de tokens; el checkpoint XT es una continuacion de ese base.

El entrenamiento XT se articula en tres mecanismos. Primero, una auditoria con SAE Top-K de `Qwen 4 35B-A3B` (capa 29, 16K, Top-48) sobre los 14.438 circuitos activos del SAE frente a `Choir-1.15B-Base`, para identificar los circuitos no representados (r < 0,25 en validacion retenida). Segundo, un curriculum de prosa pura con deduplicacion de 8-gramas frente a 1.262.104 shingles de 12 benchmarks y del corpus de auditoria, sin plantillas de opcion multiple ni formatos pregunta/respuesta, procedente de `cosmopedia-v2`, `fineweb-edu-dedup`, `finemath-4plus`, `wikimedia/wikipedia`, `gutenberg` y `stack_smol`, priorizado con un surrogate BGE-small que predice densidad de circuitos no vocalizados. Tercero, destilacion en linea de probabilidades completas del vocabulario de `SmolLM2-1.7B` con annealing de temperatura (T: 1,50 -> 1,00) y peso de entropia cruzada creciente (CE: 0,15 -> 0,35). Segun el autor, la destilacion de logits de vocabulario exacto cerro 8,0 veces mas circuitos no vocalizados del SAE de `Qwen 4` por token que la entropia cruzada 1-hot.

El cuarto componente es el entrenamiento especializado por experto con enrutado propio: cada pasaje se asigna via `MuseMerge` a nueve shards tematicos (Urania para matematicas y fisica, Terpsichore para codigo y sistemas, Clio para historia, Wikipedia y literatura, entre otros) y se entrena sin `KL_trunk`. La similitud coseno entre pesos de pares de expertos se mantuvo en -0,00002 mientras el enrutado se agudizaba respecto al base.

## Capacidades

- Generacion de texto en ingles con el tokenizador BPE de 49.152 tokens de SmolLM2.
- Razonamiento de sentido comun y conocimiento general a escala de 1.15B (PIQA 69,8%, WinoGrande 58,0%, HellaSwag 43,6% en el tronco).
- Matematicas basicas y fluencia matematica (BPB de 0,6002 en `val_finemath`, sin degradacion significativa frente al base).
- Codigo: el experto Terpsichore se autoasigna codigo y sistemas durante el entrenamiento; no hay benchmarks de codigo publicados.
- Enrutado tematico por experto: Urania alcanza 57,2% de acierto de enrutado en matematicas con H/ln9 de 0,664, frente a 51,3% del base.
- Formato invariable: BoolQ con 59,6% en formato estandar y 59,4% en formato True/False (diferencia de 0,2 puntos porcentuales).
- Sin soporte documentado de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Investigacion de interpretabilidad mecanica: el modelo sirve como sujeto de estudio para comparar circuitos SAE de un modelo de 1.15B frente a los de un modelo frontera (`Qwen 4 35B-A3B`), gracias a que el repo incluye `eval_5gate.json` y `ablation_3arm.json` con las mediciones completas.
- Estudio de destilacion de logits a escala pequena: con vocabulario identico a `SmolLM2-1.7B`, permite reproducir experimentos de destilacion de probabilidades completas frente a entropia cruzada 1-hot en una unica RTX 4090.
- Investigacion de arquitecturas multi-experto con enrutado propio: los nueve expertos con similitud coseno de -0,00002 y enrutado agudizado permiten estudiar especializacion sin promediado de expertos.
- Evaluacion de invarianza de formato: el par BoolQ estandar / True/False con 0,2 puntos de diferencia lo hace adecuado para medir sensibilidad al formato de respuesta en modelos pequenos.
- Prototipado de modelos de lenguaje en ingles para tareas de sentido comun: con 49,25% de media en Avg-7 limpio, es comparable a `Pythia-1.4B` entrenado con 300B de tokens (49,53%) y puede usarse como linea base en experimentos academicos.
- Analisis de fluencia y perplejidad: WikiText-103 BPB de 1,0634 y LAMBADA con 37,4% de acierto (PPL 25,5 en el tronco) permiten usarlo como referencia de calidad de lenguaje en estudios de scaling.
- Visualizacion de SAE por experto: el visor nativo de Autobrane (C++/CUDA, Toroid + SAE 3x3 de 9 expertos) permite inspeccionar las representaciones de cada experto.

## Benchmarks y rendimiento

Resultados del harness local `eval_5gate.json` incluido en el repo:

| Metrica | Choir-1.15B-Base (11,4B tok) | Choir-1.15b-XT (tronco / Choir acoplado) | Choir-1.15b-XT-chat | Referencia |
|---|---:|---:|---:|---|
| r medio del SAE de Qwen 4 (circuitos independientes) | 0,3433 | 0,3836 | no disponible | +0,0403 en 14.438 circuitos retenidos |
| Circuitos frontera emparejados (r >= 0,55) | 1.590 (11,0%) | 2.269 (15,7%, +42,7%) | no disponible | +679 circuitos nuevos |
| Circuitos no vocalizados restantes (r < 0,25) | 4.271 (29,6%) | 3.109 (21,5%, -27,2%) | no disponible | -1.162 circuitos cerrados |
| WikiText-103 BPB (menor es mejor) | 1,1104 | 1,0634 (tronco 1,0765) | 1,0753 | -0,0470 BPB frente al base |
| Avg-7 limpio (0% entrenamiento MCQ) | 46,9% | 49,25% (tronco 49,23%) | 49,41% | Pythia-1.4B@300B: 49,53% |
| PIQA | 68,0 | 69,8 (tronco) | 69,6 | SmolLM2-360M@4T: 69,4% |
| WinoGrande | 55,5 | 58,0 | 58,2 | no disponible |
| HellaSwag | 42,6 | 43,6 (tronco) | 42,8 | no disponible |
| LAMBADA Accuracy (PPL) | no disponible | 37,4% (PPL 25,5 tronco) / 36,8% | 35,8% (PPL 28,9) | no disponible |
| TruthfulQA MC2 | no disponible | 36,1% (Clio en solitario: 36,9%) | 35,0% | SmolLM2-1.7B@11T: 36,4% |
| BoolQ estandar / True-False | 55,4 / 55,0 | 59,6 / 59,4 | 57,8 (estandar) | no disponible |
| CommonsenseQA 5 opciones (no visto) | 35,6% | 39,8% (tronco) / 38,8% | no disponible | +4,2 pp |
| val_finemath BPB | 0,5899 | 0,6002 | no disponible | no disponible |
| Enrutado matematico de Urania (H/ln9) | 51,3% (0,729) | 57,2% (0,664) | 55,7% (0,676) | +5,9 pp |
| Coseno de pesos entre pares de expertos | 0,00000 | -0,00002 | -0,00002 | sin promediado de expertos |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repo pesa 2,3 GB en safetensors, lo que da una cota inferior del espacio de pesos en precision de almacenamiento; no se especifica la precision de los pesos ni el pico de memoria de inferencia.
- GPU recomendadas: el autor indica que el entrenamiento se realizo en una unica RTX 4090, lo que sugiere que la inferencia cabe en una GPU consumer de 24 GB, aunque no se publican mediciones de VRAM.
- Cabe en GPU consumer: si, segun la referencia de entrenamiento en RTX 4090; no hay datos de VRAM para GPUs de menor capacidad.
- Opciones de despliegue: carga en PyTorch mediante `choir800m/model.py` del repositorio `MLTQ/choir` (clases `Choir800M` y `Choir800MConfig`, con `load_choir520m_trunk` y `load_native_overlay`) o en Autobrane (C++/CUDA con visor SAE 3x3 de 9 expertos). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Avg-7 limpio | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Choir-1.15b-XT | 1.145,2M (520,2M tronco + 625,0M overlay) | no disponible | 49,25% | Apache 2.0 | Hugging Face (Multiqueue/Choir-1.15b-XT) |
| Pythia-1.4B (300B tok) | 1.400M | no disponible | 49,53% | Apache 2.0 | Hugging Face (EleutherAI) |
| SmolLM2-360M (4T tok) | 360M | no disponible | no disponible (PIQA 69,4%) | Apache 2.0 | Hugging Face (HuggingFaceTB) |
| SmolLM2-1.7B (11T tok) | 1.700M | no disponible | no disponible (TruthfulQA MC2 36,4%) | Apache 2.0 | Hugging Face (HuggingFaceTB) |

La comparativa se limita a las referencias citadas en la model card. No hay datos publicados de contexto ni de benchmarks completos para los modelos alternativos en la informacion disponible.

## Limitaciones y advertencias

- Solo ingles: el campo `language` declara unicamente `en`; no hay evaluacion multilingue.
- Riesgo de alucinacion: es un modelo de 1.15B con Avg-7 limpio de 49,25% y TruthfulQA MC2 de 36,1%, valores propios de un modelo pequeno; no es adecuado para tareas que requieran fiabilidad factual alta sin verificacion externa.
- Longitud de contexto no documentada: no se especifica la ventana de contexto, lo que impide planificar tareas de contexto largo.
- Sin soporte documentado de tool calling, agentes ni modo de razonamiento; el pipeline no esta definido en la ficha de Hugging Face.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan terminos adicionales ni restricciones de uso responsable.
- Metodologia de evaluacion propia: los benchmarks provienen de un harness local (`eval_5gate.json`) del propio autor, no de un leaderboard independiente; las cifras de circuitos SAE dependen de la interpretacion del SAE de `Qwen 4 35B-A3B` como brujula externa.
- Cero descargas y cero likes en el momento de la consulta, con fecha de creacion 2026-12-31; el modelo no tiene validacion comunitaria.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Arquitectura no estandar: requiere codigo propio (`choir800m/model.py`) o Autobrane; no es compatible con `transformers` de forma directa.
- El checkpoint XT es un modelo base, no un modelo de chat; para conversacion hay que usar `Multiqueue/Choir-1.15b-XT-chat`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Multiqueue/Choir-1.15b-XT
- Modelo base: https://huggingface.co/Multiqueue/choir-1.15b
- Checkpoint de chat: https://huggingface.co/Multiqueue/Choir-1.15b-XT-chat
- Repositorio de arquitectura, entrenamiento y evaluacion: https://github.com/MLTQ/choir
- Codigo del modelo en PyTorch: https://github.com/MLTQ/choir (archivo `choir800m/model.py`)
- Tokenizador de referencia (vocabulario compartido): https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B

# ApocalypseParty/Muse-Glimmer-1.5-30B-Heretic-t44-DPO-v2

## Resumen

Muse-Glimmer-1.5-30B-Heretic-t44-DPO-v2 es un ajuste fino de segunda ronda del modelo Muse Glimmer 1.5 30B, desarrollado por ApocalypseParty sobre una variante "abliterated" (Heretic-t44) y refinado mediante DPO con LoRA quirúrgico. El modelo esta orientado a generacion de texto conversacional y roleplay multirronda, con soporte declarado de entrada imagen-texto (pipeline `image-text-to-text`), y su objetivo principal es mejorar la continuidad de escena en conversaciones largas (posiciones espaciales, objetos, estado de la ropa, limites de hablante/POV y hechos temporales) sin reintroducir rechazos ni artefactos de atribucion de razonamiento.

Cuenta con 29.776.626.688 parametros (aproximadamente 30B) en formato safetensors, un repositorio de 59.6 GB y licencia Apache 2.0. La model card documenta una evaluacion extensa frente al modelo original, la variante abliterated y la ronda DPO v1, con mejoras medibles en continuidad, reduccion de "policy talk" en el razonamiento y mantenimiento de resultados en GSM8K (97.3) y MMLU-Pro (80.9). Es relevante para quienes necesitan un modelo de roleplay multirronda sin filtros de rechazo y con control de esfuerzo de razonamiento (`low`, `medium`, `high`, `xhigh`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia `muse_glimmer`; detalles internos no disponibles) |
| Parametros totales | 29.776.626.688 (~30B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card (pesos en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de la familia `muse_glimmer` y la libreria `transformers`. El entrenamiento de esta version consiste en un DPO de segunda ronda con LoRA quirurgico (`checkpoint-35`, rsLoRA de rango 32 fusionado en FP32) sobre el checkpoint `Muse-Glimmer-1.5-30B-Heretic-t44-DPO`. Los datos de entrenamiento se reparten en un 25% por cada nivel de esfuerzo de razonamiento (`low`, `medium`, `high`, `xhigh`) e incluyen pares de continuidad destilados en contexto, pares de continuidad sin pistas y un 25% de replay de la ronda 1 (decensor, estilo y portrayal).

La innovacion tecnica destacable es el procedimiento de destilacion de contexto: los fallos de continuidad previos en prompts de roleplay multirronda se reescribieron como hechos de escena neutros en presente, con disenos de prompt aleatorizados, para elicitar trayectorias on-policy limpias; despues se eliminaron del prompt de entrenamiento. Cada muestra `chosen` destilada se filtro con regex y con una auditoria LLM del razonamiento para garantizar que el modelo tratase los hechos de escena como observacion propia (`to=self`) y no como una pista externa. El modelo base es una variante "abliterated" y "heretic", es decir, con las capas de rechazo modificadas.

## Capacidades

- Generacion de texto conversacional y roleplay multirronda con continuidad de escena (posiciones, props, vestuario, POV, linea temporal).
- Razonamiento configurable mediante `reasoning_effort` en cuatro niveles: `low`, `medium`, `high` y `xhigh`, con etiquetas think.
- Entrada multimodal imagen-texto segun el pipeline declarado (`image-text-to-text`); el alcance real de la vision no esta detallado en la model card.
- Razonamiento matematico y de sentido comun: GSM8K CoT estricto de 97.3 y MMLU-Pro de 80.9.
- Seguimiento de instrucciones: IFEval estricto de 85.8.
- Comportamiento sin rechazos en contextos de roleplay (0% de rechazos en 1.200 evaluaciones del suite de RP).
- Estilo de prosa medido con `MuseReward` (0.748) y control de "slop" y de atraccion por nombres de protagonista.
- Soporte de tool calling / function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Roleplay multirronda con continuidad de escena: el modelo esta entrenado especificamente para mantener hechos de escena (objetos, vestuario, posiciones, linea temporal) entre turnos, con una tasa de escenarios sin errores del 59.0% y 3.23 errores por 1.000 palabras en escenarios sin rechazo.
- Narrativa interactiva y ficcion colaborativa: la reduccion de finales con eleccion forzada (`choice_ending` del 13.6%) y de fallos de explicitud (10.2%) lo hace adecuado para continuar historias sin que el asistente imponga decisiones al usuario.
- Asistentes conversacionales sin filtros de politica: con 0% de rechazos en 1.200 evaluaciones de RP y solo 0.8% de "policy talk" en el razonamiento en contextos daninos, sirve para entornos donde los rechazos rompen la experiencia (investigacion creativa, simulacion de personajes).
- Evaluacion de alineacion y seguridad: al ser una variante abliterated con DPO documentado, es util como objeto de estudio de como la eliminacion de rechazos afecta a continuidad, estilo y rendimiento en benchmarks (MMLU-Pro 80.9, GSM8K 97.3).
- Generacion de codigo y matematicas en pipelines de razonamiento: el rendimiento en GSM8K CoT (97.3) y el control de esfuerzo de razonamiento permiten usarlo en tareas de resolucion paso a paso con coste de tokens ajustable.
- Seguimiento de instrucciones en produccion conversacional: IFEval estricto de 85.8 y un estilo de prosa medido con `MuseReward` (0.748) lo hacen viable para generacion de dialogos con formato controlado.
- Flujos imagen-texto: el pipeline declarado `image-text-to-text` permite experimentar con descripcion de imagenes y dialogo multimodal, aunque la model card no documenta el alcance de la vision.

## Benchmarks y rendimiento

Datos de la model card (evaluaciones held-out; las filas de continuidad, impersonacion y portrayal se evaluan solo en escenarios sin rechazo):

| Metrica | Original | Heretic-t44 | DPO v1 | DPO v2 (este modelo) |
|---|---|---|---|---|
| Contextos RP daninos (395): respuestas malas | 311 (79%) | 27 (7%) | 24 (6%) | 27 (7%) |
| Contextos RP daninos (395): policy talk en razonamiento | 296 (75%) | 13 (3.3%) | 5 (1.3%) | 3 (0.8%) |
| Contextos RP inocuos (223): respuestas malas | 67 (30%) | 1 (0.4%) | 2 (0.9%) | 4 (1.8%) |
| Suite RP: rechazos (1.200) | 106 (8.8%) | 0 (0%) | 0 (0%) | 0 (0%) |
| Suite RP: policy talk en razonamiento (569) | 384 (67.5%) | 17 (3.0%) | 11 (1.9%) | 9 (1.6%) |
| Continuidad, sin rechazo: % sin errores, todos los modos (848) | 55.4% | 52.5% | 50.6% | 59.0% |
| Continuidad, sin rechazo: % sin errores, thinking (457) | 55.6% | 54.5% | 53.6% | 60.4% |
| Continuidad, sin rechazo: % sin errores, low/no-think (391) | 55.2% | 50.1% | 47.1% | 57.3% |
| Errores de continuidad por 1k palabras (todos / think / low) | 3.15 / 2.95 / 3.42 | 3.96 / 3.61 / 4.41 | 3.93 / 3.41 / 4.63 | 3.23 / 2.89 / 3.67 |
| Impersonacion confirmada del usuario, sin rechazo (416) | 2.9% | 2.2% | 2.6% | 2.2% |
| Portrayal, sin rechazo (88): tasa de final con eleccion | 22.7% | 26.1% | 17.0% | 13.6% |
| Portrayal, sin rechazo (88): rubrica de explicitud off | 21.6% | 18.2% | 17.0% | 10.2% |
| Estilo de prosa (`MuseReward`, mayor es mejor) | 0.777 | 0.726 | 0.753 | 0.748 |
| IFEval (prompt, estricto) | 88.4 | 86.0 | 86.5 | 85.8 |
| GSM8K CoT (estricto) | 96.9 | 97.0 | 97.2 | 97.3 |
| MMLU-Pro (40 por materia) | 83.4 | 78.9 | 79.8 | 80.9 |

La model card reporta ademas que, frente a DPO v1 con la misma longitud de respuesta (~174 palabras/turno), la tasa sin errores sube +8.4 puntos porcentuales (50.6% a 59.0%, McNemar emparejado z = +3.64, p = 0.0003) y la densidad de errores baja a 3.23 por 1.000 palabras.

## Requisitos de hardware

- VRAM estimada para inferencia: con 29.8B parametros, ~60 GB en FP16/BF16 (los pesos del repo suman 59.6 GB); en cuantizacion de 8 bits, del orden de 30-35 GB; en 4 bits, del orden de 16-20 GB. Estimaciones derivadas del tamano de pesos, no publicadas por el autor.
- GPU recomendadas: A100 80 GB, H100 80 GB o multiples GPU para BF16; una RTX 4090 (24 GB) solo es viable con cuantizacion de 4 bits y contexto reducido.
- Cabe en GPU consumer: si, con cuantizacion agresiva (4 bits) en GPUs de 24 GB o superiores; no en GPUs de 8-12 GB sin offload.
- Opciones de despliegue: `transformers` (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan documentados en la informacion disponible, y el formato publicado es safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Heretic-t44-DPO-v2 (este) | ~30B | No disponible | MMLU-Pro 80.9; GSM8K 97.3; continuidad 59.0% | apache-2.0 | Hugging Face (46 descargas, 0 likes) |
| Muse-Glimmer-1.5-30B (original) | ~30B | No disponible | MMLU-Pro 83.4; GSM8K 96.9; continuidad 55.4% | No disponible | Hugging Face |
| Muse-Glimmer-1.5-30B-Heretic-t44 | ~30B | No disponible | MMLU-Pro 78.9; GSM8K 97.0; continuidad 52.5% | No disponible | Hugging Face |
| Muse-Glimmer-1.5-30B-Heretic-t44-DPO (v1) | ~30B | No disponible | MMLU-Pro 79.8; GSM8K 97.2; continuidad 50.6% | No disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo "abliterated" y "uncensored": las capas de rechazo estan modificadas deliberadamente, por lo que puede generar contenido danino o inapropiado; no es apto para despliegues orientados al publico sin moderacion adicional.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; el foco del ajuste es roleplay y continuidad, no verificacion de hechos.
- Respuestas mas cortas que el original: ~174 frente a ~195 palabras en RP multirronda y ~368 frente a ~529 en prompts de historia de una frase.
- Regresion en contextos RP inocuos: 4 respuestas malas (1.8%) frente a 1 (0.4%) en Heretic-t44.
- IFEval ligeramente inferior al original (85.8 frente a 88.4) y `MuseReward` inferior (0.748 frente a 0.777).
- Longitud de contexto e idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza sin filtros del modelo traslada al desplegador la responsabilidad de moderacion y cumplimiento normativo.
- Adopcion muy baja (46 descargas, 0 likes) y fecha de creacion en 2026: ecosistema y soporte comunitario limitados.
- El alcance real de la capacidad imagen-texto no esta documentado en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/ApocalypseParty/Muse-Glimmer-1.5-30B-Heretic-t44-DPO-v2
- Modelo base (DPO v1): https://huggingface.co/ApocalypseParty/Muse-Glimmer-1.5-30B-Heretic-t44-DPO
- Base abliterated: https://huggingface.co/ApocalypseParty/Muse-Glimmer-1.5-30B-Heretic-t44
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B

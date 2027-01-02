# mehmetakifozdemie/Ozdemir-SwArch-Bilge-9B-TR-GGUF

## Resumen

Ozdemir-SwArch-Bilge-9B-TR-GGUF es la version cuantizada en GGUF del modelo Ozdemir-SwArch-Bilge-9B-TR, un ajuste fino con QLoRA del modelo base Bilge-9B-base de TÜBİTAK BİLGEM, orientado a tareas de arquitectura de software y diseño en turco. El modelo se especializa en patrones de diseño, refactorizacion, deteccion de code smells, generacion de diagramas PlantUML y redaccion de ADR (Architecture Decision Records). Con 9B parametros y una ventana de contexto no especificada en la informacion disponible, esta pensado para asistentes tecnicos de desarrollo en entornos donde el turco es el idioma principal.

El modelo deriva de un modelo base preentrenado por TÜBİTAK BİLGEM al que se le añadio un adaptador LoRA fusionado y una plantilla de chat ChatML. El autor declara explicitamente que se trata de un trabajo independiente, sin afiliacion ni respaldo de TÜBİTAK o TÜBİTAK BİLGEM. La version GGUF facilita el despliegue en local con herramientas como Ollama o llama.cpp, lo que resulta relevante para equipos que quieran integrar asistencia de arquitectura de software sin depender de APIs externas.

La relevancia actual del modelo radica en su enfoque especializado y en la transparencia de su evaluacion: publica metricas comparativas frente al modelo base en tareas de generacion de texto tecnico, junto con una auditoria de "olvido" (verificacion de que el ajuste no degrada capacidades generales como HumanEval o el modelado del lenguaje en turco).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (hereda la del modelo base Bilge-9B-base; detalles especificos no disponibles) |
| Parametros totales | 9B (segun el nombre del modelo y el modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (niveles de cuantizacion especificos no disponibles) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (licencia personalizada; enlace en el repositorio) |
| Formato de pesos | GGUF (safetensors en el modelo base no cuantizado) |

## Arquitectura y entrenamiento

La ficha corresponde a la version GGUF del modelo Ozdemir-SwArch-Bilge-9B-TR, que es un ajuste fino mediante QLoRA (cuantizacion NF4, rango r=64, aplicado a todas las capas lineales) del modelo base Bilge-9B-base de TÜBİTAK BİLGEM. El entrenamiento se realizo durante 2.0 epocas (6410 pasos) con una tasa de aprendizaje de 4e-04 (probados cuatro valores), alcanzando una perdida de validacion minima de 0.3550. El adaptador LoRA se fusiono en los pesos finales y se añadio la plantilla de chat ChatML.

Los datos de entrenamiento consistieron en 51.280 registros sinteticos en turco, seleccionados tras una fase de filtrado a partir de 130.100 candidatos. Las tareas y respuestas fueron generadas por google/gemma-4-26B-A4B-it (Apache-2.0, segun la informacion de la model card). El control de calidad combino la ejecucion de codigo Python y la puntuacion de cada registro por parte de Qwen/Qwen3.8-27B, con una ronda de correccion para los registros que no superaron la evaluacion. Los ejemplos de codigo del dataset son exclusivamente Python. El entrenamiento se ejecuto en una NVIDIA GeForce RTX 5090 durante 13.136 horas (consumo estimado 6,6475 kWh).

## Capacidades

- Generacion de texto tecnico en turco e ingles orientado a arquitectura de software.
- Redaccion de patrones de diseño y explicacion de decisiones arquitectonicas.
- Refactorizacion de codigo y deteccion de code smells.
- Generacion y edicion de diagramas PlantUML.
- Redaccion de ADR (Architecture Decision Records).
- Conversacion multiturno mediante plantilla ChatML.
- Ejemplos de codigo en Python (unico lenguaje presente en los datos de entrenamiento).
- No se indica soporte de tool calling, function calling, capacidades de agente, vision ni audio.

## Casos de uso

- Asistente de arquitectura de software en turco: el modelo puede generar propuestas de patrones de diseño y explicar sus compromisos ("trade-offs") en conversaciones multiturno, adecuado para equipos de desarrollo turco-hablantes.
- Revision de codigo automatizada: deteccion de code smells y sugerencias de refactorizacion en repositorios Python, integrable en un flujo de revision previa al merge.
- Generacion de diagramas PlantUML: conversacion a texto para producir diagramas de clases o secuencia a partir de descripciones arquitectonicas.
- Redaccion de ADR: el modelo puede redactar registros de decision arquitectonica estructurados y coherentes con el formato solicitado, como se muestra en el ejemplo de la model card.
- Formacion tecnica interna: explicacion de patrones de diseño y conceptos de arquitectura a desarrolladores junior en turco.
- Documentacion de sistemas: generacion de documentacion tecnica de Python para proyectos existentes con requerimientos en turco.
- Evaluacion de alternativas tecnologicas: comparacion razonada de opciones como colas de mensajes frente a HTTP sincrono, con justificacion en formato ADR.

## Benchmarks y rendimiento

La model card publica metricas comparativas sobre un conjunto de test no visto durante el entrenamiento (decodificacion greedy, repetition_penalty=1.0, bf16), separando distribucion dentro de dominio (ID) y fuera de dominio (OOD, con dos dominios de tareas completamente excluidos del entrenamiento):

| Metrica | Split | Bilge-9B-base | Este modelo | p (Holm) |
|---|---|---|---|---|
| ROUGE-L | ID | 0.186 | 0.527 | < 0.001 |
| chrF | ID | 0.422 | 0.677 | < 0.001 |
| BLEU-4 | ID | 0.162 | 0.523 | < 0.001 |
| CodeBLEU | ID | 0.308 | 0.588 | < 0.001 |
| Formato | ID | 0.710 | 0.997 | < 0.001 |
| ROUGE-L | OOD | 0.166 | 0.517 | < 0.001 |
| chrF | OOD | 0.397 | 0.674 | < 0.001 |
| BLEU-4 | OOD | 0.135 | 0.511 | < 0.001 |
| CodeBLEU | OOD | 0.281 | 0.605 | < 0.001 |
| Formato | OOD | 0.638 | 0.995 | < 0.001 |

Test en ingles (incluye Qwen2.5-7B-Instruct como referencia):

| Metrica | Split | Bilge-9B-base | Este modelo | Qwen2.5-7B-Instruct | p (Holm) |
|---|---|---|---|---|---|
| ROUGE-L | ID | 0.207 | 0.274 | 0.359 | < 0.001 |
| chrF | ID | 0.361 | 0.475 | 0.558 | < 0.001 |
| BLEU-4 | ID | 0.132 | 0.205 | 0.248 | < 0.001 |
| CodeBLEU | ID | 0.346 | 0.457 | 0.494 | < 0.001 |
| BERTScore F1 | ID | 0.110 | 0.110 | 0.348 | 0.18 |
| Formato | ID | 0.596 | 0.932 | 0.945 | < 0.001 |
| ROUGE-L | OOD | 0.197 | 0.265 | 0.363 | < 0.001 |
| chrF | OOD | 0.356 | 0.473 | 0.577 | < 0.001 |
| BLEU-4 | OOD | 0.121 | 0.195 | 0.253 | < 0.001 |
| CodeBLEU | OOD | 0.374 | 0.466 | 0.508 | < 0.001 |
| BERTScore F1 | OOD | 0.111 | 0.104 | 0.368 | 0.29 |
| Formato | OOD | 0.558 | 0.917 | 0.955 | < 0.001 |

Evaluacion con LLM juez (deepseek-r1:32b, comparacion por pares, 60 pares): este modelo 0.78, modelo base 0.02, empates 0.20.

Control de olvido (retencion de capacidades):

| Medicion | Bilge-9B-base | Este modelo |
|---|---|---|
| HumanEval pass@1 | 0.220 | 0.238 |
| Perplejidad en Wikipedia turca (menor es mejor) | 15.936 | 19.037 |

Qwen2.5-7B-Instruct en el mismo formato de HumanEval: 0.842. La model card advierte que la mejora frente al modelo base en turco puede deberse en parte a que el modelo base no fue instruido para conversar, y que en la tabla en ingles las referencias las redacto un modelo Qwen, lo que favorece a Qwen en metricas de similitud textual.

## Requisitos de hardware

- El repositorio GGUF ocupa 5,5 GB; el tamaño exacto de los pesos y el nivel de cuantizacion incluido no estan disponibles. La model card advierte explicitamente que la cifra del recuento de parametros no esta verificada y no debe usarse para inferir tamaño de pesos ni VRAM.
- VRAM estimada para inferencia: no disponible (depende del nivel de cuantizacion seleccionado, no especificado en el repo).
- GPU recomendadas: no disponible. Como referencia, el entrenamiento se realizo en una RTX 5090, pero no se indican recomendaciones de GPU para inferencia.
- La cuantizacion GGUF esta pensada para ejecucion en local y en GPUs de consumo, pero no se confirma que niveles concretos quepan en modelos especificos de GPU.
- Despliegue: el repo esta preparado para Ollama (`ollama run hf.co/mehmetakifozdemie/Ozdemir-SwArch-Bilge-9B-TR-GGUF`) y llama.cpp (library_name: gguf). La version no cuantizada se usa con transformers (bfloat16, device_map="auto"). La model card tambien menciona compatibilidad con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ozdemir-SwArch-Bilge-9B-TR-GGUF | 9B (segun nombre) | No disponible | bilge-community-1.0 | Especializado en arquitectura de software en turco; GGUF |
| Bilge-9B-base | 9B | No disponible | No disponible en la informacion proporcionada | Modelo base de TÜBİTAK BİLGEM; no entrenado para chat |
| Qwen2.5-7B-Instruct | 7B | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Usado como referencia en la model card; mejor en ingles y HumanEval (0.842) |

## Limitaciones y advertencias

- Todos los datos de entrenamiento son sinteticos y generados por IA; el control de calidad se realizo mediante ejecucion de codigo y puntuacion por otro modelo, sin revision humana experta.
- Las ideas de tareas se derivaron de tareas en ingles generadas por Qwen2.5-Coder-32B.
- Los ejemplos de codigo del entrenamiento son exclusivamente Python; el rendimiento en otros lenguajes no esta evaluado.
- La mejora reportada frente al modelo base en turco puede estar parcialmente explicada por el aprendizaje de instrucciones que el modelo base no posee.
- En ingles el modelo queda por detras de Qwen2.5-7B-Instruct en todas las metricas de similitud textual reportadas.
- Perdida de perplejidad en Wikipedia turca tras el ajuste (15.936 a 19.037), indicando cierta degradacion en modelado linguistico general.
- La licencia bilge-community-1.0 es personalizada; las restricciones de uso comercial no estan detalladas en la informacion proporcionada y deben consultarse en el archivo LICENSE del repositorio.
- El autor descarga responsabilidad: no hay afiliacion ni respaldo de TÜBİTAK o TÜBİTAK BİLGEM.
- Riesgo de alucinacion no evaluado especificamente; el modelo carece de datos verificados de robustez en produccion.
- La ventana de contexto no esta disponible, lo que limita planificar integraciones que requieran contextos largos.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mehmetakifozdemie/Ozdemir-SwArch-Bilge-9B-TR-GGUF
- Modelo base ajustado (no cuantizado): https://huggingface.co/mehmetakifozdemie/Ozdemir-SwArch-Bilge-9B-TR
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge Community 1.0: https://bilge.gov.tr/license
- Imagenes de resultados: https://huggingface.co/mehmetakifozdemie/Ozdemir-SwArch-Bilge-9B-TR/resolve/main/figures/1_corpus.png (y 2_egitim.png a 6_unutma.png)
- Papers citados en los tags (arXiv): 2305.14314, 2405.09673, 2602.04998, 2504.04030, 2306.05685
- Los datos de descargas y likes del repositorio figuran como 0 en la informacion proporcionada.

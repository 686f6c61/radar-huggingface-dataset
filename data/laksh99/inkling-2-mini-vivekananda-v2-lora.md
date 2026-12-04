# Laksh99/inkling-2-mini-vivekananda-v2-lora

## Resumen

`inkling-2-mini-vivekananda-v2-lora` es un adaptador LoRA de rango 32 entrenado por el usuario Laksh99 sobre el modelo base `thinkingmachines/Inkling-2-Mini`, un MoE con arquitectura de transformer con bucles (looped transformer) de 26,4B parametros totales y 5,4B parametros activos efectivos. El adaptador especializa el modelo base en una tarea muy concreta: responder consultas sobre los nueve volumenes de *The Complete Works of Swami Vivekananda* con citas textuales verificables, identificando pasajes exactos dentro de contextos RAG ruidosos y absteniendose cuando la cita no existe en el corpus.

El problema que aborda es la precision de citas en recuperacion aumentada (RAG) con distractores: el adaptador aprende a localizar el pasaje correcto entre 10-12 parrafos candidatos, copiar la cita de forma literal y emitir identificadores con formato `[CW-V#-###-P####]`. Se entrena con SFT multimodal seguido de RL guiado por verificador (`StableReinforce`) sobre el dataset `Laksh99/vivekananda-complete-works-verified`, con recompensas calculadas por un `CorpusVerifier` en vivo.

Es relevante como ejemplo de adaptador de dominio con evaluacion propia (`Vivekananda-Bench` v2.0) y como caso practico de LoRA sobre un modelo base poco convencional. El adaptador pesa aproximadamente 1,5 GB y esta pensado para ejecutarse junto a los pesos del modelo base (~20 GB), lo que permite desplegarlo en una Mac de 32 GB o en una unica GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32) sobre transformer con bucles tipo MoE (looped transformer) |
| Parametros totales | 26,4B (modelo base); adaptador LoRA de rango 32, tamano no disponible |
| Parametros activos | 5,4B efectivos (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `thinkingmachines/Inkling-2-Mini`, descrito en la model card como un MoE con arquitectura de transformer con bucles de 26,4B parametros totales, 5,4B activos efectivos y 48 capas efectivas. El adaptador en si es un LoRA de rango 32 entrenado en dos fases: primero SFT multimodal con tasa de aprendizaje coseno de 5,4e-4, y despues RL guiado por verificador mediante el metodo `StableReinforce`, con recompensas calculadas en vivo por un `CorpusVerifier` y registro de estabilidad (`Datum.with_provenance`, `record_stability_info=True`). Todo el entrenamiento se realizo con Tinker y los pesos se exportaron mediante `TrainingClient.save_weights_external()`.

El dataset de entrenamiento es `Laksh99/vivekananda-complete-works-verified`, una version verificada de los nueve volumenes de *The Complete Works of Swami Vivekananda*. El entrenamiento incluye trampas de citas verificadas como ausentes, de modo que el modelo aprenda a abstenerse en lugar de fabricar citas. La model card menciona el uso del renderer `tml_v0` del modelo base. No se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset mas alla de su origen.

## Capacidades

- Precision de citas en recuperacion ruidosa: localiza el pasaje exacto dentro de haystacks RAG de 10-12 parrafos en los nueve volumenes del corpus.
- Citado literal con identificadores con formato `[CW-V#-###-P####]` y copia verbatim de las citas.
- Deteccion de alucinacion y atribucion erronea: entrenado contra trampas de citas ausentes para abstenerse de forma limpia.
- Modo sin contexto (closed-book): responde sin contexto recuperado, aunque con rendimiento muy inferior al modelo base en esta variante v2 (ver benchmarks).
- Despliegue local: pensado para ejecutarse en una Mac de 32 GB o en una unica GPU junto a los pesos del modelo base (~20 GB), o via la API compatible con OpenAI de Tinker.
- Capacidades generales del modelo base (generacion de texto, razonamiento, codigo) no documentadas en la model card del adaptador; no disponible.

## Casos de uso

- Asistente de estudio sobre textos vedanticos: el adaptador responde preguntas sobre los nueve volumenes citando el pasaje exacto con su identificador, lo que permite al usuario verificar cada afirmacion en la fuente original.
- Pipeline RAG con verificacion de citas: integrado en un sistema de recuperacion que le pasa 10-12 parrafos candidatos, el modelo selecciona el relevante y descarta los distractores, reduciendo citas erroneas en produccion.
- Control de calidad de citas: usar el adaptador como verificador para comprobar si una cita atribuida a Vivekananda existe realmente en el corpus y en que volumen y pagina aparece.
- Aplicaciones editoriales y academicas: generacion de resumenes o respuestas con trazabilidad documental para publicaciones sobre filosofia vedanta, donde la atribucion incorrecta es especialmente sensible.
- Despliegue en hardware de consumo: al ejecutarse junto al modelo base en una Mac de 32 GB o una GPU unica, sirve para prototipos locales de asistentes especializados sin infraestructura en la nube.
- Deteccion de misatribuciones en contenidos existentes: el modelo puede señalar cuando una cita citada en un texto no aparece en el corpus verificado, gracias al entrenamiento con trampas de citas ausentes.
- Integracion via API compatible con OpenAI: desplegado a traves de Tinker, permite sustituir un endpoint generico por uno especializado en el dominio sin cambiar el codigo cliente.

## Benchmarks y rendimiento

Resultados de `Vivekananda-Bench` v2.0 publicados en la model card del adaptador.

Recuperacion ruidosa dura (10 distractores, N = 250):

| Modelo | Strict pass (gold + sin distractores) | Recall gold | Sin distractores | Precision en trampas de cita falsa | Recompensa media |
|---|---|---|---|---|---|
| Base Inkling-2-Mini (26B looped) | 78,8% | 96,5% | 79,6% | 100,0% | 1,0826 |
| v2 SFT+RL Inkling-2-Mini LoRA | 75,6% | 97,5% | 78,0% | 96,0% | 1,0810 |
| Base Inkling-2-Small (594B) | 73,6% | 99,0% | 73,6% | 100,0% | 1,0592 |
| v2.1 SFT+RL Inkling-2-Mini LoRA | 74,0% | 97,0% | 77,6% | 94,0% | 1,0458 |

Sin contexto (closed-book, N = 250):

| Modelo | Strict pass | Citas no fabricadas | Precision en trampas de cita falsa | Recall de volumen | Recompensa media |
|---|---|---|---|---|---|
| Base Inkling-2-Mini (26B looped) | 93,2% | 97,2% | 94,0% | 19,0% | 0,7484 |
| v2 SFT+RL Inkling-2-Mini LoRA | 17,6% | 17,6% | 18,0% | 30,0% | -0,6276 |
| Base Inkling-2-Small (594B) | 92,4% | 98,8% | 94,0% | 52,5% | 0,8720 |
| v2.1 SFT+RL Inkling-2-Mini LoRA | 88,0% | 89,6% | 70,0% | 29,0% | 0,6928 |

## Requisitos de hardware

- VRAM estimada: el adaptador pesa aproximadamente 1,5 GB; el modelo base requiere unos 20 GB de pesos, por lo que la inferencia conjunta necesita del orden de 22 GB en precision de pesos originales.
- Cabe en una Mac de 32 GB de memoria unificada segun la model card.
- Cabe en una unica GPU con al menos 24 GB de VRAM (por ejemplo, RTX 4090) en funcion de la cuantizacion y del overhead de contexto.
- GPU de datacenter recomendadas: A100 40/80 GB, H100, L40S para mayor margen de contexto y throughput.
- Opciones de despliegue: Tinker con API compatible con OpenAI; el adaptador es un LoRA PEFT, por lo que puede cargarse con la libreria `peft` sobre el modelo base. Soporte especifico de vLLM, llama.cpp, Ollama o TGI no documentado; no disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Strict pass (RAG ruidoso) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Base Inkling-2-Mini (26B looped) | 26,4B totales / 5,4B activos | no disponible | 78,8% | no disponible en la informacion | Hugging Face |
| Base Inkling-2-Small (594B) | 594B (activos no disponibles) | no disponible | 73,6% | no disponible en la informacion | Hugging Face |
| v2 SFT+RL Inkling-2-Mini LoRA (este adaptador) | 26,4B base + LoRA r32 | no disponible | 75,6% | Apache 2.0 | Hugging Face |
| v2.1 SFT+RL Inkling-2-Mini LoRA | 26,4B base + LoRA r32 | no disponible | 74,0% | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- En modo sin contexto (closed-book), la variante v2 obtiene un strict pass del 17,6% frente al 93,2% del modelo base, con recompensa media negativa (-0,6276). El adaptador esta pensado para uso con contexto recuperado, no como modelo de conocimiento autonomo.
- En recuperacion ruidosa, el adaptador no supera al modelo base en strict pass (75,6% frente a 78,8%), aunque mejora ligeramente el recall de gold (97,5% frente a 96,5%).
- El modelo esta especializado exclusivamente en el corpus de *The Complete Works of Swami Vivekananda*; fuera de ese dominio su comportamiento no esta documentado.
- Riesgo de alucinacion y misatribucion mitigado pero no eliminado: la precision en trampas de cita falsa es del 96,0% en RAG ruidoso y del 18,0% en closed-book.
- Idiomas soportados no documentados; el corpus es en ingles, por lo que el rendimiento en castellano es incierto.
- Longitud de contexto del modelo base no disponible; el diseno asume haystacks de 10-12 parrafos, por lo que contextos mucho mayores pueden degradar el rendimiento.
- Licencia Apache 2.0 declarada en la model card, pero la licencia del modelo base `thinkingmachines/Inkling-2-Mini` no se detalla en la informacion proporcionada; conviene verificarla antes de uso comercial.
- Solo 30 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy limitado.
- Existe una version v2.1 con mejor comportamiento en closed-book (88,0% strict pass) pero peor en RAG ruidoso (74,0%); elegir la version segun el caso de uso.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/Laksh99/inkling-2-mini-vivekananda-v2-lora
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/Laksh99/vivekananda-complete-works-verified

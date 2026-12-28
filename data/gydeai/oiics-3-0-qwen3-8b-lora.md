# Gydeai/oiics-3.0-qwen3-8b-lora

## Resumen
El modelo `oiics-3.0-qwen3-8b-lora` es un adaptador LoRA rank-32 entrenado sobre Qwen3-8B por Gydeai para la codificación automática de partes de accidente laboral segun el sistema OIICS 3.0 (Occupational Injury and Illness Classification System), el estandar que utilizan BLS y OSHA en Estados Unidos. A partir de una narrativa breve en ingles, el adaptador predice los cuatro codigos principales de la clasificacion: naturaleza de la lesion, parte del cuerpo afectada, evento que la causo y fuente u objeto implicado, devolviendo tambien una puntuacion de confianza por campo. La version v1.1 (27 de diciembre de 2026) anade una fase de preentrenamiento de dominio con 53.659 informes OSHA de 2024 etiquetados con codigos gruesos de dos digitos generados por el autocoder de BLS, seguida del ajuste fino con 8.131 informes severos completamente codificados. El problema que resuelve es la clasificacion manual de informes OSHA, una tarea lenta y propensa a error que, con este adaptador, puede automatizarse con precision comparable o superior a modelos frontera como Claude Opus 5.5, a un coste estimado de 0,03 USD por cada 1.000 informes. La relevancia tecnica esta en que muestra como un adaptador LoRA de bajo coste sobre un modelo abierto de 8B puede dominar una taxonomia especializada muy amplia (mas de 1.100 codigos por campo) y superar a modelos propietarios mucho mayores, manteniendo los datos sensibles dentro de la red del usuario.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-8B) con adaptador LoRA rank-32 |
| Parametros totales | No disponible en la informacion (peso del adaptador: 0,7 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3-8B, no especificada) |
| Tipos de cuantizacion | Version GGUF disponible para llama.cpp; adaptador en precision completa en el repo principal |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato PEFT/LoRA); GGUF en repositorio aparte |

## Arquitectura y entrenamiento
El modelo es un adaptador PEFT/LoRA de rango 32 aplicado sobre Qwen3-8B. No se reentrena el modelo base: se congelan los pesos originales y se entrenan las matrices de bajo rango del adaptador, lo que reduce drásticamente el almacenamiento (0,7 GB) y los requisitos de computo respecto a un ajuste completo. La tarea es de clasificacion multietiqueta estructurada: el modelo predice el codigo completo de OIICS 3.0 para los cuatro campos obligatorios y reporta una confianza por campo, permitiendo un umbral automatizado.

El entrenamiento v1.1 introduce un curriculum en dos fases. Primero, el adaptador aprende sobre 53.659 informes OSHA de 2024 etiquetados con codigos de dos digitos generados por el autocoder de BLS (supervision debil pero amplia). Despues, se ajusta sobre 8.131 informes de lesion severa de 2024 completamente codificados, la misma base que uso la v1.0. Los resultados sobre el conjunto de 2025 muestran mejoras consistentes de la v1.1 sobre la v1.0: +1,5 puntos en event y +1,4 en source en la muestra de 9.543 informes, y la mejora se mantiene en las tres ejecuciones de entrenamiento realizadas. No se detallan tecnicas de RLHF/DPO, decodificacion especulativa ni atencion lineal; el trabajo se limita al ajuste supervisado del adaptador.

## Capacidades
- Codificacion de los cuatro campos OIICS 3.0 (nature, part of body, event, source) a partir de texto narrativo.
- Prediccion de codigos completos y de dos digitos, con confianza por campo para enrutado automatico o revision humana.
- Clasificacion de texto en ingles especializado en seguridad y salud laboral.
- Inferencia local y sin salida de datos a red externa mediante pesos abiertos y version GGUF.
- Despliegue via vLLM o llama.cpp, con llamadas en linea o por lotes.
- Capacidad de razonamiento/texto general heredada de Qwen3-8B (no optimizada para la tarea).
- No se documenta soporte de tool calling, agentes, vision, audio ni modo thinking activado para esta tarea.

## Casos de uso
- Clasificacion automatica de formularios OSHA 300/301 en ingles: el adaptador lee la narrativa y devuelve los cuatro codigos OIICS con su confianza, reduciendo el tiempo de codificacion manual de minutos a milisegundos por informe.
- Triaje de informes con umbral de confianza: los codigos con confianza alta se aceptan automaticamente y los dudosos se enrutan a un revisor humano; el porcentaje de autoaceptacion ahorra trabajo sin perder precision.
- Analisis epidemiologico agregado: el modelo procesa lotes de miles de informes para generar tablas por naturaleza, parte del cuerpo, evento y fuente, utiles para estudios de siniestralidad por sector o region.
- Cumplimiento normativo en companias: clasificacion interna de incidentes para reportes regulatorios, con los datos del empleado sin salir de la infraestructura corporativa gracias a los pesos abiertos.
- Integracion en plataformas EHS (Environmental Health and Safety): el adaptador se sirve con vLLM detras de un endpoint interno al que llaman los flujos de captura de incidentes en tiempo real.
- Auditoriia y control de calidad: comparar los codigos asignados por humanos frente a la prediccion del modelo para detectar discrepancias y priorizar revisiones en la base historica de informes.
- Prototipado en portatil: la version GGUF permite pruebas offline en un portatil con llama.cpp antes de pasar a produccion en GPU.

## Benchmarks y rendimiento
Resultados publicados sobre el conjunto de 9.543 informes OSHA severos de 2025 (entrenado con datos de 2024). Precisicion de codigo completo:

| Campo | Codigo mas frecuente | TF-IDF + reg. logistica | ModernBERT-base | Qwen3-1.7B LoRA | v1.0 | Este adaptador (v1.1) |
|---|---:|---:|---:|---:|---:|---:|
| Nature | 35,9 % | 77,1 % | 87,3 % | 88,9 % | 89,5 % | 89,9 % |
| Part of body | 11,6 % | 70,8 % | 86,6 % | 88,0 % | 89,6 % | 89,8 % |
| Event | 11,7 % | 55,0 % | 64,2 % | 66,2 % | 68,5 % | 70,0 % |
| Source | 11,6 % | 49,0 % | 59,5 % | 61,7 % | 65,7 % | 67,1 % |

A nivel de dos digitos: nature 95,2 %, part of body 93,8 %, event 87,9 %, source 81,5 %.

Comparacion contra modelos propietarios sobre la misma muestra de 1.000 informes:

| Modelo | Nature | Part of body | Event | Source | Coste por 1.000 informes |
|---|---:|---:|---:|---:|---:|
| Este adaptador (v1.1) | 90,6 % | 90,8 % | 72,4 % | 67,2 % | 0,03 USD |
| Claude Opus 5.5 | 79,9 % | 78,1 % | 66,5 % | 60,6 % | 5,30 USD |
| DeepSeek V4.1 Flash (1214) | 77,8 % | 68,8 % | 52,0 % | 53,8 % | 0,098 USD |
| DeepSeek V4.1 Flash (1017) | 76,3 % | 70,4 % | 51,2 % | 50,9 % | 0,079 USD |
| GLM 5.3 Flash | 74,9 % | 73,2 % | 53,9 % | 46,7 % | 0,53 USD |
| Qwen 3.8 27B | 76,9 % | 69,6 % | 51,3 % | 45,1 % | 1,36 USD |
| GLM 5.3 | 73,3 % | 66,6 % | 52,5 % | 48,1 % | 6,16 USD |
| Gemma 4 31B | 75,4 % | 68,3 % | 45,0 % | 47,3 % | 2,04 USD |
| Jev 1.16 | 71,6 % | 73,8 % | 50,7 % | 38,1 % | 0,68 USD |
| Clef | 68,1 % | 59,5 % | 47,1 % | 36,3 % | 4,22 USD |
| Claude Haiku 5.5 | 70,4 % | 52,7 % | 33,9 % | 31,4 % | 0,25 USD |
| Sarvam 105B | 70,1 % | 55,8 % | 30,7 % | 25,4 % | 0,072 USD |

Segun la model card, los modelos de chat recibieron un unico prompt con los 1.117 codigos del campo mas 20 ejemplos aleatorios; los modelos de decision (Jev, Clef) respondieron a preguntas de opcion multiple, con la fuente dividida en dos pasos debido al limite de 255 opciones. Los costes estan a precio de lista estandar y no incluyen el descuento del Batch API de Claude.

## Requisitos de hardware
- VRAM estimada para el adaptador solo: 0,7 GB en disco. El modelo base Qwen3-8B en precision BF16 ocupa aproximadamente 16 GB, por lo que una GPU de 24 GB (RTX 4090, L4, A10) es suficiente para inferencia en BF16 con margen para el contexto.
- Para cuantizacion de 8 bits del modelo base, la huella baja a unos 8-9 GB y cabe en GPUs consumer de 12 GB; en Q4 el modelo base ronda 4-5 GB y podria caber en GPUs de 8 GB o incluso CPU con llama.cpp.
- GPU recomendadas: A100 40/80 GB, H100 para lotes grandes en vLLM; RTX 4090/5090 para produccion de bajo volumen; portatiles con 8-16 GB para pruebas con la version GGUF.
- Opciones de despliegue: vLLM para servicio en produccion en GPU; llama.cpp con los archivos GGUF para ejecucion offline; el adaptador PEFT tambien puede cargarse directamente con la libreria `transformers` + `peft`.
- Latencia y throughput no estan publicados en la informacion disponible. El coste hospedado reportado es de 0,03 USD por 1.000 informes en Portweights, equivalente a unos 116 tokens de entrada y 37 de salida por informe.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento (media 4 campos en 1.000 informes) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (v1.1, LoRA sobre Qwen3-8B) | 8B base + LoRA rank 32 | No disponible | Nature 90,6 / Part 90,8 / Event 72,4 / Source 67,2 | Apache 2.0 | Hugging Face, Portweights |
| Claude Opus 5.5 | No disponible | No disponible | 79,9 / 78,1 / 66,5 / 60,6 | Propietaria | API Anthropic |
| DeepSeek V4.1 Flash | No disponible | No disponible | hasta 77,8 / 70,4 / 52,0 / 53,8 | Propietaria (API) | API Sarvam / DeepSeek |
| ModernBERT-base (clasificador afinado) | Base encoder ~150M | No disponible | 87,3 / 86,6 / 64,2 / 59,5 | MIT/Apache (segun version) | Hugging Face |
| Qwen3-1.7B + LoRA | 1,7B | No disponible | 88,9 / 88,0 / 66,2 / 61,7 | Apache 2.0 | Hugging Face |

Nota: los datos de contexto de los modelos comparados no estan en la informacion proporcionada. Este adaptador lidera los cuatro campos en la muestra de 1.000 informes con un coste 176 veces menor que Claude Opus 5.5.

## Limitaciones y advertencias
- Entrenado exclusivamente en ingles y sobre narrativas OSHA estadounidenses; su rendimiento en otros idiomas u otros marcos regulatorios no esta documentado.
- La precision en los campos Event (70,0 %) y Source (67,1 %) a codigo completo es sustancialmente inferior a la de Nature y Part of body, por lo que estos dos campos requieren revision humana en flujos sensibles.
- El modelo devuelve una confianza autodeclarada; no hay calibracion publicada, de modo que el umbral de autoaceptacion debe validarse con datos propios antes de usarlo en produccion.
- La comparativa frente a modelos propietarios se hizo con un unico prompt por modelo; prompts mas elaborados o mayor esfuerzo podrian elevar sus resultados y reducir la ventaja.
- Los resultados de la comparativa usan el adaptador en precision completa, no los archivos GGUF; la version cuantizada puede perder precision.
- El modelo puede alucinar codigos fuera de la taxonomia; se recomienda validar la salida contra la lista oficial de codigos OIICS 3.0 antes de persistirla.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero la responsabilidad del cumplimiento regulatorio recae en el usuario final.
- No esta documentada la longitud de contexto efectiva heredada de Qwen3-8B; narrativas muy largas podrian truncarse.

## Enlaces
- Repositorio principal en Hugging Face: https://huggingface.co/Gydeai/oiics-3.0-qwen3-8b-lora
- Space de ejemplo con 20 informes aleatorios: https://huggingface.co/spaces/Gydeai/workplace-injury-coder
- Version GGUF para llama.cpp: https://huggingface.co/Gydeai/workplace-injury-coder-us-osha-GGUF
- Dataset de benchmark y predicciones: https://huggingface.co/datasets/Gydeai/oiics-3.0-injury-coding-bench
- Servicio hospedado (Portweights): https://portweights.com/try?ref=hf-oiics
- Documentacion de API de Sarvam (usada para la comparativa): https://docs.sarvam.ai/api/token-factory
- Documentacion de Jev de TypeSafe: https://docs.typesafe.ai/introduction

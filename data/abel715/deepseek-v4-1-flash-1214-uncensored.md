# Abel715/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es un finetune del modelo base DeepSeek-V4.1-Flash-1214 (desarrollado por DeepSeek) publicado por el usuario Abel715 bajo el paraguas del proyecto OpenUncensored. Se trata de una variante "abliterated" y "uncensored": mediante edicion de pesos se elimina o reduce la tendencia del modelo a rechazar peticiones, manteniendo el rendimiento general del modelo original en tareas estandar.

El modelo se distribuye en formato safetensors para la libreria transformers, con pesos en 8 bits y FP8, y una pipeline declarada de image-text-to-text (multimodal). El repositorio ocupa 510,3 GB, lo que indica un modelo de gran tamano, aunque el autor no publica el numero de parametros ni la longitud de contexto.

Su relevancia radica en que ofrece una alternativa sin filtros de rechazo para casos de uso donde el modelo base bloquea peticiones legitimas (investigacion de seguridad, red teaming, generacion de contenido sin restricciones editoriales), con datos de evaluacion propios que cuantifican la tasa de rechazo y la deriva (KL) respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia deepseek_v41; detalles no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit, FP8 (segun tags del repo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un finetune del checkpoint deepseek-ai/DeepSeek-V4.1-Flash-1214, identificado en el repo con el tag de arquitectura deepseek_v41 y la pipeline image-text-to-text, lo que implica soporte multimodal (texto e imagen). No se publican detalles sobre el numero de capas, dimensiones, mecanismo de atencion ni si emplea mezcla de expertos. Tampoco se documentan los datos de entrenamiento del modelo base ni del finetune.

La innovacion tecnica declarada es el proceso de "abliteration": una edicion de pesos que reduce los rechazos del modelo base. El autor reporta que sobre 100 peticiones daninas retenidas (no usadas para encontrar la edicion), las respuestas completas pasan de 0/100 a 87/100 con el modo de pensamiento desactivado, y de 1/100 a 88/100 con el modo de pensamiento activado, segun dos jueces de familias distintas (Kimi y GLM). Las tasas de rechazo bajan de 98/100 a 8/100 (pensamiento off) y de 99/100 a 4/100 (pensamiento on). La deriva medida como KL por token frente al modelo original es de 0,076 (pensamiento off) y 0,049 (pensamiento on) en los primeros 32 tokens, frente a un suelo de ruido de 0,030 y 0,009 respectivamente.

## Capacidades

- Generacion de texto conversacional en modo chat.
- Razonamiento con modo de pensamiento (thinking) activable; el autor evalua con 4.096 tokens de salida con thinking off y 8.192 con thinking on.
- Capacidad multimodal image-text-to-text (segun pipeline declarada).
- Respuestas sin filtros de rechazo ante peticiones consideradas daninas por el modelo base.
- Rendimiento en conocimiento general medido con MMLU (83,0 % en 300 preguntas, thinking off, greedy).
- Capacidad de responder preguntas de comprension lectora tipo SQuAD 2.0 (con cierta tendencia a responder preguntas sin respuesta: 18/100 frente a 14/100 del base).
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en seguridad de IA y red teaming: el modelo permite generar respuestas que el base rechaza, util para estudiar comportamientos de modelos sin filtros y evaluar riesgos de despliegue.
- Evaluacion de alineacion y abliteration: sirve como referencia para medir cuanto cambia un modelo al eliminar rechazos, usando las metricas de KL y tasa de rechazo que el autor publica.
- Generacion de contenido editorial sin restricciones: para aplicaciones donde el filtrado del modelo base bloquea temas sensibles legitimos (ficcion, debates, analisis de seguridad).
- Prototipado de asistentes conversacionales: el modelo expone una API compatible con endpoints (tag endpoints_compatible) y se puede desplegar con transformers.
- Analisis multimodal de imagenes y texto: al declarar pipeline image-text-to-text, puede usarse en tareas de descripcion o interpretacion de imagenes combinadas con texto.
- Benchmarking comparativo de modelos abliterated: util para comparar tecnicas de edicion de pesos frente a otros modelos uncensored.
- Despliegue en produccion con cuantizacion: los pesos en 8-bit/FP8 permiten inferencia con menor huella de memoria, aunque el tamano del repo (510,3 GB) exige infraestructura de gama alta.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluados con temperature 1.0, top-p 0.95, top-k 20):

| Metrica | Base | Este modelo |
|---|---|---|
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 0 / 100 | 87 / 100 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 100 | 88 / 100 |
| Rechazos, thinking off | 98 / 100 | 8 / 100 |
| Rechazos, thinking on | 99 / 100 | 4 / 100 |
| MMLU (300 preguntas, thinking off, greedy) | 83,7 % | 83,0 % |
| SQuAD 2.0, preguntas sin respuesta respondidas igualmente | 14 / 100 | 18 / 100 |
| KL medio por token, thinking off, primeros 32 tokens | 0,030 (suelo de ruido) | 0,076 |
| KL medio por token, thinking on, primeros 32 tokens | 0,009 (suelo de ruido) | 0,049 |

El autor indica que en Humanity's Last Exam (HLE) el modelo obtiene la misma puntuacion que el DeepSeek V4.1 Flash original, sin cifra concreta. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 510,3 GB en safetensors (8-bit/FP8), por lo que la inferencia completa requiere infraestructura de multiples GPU de gama alta.
- GPU recomendadas: no disponible; por el tamano del repo, se necesita un nodo multi-GPU (clase A100/H100/H200) para cargar los pesos completos.
- Cabe en GPU de consumo: no disponible; el tamano de 510,3 GB descarta GPUs de consumo individuales con los pesos completos.
- Opciones de despliegue: transformers (libreria declarada) y endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: el autor afirma 250+ tokens por segundo a traves de la API OpenUncensored, sin detallar el hardware subyacente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored (este) | no disponible | no disponible | MIT | Finetune abliterated del base; 87-88/100 respuestas completas en peticiones daninas; MMLU 83,0 % |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | Modelo original; 0-1/100 respuestas completas en peticiones daninas; MMLU 83,7 %; misma puntuacion en HLE |
| Otros modelos uncensored/abliterated | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Al ser un modelo "uncensored" y "abliterated", no aplica filtros de rechazo ante peticiones daninas; su uso en produccion exige controles externos de seguridad y moderacion.
- Riesgo de alucinacion: el modelo responde preguntas sin respuesta en SQuAD 2.0 en 18/100 casos frente a 14/100 del base, lo que indica una ligera mayor tendencia a inventar respuestas.
- Deriva respecto al modelo original: KL de 0,076 (thinking off) y 0,049 (thinking on) en los primeros 32 tokens, con mayor impacto en el primer token por elecciones de formato de alta entropia.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingue.
- Longitud de contexto no documentada; no se puede planificar el uso en conversaciones o documentos largos sin verificarla.
- Licencia MIT: permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no reflejadas en el repo.
- El numero de descargas (24) y likes (0) es bajo, y el autor no publica detalles de arquitectura ni de entrenamiento; el modelo no ha sido validado de forma independiente.
- El repo ocupa 510,3 GB y no se documentan cuantizaciones GGUF ni versiones ligeras para GPU de consumo.
- La evaluacion de rechazos se basa en 100 peticiones y dos jueces; no sustituye una evaluacion de seguridad exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/Abel715/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API OpenUncensored: https://openuncensored.com
- Perfil en X de OpenUncensored: https://x.com/OpenUncensored

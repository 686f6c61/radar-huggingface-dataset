# danish-foundation-models/DFM-Mimir

## Resumen

DFM-Mimir es un modelo de lenguaje de aproximadamente 1.000 millones de parametros desarrollado por Danish Foundation Models (DFM), un consorcio de investigacion danes, y entrenado en la infraestructura SDU UCloud. Se trata de un modelo entrenado desde cero sobre la arquitectura Hierarchical Reasoning Model (HRM-Text), una variante que combina razonamiento jerarquico con generacion de texto, y esta afinado para instrucciones y conversacion. Su proposito declarado es ofrecer un modelo competitivo en ingles y state of the art en danes utilizando exclusivamente datos de entrenamiento permisibles, es decir, sin recurrir a corpus de procedencia dudosa o no licenciada.

El modelo se entrena sobre una mezcla de 161 conjuntos de datos que suman aproximadamente 70.479 millones de tokens por epoca, con un vocabulario de 262.144 entradas y una ventana de contexto de 4.096 tokens. Segun la model card, supera al HRM-Text 1B original y compite con modelos frontier de mayor tamano como Qwen 3.5 4B y Gemma 4 E2B en una bateria de 20 benchmarks que cubren ingles, matematicas, codigo y danes.

La relevancia actual de Mimir radica en dos factores: por un lado, demuestra que un modelo de ~1B entrenado con datos eticos y permisibles puede alcanzar rendimientos cercanos a modelos varias veces mayores en tareas de conocimiento y razonamiento; por otro, cubre el hueco de modelos fundacionales de calidad para el danes, un idioma con escasa representacion en el ecosistema open source. La licencia Apache 2.0 facilita su adopcion tanto en investigacion como en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HRM-Text (Hierarchical Reasoning Model, variante de texto) |
| Parametros totales | ~1.786.775.040 (~1B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | danes (da), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano oculto | 1.536 |
| Capas | 16 |
| Cabezas de atencion | 12 |
| Tamano de vocabulario | 262.144 |
| Pasos de entrenamiento | 1.750.000 |
| Tokens por epoca | ~70.479 millones |
| Tamano del repo | 1.122,4 GB |

## Arquitectura y entrenamiento

Mimir se basa en HRM-Text, una arquitectura de razonamiento jerarquico orientada a generacion de texto, implementada mediante un fork del repositorio HRM-Text y ejecutada con la libreria transformers. El modelo cuenta con 16 capas, un tamano oculto de 1.536 y 12 cabezas de atencion, con un vocabulario extenso de 262.144 tokens que favorece la cobertura multilingue (danes e ingles) y la tokenizacion eficiente de texto nordico. La ventana de contexto es de 4.096 tokens, un valor contenido que condiciona los casos de uso con documentos largos.

El entrenamiento se realizo desde cero sobre una mezcla de 161 datasets que totalizan aproximadamente 70.479 millones de tokens por epoca, a lo largo de 1.750.000 pasos. La model card enfatiza que todos los datos son permisibles, lo que constituye una de las principales aportaciones del proyecto: demostrar que es posible obtener rendimiento competitivo sin depender de corpus de origen opaco. El modelo esta afinado para instrucciones y conversacion (instruction-tuned, conversational). No se detalla en la informacion disponible si se emplearon tecnicas de RLHF o DPO, ni la composicion exacta del dataset por idioma o dominio.

## Capacidades

- Generacion de texto en danes e ingles con calidad competitiva para su tamano.
- Razonamiento y conocimiento general: resultados solidos en MMLU, BoolQ, Winogrande, Hellaswag y ARC-C.
- Matematicas: resolucion de problemas aritmeticos y de razonamiento numerico (GSM8K, MATH).
- Generacion de codigo: capacidad funcional en HumanEval, muy superior a la del HRM-Text 1B original.
- Comprension lectora y extraccion de respuestas (DROP, WikiQA).
- Tareas linguisticas danesas: analisis de sentimiento, correccion gramatical (GEC), traduccion automatica (WMT) y resumen de noticias (N.News).
- Seguimiento de instrucciones (IFEval), con buen rendimiento en danes.
- Afinado para conversacion multi-turno e instrucciones.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion.
- Capacidades de vision o audio: no disponibles.
- Modo thinking explicito: no disponible en la informacion.

## Casos de uso

- Atencion al cliente en danes: el modelo puede gestionar conversaciones multi-turno en danes con un rendimiento en IFEval de 63,9, adecuado para asistentes de soporte en empresas danesas que necesiten desplegar inferencia en hardware modesto.
- Generacion y correccion de texto en danes: con un 85,6 de EM en GEC y 96,1 de F1 en DaLA, es util para herramientas de edicion, correccion gramatical y mejora de redaccion en danes.
- Traduccion danes-ingles: su chrF de 53,9 en WMT permite integrarlo en pipelines de traduccion automatica de bajo coste o como modelo de referencia en investigacion linguistica nordica.
- Analisis de sentimiento en redes sociales: el 67,4 de accuracy en Angry Tweets lo hace apto para monitorizacion de opinion en danes sobre datos de Twitter y foros.
- Asistencia educativa en matematicas: con un 89,9 en GSM8K, puede emplearse en tutores automaticos que resuelvan y expliquen problemas aritmeticos paso a paso para estudiantes de primaria y secundaria.
- Generacion de codigo en entornos con recursos limitados: su 56,7 en HumanEval permite autocompletado y generacion de funciones en editores o pipelines de CI/CD donde no sea viable desplegar modelos de mayor tamano.
- Investigacion en modelos fundacionales eticos: sirve como base para estudiar el impacto de datos permisibles en el rendimiento, al ser reproducible y de licencia Apache 2.0.
- Resumen de noticias en danes: con un chrF de 35,87 en N.News, puede emplearse para generar resumenes automaticos de articulos periodisticos daneses.

## Benchmarks y rendimiento

Resultados en ingles (conjuntos completos):

| Modelo | BoolQ | Winogrande | Hellaswag | MMLU | ARC-C | DROP | GovRep. | Media |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Mimir 1B | 87,8 | 73,5 | 67,3 | 57,5 | 81,6 | 83,1 | 32,0 | 69,0 |
| HRM-Text 1B | 87,5 | 70,4 | 60,4 | 58,7 | 82,2 | 78,1 | 25,4 | 66,1 |
| Qwen 3.5 0.8B | 69,8 | 48,9 | 37,0 | 51,5 | 68,4 | 45,2 | 32,5 | 50,5 |
| Gemma 3 1B | 62,4 | 49,1 | 30,6 | 37,5 | 43,5 | 7,0 | 29,5 | 37,1 |
| OLMo 2 1B | 67,2 | 51,0 | 42,4 | 41,6 | 48,1 | 12,4 | 37,7 | 42,9 |
| Qwen 3.5 4B | 87,0 | 70,0 | 83,2 | 75,8 | 92,9 | 48,0 | 27,9 | 69,3 |
| Gemma 4 E2B (think) | 83,4 | 63,0 | 55,8 | 72,0 | 86,8 | 70,8 | 34,7 | 66,6 |

Resultados en matematicas y codigo:

| Modelo | GSM8K | MATH | HumanEval | Media |
|---|---:|---:|---:|---:|
| Mimir 1B | 89,9 | 45,8 | 56,7 | 64,1 |
| HRM-Text 1B | 84,8 | 56,0 | 0,0 | 46,9 |
| Qwen 3.5 0.8B | 49,1 | 36,1 | 30,5 | 38,6 |
| Gemma 3 1B | 49,7 | 37,2 | 42,7 | 43,2 |
| OLMo 2 1B | 59,4 | 18,8 | 15,9 | 31,4 |
| Qwen 3.5 4B | 60,5 | 56,5 | 78,0 | 65,0 |
| Gemma 4 E2B | 88,3 | 64,2 | 73,8 | 75,4 |

Resultados en danes (medias):

| Modelo | Media danes |
|---|---:|
| Mimir 1B | 56,8 |
| HRM-Text 1B | 21,7 |
| Qwen 3.5 0.8B | 34,2 |
| Gemma 3 1B | 36,8 |
| OLMo 2 1B | 28,9 |
| Qwen 3.5 4B | 49,2 |
| Gemma 4 E2B (think) | 49,9 |
| Munin-Apertus 8B | 45,6 |
| Munin-Qwen 9B | 43,9 |

En el conjunto de benchmarks daneses, Mimir 1B obtiene la mejor media (56,8) pese a tener un orden de magnitud menos de parametros que los Munin de 8-9B. Destaca especialmente en DaLA (96,1 F1) y GEC (85,6 EM), donde supera ampliamente a todos los competidores. En matematicas y codigo, su 89,9 en GSM8K es el segundo mejor de la comparativa, solo por detras de Gemma 4 E2B en modo think (90,3).

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,6 GB solo para pesos (1,79B parametros), mas overhead de activaciones y KV cache; en la practica, entre 4 y 6 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 2 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: en torno a 1 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente; en entornos de servidor, A100, H100 o L40S ofrecen margen para lotes grandes.
- Cabe en GPU consumer: si, en practicamente todas las GPU con 8 GB o mas, e incluso en algunas integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (libreria nativa del modelo), vLLM y TGI para servido en produccion, llama.cpp y Ollama si se generan pesos GGUF (no confirmado en la informacion disponible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media ingles | Media danes | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| DFM-Mimir 1B | ~1B | 4.096 | 69,0 | 56,8 | Apache 2.0 | Hugging Face |
| HRM-Text 1B | ~1B | no disponible | 66,1 | 21,7 | no disponible | Hugging Face |
| Qwen 3.5 0.8B | ~0,8B | no disponible | 50,5 | 34,2 | no disponible | Hugging Face |
| Gemma 3 1B | ~1B | no disponible | 37,1 | 36,8 | no disponible | Hugging Face |
| Qwen 3.5 4B | ~4B | no disponible | 69,3 | 49,2 | no disponible | Hugging Face |
| Gemma 4 E2B (think) | ~2B efectivos | no disponible | 66,6 | 49,9 | no disponible | Hugging Face |

Mimir 1B iguala o supera a Qwen 3.5 4B en la media de ingles (69,0 frente a 69,3, practicamente empatados) con una cuarta parte de los parametros, y supera claramente a todos los modelos comparados en danes. Su principal desventaja frente a los modelos de 4B es la ventana de contexto (4.096 tokens) y el rendimiento en HumanEval y MATH, donde Qwen 3.5 4B y Gemma 4 E2B son superiores.

## Limitaciones y advertencias

- Ventana de contexto limitada a 4.096 tokens: no es adecuado para documentos largos, conversaciones muy extensas ni tareas de retrieval con mucho contexto inyectado.
- Cobertura linguistica restringida a danes e ingles; el rendimiento en otros idiomas, incluido el castellano, no esta documentado y previsiblemente sera bajo.
- Riesgo de alucinacion inherente a los modelos de ~1B, especialmente en tareas de conocimiento factual y razonamiento complejo.
- Rendimiento en HumanEval (56,7) y MATH (45,8) inferior al de modelos de 4B como Qwen 3.5 4B o Gemma 4 E2B; no es la mejor opcion para generacion de codigo en produccion exigente.
- Resultados en Daisy (9,6 EM) y Hellaswag-DA (35,3) bajos en terminos absolutos, lo que sugiere dificultades en comprension lectora larga y razonamiento en danes.
- No hay informacion publicada sobre sesgos, datos de RLHF/DPO ni evaluaciones de seguridad; se recomienda auditoria previa a despliegues sensibles.
- El repo ocupa 1.122,4 GB, un tamano desproporcionado para un modelo de 1,79B parametros, probablemente por artefactos de entrenamiento o checkpoints intermedios; conviene descargar solo los archivos necesarios.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las licencias de los 161 datasets subyacentes si redistribuye derivados.
- La model card advierte de seguir las instrucciones de uso para evitar que el modelo opere fuera de su dominio previsto; no se detallan dichas instrucciones en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/danish-foundation-models/DFM-Mimir
- Informe tecnico (arXiv): https://arxiv.org/pdf/2608.13517
- Repositorio HRM-Text (fork base): https://github.com/schneiderkamplab/HRM-Text

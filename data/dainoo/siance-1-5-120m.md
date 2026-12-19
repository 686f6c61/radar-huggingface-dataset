# DAINOO/Siance-1.5-120M

## Resumen

Siance-1.5-120M es un modelo de lenguaje pequeño (SLM) de aproximadamente 120 millones de parámetros, desarrollado desde cero por DAINOO. Forma parte de la familia Siance, orientada a conversación en español e inglés con soporte explícito de memoria externa y uso de herramientas. Su propuesta diferencial no es la escala, sino un diseño que prioriza la honestidad epistémica: el modelo está entrenado para responder "no lo sé" en lugar de inventar datos cuando no tiene evidencia.

La versión 1.5 corresponde a la corrida `medium2` y mantiene la misma receta de ajuste supervisado (SFT) con LoRA que la versión 1.4, incorporando un banco de hechos ampliado (114 países y alrededor de 195 hechos libres), mayor peso en tareas de memoria y una mezcla reducida (3 % + 1 %) de charla y cuentos en inglés. La arquitectura es de estilo Llama y los pesos se distribuyen en un formato propio (`SIAN`/`siance-web-1`, fp16) pensado para el motor web de Siance, no como checkpoint estándar de `transformers`.

Su relevancia actual reside en el nicho de modelos ultraligeros desplegables en entornos con recursos muy limitados, con licencia Apache 2.0 y enfoque en español, un idioma con menos oferta de SLM entrenados desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Llama, entrenado desde cero |
| Parametros totales | ~120M (~125M segun la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en fp16 en formato propio) |
| Idiomas soportados | Espanol e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propio `SIAN`/`siance-web-1` (`siance_web_15_medium2.bin`, fp16) + `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de estilo Llama, entrenada desde cero por DAINOO con un tamano aproximado de 120 millones de parametros. La model card no detalla el numero de capas, dimensiones de atencion o configuracion exacta del transformer, por lo que esos datos figuran como no disponibles.

El entrenamiento de esta version combina una fase base desde cero con un ajuste supervisado (SFT) mediante LoRA, la misma receta empleada en la version 1.4 (`medium`). Los datos de SFT de la version 1.5 incluyen un banco de hechos ampliado (114 paises y unos 195 hechos libres), un mayor peso en tareas de memoria y una mezcla pequena de charla y cuentos en ingles (3 % + 1 %). El modelo esta disenado para operar con memoria externa estructurada en tres componentes: `conv` para la conversacion, `kb` para conocimiento y `math` para calculos. No se especifica el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en espanol e ingles.
- Uso de herramientas (tool use) mediante memoria externa estructurada (`conv`, `kb`, `math`).
- Gestion de memoria de conversacion y recuperacion de hechos desde un banco de conocimiento externo.
- Calculo aritmetico delegado a un modulo externo (`math`).
- Comportamiento calibrado para admitir desconocimiento: el modelo esta entrenado para responder "no lo se" cuando no hay evidencia, en lugar de alucinar.
- Capacidad multilingue limitada a espanol e ingles.
- No se documentan capacidades de vision, audio, modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Asistente conversacional ligero en espanol: el modelo puede gestionar dialogos de varios turnos apoyandose en la memoria externa `conv`, lo que permite mantener coherencia sin necesidad de una ventana de contexto grande.
- Chatbot de atencion al cliente con base de conocimiento controlada: usando el modulo `kb`, el modelo responde consultas factuales limitadas a un banco de hechos curado y admite desconocimiento cuando la pregunta queda fuera de ese banco.
- Agente de calculo asistido: el modulo `math` permite delegar operaciones aritmeticas, util en asistentes educativos o de contabilidad basica donde se prioriza exactitud sobre fluidez.
- Despliegue en entornos con recursos muy limitados: con ~120M de parametros en fp16, el modelo cabe en CPU y en GPUs de gama baja, lo que lo hace adecuado para prototipos, demos web o dispositivos embebidos.
- Evaluacion de tecnicas de honestidad epistémica: el modelo sirve como banco de pruebas para investigar calibracion y rechazo de respuestas sin evidencia en modelos pequenos.
- Base para fine-tuning especifico de dominio: al estar bajo Apache 2.0 y entrenado desde cero, puede ajustarse con LoRA para tareas verticales en espanol sin restricciones de licencia.
- Educacion e investigacion en SLM: su receta documentada (entrenamiento desde cero + SFT con LoRA + memoria externa) lo convierte en un caso de estudio reproducible para quienes investigan modelos pequenos.

## Benchmarks y rendimiento

La model card reporta una bateria externa propia del 28 de noviembre de 2026 con 55 casos, configuracion `wiki:false` y una sola corrida, comparada con la version 1.4:

| Metrica | Siance 1.5 | Siance 1.4 |
|---|---|---|
| Memoria (casos acertados) | 7/7 | 5/7 |
| Mensajes con varios hechos ("multi") | 1/4 | 3/4 |
| Recordar el nombre | No disponible (empeora respecto a 1.4) | No disponible |
| Fallos por invencion sin evidencia | 0/8 | 0/8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor advierte que los examenes propios provienen de los mismos generadores del entrenamiento y no garantizan desempeno con usuarios reales.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,25-0,5 GB en fp16 para los pesos (~120M parametros), mas el overhead del motor y del tokenizador.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo esta disenado para ejecutarse incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: el modelo se distribuye en formato propio `SIAN` para el motor web de Siance; no es un checkpoint de `transformers`, por lo que no es directamente compatible con vLLM, llama.cpp, Ollama o TGI sin conversion previa (no documentada).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Siance-1.5-120M | ~120M | No disponible | es, en | Apache 2.0 | Formato propio SIAN |
| SmolLM2-135M | 135M | No disponible en esta ficha | en (principalmente) | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-0.5B | 500M | No disponible en esta ficha | multilingue | Apache 2.0 | safetensors, GGUF |

La comparativa se limita a parametros, licencia y formato, ya que no hay datos de rendimiento comparables publicados para Siance-1.5-120M. Frente a alternativas como SmolLM2-135M o Qwen2.5-0.5B, Siance destaca por su enfoque en espanol entrenado desde cero y su mecanismo de memoria externa, pero carece de soporte en ecosistemas estandar de inferencia y de benchmarks publicos comparables.

## Limitaciones y advertencias

- Es un modelo de 120M de parametros: falla, se equivoca y no sustituye a un modelo grande, segun advierte el propio autor.
- En la bateria externa empeora respecto a 1.4 en mensajes con varios hechos (1/4 frente a 3/4) y en recordar el nombre.
- Riesgo de alucinacion reducido por diseno (0/8 fallos por invencion sin evidencia en la bateria reportada), pero no eliminado; los examenes propios no garantizan desempeno con usuarios reales.
- Los pesos estan en un formato propio (`SIAN`/`siance-web-1`) no compatible con `transformers` ni con motores estandar como vLLM, llama.cpp, Ollama o TGI; el uso requiere el motor web de Siance.
- Longitud de contexto no documentada, lo que limita la planificacion de despliegues en produccion.
- Soporte multilingue restringido a espanol e ingles.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero el formato propietario de pesos puede condicionar la portabilidad.
- La model card aclara que Siance AI es de DAINOO y no tiene relacion con Siance Technology ni con consultoras, Seedance o Seance AI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DAINOO/Siance-1.5-120M
- Todos los modelos de DAINOO: https://huggingface.co/DAINOO
- Chat web de Siance: https://siance-chat.vercel.app
- Siance 1.4: https://huggingface.co/DAINOO/siance-1.4-medium
- Siance 1.3: https://huggingface.co/DAINOO/Siance-1.3-120M
- Siance 1.2: https://huggingface.co/DAINOO/Siance-1.2-120M
- Siance 1.1: https://huggingface.co/DAINOO/Siance-1.1-120M
- Siance 1.0: https://huggingface.co/DAINOO/Siance-1-120M
- Siance piloto: https://huggingface.co/DAINOO/Siance-1-piloto

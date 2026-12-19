# Kamallucky999/Evidence-Ledger-Qwen3.5-2B-LoRA

## Resumen

Evidence Ledger Qwen3.5-2B LoRA es un adaptador LoRA de bajo rango sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario Kamallucky999. Su proposito es asistir en la revision de curriculos: compara una descripcion de puesto con un curriculo ficticio y exige citas textuales (lineas de evidencia), detecta carencias concretas y propone pasos siguientes veraces, evitando recomendaciones de contratacion.

El adaptador se entrena mediante ajuste fino supervisado de chat sobre un conjunto de datos sintetico en ingles denominado `evidence_ledger_v2`, ampliado a 19.995 filas. Es un prototipo de investigacion, no un sistema de seleccion de personal, y su evaluacion se limita a una comparacion de preferencia con el modelo padre sin validacion humana independiente.

Es relevante como ejemplo de adaptacion especializada de un modelo pequeno (2B) para una tarea acotada de verificacion documental, con transparencia sobre el sobreajuste observado en la curva de validacion y sobre las limitaciones del protocolo de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5-2B |
| Parametros totales | No disponible (adaptador de 87.322.136 bytes; modelo base de 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base Qwen/Qwen3.5-2B mediante PEFT con rango 32, alpha 64 y dropout 0.05. Los modulos objetivo del LoRA son `q_proj`, `k_proj`, `v_proj`, `o_proj`, `up_proj`, `gate_proj` y `down_proj`. El entrenamiento consistio en ajuste fino supervisado de chat durante 7 epocas, con tasa de aprendizaje maxima de 0.0003, programacion coseno, proporcion de calentamiento de 0.1 y decaimiento de peso de 0.01. El calculo de perdida sobre tokens de entrada se desactivo.

Los datos proceden de un conjunto sintetico en ingles (`evidence_ledger_v2`) ampliado a 19.995 filas mediante Adaption Adaptive Data. Cada ejemplo empareja una descripcion de puesto y un curriculo ficticio con una revision basada en evidencia. Las curvas registradas muestran perdida de entrenamiento decreciente (0.9819 en el paso 265 hasta 0.4161 en el paso 1309) mientras la perdida de validacion aumenta de 0.9165 a 1.0570, lo que sugiere sobreajuste. Los pesos publicados corresponden al checkpoint final de la epoca 7.

## Capacidades

- Generacion de texto en ingles orientada a revision de curriculos.
- Extraccion de citas textuales (lineas de evidencia) de un documento fuente.
- Puntuacion estructurada de habilidades segun evidencia (2 puntos para implementacion, 1 para trabajo parcial, 0 sin evidencia).
- Identificacion de carencias y propuesta de pasos siguientes veraces.
- Conversacion de un solo turno con plantilla de chat; el ejemplo desactiva el modo de razonamiento (`enable_thinking=False`).
- No se documentan capacidades de tool calling, agentes, vision ni audio.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Revision de curriculos propios: un candidato puede contrastar su curriculo redactado contra una oferta concreta y obtener citas de las lineas que respaldan cada habilidad, util para corregir afirmaciones no sustentadas antes de enviar la candidatura.
- Autoevaluacion de brechas de competencias: el modelo senala que habilidades de la oferta no tienen evidencia en el curriculo y sugiere un paso formativo concreto, apropiado para planificar desarrollo profesional.
- Preparacion de entrevistas tecnicas: el candidato puede pedir al modelo que identifique que afirmaciones de su curriculo son verificables y cuales requeririan ejemplos adicionales, gracias a la exigencia de citas lineales.
- Prototipado de herramientas de coaching de carrera: desarrolladores pueden integrar el adaptador en un asistente conversacional interno que revise documentos redactados (redactados o anonimizados) sin emitir juicios de contratacion.
- Investigacion sobre evaluacion con evidencia: el adaptador sirve como caso de estudio para medir hasta que punto un modelo pequeno de 2B puede mantener trazabilidad de citas en tareas de verificacion documental.
- Generacion de conjuntos de datos sinteticos de revision: el modelo puede usarse para producir borradores de revisiones etiquetadas por linea que luego se revisan manualmente, aprovechando el formato de salida estructurado que aprendio.
- Demostracion educativa de LoRA y PEFT: el repositorio incluye un ejemplo de carga con Transformers y PEFT, util para ensenar adaptacion de bajo rango sobre modelos Qwen3.5.

## Benchmarks y rendimiento

| Metrica (Adaption AutoScientist, sobre este dataset) | Tasa de victoria mostrada |
|---|---:|
| Modelo padre Qwen3.5-2B | 42% |
| Adaptador Evidence Ledger 2B | 59% |

La comparacion la realizo un juez LLM sobre ejemplos de la misma familia de datos que el conjunto de entrenamiento. Los valores mostrados suman 101% por redondeo independiente. El recuento de comparaciones y los detalles del juez no estaban disponibles. No hay validacion humana independiente ni fuera de dominio.

| Paso | Perdida de entrenamiento | Perdida de validacion |
|---:|---:|---:|
| 265 | 0.9819 | 0.9165 |
| 526 | 0.7100 | 0.9253 |
| 787 | 0.7915 | 0.9676 |
| 1.048 | 0.6052 | 1.0330 |
| 1.309 | 0.4161 | 1.0570 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia general para un modelo base de 2B en precision de 16 bits, se situaria en torno a 4-6 GB, pero no es un dato publicado por el autor.
- GPU recomendadas: no disponible. El ejemplo de carga usa `device_map="auto"` y `dtype="auto"`, lo que permite ejecucion en GPU consumer con memoria suficiente para el modelo base.
- Compatibilidad con GPU consumer: previsiblemente si en tarjetas con 8 GB o mas, aunque no se confirma en la documentacion.
- Opciones de despliegue: Transformers con soporte para Qwen3.5, Accelerate y PEFT (segun el ejemplo oficial). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Nota de compatibilidad: el ejemplo exportado registra `togethercomputer/Qwen3.5-2B` sin revision fijada; el ejemplo carga explicitamente `Qwen/Qwen3.5-2B` y no ha sido ejecutado de forma independiente por el autor para estos pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Evidence Ledger Qwen3.5-2B LoRA | Adaptador sobre base 2B | No disponible | 59% preferencia vs padre (juez LLM, mismo dominio) | Apache 2.0 | Hugging Face (PEFT) |
| Qwen/Qwen3.5-2B (padre) | 2B | No disponible | 42% preferencia en la misma evaluacion | Apache 2.0 | Hugging Face |
| Evidence Ledger Qwen3.5-4B LoRA (experimento previo) | Adaptador sobre base 4B | No disponible | 38% preferencia vs su padre (62%) | No disponible | Hugging Face |

No se dispone de comparativas con otros adaptadores de revision de curriculos ni con modelos de la misma categoria fuera de los citados.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; el conjunto de datos es sintetico y en ingles, lo que puede introducir sesgos de dominio y de estilo de redaccion.
- Riesgo de alucinacion: el autor advierte explicitamente de que el modelo puede inventar citas, pasar por alto negaciones y calcular mal totales. Cada pasaje citado debe verificarse contra el curriculo original.
- Sobreajuste: la perdida de validacion aumento de 0.9165 a 1.0570 entre la epoca 1.4 y la 7; los pesos publicados son el checkpoint final, no el de menor perdida de validacion.
- Evaluacion limitada: la tasa de victoria del 59% procede de un juez LLM sobre ejemplos de la misma familia de datos, sin validacion humana ni fuera de dominio; mide preferencia, no exactitud.
- Restricciones de uso: es un prototipo de investigacion para revisar documentos propios redactados. El autor prohibe explicitamente usarlo para clasificar o filtrar personas.
- Idioma: solo ingles.
- Licencia: Apache 2.0 en el adaptador y en el modelo base, lo que permite uso comercial, pero el prototipo no esta validado para produccion.
- Compatibilidad: el adaptador registra un modelo base distinto (`togethercomputer/Qwen3.5-2B`) sin revision fijada; conviene verificar la carga en el entorno propio.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Kamallucky999/Evidence-Ledger-Qwen3.5-2B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Experimento previo 4B: https://huggingface.co/Kamallucky999/Evidence-Ledger-Qwen3.5-4B-LoRA

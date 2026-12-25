# kunal13kashyap/clinical-note-generator

## Resumen

Clinical Note Generator es un ajuste fino de Qwen2.5-1.5B-Instruct orientado a la generacion automatica de notas clinicas estructuradas a partir de conversaciones medico-paciente. Lo desarrolla el usuario de Hugging Face kunal13kashyap y se distribuye unicamente como un unico archivo GGUF cuantizado en Q4_K_M (aproximadamente 0,918 GB), lo que permite ejecutarlo en equipos modestos con llama.cpp.

El modelo transforma un dialogo clinico en un objeto JSON con exactamente cinco campos de texto: `chief_complaint`, `history`, `medications`, `assessment` y `plan`. Se instruye al modelo para que utilice solo la informacion documentada en la conversacion y deje vacios los campos sin datos, en lugar de inventar detalles clinicos.

Su relevancia es limitada pero ilustrativa: es un prototipo de ingenieria de IA aplicada a documentacion clinica, entrenado con QLoRA sobre el conjunto publico ACI-BENCH (67 registros de entrenamiento y 20 de validacion), pensado para investigacion y fines educativos. No es un dispositivo medico ni debe usarse para diagnostico o documentacion clinica sin supervision profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct como modelo base) |
| Parametros totales | 1,5B (modelo base Qwen2.5-1.5B-Instruct); no disponible el recuento del ajuste LoRA |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4608 tokens (longitud maxima de secuencia usada durante el entrenamiento); no disponible la ventana nativa del modelo base en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (unico formato publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`gguf/Qwen2.5-1.5B-Instruct.Q4_K_M.gguf`, ~0,918 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5B parametros, y se ajusta mediante QLoRA en 4 bits con Unsloth. La configuracion de entrenamiento documentada es: rango LoRA 8, alpha 16, 2 epocas, tasa de aprendizaje 5e-5, longitud maxima de secuencia 4608 y semilla aleatoria 42. El entrenamiento se realizo sobre ACI-BENCH, con 67 registros de entrenamiento y 20 de validacion; los registros de test reservados no se usaron.

No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. Tampoco se describen innovaciones tecnicas adicionales (decodificacion especulativa, atencion linear, etc.). La salida esta restringida por instruccion a un objeto JSON con cinco campos de cadena, lo que convierte el ajuste en una tarea de generacion estructurada mas que en una tarea abierta.

## Capacidades

- Generacion de texto y conversion de conversaciones clinicas en notas estructuradas con cinco campos JSON fijos.
- Salida restringida a JSON con los campos `chief_complaint`, `history`, `medications`, `assessment` y `plan`.
- Instruccion explicita de no inventar datos: los campos sin informacion deben quedar vacios.
- Generacion en formato conversacional (`-cnv` en llama.cpp) para interaccion de varios turnos.
- Razonamiento y codigo: no documentados como capacidades del ajuste.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en documentacion clinica: usar el modelo para generar notas estructuradas a partir de transcripciones de ACI-BENCH y evaluar metricas de conformidad estructural y solapamiento lexico, comparando base frente a ajuste fino.
- Prototipado educativo: demostrar un pipeline completo de ajuste QLoRA con Unsloth y exportacion a GGUF en un entorno de bajo coste (GPU de Kaggle) para docentes y estudiantes.
- Pruebas de extraccion de campos: alimentar dialogos sinteticos y medir cuantas veces el modelo devuelve JSON valido con los cinco campos presentes, como test de regresion en un blog o repositorio.
- Asistente de borrador supervisado: generar un primer borrador de nota que un profesional revisa y edita, aprovechando la instruccion de dejar vacios los campos no documentados.
- Ejecucion local y privacidad: desplegar el GGUF con llama.cpp en una maquina sin GPU dedicada, manteniendo las conversaciones clinicas en el entorno local.
- Generacion de conjuntos de datos aumentados: producir notas de referencia para investigacion en NLP clinico, siempre con revision humana y sin uso asistencial.
- Demostracion de inferencia cuantizada: comparar el rendimiento del GGUF Q4_K_M en CPU frente a la version base en GPU para un proyecto de optimizacion de despliegue.

## Benchmarks y rendimiento

Resultados registrados sobre los mismos 20 ejemplos de validacion por el autor:

| Metrica | Modelo base | Modelo ajustado |
|---|---:|---:|
| JSON valido | 95 % | 90 % |
| Los cinco campos estructuralmente correctos | 40 % | 85 % |
| ROUGE-L | 0,1487 | 0,1813 |

El ajuste fino mejoro la conformidad estructural en 45 puntos porcentuales y el ROUGE-L en aproximadamente 0,0326, pero redujo la validez de JSON del 95 % al 90 %. El autor advierte que estas metricas no establecen exactitud factual clinica ni prueban ausencia de alucinaciones. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa aproximadamente 0,918 GB, por lo que la inferencia puede ejecutarse con alrededor de 1-2 GB de memoria disponible, dependiendo de la longitud de contexto activa.
- GPU recomendadas: no se especifican; el despliegue documentado es en CPU mediante llama.cpp.
- Cabe en GPU de consumo: si, en cualquier GPU con 2 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3060, RTX 4090), aunque el autor no proporciona mediciones.
- Opciones de despliegue: llama.cpp (`llama-cli -m Qwen2.5-1.5B-Instruct.Q4_K_M.gguf -cnv`); la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI, aunque no se documenta configuracion concreta. vLLM, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clinical-note-generator (este modelo) | 1,5B base | 4608 tokens de entrenamiento | JSON valido 90 %; 5 campos correctos 85 %; ROUGE-L 0,1813 en 20 ejemplos de validacion | Apache 2.0 | GGUF Q4_K_M en Hugging Face |
| Qwen2.5-1.5B-Instruct (modelo base) | 1,5B | no disponible en la informacion proporcionada | JSON valido 95 %; 5 campos correctos 40 %; ROUGE-L 0,1487 en la misma validacion | Apache 2.0 | pesos en Hugging Face (no verificado en esta ficha) |
| Otros modelos de documentacion clinica | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos es frente al modelo base; no se dispone de informacion sobre alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el modelo hereda los sesgos de Qwen2.5-1.5B-Instruct y de ACI-BENCH, cuyo contenido no se detalla.
- Riesgo de alucinacion: las metricas publicadas (ROUGE-L y conformidad estructural) no miden exactitud clinica; la validez de JSON bajo al 90 %, lo que implica un 10 % de salidas no parseables en validacion.
- Limitaciones de contexto e idioma: la ventana de entrenamiento fue de 4608 tokens; los idiomas soportados no estan documentados, por lo que no se garantiza el rendimiento fuera del idioma de ACI-BENCH.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor declara que el proyecto es un prototipo experimental para investigacion y educacion, no un dispositivo medico.
- Advertencia de produccion: prohibido su uso para diagnostico autonomo, decisiones de tratamiento o documentacion clinica sin supervision; toda nota generada requiere revision por un profesional sanitario cualificado.
- Tamano del dataset de entrenamiento muy reducido (67 registros) y validacion de solo 20 ejemplos: los resultados tienen alta varianza y no son extrapolables a entornos reales.
- Descargas y likes del repositorio a cero en el momento de la consulta; no hay evidencia de uso o validacion externa.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/kunal13kashyap/clinical-note-generator
- Archivo GGUF: https://huggingface.co/kunal13kashyap/clinical-note-generator/tree/main/gguf (ruta indicada en la model card: `./gguf/Qwen2.5-1.5B-Instruct.Q4_K_M.gguf`)
- Papeles, blogs, repositorios y demos adicionales: no disponibles en la informacion proporcionada.

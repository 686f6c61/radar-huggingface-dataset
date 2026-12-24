# nagarajan1320/machine-doctor-tamil

## Resumen

Machine Doctor Tamil es un adaptador LoRA de codigo abierto que convierte el modelo base Qwen/Qwen3.5-4B en un asistente de mantenimiento industrial centrado en la seguridad, pensado para pequenas y medianas empresas (MSME) de la India. Lo desarrolla Nagarajan R (@nagarajan1320) mediante la plataforma Adaption (AutoScientist) para el Adaptive Intelligence Challenge (Adaption x HackCulture, diciembre de 2026).

El problema que resuelve es concreto: en los clusters industriales de Tamil Nadu (Coimbatore, Hosur, Madurai, Chennai), los tecnicos describen fallos de maquinaria en tamil, Tanglish (tamil en alfabeto latino) o ingles sencillo, y los modelos generalistas responden con parrafos largos en ingles, omiten pasos de seguridad o inventan numeros de pieza. Este adaptador responde en el mismo estilo linguistico del usuario, prioriza el bloqueo y etiquetado (LOTO), propone causas raiz ordenadas y pasos numerados, e indica cuando escalar a un tecnico especializado.

El modelo cubre maquinas como tornos CNC, VMC, inyectoras, compresores de aire, motores de induccion, prensas hidraulicas, transportadores, reductores, bombas y equipos de soldadura. Es relevante porque es un ejemplo temprano de ajuste fino de dominio industrial para idiomas de bajos recursos y codigo mezclado, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-4B + adaptador LoRA PEFT) |
| Parametros totales | 4B (modelo base Qwen3.5-4B); adaptador LoRA de ~170 MB en safetensors, r=16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no especificada en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (no especificada en la informacion proporcionada) |
| Idiomas soportados | Tamil (ta), Tanglish (tamil en alfabeto latino), Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT LoRA adapter) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen3.5-4B, un transformer de 4 mil millones de parametros. El adaptador tiene rango r=16 y un tamano de ~170 MB en safetensors, entrenado en una sola H100 durante aproximadamente 500 pasos. El pipeline completo se ejecuto en Adaption: la generacion de datos con el producto "Invent a Dataset" produjo un conjunto `msme_machine_troubleshooting` de 1.000 pares de instruccion-respuesta con restricciones explicitas de prompt y completion; tras la aumentacion de datos de Adaption, el conjunto de entrenamiento crecio hasta 19.999 filas.

La seleccion del modelo base y la co-optimizacion de datos y receta de entrenamiento fue realizada por Adaption AutoScientist. Las metricas del conjunto de datos reportadas incluyen una puntuacion de calidad de 7.4 (grado B), un 96.9% de completions que comienzan con una comprobacion de seguridad/LOTO y una mezcla de prompts de 76.8% Tanglish y 23.2% ingles. No hay informacion sobre uso de RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Generacion de texto en tamil, Tanglish y ingles sencillo, adaptando el estilo linguistico al del usuario.
- Razonamiento tecnico para diagnostico de fallos: identifica las 2-3 causas raiz mas probables, ordenadas por probabilidad.
- Generacion de pasos de diagnostico y reparacion numerados, realizables con herramientas basicas.
- Priorizacion de seguridad: inicia con LOTO, aislamiento de energia, despresurizacion hidraulica/neumatica, enfriamiento de piezas y PPE; rechaza atajos inseguros como puentear enclavamientos o trabajar en paneles con tension.
- Indicacion de escalado: senala cuando detenerse y llamar a un electricista o ingeniero de servicio del OEM.
- Sugerencia de una accion de mantenimiento preventivo por consulta.
- Formulacion de una pregunta aclaratoria cuando la descripcion del fallo es demasiado vaga.
- Restriccion de alucinacion: evita inventar numeros de pieza o especificaciones.
- Cobertura de maquinaria: tornos CNC, VMC, inyectoras, compresores de aire, motores de induccion, prensas hidraulicas, transportadores, reductores, bombas y equipos de soldadura.
- No dispone de tool calling, vision, audio ni modo de razonamiento extendido segun la informacion proporcionada.

## Casos de uso

- Asistencia en linea a tecnicos de planta: un operario describe un fallo en tamil o Tanglish y recibe una guia estructurada en el mismo idioma, con pasos realizables en el taller.
- Diagnostico rapido de paradas en tornos CNC y VMC: el modelo identifica causas raiz tipicas (sobrecarga de husillo, alarmas de servo) y propone verificaciones escalonadas.
- Mantenimiento de compresores de aire y sistemas neumaticos: ante sintomas como sonidos anormales o presion limitada, el modelo sugiere comprobaciones de seguridad, diagnostico y mantenimiento preventivo.
- Formacion y seguridad industrial: las respuestas incluyen sistematicamente procedimientos LOTO, sirviendo como material de refuerzo para los operarios.
- Estandarizacion de respuestas tecnicas en PMEs: al producir salidas estructuradas y consistentes, ayuda a homogeneizar la documentacion de mantenimiento.
- Deteccion de cuando escalar: el modelo reconoce situaciones que requieren electricista o servicio OEM, evitando reparaciones inseguras por parte de personal no cualificado.
- Soporte en ingles y Tanglish para equipos mixtos: permite a tecnicos con distintos niveles de ingles consultar en su idioma habitual.

## Benchmarks y rendimiento

Los resultados reportados por Adaption AutoScientist comparan el modelo ajustado con el base Qwen3.5-4B:

| Evaluacion (Adaption AutoScientist) | Base Qwen3.5-4B | Machine Doctor |
|---|---|---|
| Win rate en la tarea de taller (dataset propio) | 42 | 58 |
| Win rate general (todas las tareas generales) | 40 | 70 |

- Adaption reporta una ganancia del 57.9% en esta ejecucion.
- El modelo ajustado supera al base en la tarea especifica y mejora tambien en tareas generales.
- Metricas del dataset: 1.000 filas inventadas, Quality Score 7.4 (grado B); 19.999 filas tras aumentacion; 96.9% de completions que abren con comprobacion de seguridad/LOTO; 76.8% de prompts en Tanglish y 23.2% en ingles.
- No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 4B parametros; el adaptador LoRA anade ~170 MB. No se especifican requisitos exactos de VRAM en la informacion proporcionada.
- GPU recomendadas: entrenamiento realizado en 1x H100; para inferencia no se especifican GPU recomendadas.
- Cabe en GPU de consumo: no disponible (no confirmado en la informacion proporcionada; un modelo de 4B es teoricamente desplegable en GPU de consumo con cuantizacion, pero no se detalla).
- Opciones de despliegue: via transformers + PEFT segun el ejemplo de uso de la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Machine Doctor Tamil (LoRA sobre Qwen3.5-4B) | 4B (base) + LoRA r=16 | no disponible | Tamil, Tanglish, Ingles | Apache 2.0 | Hugging Face, Kaggle |
| Qwen/Qwen3.5-4B (modelo base) | 4B | no disponible | no disponible | no disponible | Hugging Face |
| Otros asistentes tecnicos de dominio | no disponible | no disponible | no disponible | no disponible | no disponible |

No constan en la informacion proporcionada modelos comparables especificos de mantenimiento industrial en tamil o Tanglish.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: el modelo esta entrenado para no inventar numeros de pieza ni especificaciones, pero no hay evaluacion independiente que cuantifique este riesgo; verificar siempre recomendaciones criticas contra documentacion del fabricante.
- Limitaciones de idioma: solo cubre tamil, Tanglish e ingles; no se especifica el rendimiento en otros idiomas.
- Limitacion de contexto: la longitud de contexto no esta disponible, lo que impide garantizar conversaciones de multiples turnos largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial; no obstante, consultar los terminos del modelo base Qwen/Qwen3.5-4B y de la plataforma Adaption.
- Caveat para produccion: se trata de un adaptador LoRA que requiere cargar el modelo base Qwen3.5-4B; no es un modelo autonomo. Los resultados de win rate provienen del dataset propio y de la evaluacion de Adaption, no de benchmarks independientes.
- Seguridad: las respuestas del modelo no sustituyen la formacion reglada ni los procedimientos oficiales de seguridad industrial; cualquier intervencion en maquinaria debe seguir los protocolos del fabricante y la normativa local.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nagarajan1320/machine-doctor-tamil
- Adaptador LoRA (pesos): https://huggingface.co/nagarajan1320/adaption_msme_machine_troubleshooting
- Modelo en Kaggle: https://www.kaggle.com/models/nagarajan1320/machine-doctor-tamil
- Codigo: https://github.com/Nagaraj1399/machine-doctor-adaption
- Plataforma Adaption: https://adaptionlabs.ai
- Imagen de win rates: https://huggingface.co/nagarajan1320/adaption_msme_machine_troubleshooting/resolve/main/win-rates.png
- Metricas de entrenamiento: https://huggingface.co/nagarajan1320/adaption_msme_machine_troubleshooting/resolve/main/training-metrics.png
- Log de entrenamiento: https://huggingface.co/nagarajan1320/adaption_msme_machine_troubleshooting/blob/main/trainer_state.json

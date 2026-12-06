# Joakimpalm-Zen/Xyntetik-Kvist-14B

## Resumen

Xyntetik-Kvist-14B es un modelo de lenguaje de tipo texto, desarrollado por Joakimpalm-Zen, que se presenta como un "estudiante" destilado del modelo Muse-Glimmer-30B de meta-models. No se trata de una copia cuantizada, sino de un modelo nuevo obtenido mediante poda de anchura (width pruning) del modelo padre: se conservan las 52 capas, pero se reduce la anchura oculta de 6.656 a 5.760, la FFN de 19.968 a 10.240 y las cabezas de atención de 32 a 24 (con 2 KV heads). El resultado es un modelo denso de 14.443.781.760 parámetros, aproximadamente la mitad de los 27,9 B del modelo de lenguaje del padre.

El modelo está diseñado para un propósito muy concreto: ejecutar bucles de agentes con tool calling sobre el runtime Xyntetik Runner desde una tarjeta gráfica de 24 GB. Su entrenamiento es deliberadamente modesto: 6.000 pasos de destilación (98,3 M tokens, 162 horas) y 1.440 pasos adicionales sobre trayectorias agénticas en el formato de cable `muse` de Runner. Es texto únicamente; no hereda el codificador visual de 1,92 B parámetros del padre.

Es relevante ahora porque documenta de forma preregistrada y verificable el coste de comprimir un modelo grande en uno pequeño: frente al padre BF16 en un split held-out de 45.056 posiciones, el estudiante obtiene KLD 0,762 y top-1 cualificado por margen del 84,0% (el padre, 79,2%). Resuelve 57 de 60 tareas agénticas held-out frente a las 60 del padre, y sus tool calls validan contra el esquema ofrecido en 99 de 99 casos. El autor advierte explícitamente que no es un reemplazo directo del padre ni de modelos de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (poda de anchura del padre Muse-Glimmer-30B), 52 capas |
| Parametros totales | 14.443.781.760 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q5_0-mix, IQ4_NL-mix (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso derivado por poda de anchura del modelo de lenguaje de Muse-Glimmer-30B. Se mantienen las 52 capas del padre, pero se reduce la dimensión oculta de 6.656 a 5.760, la FFN de 19.968 a 10.240 y las cabezas de atención de 32 a 24, con 2 KV heads. El codificador visual del padre (1,92 B parámetros) no se conserva: el modelo es solo texto.

El entrenamiento consta de dos fases. Primero, destilación desde el padre BF16 congelado durante 6.000 pasos (98,3 M tokens, 162 horas), usando los datasets smoltalk, tulu-3-sft-mixture y wikitext, además del registro de entrenamiento propio del autor. Después, 1.440 pasos adicionales sobre trayectorias agénticas escritas en el formato de cable `muse` de Xyntetik Runner. El autor indica que los corpus de la destilación general no contenían documentos de tool calling, por lo que cualquier capacidad de tool calling procede exclusivamente de la segunda fase. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto conversacional y continuaciones de texto general.
- Escritura del formato de cable `muse` de Xyntetik Runner: 199 de 200 primeros turnos bien formados en la evaluación del autor.
- Tool calling / function calling: las llamadas se parsean y validan contra el esquema ofrecido en 99 de 99 casos.
- Ejecución de bucles agénticos de múltiples pasos en el entorno ejecutable del estudio: 57 de 60 tareas held-out resueltas de extremo a extremo.
- Razonamiento numérico dentro del entorno de tareas (57 de 60 también cuando una tarea numérica solo cuenta con la respuesta en negrita correcta).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión, audio o modo de pensamiento explícito: no disponibles; el modelo es solo texto.

## Casos de uso

- Bucles de agentes con tool calling en producción: el modelo está entrenado específicamente para emitir el formato `muse` de Xyntetik Runner y validar llamadas contra el esquema ofrecido, lo que permite servir agentes que encadenan herramientas desde una GPU de 24 GB con la cuantización Q8_0.
- Automatización de tareas ejecutables en entornos controlados: con 57 de 60 tareas held-out resueltas por re-ejecución contra la verdad de referencia, encaja en pipelines donde el agente debe ejecutar comandos o consultas y verificar el resultado.
- Asistente de atención al cliente con herramientas: puede gestionar conversaciones multi-turno e invocar funciones de consulta o modificación de datos, siempre que el backend hable el formato `muse` de Runner.
- Servicio local en estación de trabajo con RTX 4090 o similar: los archivos Q8_0 (15,4 GB), Q5_0-mix (10,3 GB) e IQ4_NL-mix (7,6 GB) caben enteros en una tarjeta de 24 GB y se ejecutan residentes en GPU.
- Investigación sobre destilación y poda: el registro de entrenamiento público (preregistros K1 a K3, registros de envelope gate, manifiestos de corpus y código) permite reproducir y auditar el proceso de compresión.
- Evaluación comparativa de estudiantes destilados: sirve como referencia documentada del coste en KLD y top-1 al reducir a la mitad los parámetros del padre, útil para calibrar expectativas en proyectos de compresión propios.
- Prototipado de agentes con presupuesto de hardware limitado: al no requerir el BF16 de 28,9 GB, permite iterar sobre lógica de agente en una sola GPU consumer antes de escalar al modelo padre.

## Benchmarks y rendimiento

| Metrica | Xyntetik-Kvist-14B | Muse-Glimmer-30B (padre BF16) |
|---|---|---|
| KLD en split held-out (45.056 posiciones) | 0,762 | Referencia (0) |
| Top-1 cualificado por margen | 84,0% | 79,2% (top-1) |
| Tareas agénticas held-out resueltas | 57 de 60 | 60 de 60 |
| Primeros turnos bien formados en formato `muse` | 199 de 200 | No disponible |
| Tool calls válidas contra esquema | 99 de 99 | No disponible |

El autor indica que estos resultados son la "propia fila" del estudiante y no cumplen el umbral interno para copias cuantizadas (KLD ≤ 0,05, top-1 cualificado ≥ 97%), umbral que no aplica a un modelo con 14,4 B de los 27,9 B de parámetros del padre. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: Q8_0 (15,4 GB), Q5_0-mix (10,3 GB) e IQ4_NL-mix (7,6 GB) caben enteros en una GPU de 24 GB y se ejecutan residentes en GPU. BF16 (28,9 GB) no cabe entero en 24 GB; el autor lo sirvió con 38 de 52 capas en GPU y el resto en CPU.
- GPU recomendadas: RTX 4090 o cualquier GPU de 24 GB para las cuantizaciones GGUF; el BF16 requiere GPUs de mayor memoria o offload parcial.
- Cabe en GPU consumer: sí, en tarjetas de 24 GB con las cuantizaciones Q8_0, Q5_0-mix e IQ4_NL-mix.
- Opciones de despliegue: Xyntetik Runner v0.5.7 o posterior (ruta de servicio validada por el autor); los archivos GGUF están en el repositorio Xyntetik-Kvist-14B-GGUF. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles. El autor recomienda mantener `"repeat_penalty": 1.0` para cualquier generación que pueda producir una tool call, valor por defecto de Runner v0.5.7 para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xyntetik-Kvist-14B | 14,44 B densos | No disponible | KLD 0,762 vs padre; 57/60 tareas agénticas; 99/99 tool calls válidas | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Muse-Glimmer-30B (padre) | 27,9 B LM + 1,92 B visión | No disponible | 60/60 tareas agénticas; top-1 79,2% | No disponible | Hugging Face |
| Alternativas de 14B de propósito general | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks estándar ni de especificaciones de modelos comparables de la misma categoría en la información proporcionada, por lo que la comparativa se limita al modelo padre.

## Limitaciones y advertencias

- No es un reemplazo directo de Muse-Glimmer-30B, Gemma ni ningún modelo de propósito general; el propio autor lo desaconseja explícitamente para ese uso.
- El resultado de tool calling (57 de 60) está acotado al entorno del estudio y al formato de cable `muse` de Xyntetik Runner; no se reclama nada más allá de ese ámbito.
- La destilación general no incluyó documentos de tool calling, por lo que la capacidad agéntica depende por completo de la fase de entrenamiento sobre trayectorias.
- KLD de 0,762 frente al padre: la distribución de salida del estudiante se aleja notablemente de la del modelo original, con el consiguiente riesgo de degradación en texto general.
- Riesgo de alucinación: no cuantificado en la información disponible; el autor no publica métricas de factualidad.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingüe.
- Longitud de contexto: no disponible; no se especifica la ventana máxima de entrenamiento ni de inferencia.
- Sin codificador visual: no procesa imágenes aunque el padre sí lo haga.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los datasets de entrenamiento pueden imponer condiciones adicionales no detalladas.
- Dependencia del runtime: la ruta de servicio validada es Xyntetik Runner v0.5.7 o posterior; otros motores de inferencia no están documentados.
- Presupuesto de entrenamiento reducido (6.000 + 1.440 pasos), lo que limita la generalización fuera del dominio evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Joakimpalm-Zen/Xyntetik-Kvist-14B
- Repositorio GGUF: https://huggingface.co/Joakimpalm-Zen/Xyntetik-Kvist-14B-GGUF
- Colección Xyntetik Kvist: distilled agents: https://huggingface.co/collections/Joakimpalm-Zen/xyntetik-kvist-distilled-agents-6ab9f930af19ca84df9ebf6b
- Registro de entrenamiento (dataset): https://huggingface.co/datasets/Joakimpalm-Zen/Xyntetik-Kvist-14B-training-record
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Xyntetik Runner (repositorio): https://github.com/Joakimpalm-Zen/xyntetik-runner
- Resultados de la comunidad: https://github.com/Joakimpalm-Zen/xyntetik-runner/blob/main/docs/community-results.md
- Solicitud de modelo: https://github.com/Joakimpalm-Zen/xyntetik-runner/issues/new?template=model_request.yml
- Reporte de resultados: https://github.com/Joakimpalm-Zen/xyntetik-runner/issues/new?template=result_report.yml
- Paper referenciado (arXiv 2408.11796): https://arxiv.org/abs/2408.11796
- Paper referenciado (arXiv 2602.01997): https://arxiv.org/abs/2602.01997

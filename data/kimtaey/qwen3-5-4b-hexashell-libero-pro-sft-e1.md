# kimtaey/Qwen3.5-4B-HexaShell-LIBERO-PRO-SFT-e1

## Resumen

Qwen3.5-4B-HexaShell-LIBERO-PRO-SFT-e1 es un ajuste fino supervisado (SFT) del modelo multimodal Qwen/Qwen3.5-4B, publicado por el usuario kimtaey. El modelo se entrena para actuar como agente de un arnés de control robótico llamado HexaShell, en el que el modelo maneja un brazo de robot simulado escribiendo celdas de Python (una llamada a la herramienta `python` por turno). El problema que aborda es el de evaluar hasta qué punto un modelo de 4.000 millones de parametros puede adquirir, mediante SFT, la capacidad de razonar sobre observaciones visuales y emitir acciones de control en un entorno de manipulacion.

El entrenamiento se realizo sobre 129 episodios exitosos generados por Claude Opus 5.5 ejecutando el arnes HexaShell en el benchmark LIBERO-PRO, lo que suma 1.010 turnos de decision. Se trata de un artefacto de investigacion, no de un modelo de proposito general: su valor esta en medir el efecto de este tipo de ajuste fino, no en su uso productivo.

El repositorio corresponde al checkpoint tras la primera de tres epocas (existen repositorios separados `-e1`, `-e2` y `-e3`). El modelo conserva la licencia Apache 2.0 del modelo base y el pipeline `image-text-to-text`, con un total de 4.659.865.088 parametros y un tamano de repositorio de 9,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-4B); vision tower congelado durante el ajuste |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de servicio usa `--max-model-len 131072` |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; el repo no incluye GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal con torre de vision, y aplica un ajuste fino completo del modelo de lenguaje manteniendo congelada la torre de vision. El entrenamiento usa el codigo de SFT de Fast-RUA (`sft/`) con los siguientes hiperparametros: tasa de aprendizaje 1e-5, schedule coseno, warmup del 3 %, sin weight decay, gradient clipping de 1.0, 32 turnos de decision por actualizacion, 3 epocas (96 actualizaciones en total), precision bf16 con pesos maestros en fp32 y DeepSpeed ZeRO-2.

Los datos de entrenamiento son 129 episodios exitosos de Claude Opus 5.5 operando el arnes HexaShell sobre LIBERO-PRO (estado inicial 20 de cada tarea), lo que produce 1.010 turnos de decision. Cada fila de entrenamiento es un turno del asistente, con la conversacion y las imagenes de camara previas como contexto. Los turnos cuya celda de Python produjo un error se usan solo como contexto, no como objetivos. El repositorio contiene unicamente pesos, configuracion, tokenizer y ficheros de processor; no incluye estado del optimizador ni del trainer, y todo lo que no son los pesos proviene del modelo base.

## Capacidades

- Generacion de codigo Python dentro de un bucle agente: emite una celda de codigo por turno como llamada a la herramienta `python`.
- Razonamiento multimodal: procesa imagenes de camara junto con el historial de conversacion para decidir la siguiente accion.
- Tool calling / function calling: el ejemplo de servicio habilita `--enable-auto-tool-choice` con el parser `qwen3_coder`.
- Control de robot simulado: genera acciones para un brazo de robot en tareas de manipulacion de LIBERO-PRO.
- Razonamiento multi-paso: encadena turnos de decision sucesivos dentro de un episodio.
- Modo no-thinking: los turnos de entrenamiento son no-thinking, por lo que se recomienda servir con thinking desactivado (`enable_thinking: false`).
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion sobre SFT en agentes roboticos: reproducir el experimento y comparar los checkpoints de las epocas 1, 2 y 3 para medir como evoluciona la tasa de exito en LIBERO-PRO.
- Evaluacion de modelos pequenos como controladores de brazos roboticos: usar el modelo como linea base de 4B parametros frente a modelos mayores como Claude Opus 5.5 en el mismo arnes.
- Estudio de destilacion de trayectorias: analizar como se transfieren las decisiones de un modelo grande a uno pequeno a partir de 129 episodios y 1.010 turnos.
- Pruebas de integracion de tool calling con vLLM: validar el pipeline de `--tool-call-parser qwen3_coder` y el parseo de celdas Python en entornos de simulacion.
- Analisis de errores en agentes multimodales: los turnos con celdas erroneas se conservan como contexto, lo que permite estudiar la recuperacion tras fallos.
- Prototipado de arneses de evaluacion: usar el modelo para probar infraestructura de evaluacion tipo HexaShell antes de desplegar modelos mas costosos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4.659.865.088 parametros, en bf16 los pesos ocupan aproximadamente 9,3 GB, por lo que se necesita margen adicional para cache KV y procesamiento de imagenes.
- GPU recomendadas: no disponible en la model card; el ejemplo de servicio usa vLLM con `--max-model-len 131072` y hasta 128 imagenes por prompt, lo que exige memoria considerable.
- GPU de consumo: con cuantizacion a 8 bits o 4 bits cabria en GPUs de 16-24 GB, aunque el repositorio no publica pesos cuantizados y la cuantizacion no esta validada por el autor.
- Opciones de despliegue: vLLM es la opcion documentada por el autor, con los flags `--reasoning-parser qwen3`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_coder`, `--limit-mm-per-prompt '{"image": 128}'` y `--default-chat-template-kwargs '{"enable_thinking": false}'`. Otros motores (llama.cpp, Ollama, TGI) no estan documentados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-HexaShell-LIBERO-PRO-SFT-e1 | 4.659.865.088 | no disponible (ejemplo con 131072) | Agente robotico SFT sobre LIBERO-PRO | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B (base) | no disponible | no disponible | Modelo multimodal generalista | Apache 2.0 | Hugging Face |
| Claude Opus 5.5 | no disponible | no disponible | Modelo generador de las trayectorias | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: el propio autor indica que esta entrenado sobre las tareas de un unico benchmark a partir de 129 episodios y que no esta pensado para uso general.
- Sesgos: no disponible; no se documentan sesgos conocidos, pero al derivar de un modelo base y de trayectorias de un unico modelo profesor, puede heredar sus sesgos.
- Riesgo de alucinacion: alto en usos fuera de dominio, dado el entrenamiento estrecho sobre un unico entorno simulado.
- Limitaciones de contexto e idioma: no se documentan idiomas soportados; el contexto maximo no se especifica en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no es adecuado para produccion por su naturaleza experimental.
- Caveat de produccion: debe servirse con thinking desactivado; los turnos de entrenamiento son no-thinking y activar el razonamiento puede degradar el comportamiento.
- Generalizacion limitada: entrenado solo con el estado inicial 20 de cada tarea de LIBERO-PRO, por lo que la transferencia a otras condiciones iniciales no esta validada.
- Sin estado de entrenamiento: el repositorio no incluye optimizador ni trainer state, lo que dificulta reanudar el entrenamiento desde este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kimtaey/Qwen3.5-4B-HexaShell-LIBERO-PRO-SFT-e1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Codigo de SFT de Fast-RUA: https://github.com/roboterax/Fast-RUA

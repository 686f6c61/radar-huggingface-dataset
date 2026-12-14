# idopinto/Wonda-Mistral-7B-Instruct-v0.3-V2-gt2-e3

## Resumen

Wonda-Mistral-7B-Instruct-v0.3-V2-gt2-e3 es un ajuste fino supervisado (SFT) de mistralai/Mistral-7B-Instruct-v0.3 desarrollado por Ido Pinto en el marco del proyecto WONDA, presentado en el articulo "Not All Invariants Are Equal: Curating Training Data to Accelerate Program Verification with SLMs" (ICML 2026, arXiv:2603.15510). No es un modelo de proposito general: esta especializado en generar invariantes de bucle para programas en C que permitan a un verificador simbolico (UAutomizer) demostrar propiedades de forma mas rapida.

El modelo recibe un programa C instrumentado con marcadores de bucle y un marcador objetivo, y devuelve un unico objeto JSON con una expresion booleana en C que actua como invariante candidato. La innovacion del trabajo no reside en la arquitectura (hereda el transformer denso de 7.248 millones de parametros de Mistral), sino en la curacion del dataset de entrenamiento: se filtran invariantes por grado de calidad (grade >= 2) en la version V2 de Wonda-Training-Dataset-Full, y se entrena durante 3 epocas.

Es relevante porque demuestra que un modelo pequeno (7B) con datos bien curados puede acelerar tareas de verificacion formal: en el split hard de InvBench, la tasa de invariantes correctos pasa del 18,4 % al 31,4 % y el tiempo de verificacion end-to-end baja de 186,9 s a 169,4 s frente a la linea base solo-verificador de 193 s. La licencia es Apache 2.0, lo que facilita su uso en investigacion y en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Mistral-7B-Instruct-v0.3) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF no confirmadas) |
| Idiomas soportados | No disponibles (el modelo esta especializado en C y en prompts en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Mistral-7B-Instruct-v0.3, un transformer decoder-only denso de 7.248 millones de parametros. No se introducen cambios arquitectonicos: se conserva el tokenizador y la plantilla de chat del modelo base, y la generacion se realiza con `apply_chat_template` y `model.generate`. El modelo produce una salida estructurada de una sola linea JSON con las claves `marker` y `content`.

El entrenamiento es SFT (supervised fine-tuning) con la libreria TRL sobre el dataset idopinto/Wonda-Training-Dataset-Full, version V2, restringido a invariantes con grado de calidad mayor o igual a 2, durante 3 epocas. La contribucion metodologica del paper es precisamente la curacion del dataset: no todos los invariantes aportan el mismo valor al verificador, y filtrar por calidad mejora la tasa de exito sin aumentar el tamano del modelo. No se menciona en la informacion disponible el uso de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de invariantes de bucle en C a partir de programas instrumentados con marcadores `INVARIANT_MARKER_k()`.
- Salida estructurada en JSON con el marcador objetivo y una expresion booleana en C valida.
- Razonamiento sobre propiedades de programas: el invariante generado debe ser inductivo y ayudar a probar la asercion objetivo.
- Integracion con verificadores simbolicos (UAutomizer) dentro de un bucle de verificacion.
- Capacidad de seguir una plantilla de prompt estricta (system prompt y user template especificos de WONDA).
- No esta disenado para chat general ni para tareas fuera de la generacion de invariantes.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Verificacion formal de programas C en investigacion: el modelo propone invariantes candidatos que UAutomizer comprueba; encaja en pipelines academicos de verification-based programming (VBP) donde cada segundo de verificacion cuenta.
- Aceleracion de pipelines de verificacion en CI: integrado en el bucle de verificacion, reduce el tiempo end-to-end medio (de 186,9 s a 169,4 s en el split hard de InvBench) frente a la linea base solo-verificador.
- Generacion de candidatos para benchmarking de verificadores: permite comparar la calidad de distintos verificadores simbolicos usando el mismo generador de invariantes.
- Docencia y formacion en verificacion formal: sirve para ilustrar como un SLM puede asistir en la construccion de invariantes inductivos sobre bucles.
- Investigacion en curacion de datos: el modelo es un artefacto reproducible del estudio sobre como el filtrado por calidad de los datos de entrenamiento afecta al rendimiento en una tarea formal.
- Extension a otros lenguajes o dominios de verificacion: el esquema de prompt y salida JSON es reutilizable como plantilla para experimentos similares con otros lenguajes imperativos.
- Analisis de programas heredados: asistencia en la anotacion de bucles con invariantes para facilitar pruebas de correccion en codigo C existente.

## Benchmarks y rendimiento

Resultados del split hard de InvBench, media sobre 3 ejecuciones, modelo base frente a este modelo (segun la model card):

| Metrica | Mistral-7B-Instruct-v0.3 | Wonda-Mistral-7B-Instruct-v0.3-V2-gt2-e3 |
|---|---|---|
| Invariantes correctos (%) | 18,4 | 31,4 |
| Tasa de speedup (%) | 7,3 | 16,0 |
| VBP end-to-end (s) | 186,9 | 169,4 |

Linea base solo-verificador: 193 s de VBP end-to-end. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14-15 GB en FP16/BF16 para los 7.248 millones de parametros, mas overhead de contexto y cache KV.
- Cuantizacion a 8 bits: alrededor de 8 GB; a 4 bits: alrededor de 4-5 GB (estimacion estandar para un modelo de 7B; no confirmada por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion; RTX 4090 (24 GB) suficiente para FP16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y, con cuantizacion, en GPUs de 8-12 GB.
- Opciones de despliegue: transformers (metodo documentado en la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y potencialmente vLLM u Ollama si se generan pesos GGUF (no confirmado).
- Latencia y throughput: no disponibles en la informacion proporcionada; el modelo genera como maximo 256 tokens nuevos en el ejemplo de la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wonda-Mistral-7B-Instruct-v0.3-V2-gt2-e3 | 7,25 B | No disponible | Invariantes de bucle en C | Apache 2.0 | Hugging Face |
| mistralai/Mistral-7B-Instruct-v0.3 | 7,25 B | No disponible | Chat general | Apache 2.0 | Hugging Face |
| Modelos de verificacion formales especializados | No disponible | No disponible | Verificacion formal | No disponible | No disponible |

La comparativa directa con otros generadores de invariantes no esta disponible en la informacion proporcionada. El modelo base es la referencia natural: este ajuste mejora la tasa de invariantes correctos en 13 puntos porcentuales y casi duplica la tasa de speedup en el split hard de InvBench.

## Limitaciones y advertencias

- Modelo especializado: no esta pensado para chat general ni para tareas fuera de la generacion de invariantes de bucle en C.
- Riesgo de alucinacion: puede producir expresiones C sintacticamente validas pero no inductivas o irrelevantes para la propiedad objetivo; por diseno, el invariante debe ser comprobado por el verificador.
- El rendimiento se ha medido unicamente en el split hard de InvBench; la generalizacion a otros conjuntos de programas no esta documentada.
- Idiomas soportados no disponibles; los prompts de la model card estan en ingles y la salida es codigo C.
- Sin datos publicados sobre sesgos, robustez ante entradas malformadas o comportamiento fuera de distribucion.
- La licencia Apache 2.0 permite uso comercial, pero la utilidad practica esta acotada a la tarea de verificacion.
- El repo ocupa 43,5 GB, lo que puede implicar pesos duplicados o artefactos adicionales; conviene revisar los archivos antes de descargar.
- No hay informacion sobre cuantizaciones oficiales ni sobre soporte en runtimes distintos de transformers y TGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/idopinto/Wonda-Mistral-7B-Instruct-v0.3-V2-gt2-e3
- Dataset de entrenamiento: https://huggingface.co/datasets/idopinto/Wonda-Training-Dataset-Full
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Paper (ICML 2026, PMLR): https://proceedings.mlr.press/v306/pinto26a.html
- arXiv: https://arxiv.org/abs/2603.15510
- Codigo: https://github.com/idopinto/wonda
- Pagina del proyecto: https://idopinto.github.io/wonda-project-page/

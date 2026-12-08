# focustiki/eigentiki-v4-pi

## Resumen

Eigentiki-v4-pi es un adaptador LoRA (PEFT) entrenado sobre el modelo base unsloth/gemma-2-9b-it, orientado a tareas de agente de programacion (coding agent) con ejecucion real de herramientas de shell y edicion de ficheros. Lo desarrolla el usuario focustiki y se publica en Hugging Face bajo licencia Gemma. No es un modelo completo, sino un delta de pesos que requiere cargar el modelo base para su uso.

El entrenamiento se realizo mediante Group Relative Policy Optimization asincrono (AsyncGRPO) en un bucle multi-turno, donde cada rollout ejecuta herramientas reales de bash, lectura, escritura y edicion sobre espacios de trabajo aislados, con la carpeta tests/ en modo solo lectura y comprobaciones de seguridad mediante el framework safeagents. El objetivo es mejorar el comportamiento agentico del modelo base en tareas de ingenieria de software (SWE).

La relevancia de esta ficha es acotada: se trata de un experimento de investigacion con cero descargas y cero likes en el momento de la consulta, sin datos publicados de idiomas soportados ni pipeline declarado. La model card reporta una progresion de benchmarks modesta y, en algunos casos, sin mejora respecto a checkpoints anteriores del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), adaptador LoRA sobre el modelo base |
| Parametros totales | 9B en el modelo base; el adaptador LoRA ocupa 0,5 GB en el repositorio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Gemma 2 9B; no confirmada en la informacion) |
| Tipos de cuantizacion | No disponible (el repositorio contiene safetensors del adaptador; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | Gemma (terminos de licencia de Google Gemma) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), libreria peft |

## Arquitectura y entrenamiento

El modelo base es Gemma 2 9B en su variante instruction-tuned (unsloth/gemma-2-9b-it), un transformer decoder-only. Sobre el se aplica un adaptador LoRA entrenado con PEFT. El entrenamiento usa AsyncGRPO: el autor ejecuta dos GPUs en paralelo, una con vLLM y el runtime multi-LoRA PunicaWrapperGPU (graficas CUDA) para generar ocho rollouts multi-turno por tarea en espacios aislados, y otra con PyTorch para calcular las actualizaciones GRPO recortadas con mascara de tokens.

Las actualizaciones se aplican sobre los turnos del asistente marcados con etiquetas think y tool_call, con una penalizacion KL exacta (beta=0.03) anclada al checkpoint focustiki/eigentiki-v3, y posterior intercambio en caliente de los pesos LoRA en vLLM. El filtrado de tareas exige dispersion de recompensa grupal entre 1/8 y 7/8 aciertos. Un filtro de seguridad (safeagents) inspecciona cada llamada a herramienta y bloquea intentos de editar tests/ o de acceder a internet, asignando recompensa 0,0. Las referencias de investigacion citadas son DeepSeekMath GRPO (arXiv:2402.03300), SWE Gym (arXiv:2412.21139), SkyRL Agent (arXiv:2504.21798) y BlenderProc2 (arXiv:2306.13649).

## Capacidades

- Generacion de texto y razonamiento general heredados de Gemma 2 9B instruction-tuned.
- Comportamiento de agente de codigo multi-turno: ejecucion de herramientas bash, read, write y edit sobre un espacio de trabajo.
- Razonamiento multi-paso con turnos de pensamiento (etiquetas think) y de llamada a herramienta (tool_call).
- Uso de herramientas (tool calling) en el formato entrenado durante el bucle GRPO.
- Edicion de codigo con restricciones de seguridad: bloqueo de escritura en tests/ y de acceso a red.
- Capacidades multilingues: no disponibles como dato verificado; dependen del modelo base.
- Capacidades de vision, audio o modo thinking extendido: no disponibles.

## Casos de uso

- Reparacion automatica de tests fallidos: el adaptador esta entrenado para leer codigo, ejecutar la suite de pruebas en bash y editar ficheros fuente sin tocar tests/, lo que encaja en un pipeline de correccion de errores sobre repositorios con tests de solo lectura.
- Agente de refactorizacion controlada: dado que el entrenamiento impone edicion mediante las herramientas write y edit, puede emplearse para aplicar cambios acotados en ficheros concretos con trazabilidad de cada llamada.
- Evaluacion de frameworks de RL para agentes: sirve como checkpoint de referencia para reproducir un bucle AsyncGRPO con vLLM y verificacion de seguridad, util en investigacion sobre entrenamiento agentico.
- Prototipado de asistentes de terminal: el modelo aprende a combinar bash con lectura y escritura de ficheros, adecuado para experimentos de agentes CLI en entornos aislados.
- Generacion de parches en entornos sandbox: con la carpeta tests/ protegida, puede integrarse en un entorno de ejecucion que valide parches antes de aplicarlos.
- Base para experimentos de seguridad en agentes: el filtro safeagents y la recompensa cero ante accesos no permitidos lo hacen util para estudiar comportamiento seguro en agentes de codigo.
- Tareas de codigo generales (HumanEval): puede usarse para generacion de funciones aisladas, aunque su rendimiento reportado es similar al del modelo base.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card:

| Modelo / checkpoint | Strict 25 Repo Suite | BlenderBench 30 | HumanEval (164) |
|---|---|---|---|
| focustiki/eigentiki (Stage 1 SFT) | 0 / 25 (0,0 %) | No disponible | 107 / 164 (65,24 %) |
| focustiki/eigentiki-v3 (R1 Strict Baseline) | 2 / 25 (8,0 %) | 8 / 30 (26,7 %) | 112 / 164 (68,29 %) |
| focustiki/eigentiki-v4-pi (Stage 4 SWE GRPO) | 2 / 25 (8,0 %) | Ver eigentiki-v4-blender | 107 / 164 (65,24 %) |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. Los datos de BlenderBench para este checkpoint remiten a otro modelo del mismo autor y no se incluyen aqui.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Gemma 2 9B en precision completa requiere del orden de 18-20 GB; en cuantizacion de 8 bits, unos 10-12 GB; en 4 bits, unos 6-8 GB. Estas cifras son estimaciones para el modelo base y no estan verificadas en la informacion proporcionada.
- GPU recomendadas: A100 o H100 para entrenamiento e inferencia en precision completa; RTX 4090 (24 GB) suficiente para el modelo base en 8 o 16 bits.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas usando cuantizacion (dato no confirmado en la model card).
- Opciones de despliegue: el autor cita vLLM con runtime multi-LoRA (PunicaWrapperGPU) para los rollouts de entrenamiento. Para inferencia del adaptador seria necesario cargar el modelo base con PEFT; no se documentan opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| focustiki/eigentiki-v4-pi | 9B (base) + LoRA | No disponible | HumanEval 65,24 %; Strict 25 Repo 8,0 % | Gemma | Hugging Face (0 descargas) |
| focustiki/eigentiki-v3 | 9B (base) + LoRA | No disponible | HumanEval 68,29 %; Strict 25 Repo 8,0 % | Gemma | Hugging Face |
| unsloth/gemma-2-9b-it | 9B | No disponible | No disponible | Gemma | Hugging Face |

No se dispone de datos de benchmarks de terceros ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere descargar y cargar unsloth/gemma-2-9b-it para funcionar.
- El rendimiento reportado no mejora a checkpoints anteriores del mismo autor en HumanEval (107/164 frente a 112/164 de v3) y empata en la Strict 25 Repo Suite (2/25).
- No se documentan sesgos conocidos especificos; hereda los del modelo base Gemma 2.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el entrenamiento con herramientas reales no elimina este riesgo en produccion.
- Limitaciones de contexto e idioma: no documentadas; dependen del modelo base.
- Restricciones de licencia: la licencia Gemma impone condiciones de uso comercial y de redistribucion que deben revisarse antes de desplegar.
- El entrenamiento depende de un filtro de seguridad (safeagents) y de espacios de trabajo aislados; fuera de ese entorno, el comportamiento del agente no esta garantizado.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion externa.
- Fecha de creacion futura respecto a la fecha habitual de publicacion (2026-12-08), lo que conviene verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/focustiki/eigentiki-v4-pi
- Modelo base: https://huggingface.co/unsloth/gemma-2-9b-it
- DeepSeekMath GRPO: https://arxiv.org/abs/2402.03300
- SWE Gym: https://arxiv.org/abs/2412.21139
- SkyRL Agent: https://arxiv.org/abs/2504.21798
- BlenderProc2: https://arxiv.org/abs/2306.13649

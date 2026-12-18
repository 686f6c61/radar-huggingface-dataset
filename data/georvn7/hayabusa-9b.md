# georvn7/hayabusa-9b

## Resumen

Hayabusa 9B es un ajuste fino completo (full-weight fine-tune) de `Qwen/Qwen3.5-9B` desarrollado por el usuario georvn7, especializado en depuracion de software y seleccion estructurada de acciones para agentes. No es un LoRA ni un adaptador: el repositorio contiene un checkpoint fusionado en BF16 listo para cargarse directamente con Transformers o como origen para conversion a MLX. El modelo tiene 8.953.803.264 parametros (aproximadamente 8,95 mil millones) y se distribuye bajo licencia Apache-2.0 heredada del modelo base.

El entrenamiento combina SFT, DPO y aprendizaje por refuerzo (RL) sobre contextos de depurador estructurados que incluyen codigo fuente, logs, trazas, resultados de tests, historial compacto de progreso y un conjunto restringido de acciones. El checkpoint publicado corresponde al paso 6 (ronda de recuperacion 2, ciclo 6) de una escalera de entrenamiento que el autor describe como experimental y no definitiva. Su relevancia actual reside en que ejemplifica un caso de especializacion vertical de un modelo de ~9B para tareas de agente con formato de salida muy acotado, en lugar de un asistente generalista.

Es un modelo solo texto, orientado a ingles, con soporte de modo de razonamiento (etiquetas think) heredado del modelo base y sin capacidad de vision. No esta pensado como chatbot general, sino como motor de decision dentro de un bucle de depuracion automatizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, `qwen3_5_text`) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; pesos publicados en BF16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint BF16 fusionado, con tokenizer, chat template, generation config e indice safetensors en la raiz) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-9B` y aplica un ajuste fino completo de todos los pesos, no un adaptador. La arquitectura subyacente es un transformer decoder-only de la familia Qwen3.5, con plantilla de chat y configuracion de generacion incluidas en el repositorio. El autor no detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, mas alla de que los ejemplos consisten en contextos de depurador estructurados con fuente, logs, trazas, resultados de tests, historial de progreso y acciones restringidas.

El proceso de entrenamiento documentado combina tres fases: SFT, DPO y RL. El checkpoint final auditado corresponde al paso 6, ronda de recuperacion 2, ciclo 6, completado el 17 de diciembre de 2026 tras 47 actualizaciones de RL y 24 actualizaciones de SFT, con una tasa de aprendizaje de SFT de 5e-6. El autor indica que el estudiante del paso 6 supero 157 acciones de depurador sin guia del profesor, incluyendo comprobaciones publicas, privadas y de regresion en "Hen", y advierte explicitamente de que esto no constituye un resultado del paso 7 ni de la escalera final. El repositorio incluye `checkpoint_provenance.json` y `SHA256SUMS` para verificar la identidad del checkpoint (`432d26b168e3ebfcbf44fdc6132d3f5f90cde805f1050fd9b582d2da6e990622`).

## Capacidades

- Generacion de texto en ingles orientada a contextos tecnicos de depuracion.
- Seleccion estructurada de acciones de depurador dentro de un esquema de acciones restringido.
- Razonamiento de varios pasos sobre trazas, logs y resultados de tests, con modo de pensamiento activable mediante etiquetas think.
- Soporte de conversaciones multi-turno con plantilla de chat (`apply_chat_template`).
- Capacidad de agente: el autor lo describe como especializado en "structured agent action selection" y en depuracion autonoma de largo horizonte, aunque la califica como experimental.
- No soporta vision ni audio.
- No se documenta soporte explicito de tool calling generico fuera del esquema de acciones de depuracion usado en entrenamiento.

## Casos de uso

- Depuracion automatizada de tests fallidos: el modelo recibe el codigo fuente, la salida del test y el historial de intentos, y elige la siguiente accion de depurador (leer un fichero, ejecutar un comando, inspeccionar una variable) dentro del esquema entrenado.
- Agentes de reparacion en pipelines de CI: integrado como paso de decision tras un fallo de build o de test, con el contexto estructurado que espera el modelo y un conjunto acotado de acciones permitidas.
- Analisis de trazas y logs: dado un volcado de traza y un historial compacto de progreso, el modelo propone hipotesis y acciones de inspeccion sobre el codigo relevante.
- Asistente de triaje de regresiones: con resultados de checks publicos, privados y de regresion, el modelo selecciona que comprobacion ejecutar a continuacion o que fichero revisar.
- Conversion a MLX para ejecucion local en Apple Silicon: el autor indica que el checkpoint es apto para descarga y conversion con herramientas MLX, lo que permite prototipar el bucle de depuracion en portatiles Mac.
- Evaluacion de investigacion sobre RL para agentes: el repositorio documenta el paso 6 de una escalera de entrenamiento con SFT, DPO y RL, util como referencia reproducible para estudiar especializacion vertical de modelos de ~9B.
- Bucle de depuracion con verificacion humana: el modelo propone la siguiente accion y un operador la valida antes de ejecutarla, aprovechando el formato de accion restringido para reducir salidas invalidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado por el autor es cualitativo y especifico de su entorno: el estudiante del paso 6 supero 157 acciones de depurador sin guia del profesor, incluyendo comprobaciones publicas, privadas y de regresion en "Hen". No se proporcionan cifras de MMLU, HumanEval, GSM8K ni de benchmarks de agente estandar.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos (8,95B x 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 9-10 GB para pesos; en 4 bits, alrededor de 5-6 GB. El autor no publica cuantizaciones oficiales, por lo que estas cifras son estimaciones basadas en el tamano de parametros.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con contexto moderado; GPUs consumer de 12-16 GB solo con cuantizacion.
- Cabe en GPU consumer: si, en RTX 4090/3090 en BF16 con contexto limitado, y en GPUs de 8-12 GB con cuantizacion de 4-8 bits.
- Opciones de despliegue: Transformers (metodo documentado por el autor), vLLM y TGI como servidores compatibles con checkpoints de la familia Qwen, llama.cpp/Ollama si se generan GGUF a partir de los safetensors, y conversion a MLX para Apple Silicon.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hayabusa 9B | ~8,95B | no disponible | Depuracion y seleccion de acciones de agente | Apache-2.0 | Hugging Face (georvn7/hayabusa-9b) |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | Modelo generalista de texto | Apache-2.0 | Hugging Face |
| Qwen3.5-9B con LoRA de depuracion | ~9B + adaptador | no disponible | Ajuste ligero sobre la misma base | Apache-2.0 (segun base) | no disponible |

La comparativa mas directa es con el propio `Qwen/Qwen3.5-9B`: Hayabusa 9B comparte arquitectura, tamano y licencia, pero sustituye el comportamiento generalista por una especializacion en contextos de depurador y acciones restringidas. Frente a un ajuste con LoRA, la diferencia principal es que Hayabusa publica un checkpoint fusionado en BF16, lo que simplifica el despliegue pero multiplica el tamano del repositorio (322,4 GB en el Hub, incluyendo artefactos de entrenamiento y ficheros auxiliares). No se dispone de datos para comparar rendimiento numerico con alternativas.

## Limitaciones y advertencias

- Modelo especializado en depuracion y seleccion de acciones: el autor advierte explicitamente de que no es un asistente general ni una publicacion de benchmark de proposito general.
- Los mejores resultados requieren el contexto estructurado y el esquema de acciones usados durante el entrenamiento; fuera de ese formato el rendimiento puede degradarse.
- El autor lo califica como experimental para depuracion autonoma de largo horizonte.
- No soporta entradas de vision.
- Solo ingles: no hay soporte multilingue documentado.
- Riesgo de alucinacion no cuantificado: no se publican evaluaciones de fidelidad ni de tasas de error en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0 heredada del modelo base, permite uso comercial con las obligaciones de atribucion y aviso de licencia correspondientes.
- El checkpoint corresponde al paso 6 de una escalera de entrenamiento y el autor indica que no es un resultado del paso 7 ni final; conviene tratarlo como una instantanea intermedia.
- El repositorio ocupa 322,4 GB, muy por encima de los ~18 GB de pesos BF16, por lo que la descarga completa incluye artefactos adicionales; para inferencia basta con los safetensors y ficheros de tokenizer/configuracion.
- El numero de descargas (84) y likes (2) es bajo, lo que refleja un modelo poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/georvn7/hayabusa-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Ficheros de procedencia citados en la model card: `checkpoint_provenance.json` y `SHA256SUMS` en la raiz del repositorio
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios de codigo ni demos adicionales.

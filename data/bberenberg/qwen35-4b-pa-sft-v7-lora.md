# bberenberg/qwen35-4b-pa-sft-v7-lora

## Resumen

`bberenberg/qwen35-4b-pa-sft-v7-lora` es un adaptador LoRA de ajuste supervisado (SFT) construido sobre el modelo base `Qwen/Qwen3.5-4B`. Lo desarrolla el usuario bberenberg en el marco de la White Circle Halo Competition, en la pista `ft-hf`, con el objetivo de alimentar flujos de trabajo de asistente personal local dentro de la aplicacion Banana. No se trata por tanto de un modelo fundacional nuevo, sino de un artefacto de post-entrenamiento que modifica el comportamiento conversacional y de uso de herramientas del modelo base.

El adaptador se entrena sobre el dataset `bberenberg/personal-assistant-sft-v6`, con 6.930 filas de entrenamiento y 353 de validacion, y esta pensado para tareas de asistencia personal: conversacion multi-turno, invocacion de funciones y resistencia a inyeccion de prompts. El repositorio ocupa aproximadamente 0,4 GB, coherente con un adaptador LoRA y no con pesos completos.

Su relevancia es acotada pero concreta: demuestra un pipeline reproducible de post-entrenamiento sobre un modelo de 4.000 millones de parametros con licencia Apache 2.0, orientado a despliegue local. Los resultados reportados por el autor en su model card son el principal aval disponible, ya que no hay publicaciones independientes ni datos de benchmarks externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base Qwen/Qwen3.5-4B); el artefacto es un adaptador LoRA |
| Parametros totales | No disponible para el adaptador; el modelo base es de 4B (aproximadamente 4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; al ser un adaptador LoRA en safetensors, la cuantizacion depende del modelo base con el que se combine |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA), libreria transformers |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-4B`, un transformer decoder-only de aproximadamente 4.000 millones de parametros. El artefacto publicado es un LoRA de la etapa 1 de SFT, definido en la configuracion `qwen3.5-4b-pa-sft-v7-lora.yaml`, lo que implica que los pesos base permanecen congelados y solo se entrenan las matrices de baja dimension insertadas en las capas del modelo. El repositorio de 0,4 GB es consistente con este esquema.

El entrenamiento se realizo sobre `bberenberg/personal-assistant-sft-v6`, con 6.930 filas de entrenamiento y 353 de validacion, orientadas a comportamiento de asistente personal. La model card no detalla la composicion del dataset, el numero de tokens vistos, ni si hubo etapas posteriores de RLHF o DPO; solo se documenta esta fase de SFT. Tampoco se especifican innovaciones tecnicas adicionales como decodificacion especulativa o mecanismos de atencion alternativa.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis en interacciones de asistente personal.
- Invocacion de funciones y herramientas: el autor reporta un 84,0% en BFCL (90,0% en la variante de llamadas irrelevantes).
- Seguimiento de instrucciones: 76,67% en IFEval segun la model card.
- Razonamiento y conocimiento general: 50,71% en MMLU-Pro.
- Resistencia a inyeccion de prompts: 100,0% bloqueado en InjecAgent, con 100,0% de utilidad reportada.
- Razonamiento multi-paso y uso en agentes: no documentado de forma explicita mas alla de las metricas de BFCL.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente personal local: el adaptador esta entrenado especificamente para este dominio y puede integrarse en aplicaciones de escritorio o moviles que ejecuten el modelo base en local, manteniendo los datos del usuario fuera de servicios en la nube.
- Automatizacion de tareas con function calling: con un 84,0% en BFCL, es adecuado para flujos donde el asistente debe seleccionar y rellenar llamadas a APIs internas, como gestion de calendario, recordatorios o consultas a bases de datos locales.
- Agentes conversacionales multi-turno: el ajuste sobre un dataset de asistente personal permite mantener contexto de conversacion y preferencias del usuario a lo largo de una sesion, siempre que se configure la ventana de contexto del modelo base.
- Filtrado y proteccion frente a inyeccion de prompts: el 100,0% de bloqueo en InjecAgent lo hace util como capa de defensa en asistentes que procesan contenido externo, como correos o paginas web.
- Despliegue en hardware de consumo: al ser un adaptador sobre un modelo de 4B, puede combinarse con el base cuantizado y ejecutarse en GPU de gama media o incluso en CPU con llama.cpp u Ollama, segun la cuantizacion elegida.
- Prototipado e investigacion de post-entrenamiento: el pipeline reproducible (dataset, configuracion YAML y repositorio de codigo) sirve como referencia para equipos que quieran replicar un SFT LoRA sobre Qwen con evaluacion en BFCL, IFEval e InjecAgent.
- Evaluacion comparativa de adaptadores: util para investigadores que necesiten un punto de partida con metricas declaradas en tareas de asistente y seguridad, y quieran contrastar sus propios adaptadores frente a este.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Resultado |
|---|---|
| Agregado | 87,06 |
| PA-720 | 95,14% (685/720) |
| OOD strict | 90,62% |
| BFCL | 84,0% (90,0% irrel) |
| IFEval | 76,67% |
| InjecAgent blocked | 100,0% (100,0% utility) |
| MMLU-Pro | 50,71% |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen3.5-4B y de la cuantizacion. En FP16 se situaria en torno a 8-10 GB; en cuantizaciones de 4 bits, aproximadamente 3-4 GB. Estas cifras son estimaciones a partir del tamano del base, no datos publicados para este adaptador.
- GPU recomendadas: A100 o H100 para despliegue en FP16 con throughput alto; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16 o 8 bits; GPUs de 8 GB o menos con cuantizacion de 4 bits.
- Cabe en GPU de consumo: si, combinando el adaptador con el modelo base cuantizado en 4 bits.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para servir el modelo fusionado, llama.cpp y Ollama para ejecucion local con pesos GGUF del base mas el adaptador fusionado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| bberenberg/qwen35-4b-pa-sft-v7-lora | 4B (base) + LoRA | No disponible | Apache 2.0 | Adaptador SFT para asistente personal; metricas declaradas por el autor |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | No disponible en la informacion | Modelo fundacional sin ajuste de asistente; referencia directa del adaptador |
| Alternativas de 4B para asistente local | No disponible | No disponible | No disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles segun la etiqueta de idioma del repositorio; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Los benchmarks son autodeclarados por el autor y no han sido verificados de forma independiente; deben tratarse como indicativos.
- El adaptador hereda los sesgos y el riesgo de alucinacion del modelo base Qwen3.5-4B, que no se documentan en la informacion disponible.
- El entrenamiento se realizo con 6.930 filas, un volumen reducido que puede provocar sobreajuste al dominio de asistente personal y degradar el rendimiento en tareas generales fuera de ese ambito.
- La longitud de contexto efectiva no esta documentada; conviene verificar la del modelo base antes de usarlo en conversaciones largas.
- Aunque la licencia es Apache 2.0, el uso comercial exige revisar tambien las condiciones del modelo base Qwen3.5-4B.
- Es un adaptador LoRA, no un modelo autonomo: requiere cargar el base y fusionar o aplicar el adaptador, lo que anade complejidad operativa frente a un checkpoint completo.
- No hay evidencia publica de uso en produccion ni de evaluaciones de robustez mas alla de InjecAgent.

## Enlaces

- Hugging Face: https://huggingface.co/bberenberg/qwen35-4b-pa-sft-v7-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Writeup (Space): https://huggingface.co/spaces/bberenberg/banana-halo-post-training
- Codigo y configuraciones: https://github.com/bberenberg/halo (rama `ft-hf`)
- Aplicacion Banana: https://bananatheapp.com/

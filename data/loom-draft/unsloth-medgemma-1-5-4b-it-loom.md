# loom-draft/unsloth-medgemma-1.5-4b-it-loom

## Resumen

`loom-draft/unsloth-medgemma-1.5-4b-it-loom` es un paquete de despliegue para la plataforma Loom (runtime de inferencia sobre ROCm/HIP para GPUs AMD) que empaqueta el checkpoint GGUF sin modificar `unsloth/medgemma-1.5-4b-it-GGUF` en su cuantizacion Q4_K_M. No es un modelo entrenado por el autor: es una distribucion generada automaticamente con la herramienta `loom-port` (sin intervencion de un LLM en el bucle) que traduce los pesos y la configuracion del GGUF original a programas `.loom` ejecutables por `loom-serve`. El modelo subyacente es MedGemma 1.5 4B instruct, un modelo medico multimodal de Google derivado de la familia Gemma.

El interes practico de esta ficha esta en el empaquetado, no en el modelo: permite servir MedGemma 1.5 4B sobre GPUs AMD de consumo y workstation (Ryzen AI Max+ 395 "Strix Halo" con gfx1151 y Radeon AI PRO R9700 de 32 GB con gfx1201) a traves de una API compatible con OpenAI (`/v1/chat/completions`), con un contexto declarado de 131.072 tokens por peticion y hasta 4 peticiones concurrentes. La model card limita explicitamente la entrada de imagen: aunque el modelo original es multimodal, Loom no soporta vision en este paquete, por lo que solo se puede usar el canal de texto.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB, lo que sugiere que los artefactos no estan materializados o son meras referencias. Ademas, todas las mediciones de rendimiento y las puertas de correccion (`kernel_tests`, `golden`, `compare`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured" para ambas GPUs, por lo que no hay evidencia publicada de que el paquete funcione de forma verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (base MedGemma 1.5 4B); empaquetado como programas Loom generados por `loom-port` |
| Parametros totales | 4B (heredado del modelo base MedGemma 1.5 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens por peticion (segun la model card del paquete) |
| Tipos de cuantizacion | Q4_K_M (unico formato empaquetado) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT (declarada en el paquete); la del modelo base debe consultarse en su repositorio |
| Formato de pesos | GGUF de origen (`medgemma-1.5-4b-it-Q4_K_M.gguf`), empaquetado como `program/*.loom` y `weights.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 4 peticiones simultaneas |
| API | Compatible OpenAI (`/v1/chat/completions`) |
| GPUs objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Runtime | `hrx-loom[hf]==0.2.0` sobre ROCm |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo: toma el GGUF Q4_K_M de `unsloth/medgemma-1.5-4b-it-GGUF` y genera, mediante `loom-port`, un conjunto de programas `.loom` y un fichero `weights.loom` que `loom-serve` ejecuta sobre GPUs AMD. La arquitectura efectiva es la del modelo base MedGemma 1.5 4B (transformer decoder-only con capacidad multimodal de imagen en el modelo original), pero el paquete Loom expone unicamente el canal de texto. La configuracion de la que se generaron los programas queda registrada en `llm_config.json`, y los ficheros fuente estan fijados por sha256 en `model.json.lock`.

No hay informacion en la model card sobre el dataset de entrenamiento, el numero de tokens, el proceso de alineacion (RLHF/DPO) ni innovaciones tecnicas del modelo subyacente; esos datos corresponden a la model card original de MedGemma 1.5 4B de Google, no a este paquete. Lo unico reseñable a nivel de ingenieria es el pipeline de generacion automatica de kernels y la verificacion por puertas de correccion frente a llama.cpp, aunque todas ellas aparecen sin medir en esta publicacion.

## Capacidades

- Generacion de texto en el dominio medico (el modelo base esta orientado a tareas clinicas y de salud).
- Conversacion multi-turno a traves de API compatible con OpenAI.
- Contexto largo: hasta 131.072 tokens por peticion, util para documentos clinicos extensos.
- Concurrencia de hasta 4 peticiones simultaneas.
- Salida limitada a 4.096 tokens por peticion.
- Tool calling: no aplicable segun la model card.
- Razonamiento / thinking mode: no aplicable segun la model card; tampoco hay soporte de "reasoning effort".
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom en este paquete, aunque el modelo original la tiene.
- Entrada/salida de audio: no determinado.
- Muestreo (sampling): no determinado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Resumen de historiales clinicos extensos: el contexto de 131.072 tokens permite ingerir informes, notas de evolucion y analiticas en una sola peticion para generar resumenes estructurados, algo habitual en entornos sanitarios con documentacion larga.
- Preguntas y respuestas sobre guias clinicas: servir el modelo en local sobre una Radeon AI PRO R9700 permite consultar protocolos y guias sin enviar datos de pacientes a la nube, lo que ayuda con requisitos de confidencialidad.
- Apoyo a la codificacion CIE-10/SNOMED: usar el modelo para mapear texto libre de diagnosticos a codigos estandar, con validacion humana posterior, aprovechando su especializacion medica.
- Educacion medica y simulacion de casos: generar explicaciones y preguntas de repaso a partir de material docente, con la ventaja de ejecutarse en hardware de sobremesa (Strix Halo) sin coste por token.
- Triaje asistido por texto: clasificar la urgencia de descripciones de sintomas en un primer filtro, siempre con supervision clinica y sin sustituir el juicio profesional.
- Prototipado de asistentes clinicos en hardware AMD: desplegar un endpoint compatible con OpenAI sobre ROCm para integrar en aplicaciones internas de hospitales o laboratorios que ya usan GPUs AMD.
- Investigacion en NLP clinico: usar el modelo como linea base local para experimentos de extraccion de entidades o clasificacion de notas clinicas, con la ventaja de no depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp para Strix Halo (gfx1151) y Radeon AI PRO R9700 (gfx1201) "are not yet re-measured", y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base Q4_K_M de 4B ocupa del orden de 2,5-3 GB de pesos, pero el pool de memoria de Loom se reserva por adelantado con `--pool_backing=fixed` y el contexto de 131.072 tokens incrementa el consumo de KV cache de forma significativa.
- GPUs objetivo declaradas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU de consumo: Strix Halo es un APU de sobremesa/portatil con memoria unificada; el paquete esta pensado para ese perfil. No se mencionan GPUs NVIDIA ni otras Radeon.
- Despliegue: `pipx install "hrx-loom[hf]==0.2.0"`, seguido de `loom-fetch huggingface:loom-draft/unsloth-medgemma-1.5-4b-it-loom:chat --materialize=copy --output=medgemma-1.5-4b-it` y `loom-serve --model=medgemma-1.5-4b-it '--device=amdgpu://?completion_spin_ns=4294967295' --pool_backing=fixed --parameter_mode=preload`.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no mencionadas en la model card; el paquete esta atado al runtime Loom.
- Latencia y throughput: no disponibles; las mediciones frente a llama.cpp no se han vuelto a realizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `loom-draft/unsloth-medgemma-1.5-4b-it-loom` (este paquete) | 4B | 131.072 tokens | MIT | Paquete Loom para AMD gfx1151/gfx1201 | Sin benchmarks ni puertas de correccion medidas; 0 descargas |
| `unsloth/medgemma-1.5-4b-it-GGUF` (modelo base) | 4B | No disponible en la informacion proporcionada | Consultar en su repositorio | GGUF para llama.cpp y runtimes compatibles | Checkpoint original sin modificar; soporta vision |
| MedGemma 1.5 4B IT (Google, formato original) | 4B | No disponible en la informacion proporcionada | Consultar en su repositorio | Pesos originales para frameworks estandar | Modelo medico multimodal de referencia |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete no ha sido validado: todas las puertas de correccion y las mediciones de rendimiento aparecen como "not yet re-measured" para ambas GPUs objetivo.
- La entrada de imagen no esta soportada por Loom en este paquete, pese a que el modelo base es multimodal; se pierde una parte importante de las capacidades de MedGemma.
- Tool calling, thinking mode, reasoning effort y decodificacion especulativa estan marcados como "not applicable".
- El muestreo y el soporte de audio aparecen como "not determined".
- El repositorio muestra 0 descargas, 0 likes y un tamano de 0.0 GB, lo que sugiere que los artefactos pueden no estar materializados o que el paquete es un borrador ("loom-draft").
- La licencia MIT declarada en el paquete no sustituye a la licencia del modelo base MedGemma; es imprescindible revisar los terminos de Google para uso comercial y clinico antes de desplegar.
- Riesgo de alucinacion: inherente a cualquier LLM de 4B; en dominio medico es especialmente critico y exige supervision humana.
- Sesgos conocidos del modelo base: no documentados en la informacion proporcionada.
- Limitaciones de idioma: no disponibles; la model card no declara idiomas soportados.
- Dependencia del runtime Loom (`hrx-loom[hf]==0.2.0`) y de ROCm; no es portable a otros motores de inferencia sin conversion adicional.
- El contexto de 131.072 tokens con `--pool_backing=fixed` puede agotar la memoria del APU Strix Halo si se solicita la ventana completa.

## Enlaces

- Repositorio del paquete: https://huggingface.co/loom-draft/unsloth-medgemma-1.5-4b-it-loom
- Modelo base GGUF: https://huggingface.co/unsloth/medgemma-1.5-4b-it-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Generador `loom-port`: https://github.com/loom-fun/loom-port
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/

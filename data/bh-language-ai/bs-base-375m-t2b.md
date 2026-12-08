# BH-Language-AI/bs-base-375m-t2b

## Resumen

bs-base-375m-t2b es un modelo de lenguaje base desarrollado por BH-Language-AI, entrenado desde cero ("from-scratch") sobre aproximadamente 2.000 millones de tokens, con un enfoque declarado en bosnio e ingles. Se trata de un transformer de tipo decoder-only con 442.549.248 parametros reales segun los pesos en safetensors (el nombre comercial "375m" no coincide con el recuento efectivo). El modelo se publica como base LM: no es un modelo instruccional ni un tool-call model, aunque durante su entrenamiento se expuso a seis herramientas concretas (vremenska_prognoza, posalji_email, prevedi_tekst, otvori_aplikaciju, procitaj_fajl, kalkulator).

Su relevancia es acotada pero clara: es un ejemplo de modelo pequeno entrenado desde cero para un idioma de bajos recursos como el bosnio, con licencia Apache 2.0 y pesos abiertos. No compite en capacidades generales con modelos multilingues grandes; su interes esta en servir como base para fine-tuning en tool calling, experimentacion con tokenizers BPE de dominio especifico y estudio de modelos de menos de 500 millones de parametros en entornos con recursos limitados.

La model card advierte de un incidente relevante: hasta el 2026-12-05 se distribuyo un tokenizer incorrecto (otro BPE, distinto orden de vocabulario) que producia salidas incoherentes. Quien haya descargado el modelo antes de esa fecha debe volver a descargarlo. La ventana de contexto es de solo 1024 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia `bs_llm`, codigo propio con `custom_code`) |
| Parametros totales | 442.549.248 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (no se documentan GGUF, AWQ ni GPTQ en la informacion proporcionada) |
| Idiomas soportados | bosnio (bs), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; libreria transformers |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only entrenado desde cero, con tokenizer BPE propio y codigo de modelado personalizado (`bs_llm`, requiere `custom_code` y `trust_remote_code` en transformers). Se entreno sobre 2.000 millones de tokens, una cantidad muy por debajo de los estandares actuales para modelos comparables de su tamano, lo que limita su competencia linguistica general. La model card no detalla la composicion exacta del dataset ni si hubo fases de RLHF o DPO; el unico dato de alineamiento es que los datos de SFT fueron 100 % tool-call, lo que explica que tareas como clasificacion, lectura comprensiva o topic classification midan 0 % en su benchmark interno.

La innovacion tecnica destacable no esta en la arquitectura sino en el proceso: un modelo base de menos de 500 millones de parametros entrenado para bosnio con soporte de tool calling nativo en seis herramientas. La familia incluye tres repositorios: el base LM (`bs-base-375m-t2b`), el modelo de tool calling en formato nativo (`bs-toolcall-375m-t4b`) y el mismo modelo convertido a `LlamaForCausalLM` estandar (`bs-toolcall-375m-t4b-llama`). No se documentan tecnicas como decodificacion especulativa, atencion lineal ni arquitecturas hibridas.

## Capacidades

- Generacion de texto autoregresiva como modelo base (continuacion de texto, no instrucciones).
- Tool calling restringido a seis herramientas: `vremenska_prognoza`, `posalji_email`, `prevedi_tekst`, `otvori_aplikaciju`, `procitaj_fajl` y `kalkulator`.
- Function calling en formato nativo con secuencia de parada `</tool_call>`.
- Capacidad multilingue limitada a bosnio e ingles.
- No soporta agentes multi-paso de forma fiable: puede continuar generando texto despues del cierre del tool call.
- No soporta vision, audio ni modo de razonamiento explicito.
- No es adecuado para clasificacion, lectura comprensiva ni analisis de tema (0 % en el benchmark interno del autor para esas tareas).

## Casos de uso

- Fine-tuning para asistentes de voz en bosnio: el modelo sirve como base para ajustar un clasificador de intenciones o un generador de llamadas a herramientas en un idioma con pocos recursos, partiendo de sus seis herramientas ya aprendidas.
- Prototipado de pipelines de function calling en local: con 442 millones de parametros y contexto de 1024 tokens, se puede desplegar en una sola GPU consumer para validar esquemas de llamadas a herramientas antes de migrar a un modelo mayor.
- Investigacion sobre tokenizers de bajos recursos: el incidente documentado del tokenizer incorrecto y su correccion (bpb 0,735) lo convierten en un caso de estudio util para evaluar el impacto del vocabulario BPE en la coherencia de modelos pequenos.
- Generacion de texto bosnio en entornos con restricciones de memoria: continuacion de texto y generacion de borradores cortos en aplicaciones donde no cabe un modelo de 7B o superior.
- Base para experimentos de destilacion: al ser un modelo desde cero con licencia Apache 2.0, se puede usar como alumno en procesos de destilacion desde modelos multilingues mayores.
- Traduccion asistida bosnio-ingles acotada: mediante la herramienta `prevedi_tekst`, integrable en un pipeline de preprocesamiento de documentos, siempre con validacion posterior de la salida.
- Evaluacion de robustez en tool calling: util para medir como se degrada un modelo pequeno cuando se le presentan herramientas no vistas (23 % de name_acc con 24 herramientas frente al 77,9 % con las seis entrenadas).

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| BosnianBench 2.0 (subconjunto interno de 77 items con las 6 herramientas entrenadas) | name_acc | 77,9 % |
| BosnianBench 2.0 (mismo subconjunto) | exact match | 31,2 % |
| Test completo con 24 herramientas | name_acc | 23 % |
| Test completo con 24 herramientas | exact match | 8 % |
| Tareas generales (clasificacion, lectura comprensiva, tema) | rendimiento | 0 % |
| Tokenizer corregido | bits per byte (bpb) | 0,735 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks estandar en la informacion disponible. El autor indica que las predicciones por item del subconjunto interno no estan publicadas y que existe un score publico en el dataset `bosnianbench` sobre 2.704 items de la version v3, pero no se incluye su valor.

## Requisitos de hardware

- VRAM estimada en FP16: aproximadamente 0,9 GB para los pesos (442 millones de parametros), mas overhead de activaciones y cache KV; en la practica cabe en cualquier GPU con 2 GB o mas.
- VRAM estimada en cuantizacion de 8 bits: en torno a 0,5 GB; en 4 bits, alrededor de 0,3 GB, aunque el autor no publica artefactos GGUF ni cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en CPU para inferencia por lotes pequenos.
- Despliegue: transformers con `trust_remote_code=True` es la via documentada. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada; la ausencia de pesos GGUF y el codigo custom hacen probable que requiera conversion previa.
- Latencia y throughput: no disponibles. Con 442 millones de parametros y contexto de 1024 tokens, se espera una latencia baja en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| bs-base-375m-t2b | 442 M | 1024 | bs, en | Apache 2.0 | Base LM desde cero, tool calling limitado a 6 herramientas |
| Qwen2.5-0.5B | 494 M | 32.768 | multilingue | Apache 2.0 | Modelo general con contexto muy superior y tool calling nativo |
| SmolLM2-360M | 362 M | 8.192 | en (principalmente) | Apache 2.0 | Base e instruct, sin soporte de bosnio especifico |
| Gemma-2-2B | 2.600 M | 8.192 | multilingue | Gemma license | Mayor capacidad general, licencia mas restrictiva |

La comparativa es orientativa: no hay benchmarks publicados de este modelo frente a las alternativas en la informacion disponible. Frente a Qwen2.5-0.5B y SmolLM2-360M, el modelo de BH-Language-AI ofrece un contexto mucho menor (1024 frente a 8.192-32.768 tokens) y menos datos de entrenamiento (2.000 millones de tokens), pero esta especializado en bosnio y en un conjunto cerrado de herramientas.

## Limitaciones y advertencias

- Alucinacion de argumentos: el modelo inventa parametros que no estan en la peticion (por ejemplo, fechas), por lo que no es fiable para ejecutar acciones sin validacion externa.
- Generacion posterior al tool call: puede seguir escribiendo despues del cierre; es obligatorio usar la secuencia de parada `</tool_call>`.
- Contexto muy corto: 1024 tokens limita conversaciones multi-turno y documentos largos.
- Herramientas no vistas: con 24 herramientas disponibles, el name_acc cae al 23 %; el modelo devuelve la herramienta conocida mas cercana en lugar de rechazar la peticion.
- Sin capacidades generales: clasificacion, lectura comprensiva y topic classification miden 0 % en el benchmark interno porque el SFT fue 100 % tool-call.
- Tokenizer: las descargas anteriores al 2026-12-05 contienen un tokenizer incorrecto que produce salidas sin sentido; es imprescindible volver a descargar.
- Idiomas: solo bosnio e ingles; no hay evidencia de soporte de castellano ni de otras lenguas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias y el modelo no esta validado para produccion.
- Codigo custom: requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio y revisarlo antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bs-base-375m-t2b
- Modelo de tool calling (formato nativo): https://huggingface.co/BH-Language-AI/bs-toolcall-375m-t4b
- Modelo de tool calling (LlamaForCausalLM): https://huggingface.co/BH-Language-AI/bs-toolcall-375m-t4b-llama
- Dataset de referencia: `bosnianbench` en Hugging Face (mencionado en la model card, sin URL directa en la informacion proporcionada)
- Mirrors: GitCode (AtomGit) y CSDN, indicados por el autor como no oficiales y no actualizados

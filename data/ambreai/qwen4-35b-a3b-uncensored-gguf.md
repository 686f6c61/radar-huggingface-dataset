# AmbreAi/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una cuantizacion en formato GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario AmbreAi. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) al que se le ha eliminado la capa de rechazo (refusal layer) para producir respuestas sin los filtros de seguridad habituales del modelo base. La cuantizacion empleada es IQ2_XS con imatrix, lo que reduce el peso a 24,2 GB repartidos en nueve shards, con un pico de memoria de 13,9 GB a 4096 tokens en CPU.

El modelo conserva la estructura MoE del original: de los aproximadamente 56.376 millones de parametros totales que indican los metadatos del Hub, solo unos 3.000 millones se activan por token, lo que permite una inferencia relativamente rapida en CPU pese al tamano del modelo. Esta pensado para ejecucion local, sin telemetria, sin cuenta y sin clave de API, y se distribuye con licencia Apache 2.0.

La relevancia de esta ficha radica en que documenta una variante "uncensored" de un modelo reciente (Qwen4), con implicaciones claras para su uso en produccion: la eliminacion de la capa de rechazo cambia el perfil de riesgo del modelo y exige evaluacion cuidadosa antes de desplegarlo en entornos con requisitos de moderacion. Los idiomas declarados son ingles y frances.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; tokenizer `qwen4` |
| Parametros totales | 56.376.690.560 (~56,4 mil millones) |
| Parametros activos | ~3 mil millones por token |
| Longitud de contexto | 8192 tokens (valor usado en los ejemplos de la model card; el maximo del modelo base no se especifica) |
| Tipos de cuantizacion | IQ2_XS con imatrix (24,2 GB en 9 shards); se menciona IQ2_XXS como alternativa de referencia |
| Idiomas soportados | Ingles (en), frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (multi-shard, split con `llama-gguf-split`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen/Qwen4-35B-A3B, un transformer con arquitectura Mixture-of-Experts en el que solo una fraccion reducida de los parametros (aproximadamente 3.000 millones) se activa por token. La model card no detalla la composicion del dataset de entrenamiento original, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esa informacion corresponderia al modelo base y no se incluye en la documentacion disponible de esta variante.

La innovacion principal de esta publicacion es el proceso de cuantizacion: IQ2_XS con imatrix, que segun el autor obtiene un 79,8 % en la evaluacion incluida, frente al 76,8 % de IQ2_XXS. La division en nueve shards usa metadatos de split apropiados de `llama-gguf-split`, no un corte de bytes. Ademas, se ha eliminado la capa de rechazo del modelo base, lo que constituye la modificacion funcional mas relevante respecto al original.

## Capacidades

- Generacion de texto conversacional en ingles y frances.
- Respuestas a preguntas generales, reescritura de texto y explicaciones tecnicas (el ejemplo de la model card es la diferencia entre TCP y UDP).
- Generacion y asistencia de codigo, segun se indica en la descripcion del modelo ("questions, code, rewrites").
- Ejecucion local sin telemetria, sin cuenta y sin clave de API.
- Compatibilidad con `llama-server`, `llama-cli` y Ollama mediante el `Modelfile` incluido.
- Uso de la plantilla de chat embebida mediante el flag `--jinja`.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistencia conversacional local y privada: el modelo puede responder preguntas y mantener conversaciones multi-turno en ingles y frances dentro de una ventana de 8192 tokens, sin enviar datos a servicios externos, lo que encaja en entornos con requisitos de confidencialidad.
- Generacion de codigo en estaciones de trabajo sin GPU dedicada: con ~3B parametros activos por token y un pico de 13,9 GB de RSS a 4096 tokens en CPU, es viable para autocompletado y explicacion de fragmentos de codigo en portatiles.
- Reescritura y edicion de textos: la model card menciona explicitamente tareas de reescritura, utiles para adaptar documentacion o correos manteniendo el idioma original.
- Despliegue en entornos aislados (air-gapped): al no requerir cuenta, clave de API ni telemetria, puede integrarse en maquinas sin conexion a internet.
- Experimentacion con modelos sin filtros de rechazo: investigadores que estudian el comportamiento de modelos "uncensored" pueden usar esta variante como referencia, asumiendo las advertencias de la seccion de limitaciones.
- Pruebas de inferencia en CPU con llama.cpp: sirve para evaluar el rendimiento de una arquitectura MoE de ~56B parametros totales cuantizada a 2 bits en hardware sin GPU, con el `Modelfile` de Ollama como via rapida de despliegue.
- Uso educativo y demostraciones de cuantizacion agresiva: el contraste entre IQ2_XS (79,8 %) e IQ2_XXS (76,8 %) en la eval incluida permite ilustrar el impacto de la cuantizacion en la calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de evaluacion es el de la eval incluida por el autor:

| Metrica | IQ2_XS | IQ2_XXS |
|---|---|---|
| Eval incluida (porcentaje) | 79,8 % | 76,8 % |
| Tamano en disco | 24,2 GB (9 shards) | no disponible |
| Pico de RSS (CPU, 4096 tokens) | 13,9 GB | no disponible |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el autor reporta un pico de RSS de 13,9 GB a 4096 tokens en CPU; el tamano en disco es de 24,2 GB (IQ2_XS, 9 shards).
- GPU recomendadas: no se especifican en la informacion disponible. Dado el perfil de cuantizacion a 2 bits, el modelo esta orientado a ejecucion en CPU; el uso de GPU no se documenta.
- Cabe en GPU de consumo: no confirmado; la model card no aporta datos de VRAM en GPU ni de offloading.
- Opciones de despliegue: llama.cpp (build b13171 o superior, por el tokenizer `qwen4`), `llama-server`, `llama-cli` con `--jinja`, y Ollama mediante `ollama create qwen4 -f Modelfile`.
- Latencia y throughput: no disponibles. El autor solo indica que, al activar ~3B parametros por token, "funciona en CPU mas rapido de lo que su tamano sugiere", sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (este) | ~56,4B totales / ~3B activos | 8192 (uso documentado) | GGUF IQ2_XS | Apache 2.0 | Capa de rechazo eliminada; en/fr |
| Qwen/Qwen4-35B-A3B (base) | ~56,4B totales / ~3B activos | no disponible | safetensors (presumible) | Apache 2.0 | Modelo original con filtros de seguridad |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos en la informacion proporcionada |

## Limitaciones y advertencias

- La capa de rechazo ha sido eliminada: el modelo puede generar contenido que el modelo base rechazaria. Esto exige moderacion externa si se despliega en produccion o en aplicaciones orientadas al publico.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; la cuantizacion agresiva a 2 bits (IQ2_XS) puede degradar la calidad respecto al modelo base.
- Idiomas limitados a ingles y frances; no se declara soporte de castellano ni de otros idiomas.
- Contexto documentado de 8192 tokens en los ejemplos; el maximo real del modelo base no se especifica y podria ser mayor, pero no esta confirmado para esta cuantizacion.
- Requiere una build reciente de llama.cpp (b13171 o superior) por el tokenizer `qwen4`; versiones anteriores pueden fallar.
- El repositorio declara 0 likes y ~1562 descargas, lo que indica una validacion comunitaria limitada.
- Licencia Apache 2.0 permite uso comercial, pero la eliminacion de filtros de seguridad puede entrar en conflicto con las politicas de las plataformas donde se integre; la responsabilidad legal recae en el desplegador.
- No se documentan sesgos especificos, pero al derivar de un modelo base sin ficha de evaluacion de sesgos disponible, deben asumirse los riesgos habituales de los modelos entrenados con datos web.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmbreAi/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp (requerido, build b13171 o superior): no disponible en la informacion proporcionada
- Ollama: no disponible en la informacion proporcionada

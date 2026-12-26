# jeffasante/cellm-models

## Resumen

`jeffasante/cellm-models` es un repositorio de artefactos de modelos en formato propio `.cellm`, publicados por el desarrollador jeffasante para su uso con Cellm, un runtime de inferencia escrito en Rust orientado a la ejecucion local de LLM en movil y escritorio, con aceleracion Metal y carga de pesos mediante memory-mapping. El repositorio no entrena modelos propios: redistribuye pesos cuantizados de terceros (Qwen2.5 0.5B Instruct y Gemma-3 1B IT) reempaquetados en un contenedor binario especifico del runtime.

El interes practico esta en la cuantizacion y el formato: ofrece variantes INT8 simetricas weight-only y variantes INT4 simetricas, incluida una mixta que mantiene atencion y embeddings en mayor precision y comprime el MLP a INT4. Los tamanos de artefacto van de unos 472 MB (Qwen2.5 0.5B INT8) a unos 1,2 GB (Gemma-3 1B IT INT8), lo que permite ejecutar modelos de menos de mil millones de parametros en hardware de consumo y telefonos.

La relevancia es limitada pero concreta: el repositorio sirve como catalogo de pesos listos para el CLI de Cellm, no como un modelo nuevo. No hay model card tecnica detallada, ni datos de entrenamiento, ni benchmarks, ni licencia propia declarada; el autor remite a las licencias upstream de Qwen y Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (los artefactos corresponden a Qwen2.5 0.5B Instruct y Gemma-3 1B IT; el contenedor `.cellm` no documenta arquitectura) |
| Parametros totales | no disponible como dato agregado del repo; los modelos subyacentes son de 0,5B (Qwen2.5) y 1B (Gemma-3) |
| Parametros activos | no aplica (no se describe ningun modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 simetrica weight-only; INT4 simetrica weight-only; mixta INT4 (atencion y embeddings en mayor precision, MLP mayoritariamente INT4) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible en el repo; el autor indica que se deben respetar las licencias upstream de Qwen y Gemma |
| Formato de pesos | `.cellm` (formato propio del runtime Cellm); tokenizers en `tokenizer.json` |

Artefactos listados en el repositorio:

| Artefacto | Tamano | Cuantizacion | Tokenizer asociado |
|---|---|---|---|
| `models/qwen2.5-0.5b-int8-v1.cellm` | ~472 MB | INT8 simetrica weight-only | `models/qwen2.5-0.5b-bnb4/tokenizer.json` |
| `models/gemma-3-1b-it-int4-v1.cellm` | ~478 MB | INT4 simetrica weight-only | `models/hf/gemma-3-1b-it-full/tokenizer.json` |
| `models/gemma-3-1b-it-mixed-int4-v1.cellm` | ~1,0 GB | Mixta INT4 | `models/hf/gemma-3-1b-it-full/tokenizer.json` |
| `models/gemma-3-1b-it-int8-v1.cellm` | ~1,2 GB | INT8 simetrica weight-only | `models/hf/gemma-3-1b-it-full/tokenizer.json` |

Tamano total del repositorio: 44,0 GB.

## Arquitectura y entrenamiento

El repositorio no describe arquitectura ni proceso de entrenamiento propios. Los artefactos son conversiones de modelos preentrenados de terceros: Qwen2.5 0.5B Instruct (familia Qwen2.5 de Alibaba) y Gemma-3 1B IT (familia Gemma de Google). No se documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento; esos datos corresponden a las model cards upstream, no a este repositorio.

La innovacion tecnica atribuible al proyecto reside en el runtime y en el empaquetado de pesos: Cellm es un runtime nativo en Rust para servir LLM en local en movil y escritorio, con backend Metal, carga de pesos por memory-mapping (lo que evita copiar el fichero completo a RAM antes de inferir) y soporte de KV cache configurable (`--kv-encoding f16` en los ejemplos). El esquema mixto INT4 aplica mayor precision a atencion y embeddings y comprime el MLP, un compromiso habitual para preservar calidad de representacion con menor huella de memoria. No se documenta soporte de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional: el CLI dispone de modo `--chat` y de parametros `--gen` y `--temperature`, con `--chat-format plain` para Gemma-3.
- Razonamiento y respuesta a preguntas de cultura general en modelos de menos de 1B (los ejemplos de la model card usan preguntas conceptuales como "What is sycophancy?" o "What is consciousness?").
- Capacidades heredadas de Qwen2.5 0.5B Instruct y Gemma-3 1B IT; el repositorio no documenta funciones adicionales propias.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta modo thinking ni etiquetas think.
- No se documenta entrada multimodal (vision, audio) para estos artefactos.
- Ejecucion local en movil y escritorio con backend Metal.
- Generacion controlada de longitud maxima y temperatura (`--temperature 0` en los ejemplos, es decir, decodificacion determinista).

## Casos de uso

- Asistente conversacional embebido en aplicaciones de escritorio en macOS: el runtime usa Metal y memory-mapping, de modo que una app puede cargar Gemma-3 1B IT en INT8 (~1,2 GB) y mantener una sesion de chat sin un proceso servidor externo ni conexion a red.
- Inferencia completamente offline en dispositivos moviles: los artefactos INT4 de Gemma-3 1B IT (~478 MB) y el INT8 de Qwen2.5 0.5B (~472 MB) caben en el presupuesto de memoria de un telefono actual, permitiendo clasificacion de texto, resumenes cortos y respuestas FAQ sin enviar datos a la nube.
- Prototipado rapido de prompts en local: los ejemplos de la model card muestran ejecuciones directas con `--gen 64 --temperature 0`, utiles para comparar respuestas deterministas de dos modelos distintos ante el mismo prompt.
- Experimentos de cuantizacion: al ofrecer INT4 simetrica, INT4 mixta e INT8 simetrica del mismo modelo base (Gemma-3 1B IT), el repositorio sirve para medir la degradacion de calidad frente a la huella de memoria en un caso controlado.
- Evaluacion de runtimes alternativos: permite comparar el rendimiento de Cellm frente a llama.cpp, Ollama o MLX con los mismos pesos subyacentes, usando el tokenizer `tokenizer.json` original.
- Docencia y laboratorios de IA: los requisitos de memoria bajos y la ausencia de dependencias de servicios en la nube facilitan practicas de inferencia local en aulas con portatiles.
- Preprocesado de texto en pipelines locales: tareas como extraccion de entidades, etiquetado de intenciones o generacion de titulos pueden ejecutarse con un modelo de 0,5B sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia, segun el tamano de los artefactos: ~472 MB para Qwen2.5 0.5B INT8 y Gemma-3 1B IT INT4; ~1,0 GB para Gemma-3 1B IT mixta INT4; ~1,2 GB para Gemma-3 1B IT INT8. A esto hay que sumar la KV cache (configurable con `--kv-encoding f16`) y el tokenizer.
- GPU recomendadas: hardware Apple con soporte Metal, dado que el backend documentado en los ejemplos es `--backend metal`. No se documenta backend CUDA, ROCm ni Vulkan.
- Cabe en GPU de consumo ampliamente: cualquier Apple Silicon con 8 GB o mas de memoria unificada puede alojar cualquiera de los artefactos; en GPUs NVIDIA o AMD el repositorio no documenta backend.
- Opciones de despliegue: CLI `infer` del runtime Cellm (binario `./target/release/infer`), con carga de pesos por memory-mapping. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI; el formato `.cellm` es propietario del runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jeffasante/cellm-models (artefactos Qwen2.5 0.5B y Gemma-3 1B) | 0,5B / 1B | no disponible | no disponible | no disponible en el repo (remite a licencias upstream) | Hugging Face, formato `.cellm`, runtime Cellm en Rust |
| Qwen2.5 0.5B Instruct (upstream) | 0,5B | no disponible en este repo | no disponible en este repo | licencia upstream de Qwen | pesos originales en safetensors, amplio soporte de runtimes |
| Gemma-3 1B IT (upstream) | 1B | no disponible en este repo | no disponible en este repo | terminos de Gemma | pesos originales, amplio soporte de runtimes |
| Llama 3.2 1B Instruct | 1B | no disponible en este repo | no disponible en este repo | licencia de Llama | safetensors y GGUF, soporte en llama.cpp, Ollama, MLX |

## Limitaciones y advertencias

- No hay model card tecnica completa: faltan datos de contexto, idiomas, licencia explicita y benchmarks; cualquier evaluacion de calidad debe hacerse contra las model cards upstream de Qwen2.5 y Gemma-3.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 44 GB, lo que sugiere un proyecto personal o experimental sin validacion externa.
- El formato `.cellm` es propietario de Cellm: los pesos no son directamente portables a vLLM, llama.cpp, Ollama o Transformers sin reconvertir.
- Riesgo de alucinacion alto inherente a modelos de 0,5B y 1B parametros; no son adecuados para tareas que exijan precision factual sin verificacion.
- Los ejemplos documentan el backend `metal`, lo que restringe en la practica el uso a macOS y Apple Silicon; no hay backend CUDA documentado.
- La licencia no esta declarada en el repo; el propio autor remite a los terminos upstream. Antes de redistribuir o usar comercialmente hay que verificar la licencia concreta de Qwen2.5 0.5B y de Gemma-3 1B IT, que ademas puede incluir condiciones de uso aceptable.
- El tokenizer de Qwen2.5 apunta a una ruta con nombre `bnb4` (`models/qwen2.5-0.5b-bnb4/tokenizer.json`), lo que sugiere que se copio de un directorio cuantizado con bitsandbytes; conviene verificar que la tokenizacion coincide exactamente con la del modelo base.
- Al estar cuantizados a INT4/INT8 weight-only, los artefactos pueden degradar la calidad respecto a los pesos originales; no se publican medidas de perplexity ni de perdida por cuantizacion.
- El parametro `--chat-format plain` empleado en el ejemplo de Gemma sugiere que el formateado de chat puede no ser el nativo del modelo en todos los casos, con riesgo de prompts mal construidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jeffasante/cellm-models
- Proyecto Cellm: https://jeffasante.github.io/cellm/
- Modelo upstream Qwen2.5 0.5B Instruct: no disponible en la informacion proporcionada
- Modelo upstream Gemma-3 1B IT: no disponible en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada

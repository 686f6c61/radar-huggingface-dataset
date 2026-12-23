# flintglass/Gemma-4-26B-A4B-PrismRust-GGUF

## Resumen

Gemma-4-26B-A4B-PrismRust-GGUF es la cuantización en formato GGUF (Q4_K_M) del ajuste fino PrismRust, desarrollado por el usuario flintglass sobre el modelo base google/gemma-4-26b-a4b-it. El ajuste se ha entrenado con el corpus PrismRust-Hard-Corpus para especializar el modelo en programación de sistemas en Rust, con enfasis en correccion verificada por el compilador (rustc 1.84.0), el borrow checker y la generacion de codigo que compila sin avisos.

El modelo conserva la arquitectura del Gemma-4-26B-A4B original: un transformer disperso (MoE) con 25.233.142.046 parametros totales y aproximadamente 4.000 millones de parametros activos por token, lo que permite una inferencia notablemente mas barata que un modelo denso de 26B. El repositorio distribuye unicamente los pesos cuantizados en Q4_K_M (16,8 GB), pensados para ejecucion local con llama.cpp, Ollama y LM Studio.

Su relevancia actual radica en que demuestra un caso de especializacion vertical sobre un modelo abierto: un LoRA entrenado sobre un corpus de Rust de dificultad alta mejora al modelo base en tareas de compilacion y tests ocultos, manteniendo la licencia Apache 2.0 y el formato GGUF listo para consumo en entornos de desarrollo locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de google/gemma-4-26b-a4b-it) |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | ~4B (A4B, segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado) |
| Idiomas soportados | Ingles (segun metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Gemma-4-26B-A4B-PrismRust-Q4_K_M.gguf`, 16,80 GB) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26b-a4b-it, un transformer con mezcla de expertos (MoE) de aproximadamente 25,2B parametros totales y unos 4B activos por token. Sobre esa base se aplico un adaptador PEFT LoRA (publicado como flintglass/Gemma-4-26B-A4B-PrismRust) entrenado con el dataset flintglass/PrismRust-Hard-Corpus, orientado a problemas de Rust de dificultad alta. El checkpoint resultante se fusiono en BF16 y posteriormente se cuantizo a Q4_K_M para su distribucion en este repositorio.

La model card indica que el entrenamiento busca mejorar la correccion verificada por el compilador: generacion de bibliotecas Rust sin warnings con `-D warnings`, superacion de tests visibles y ocultos, y reduccion del numero medio de tokens generados. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del corpus, ni si se emplearon tecnicas de RLHF o DPO adicionales. Tampoco se documentan innovaciones tecnicas propias mas alla del ajuste LoRA y la cuantizacion Q4_K_M.

## Capacidades

- Generacion de codigo en Rust orientada a sistemas: bibliotecas, funciones y programas que deben compilar con rustc 1.84.0 y pasar tests.
- Razonamiento sobre el borrow checker y restricciones de propiedad y prestamos del lenguaje.
- Generacion de codigo que compila sin avisos (`-D warnings`) segun los resultados reportados en la model card.
- Conversacion multi-turno (etiqueta `conversational` en metadatos).
- Capacidad de seguir instrucciones heredada del modelo base it.
- Ejecucion local mediante llama.cpp, Ollama y LM Studio.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Generacion de bibliotecas Rust en local: el modelo produce codigo que compila con rustc 1.84.0 y supera tests ocultos en el 55% de los casos evaluados, lo que lo hace util para prototipado de modulos y utilidades en entornos sin acceso a la nube.
- Reescritura de codigo para eliminar warnings: con un 67,2% de exito generando bibliotecas sin avisos bajo `-D warnings`, puede emplearse en pipelines de CI que exijan compilacion limpia antes de fusionar cambios.
- Asistencia en tareas de sistemas con restricciones de propiedad: el ajuste sobre el borrow checker permite plantear soluciones a errores de prestamos y lifetimes en revisiones de codigo.
- Integracion en editores y asistentes locales: al estar en GGUF Q4_K_M (16,8 GB), puede servirse con Ollama o LM Studio para autocompletado y explicacion de codigo Rust en estaciones de trabajo.
- Evaluacion comparativa de modelos especializados: sirve como referencia para medir el efecto de un LoRA de dominio sobre un MoE abierto frente al modelo base.
- Reduccion de coste de generacion: el modelo reporta un 48,3% menos de tokens medios que el base en la evaluacion, lo que reduce latencia y coste en generacion de codigo repetitiva.
- Educacion y formacion en Rust: puede explicar y corregir fragmentos de codigo con foco en las reglas del compilador, aunque con las cautelas de alucinacion habituales.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el checkpoint fusionado en BF16, antes de la cuantizacion Q4_K_M, con rustc 1.84.0 y `n=500`:

| Modelo | Pass@1 Rust | Lib sin warnings (`-D warnings`) | Tests visibles | Tests ocultos | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-26B-A4B-PrismRust (ajustado) | 55,00% | 67,2% | 62,6% | 55,0% | 777,6 |
| google/gemma-4-26b-a4b-it (base) | 45,40% | 58,4% | 54,2% | 45,4% | 1504,4 |
| Gemma-4-31B-IT (zero-shot) | 59,20% | 78,2% | 71,2% | 59,2% | 1093 |
| GPT-OSS-120B (zero-shot) | 53,20% | 70,2% | 64,8% | 53,2% | 1971 |
| Qwen3.8-27B (zero-shot) | 31,60% | 45,6% | 38,6% | 31,6% | 1488 |
| Qwen3.6-35B-A3B (zero-shot) | 30,00% | 51,0% | 42,0% | 30,0% | 1406 |
| DeepSeek-V3.2 (zero-shot) | 5,00% | 9,4% | 7,0% | 5,0% | 1970 |

La model card indica que Q4_K_M suele retener en torno al 98-99% de la precision del BF16 reduciendo el uso de memoria aproximadamente un 70%. No se han publicado resultados de benchmarks sobre el fichero GGUF cuantizado en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M ocupa 16,8 GB; se recomienda al menos 18-20 GB de VRAM para cargarlo completo en GPU con margen para el contexto KV.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para ejecucion integra en GPU.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 (24 GB); en tarjetas de 16 GB requeriria descarga parcial a CPU o contextos reducidos.
- Opciones de despliegue: llama.cpp (`llama-cli -hf ...`), Ollama, LM Studio y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles. El ejemplo de la model card usa `-c 8192 --temp 0.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 Rust | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Gemma-4-26B-A4B-PrismRust-GGUF (Q4_K_M) | ~25,2B totales / ~4B activos | no disponible | 55,00% (BF16) | Apache 2.0 | GGUF en Hugging Face |
| google/gemma-4-26b-a4b-it | ~25,2B totales / ~4B activos | no disponible | 45,40% | Apache 2.0 | Modelo base |
| Gemma-4-31B-IT | ~31B | no disponible | 59,20% | no disponible | Modelo denso de referencia |
| GPT-OSS-120B | ~120B | no disponible | 53,20% | no disponible | Modelo de frontera |

La comparativa se limita a los datos de la model card; no se dispone de informacion sobre contextos, cuantizaciones alternativas ni disponibilidad de los modelos de frontera en el repositorio.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste se orienta a Rust y el modelo puede degradar su comportamiento generalista fuera de ese dominio.
- Idioma: los metadatos declaran solo ingles, por lo que el soporte multilingue no esta garantizado.
- Riesgo de alucinacion: como todo modelo generativo de codigo, puede producir APIs o fragmentos inexistentes; los resultados de compilacion deben verificarse siempre con rustc.
- Resultados de benchmarks medidos en BF16: la model card no publica la evaluacion sobre el GGUF Q4_K_M, solo una estimacion de retencion del 98-99%.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion independiente.
- Contexto no documentado: el unico dato es el `-c 8192` del ejemplo, sin confirmar la ventana maxima real del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base google/gemma-4-26b-a4b-it y del dataset empleado.
- Sin informacion sobre sesgos, filtros de seguridad ni comportamiento en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismRust-GGUF
- Adaptador LoRA: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismRust
- Dataset: https://huggingface.co/datasets/flintglass/PrismRust-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it

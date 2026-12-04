# 1bit-MONSTER/Qwen2.5-Coder-32B-Instruct-GGUF

## Resumen

Este repositorio es un espejo (mirror) del fichero GGUF Q4_K_M oficial de Qwen/Qwen2.5-Coder-32B-Instruct, re-alojado sin modificaciones por el usuario 1bit-MONSTER en la revision `9d3053fce650fe1cdbdb75998c2a87add9d178ef`. No se ha recuantizado, convertido ni reescrito la model card original: los bytes son los de Qwen. El modelo base es Qwen2.5-Coder-32B-Instruct, un transformer decoder-only denso de 32.763.876.352 parametros (~32,8 B) especializado en generacion y comprension de codigo, desarrollado por el equipo Qwen de Alibaba.

La relevancia de este repositorio no esta en el modelo en si, sino en la medicion de calidad que aporta el autor: frente al BF16 del modelo original, el fichero Q4_K_M obtiene un 93,9 % de coincidencia en top-1 (KLD media de 0,0181) sobre 16 ventanas de 512 tokens de wikitext-2, medido en CPU el 2026-11-29. El propio autor advierte que ese resultado queda por debajo de su umbral de calidad del 95 % para una cuantizacion anunciada, y recomienda usar Q8_0 o superior cuando la fidelidad sea critica.

El repositorio incluye ademas cifras de rendimiento del motor 1bit sobre un equipo Strix Halo con backend Vulkan (pp512: 279 tok/s, tg128: 9,2 tok/s), si bien esas mediciones corresponden a 2026-09 y el backend Vulkan ya fue retirado del motor, por lo que no son representativas del estado actual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (modelo base Qwen2.5-Coder-32B-Instruct) |
| Parametros totales | 32.763.876.352 (~32,8 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico fichero incluido en este repo) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (`qwen2.5-coder-32b-instruct-q4_k_m.gguf`) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only denso de aproximadamente 32,8 B de parametros, perteneciente a la familia Qwen2.5-Coder de Alibaba. La informacion disponible en este repositorio no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO; la model card aqui publicada es unicamente la del espejo GGUF y remite implicitamente a la documentacion de Qwen para esos datos.

La innovacion tecnica documentada en este repositorio es la evaluacion de fidelidad de la cuantizacion: se compara el fichero Q4_K_M contra el BF16 del modelo original mediante coincidencia top-1 y divergencia KL sobre 16 ventanas de 512 tokens de wikitext-2, ejecutando en CPU. El resultado (93,9 % top-1, KLD media 0,0181) sirve como criterio objetivo para decidir si esta cuantizacion es aceptable en un despliegue concreto. No se documentan en la informacion disponible tecnicas como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido.

## Capacidades

- Generacion de codigo en multiples lenguajes de programacion, heredada del modelo base Qwen2.5-Coder-32B-Instruct.
- Comprension y explicacion de codigo existente, incluyendo tareas de refactorizacion y depuracion.
- Generacion de texto tecnico y conversacional (el repositorio esta etiquetado como `conversational`).
- Formato de chat instructivo, adecuado para dialogos multi-turno.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del repositorio).
- Ejecucion mediante llama.cpp y el motor propietario 1bit (ruta GGUF).
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada para este repositorio.

## Casos de uso

- Autocompletado y generacion de codigo en IDE: el modelo puede integrarse en extensiones de editor mediante llama.cpp o el motor 1bit para sugerir lineas y funciones completas; su tamano de 32,8 B ofrece mejor calidad que modelos de 7 B, a costa de mayor coste de inferencia.
- Revision de codigo automatizada: dado un diff o un fichero, el modelo puede generar comentarios de revision y detectar patrones problematicos, aprovechando su entrenamiento especifico en codigo.
- Generacion de tests unitarios: a partir de una funcion o modulo, producir casos de prueba en el framework del proyecto; el formato instructivo permite guiar el estilo y la cobertura deseada.
- Asistente de documentacion tecnica: redactar docstrings, README y guias de API a partir del codigo fuente, tarea para la que el modelo base esta optimizado.
- Migracion de codigo entre lenguajes o versiones de framework: traducir fragmentos de, por ejemplo, Python 2 a Python 3 o de un ORM a otro, con contexto suficiente para mantener la semantica.
- Despliegue en hardware de gama alta para equipos pequenos: con el fichero Q4_K_M (~19,9 GB de repositorio) puede servirse en una sola GPU de 24 GB o en un equipo con memoria unificada como Strix Halo, segun las mediciones del autor (9,2 tok/s de generacion en esa plataforma).
- Analisis de repositorios en pipelines de CI: integrado como paso de revision automatica, el modelo puede resumir cambios y señalar riesgos antes de fusionar una pull request.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Coincidencia top-1 vs BF16 | 93,9 % | 16 ventanas de 512 tokens de wikitext-2, CPU, 2026-11-29 |
| KLD media vs BF16 | 0,0181 | Mismas condiciones |
| Prompt processing (pp512) | 279 tok/s | Strix Halo, backend Vulkan, 2026-09 (backend retirado) |
| Generacion (tg128) | 9,2 tok/s | Strix Halo, backend Vulkan, 2026-09 (backend retirado) |

No se han publicado en la informacion disponible resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) para este repositorio concreto; los datos anteriores miden fidelidad de cuantizacion y velocidad, no capacidad del modelo.

## Requisitos de hardware

- VRAM estimada para el fichero Q4_K_M: aproximadamente 20 GB para los pesos, mas overhead de contexto KV; en la practica, unos 22-24 GB para contextos moderados.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB, justo para Q4_K_M con contexto limitado).
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con contexto reducido; en GPUs de 16 GB no cabe sin offload a CPU.
- Opciones de despliegue: llama.cpp (ruta GGUF estandar), Ollama, y el motor 1bit (`1bit serve -m ... --device hrx`); vLLM y TGI no consumen GGUF de forma nativa, requeririan el modelo en safetensors.
- Rendimiento medido: 279 tok/s de prefill y 9,2 tok/s de generacion en Strix Halo con Vulkan (medicion de 2026-09, backend ya eliminado); no hay cifras actuales para la ruta HRX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-Coder-32B-Instruct (BF16) | 32,8 B | no disponible | Apache 2.0 | safetensors | Referencia de calidad; requiere ~65 GB en BF16 |
| Este repositorio (Q4_K_M) | 32,8 B | no disponible | Apache 2.0 | GGUF | 93,9 % top-1 vs BF16; ~20 GB |
| Qwen2.5-Coder-32B-Instruct-GGUF (oficial) | 32,8 B | no disponible | Apache 2.0 | GGUF | Fuente original de los bytes re-alojados aqui |
| DeepSeek-Coder-V2 / otros coder de tamano similar | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

La comparativa se limita a variantes del mismo modelo porque la informacion disponible no incluye datos verificables de alternativas de la misma categoria.

## Limitaciones y advertencias

- Calidad de cuantizacion por debajo del umbral del autor: 93,9 % de coincidencia top-1 frente al 95 % que el autor exige a una cuantizacion anunciada; para produccion con requisitos de fidelidad se recomienda Q8_0 o superior.
- Las mediciones de rendimiento (279/9,2 tok/s) corresponden a un backend Vulkan ya retirado del motor; no deben usarse para planificar capacidad actual.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en APIs o funciones poco representadas en el entrenamiento; conviene validar el codigo generado con tests.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles en la informacion proporcionada; el modelo base esta orientado a codigo, con cobertura de ingles y otros idiomas no confirmada aqui.
- Longitud de contexto: no disponible en la informacion proporcionada; debe consultarse la model card de Qwen para planificar conversaciones largas.
- Licencia Apache 2.0: permite uso comercial y modificacion, con obligacion de conservar avisos de licencia y atribucion; el autor del espejo mantiene la atribucion a Qwen.
- El repositorio tiene 673 descargas y 0 likes, y fue creado en 2026-09-26; es un espejo de un tercero, no la fuente oficial, por lo que la integridad debe verificarse contra la revision indicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen2.5-Coder-32B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct
- GGUF oficial de Qwen: https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct-GGUF
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here

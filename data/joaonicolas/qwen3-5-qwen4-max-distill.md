# joaonicolas/qwen3.5-qwen4-max-distill

## Resumen

qwen3.5-qwen4-max-distill es un modelo de lenguaje y vision (vision-language model) distribuido en formato GGUF por el usuario joaonicolas, que lo ha convertido mediante la herramienta Unsloth. Por el nombre y los ficheros publicados, el modelo base subyacente es un Qwen3.5 de 9B parametros (9.197.093.888 parametros segun los safetensors del repo), presentado como una destilacion orientada a "qwen4-max". La publicacion es una conversion de formato, no un entrenamiento original: el autor no documenta el proceso de destilacion ni los datos empleados.

El modelo resuelve el problema practico de ejecutar un LLM multimodal de ~9B en llama.cpp, con ficheros ya preparados para inferencia local tanto en texto como en vision. Incluye un proyector multimodal (mmproj) que habilita el procesamiento de imagenes mediante `llama-mtmd-cli`, ademas de pesos de texto en precision completa (F16) y cuantizados (Q4_K_M). El repositorio ocupa 25,2 GB, coherente con un modelo de 9B en F16/BF16 mas el proyector visual.

La relevancia es limitada y debe tratarse con cautela: el repositorio no tiene descargas ni likes, no declara licencia, no declara idiomas y no incluye resultados de evaluacion. Es un artefacto de conversion de un modelo Qwen3.5 de terceros, y su nombre hace referencia a "qwen4-max", un modelo que no esta identificado en la informacion disponible. Cualquier uso en produccion exige verificar primero la procedencia y los terminos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM + proyector visual mmproj); detalles no disponibles |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 y Q4_K_M (ficheros GGUF publicados); BF16 en el proyector mmproj |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); ficheros: Qwen3.5-9B.BF16-mmproj.gguf, Qwen3.5-9B.F16.gguf, Qwen3.5-9B.Q4_K_M.gguf |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna mas alla de lo que indican los tags y los nombres de fichero: un modelo de lenguaje de tipo transformer con un proyector multimodal separado (mmproj) para entrada de imagenes, empaquetado para llama.cpp. El nombre sugiere una destilacion a partir de un modelo mayor ("qwen4-max"), pero el autor no documenta la arquitectura del profesor, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

Tampoco se detalla ninguna innovacion tecnica (atencion lineal, decodificacion especulativa, modos de razonamiento) ni la configuracion de contexto. La unica informacion operativa fiable es la del proceso de conversion a GGUF mediante Unsloth y los comandos de ejecucion con llama.cpp (`llama-cli` para texto y `llama-mtmd-cli` para multimodal, ambos con `--jinja`).

## Capacidades

- Generacion de texto conversacional en formato chat (tag `conversational`).
- Procesamiento de imagenes mediante el proyector multimodal mmproj (vision-language model).
- Ejecucion local en llama.cpp, con soporte de plantillas Jinja (`--jinja`).
- Compatibilidad declarada con endpoints (`endpoints_compatible`), lo que sugiere uso detras de una API compatible con OpenAI/llama.cpp.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso o modo de pensamiento explicito: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Capacidades de audio: no disponibles.

## Casos de uso

- Procesamiento local de documentos con imagenes: usar `llama-mtmd-cli` con el fichero mmproj para extraer texto o descripciones de capturas, diagramas o formularios escaneados en un equipo sin GPU de datacenter.
- Asistente conversacional offline: desplegar el GGUF Q4_K_M con llama.cpp u Ollama para un chatbot de escritorio que no envia datos a la nube, adecuado por el tamano de ~9B y la cuantizacion de 4 bits.
- Prototipado rapido de pipelines multimodales: validar flujos de imagen + texto (por ejemplo, clasificacion de imagenes con justificacion textual) antes de invertir en un modelo mayor o en servicios gestionados.
- Evaluacion comparativa de destilaciones: usar el modelo como candidato en pruebas A/B frente al Qwen3.5 base para medir cuanto se pierde con la destilacion, dado que el autor no publica metricas.
- Backend compatible con endpoints: servirlo detras de una API compatible y conectarlo a herramientas que esperan el esquema de chat de llama.cpp, gracias al tag `endpoints_compatible`.
- Inferencia en estaciones de trabajo con una sola GPU consumer: el fichero Q4_K_M permite ejecutar el modelo completo en VRAM de 8-12 GB, util para demos y entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica, ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para Q4_K_M: aproximadamente 5,5-6,5 GB para los pesos, mas overhead de contexto; en la practica, 8 GB de VRAM son suficientes para contextos moderados.
- VRAM estimada para F16: aproximadamente 18-19 GB solo para los pesos de texto, mas el proyector mmproj en BF16; se recomienda 24 GB o mas.
- GPU recomendadas: RTX 4090 (24 GB) o A100/H100 para F16; RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4070 para Q4_K_M.
- Cabe en GPU consumer: si, con Q4_K_M en tarjetas de 8 GB o mas; F16 requiere gama alta o dos GPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`, `llama-server`), Ollama y cualquier frontend que cargue GGUF; vLLM y TGI no estan indicados para este formato.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion, sin datos publicados por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| qwen3.5-qwen4-max-distill | ~9,2B | no disponible | no disponible | GGUF | Vision via mmproj; sin benchmarks ni descargas |
| Qwen3.5-9B (base) | ~9B | no disponible | no disponible | safetensors/GGUF | Modelo de referencia del que deriva esta conversion |
| Otros GGUF de ~9B en llama.cpp | ~7-9B | variable | variable | GGUF | Alternativas genericas de la misma categoria; datos concretos no disponibles |

La comparacion cuantitativa no es posible: no hay benchmarks publicados para este artefacto ni se identifican en la informacion disponible modelos directamente equivalentes con los que contrastar.

## Limitaciones y advertencias

- Ausencia total de evaluacion: no hay benchmarks, por lo que no puede afirmarse nada sobre la calidad de la destilacion frente al modelo base.
- Licencia no declarada: no se puede confirmar el uso comercial; hay que verificar los terminos del modelo Qwen3.5 original antes de desplegarlo.
- Procedencia incierta: el nombre referencia "qwen4-max", un modelo no identificado en la informacion disponible; conviene confirmar con el autor que el modelo base y el proceso de destilacion son legitimos.
- Idiomas no declarados: el rendimiento multilingue es desconocido y puede degradarse respecto al modelo base.
- Contexto desconocido: no se puede planificar el uso con documentos largos sin medir empiricamente la ventana efectiva.
- Riesgo de alucinacion: inherente a los LLM y no cuantificado para este modelo; sin datos de entrenamiento no se pueden evaluar sesgos conocidos.
- Repositorio sin traccion: 0 descargas y 0 likes, sin issues ni discusion; no hay senales de validacion por la comunidad.
- El fichero mmproj es imprescindible para vision; usar solo `llama-cli` desactiva las capacidades multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/joaonicolas/qwen3.5-qwen4-max-distill
- Unsloth (herramienta de conversion): https://github.com/unslothai/unsloth
- llama.cpp: https://github.com/ggml-org/llama.cpp

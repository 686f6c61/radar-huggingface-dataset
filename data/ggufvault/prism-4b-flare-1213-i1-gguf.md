# ggufvault/Prism-4B-Flare-1213-i1-GGUF

## Resumen

Prism-4B-Flare-1213-i1-GGUF es la version cuantizada en formato GGUF del modelo Prism-4B-Flare-1213, publicada por el usuario ggufvault. El modelo base, desarrollado por saurabh4269, deriva a su vez de Qwen/Qwen3-4B-Instruct-2507, por lo que hereda la arquitectura Qwen3ForCausalLM con 4.022 millones de parametros y una ventana de contexto de 262.144 tokens. La cuantizacion se ha realizado con llama.cpp aplicando el perfil i1-GGUF basado en iMatrix, con variantes IQ4_NL, IQ4_XS e IQ3_M.

El modelo resuelve el problema de ejecutar un LLM de 4.000 millones de parametros en hardware de consumo o en entornos locales sin GPU de gran capacidad, manteniendo un equilibrio entre tamano en disco, calidad y velocidad de inferencia. Es relevante porque permite desplegar un modelo conversacional con soporte de tool calling y contexto muy largo en herramientas como Ollama, LM Studio, llama.cpp o Jan, con licencia Apache 2.0 y sin dependencia de APIs externas.

La ficha se centra en la version cuantizada; los detalles de entrenamiento y capacidades del modelo original no estan documentados en la informacion disponible y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 4.022.468.096 (~4,02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (i1-GGUF con iMatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en el repo hermano |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 6,9 GB |
| Plantilla de chat | ChatML (Jinja2 embebida en el GGUF, compatible con `--jinja`) |
| Tokens de parada | `<|im_start|>`, `<|im_end|>` |
| Sampling por defecto | temperature=0.0, top_p=1.0, top_k=-1 |
| Modelo base | saurabh4269/Prism-4B-Flare-1213 |
| Linaje upstream | Qwen/Qwen3-4B-Instruct-2507 |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Qwen3 (`Qwen3ForCausalLM`), con 4.022 millones de parametros densos (no es un modelo MoE). El contexto maximo declarado es de 262.144 tokens. La plantilla de chat es ChatML, embebida como plantilla Jinja2 en el propio archivo GGUF, con soporte para `--jinja` en llama.cpp y para tool calling mediante bloques `<tool_call>` con argumentos JSON.

Sobre el entrenamiento del modelo base no hay informacion disponible en la documentacion proporcionada: no se indica numero de tokens, composicion del dataset, ni si hubo RLHF, DPO u otra fase de alineamiento. Lo que si se documenta es el proceso de cuantizacion: se ha usado llama.cpp con el perfil i1-GGUF basado en iMatrix, con proteccion de tensores de salida y embeddings en Q8_0 y un corpus de calibracion denominado `bartowski_v6` (mezcla de chat multi-turno, tool calling, chain-of-thought matematico y codigo, combinando `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`). Los parametros de calibracion son `--chunks 40` y `--chunk 512`, equivalentes a unos 20.480 tokens de calibracion.

## Capacidades

- Generacion de texto conversacional en formato ChatML, con system prompt, turnos de usuario y respuestas de asistente.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con argumentos JSON, segun la plantilla documentada.
- Capacidad de extraccion de informacion estructurada en JSON, segun los tags del repositorio (`json`, `information-extraction`) y la plantilla de sistema embebida que instruye a devolver un unico objeto JSON compacto con un esquema dado.
- Ventana de contexto larga de hasta 262.144 tokens, apta para documentos extensos y conversaciones multi-turno.
- Razonamiento matematico y de cadena de pensamiento, inferido de la inclusion de `gsm8k` en el corpus de calibracion y del tag `qwen3`.
- Generacion de codigo, inferido de la inclusion de `python_code_instructions_18k_alpaca` en el corpus de calibracion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Extraccion de informacion estructurada de documentos: el modelo puede recibir texto libre (facturas, contratos, formularios) y devolver un JSON compacto con un esquema fijo, gracias a la plantilla de sistema embebida y a los tags de extraccion de informacion del repositorio.
- Asistentes conversacionales locales: con la plantilla ChatML y la ventana de 262.144 tokens, puede gestionar conversaciones multi-turno con historial extenso en aplicaciones de escritorio o web autoalojadas.
- Automatizacion de agentes con tool calling: la plantilla soporta la emision de bloques `<tool_call>` con argumentos JSON, lo que permite integrar el modelo en pipelines de agentes que invocan funciones externas (APIs, bases de datos, calculadoras).
- Generacion de codigo en entornos de desarrollo: al estar calibrado con datos de codigo Python y soportar ChatML, puede usarse como asistente de programacion integrado en editores o en pipelines de CI/CD mediante llama.cpp u Ollama.
- Resolucion de problemas matematicos paso a paso: la inclusion de GSM8K en la calibracion y la herencia de Qwen3 lo hacen adecuado para tareas de razonamiento numerico de varios pasos.
- Despliegue en hardware de consumo: con cuantizaciones IQ4_NL, IQ4_XS o IQ3_M, el modelo cabe en GPUs de gama media y en equipos sin GPU, lo que permite prototipado y demos locales sin coste de API.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite resumir, extraer o responder preguntas sobre documentos extensos en una sola pasada, siempre que el hardware soporte el coste de atencion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numericas con otros modelos; unicamente documenta el corpus de calibracion y los parametros de cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia (orientativa, segun cuantizacion y longitud de contexto):
  - IQ3_M: aproximadamente 2,0-2,5 GB de pesos; con overhead de contexto, alrededor de 3-4 GB.
  - IQ4_XS: aproximadamente 2,3-2,7 GB de pesos; con overhead, alrededor de 3,5-4,5 GB.
  - IQ4_NL: aproximadamente 2,4-2,8 GB de pesos; con overhead, alrededor de 3,5-4,5 GB.
  - Los valores exactos por archivo no estan disponibles en la informacion proporcionada.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para cuantizaciones IQ4; RTX 3060, RTX 4060, RTX 4070 o superiores son suficientes. Para contexto muy largo (decenas o cientos de miles de tokens) se recomienda A100, H100 o GPUs con 24 GB o mas.
- Cabe en GPU de consumo: si, en GPUs con 4 GB o mas de VRAM para las cuantizaciones IQ4; las IQ3_M pueden ejecutarse incluso en equipos con menos VRAM o en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien vLLM segun los tags del repositorio, aunque la compatibilidad con GGUF en vLLM depende de la version.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Prism-4B-Flare-1213-i1-GGUF (este) | 4,02B | 262.144 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Cuantizacion iMatrix de un derivado de Qwen3-4B-Instruct-2507 |
| Qwen/Qwen3-4B-Instruct-2507 | ~4B | 262.144 (segun linaje declarado) | Apache 2.0 | safetensors, GGUF | Modelo upstream original; sin cuantizacion iMatrix |
| saurabh4269/Prism-4B-Flare-1213 | 4,02B | 262.144 (segun linaje) | Apache 2.0 | safetensors (formato no confirmado) | Modelo base sin cuantizar del que deriva este repo |
| ggufvault/Prism-4B-Flare-1213-GGUF | 4,02B | 262.144 (segun linaje) | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Cuantizaciones K-quant estandar del mismo modelo base |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen3-4B-Instruct-2507, hereda los sesgos del modelo upstream, que no se documentan aqui.
- Riesgo de alucinacion: no cuantificado; como todo LLM de 4B, puede generar contenido plausible pero incorrecto, especialmente en tareas de extraccion de informacion sin validacion posterior.
- Limitaciones de contexto o idioma: el contexto maximo declarado es de 262.144 tokens, pero el rendimiento real a longitudes muy largas no esta documentado. Los idiomas soportados no estan disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de licencia; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: al ser una cuantizacion IQ (no lineal), la calidad puede degradarse respecto al modelo en precision completa, especialmente en IQ3_M; se recomienda validar la tarea concreta antes de desplegar. La plantilla Jinja2 embebida es extensa (33.920 caracteres) e incluye logica de extraccion de facturas; conviene revisarla si se usa con otros propositos. El sampling por defecto es temperature=0.0, lo que produce salidas deterministas y puede no ser adecuado para generacion creativa.
- El repositorio no documenta el proceso de entrenamiento del modelo base, por lo que no se puede evaluar su alineamiento ni su comportamiento en dominios sensibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Prism-4B-Flare-1213-i1-GGUF
- Modelo base: https://huggingface.co/saurabh4269/Prism-4B-Flare-1213
- Modelo upstream: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de cuantizaciones K-quant estandar: https://huggingface.co/ggufvault/Prism-4B-Flare-1213-GGUF
- Perfil del autor de cuantizaciones: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp

# ggufvault/Prism-4B-Flare-1213-i1-GGUF

## Resumen

Prism-4B-Flare-1213-i1-GGUF es la version cuantizada en formato GGUF del modelo Prism-4B-Flare-1213, publicado por el usuario ggufvault sobre el modelo base saurabh4269/Prism-4B-Flare-1213, cuya linea de ascendencia es Qwen/Qwen3-4B-Instruct-2507. El modelo tiene 4.022.468.096 parametros y una arquitectura Qwen3ForCausalLM con una ventana de contexto maxima de 262.144 tokens. Esta pensado para generacion de texto conversacional, extraccion de informacion y salida en JSON, y su publicacion GGUF facilita su ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La relevancia de este repositorio radica en las cuantizaciones no lineales de tipo IQ (IQ4_NL, IQ4_XS e IQ3_M) generadas con iMatrix y con proteccion Q8_0 en los tensores de salida y embeddings, lo que permite reducir el peso manteniendo la calidad en un modelo de 4B con contexto muy extenso. Ademas, la model card conserva una plantilla Jinja2 de ChatML de 33.920 caracteres con logica de extraccion y normalizacion de campos (fechas, importes, esquema JSON), lo que sugiere un modelo afinado para tareas estructuradas.

El repositorio se actualizo el 24 de diciembre de 2026, la licencia es Apache 2.0 y acumula 3096 descargas en el Hub de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer, familia Qwen3) |
| Parametros totales | 4.022.468.096 (~4,02B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); existe una coleccion aparte con Q8_0, Q6_K, Q5_K_M y Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |
| Plantilla de chat | ChatML (Jinja2, 33.920 caracteres, compatible con --jinja) |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Configuracion por defecto de muestreo | temperature=0.0, top_p=1.0, top_k=-1 |
| Tamano del repositorio | 6,9 GB |

## Arquitectura y entrenamiento

El modelo es una variante de Qwen3ForCausalLM, la arquitectura transformer causal de la familia Qwen3, con 4,02 mil millones de parametros y una ventana de contexto maxima de 262.144 tokens. No se especifica si emplea atencion densa o variantes hibridas en la informacion disponible. La plantilla de chat es ChatML, compatible con el modo --jinja de llama.cpp, e incluye una cabecera de sistema orientada a extraccion de datos que exige devolver un unico valor JSON compacto, con claves en orden, normalizacion de fechas a YYYY-MM-DD, conversion de importes y uso de null para campos ausentes.

El autor de la cuantizacion (ggufvault) genera las versiones IQ con iMatrix y protege los tensores de salida y de embedding en Q8_0. La calibracion emplea el corpus bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt combinado con teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, es decir, una mezcla estratificada de chat multi-turno, llamadas a herramientas, razonamiento matematico y codigo. Los parametros de calibracion son --chunks 40 y --chunk 512, aproximadamente 20.480 tokens. No se documenta si el modelo base recibio RLHF, DPO u otro tipo de alineamiento.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Extraccion de informacion estructurada y salida en JSON, con esquema y normalizacion de campos segun la plantilla embebida.
- Soporte de tool calling y function calling mediante bloques `<tool_call>` con nombre y argumentos en JSON.
- Ventana de contexto de 262.144 tokens, adecuada para documentos extensos y conversaciones largas.
- Razonamiento tipo chain of thought y resolucion de problemas matematicos (el corpus de calibracion incluye gsm8k).
- Generacion de codigo (el corpus de calibracion incluye instrucciones de Python de Alpaca).
- Integracion con ecosistemas locales: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Compatibilidad con endpoints compatibles con inferencia tipo OpenAI (etiqueta endpoints_compatible) y con vLLM.
- Capacidades multilingues: no disponible (los metadatos de idioma no estan publicados).

## Casos de uso

- Extraccion estructurada de facturas y documentos: la plantilla de sistema embebida esta disenada para devolver un unico JSON con esquema fijo, normalizando fechas a YYYY-MM-DD y limpiando importes, lo que permite procesar documentos sin post-procesado complejo.
- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con ChatML y una ventana de 262.144 tokens, suficiente para mantener historial extenso y contexto de cliente en una misma sesion.
- Agentes con llamadas a herramientas: el soporte de `<tool_call>` con `{"name": ..., "arguments": ...}` permite integrar el modelo en agentes que consulten APIs o bases de datos en varios pasos.
- Generacion de codigo asistida en local: con 4,02B y cuantizaciones IQ4, el modelo cabe en equipos de consumo y puede asistir en tareas de autocompletado y generacion de scripts, ademas de integrarse en pipelines de desarrollo.
- Clasificacion y enriquecimiento de datos en lotes: la salida JSON restringida y la compatibilidad con vLLM y endpoints compatibles con OpenAI permiten montar un servidor de extraccion masiva de campos sobre texto no estructurado.
- Razonamiento y resolucion de problemas matematicos: su calibracion incluye gsm8k y cadena de pensamiento, por lo que sirve para asistencia educativa y verificacion de calculos sencillos en local.
- Despliegue en estaciones de trabajo sin GPU dedicada: las variantes IQ3_M e IQ4_XS de 4B permiten ejecutar el modelo en CPU o GPU modesta con llama.cpp u Ollama para prototipos y pruebas de pipelines de extraccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta los parametros de calibracion (corpus bartowski_v6, 40 chunks de 512 tokens) y no aporta cifras de MMLU, HumanEval, GSM8K ni comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia (sustentada en el tamano de 4,02B y en el formato IQ, sin cifras publicadas por el autor): aproximadamente 3,5-4,5 GB en IQ4_NL o IQ4_XS y en torno a 2,5-3,5 GB en IQ3_M, mas el overhead de la cache KV, que crece con el contexto y puede hacer inviable el uso de 262.144 tokens en memoria de consumo.
- GPU recomendadas: para uso local completo, RTX 4090, RTX 3090 o RTX 4070 Ti con 12-24 GB de VRAM; para servicio en produccion, A100 40/80 GB, H100 o L40S, sobre todo si se necesita el contexto maximo y concurrencia.
- GPU de consumo: cabe comodamente en GPUs de 8 GB (RTX 3060 Ti, RTX 4060 Ti, RTX 3070); en IQ3_M puede funcionar en GPUs de 6 GB o en modo hibrido CPU+GPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (mencionados por el autor); vLLM aparece en las etiquetas del repositorio; tambien es posible usar transformers con los pesos GGUF mediante llama-cpp-python.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Prism-4B-Flare-1213-i1-GGUF (este) | 4,02B | 262.144 | apache-2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Cuantizacion iMatrix con proteccion Q8_0 en salida y embeddings |
| Qwen/Qwen3-4B-Instruct-2507 (ascendente) | ~4B | 262.144 | no disponible | safetensors | Modelo original de la familia Qwen3; misma arquitectura Qwen3ForCausalLM |
| ggufvault/Prism-4B-Flare-1213-GGUF | 4,02B | 262.144 | apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Variante del mismo autor con cuantizacion K estandar |
| saurabh4269/Prism-4B-Flare-1213 | ~4B | 262.144 | apache-2.0 | no disponible | Modelo base sin cuantizar del que deriva este repositorio |

## Limitaciones y advertencias

- Los metadatos de idiomas no estan publicados, por lo que no se puede confirmar el soporte multilingue real.
- No hay resultados de benchmarks publicados, de modo que el rendimiento frente a Qwen3-4B-Instruct-2507 o a la version K-quant no esta verificado en la informacion disponible.
- Riesgo de alucinacion en tareas de extraccion: aunque la plantilla exige JSON con esquema fijo, el modelo puede inventar valores o devolver null cuando no encuentra un campo; se recomienda validacion de esquema en produccion.
- La plantilla Jinja2 embebida incluye logica muy especifica de facturacion (impuestos GST, subtotales, normalize monetario) y su comportamiento fuera de esos dominios no esta documentado.
- El contexto maximo de 262.144 tokens implica un consumo de memoria KV muy alto; no es practicable en GPUs de consumo y las cuantizaciones IQ pueden degradar la precision en contextos muy largos no verificados.
- Las cuantizaciones IQ3_M reducen mas el tamano pero aumentan el riesgo de degradacion de calidad; no hay mediciones publicadas de dicha degradacion.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero no se especifican terminos adicionales del modelo base saurabh4269/Prism-4B-Flare-1213 ni de Qwen3-4B-Instruct-2507.
- La configuracion de muestreo por defecto (temperature=0.0) es determinista; para conversacion abierta puede requerir ajuste manual.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/ggufvault/Prism-4B-Flare-1213-i1-GGUF
- Modelo base: https://huggingface.co/saurabh4269/Prism-4B-Flare-1213
- Variante K-quant del mismo autor: https://huggingface.co/ggufvault/Prism-4B-Flare-1213-GGUF
- Linea de ascendencia Qwen3: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp

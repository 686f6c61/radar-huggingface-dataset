# ggufvault/Spark-X2.6-4B-i1-GGUF

## Resumen

Spark-X2.6-4B-i1-GGUF es un repositorio de cuantizaciones GGUF del modelo XHToken/Spark-X2.6-4B, publicado por ggufvault el 15 de diciembre de 2026. El modelo base es un LLM conversacional de 4.112.079.360 parámetros (4,11B) con arquitectura Spark2_5ForCausalLM y una ventana de contexto declarada de 1.048.576 tokens (1024K), empaquetado para su ejecución local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El interés de esta publicación radica en que ofrece cuantizaciones no lineales de tipo IQ (IQ4_NL, IQ4_XS, IQ3_M) generadas con iMatrix y con protección de tensores de salida/embeddings en Q8_0, lo que permite ejecutar un modelo de más de 4B parámetros con contexto muy largo en hardware de consumo. El repositorio pesa 7,2 GB en total y acumula 2924 descargas.

La licencia Apache 2.0 y la disponibilidad de plantilla Jinja2 embebida (con soporte de tool calling y etiquetas think para razonamiento) lo hacen adecuado para casos conversacionales y de agentes. El autor mantiene separada una colección de cuantizaciones K-quant estándar en ggufvault/Spark-X2.6-4B-GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Spark2_5ForCausalLM (transformers, custom_code) |
| Parametros totales | 4.112.079.360 (4,11B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens (1024K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (con proteccion de tensores en Q8_0); K-quants estandar disponibles en repo aparte |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Spark2_5ForCausalLM, un Transformer causal de tipo decoder-only de 4,11B parámetros. La model card no detalla el numero de capas, dimensiones de atencion o mecanismo de atencion; solo indica el identificador de arquitectura y los parametros totales. La plantilla de chat gestiona un canal de razonamiento con un parametro `reasoning_effort` que acepta dos valores, `low` y `high`, y por defecto establece `high`. No se documenta si se trata de una innovacion tipo reasoning extremo o simplemente control de longitud del canal de pensamiento.

El proceso de cuantizacion, que es el objeto real de esta ficha, utiliza iMatrix con un corpus de calibracion denominado `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La calibracion se ejecuto con `--chunks 40` y `--chunk 512`, lo que supone unos 20.480 tokens. El perfil de cuantizacion aplica proteccion SOTA (`sota_protect`) en tensores criticos con Q8_0. No se dispone de informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF o DPO).

## Capacidades

- Generacion de texto conversacional multi-turno.
- Canal de razonamiento configurable mediante `reasoning_effort` (`low` o `high`), con etiquetas think segun la plantilla Jinja2 del modelo.
- Tool calling y function calling: la plantilla contempla un bloque `## Tools` con lista de funciones en JSON.
- Soporte de agentes y razonamiento en varios pasos, mediante el canal de pensamiento y el soporte de herramientas.
- Contexto muy largo: hasta 1.048.576 tokens declarados, util para documentos extensos y conversaciones persistentes.
- Multilingue limitado a ingles y chino.
- Ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI con `--jinja`.
- Compatible con endpoints de transformers/API (`endpoints_compatible` en metadatos).

## Casos de uso

- Atencion al cliente automatizada: la ventana de 1M tokens permite mantener historicos de conversacion extensos y documentacion de producto en el contexto, evitando resumenes que degradan la coherencia en turnos largos.
- Asistente local de codigo: con soporte de tool calling y el formato de plantilla compatible con `--jinja`, puede integrarse en editores o terminales mediante Ollama o llama.cpp para autocompletar, explicar y refactorizar codigo.
- Agentes con herramientas en entorno de escritorio: la capacidad de function calling y el canal de razonamiento configurable permiten planificar en `high` y responder rapido en `low` segun la tarea, ejecutando acciones locales sin salida a la nube.
- Analisis de documentos muy extensos: libros tecnicos, expedientes o registros de 100K-500K tokens caben de una vez en la ventana, util para extraccion y preguntas sobre el documento completo.
- Procesamiento de codigo en pipelines de CI/CD: puede analizar diffs, generar tests o revisar cambios cuando se despliega en un servidor con GPU de gama media y llama.cpp como servidor.
- Asistentes conversacionales bilingues ingles-chino en entornos privados: para equipos que trabajan con clientes o contenidos en ambos idiomas sin enviar datos a terceros.
- Prototipado de investigacion en modelo local: la cuantizacion IQ4/IQ3 reduce requisitos de VRAM, lo que permite evaluar el comportamiento del razonamiento y del tool calling en una GPU de consumo antes de invertir en el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo solicita parametros de calibracion (`--chunks 40`, `--chunk 512`); no incluye MMLU, HumanEval, GSM8K ni comparativas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia (4,11B parametros):~~2,3-2,5 GB en IQ3_M, ~~2,7-2,9 GB en IQ4_XS y ~~3,0-3,3 GB en IQ4_NL, ambas calculadas a 3,5-3,8 bits efectivos por parametro mas overhead de contexto KV.
- La ventana de 1M tokens implica un consumo de memoria KV-cache muy elevado: con 4,11B parametros y contexto completo, la cache KV puede superar decenas de GB, por lo que en GPU de consumo conviene limitar la longitud efectiva de contexto o usar atencion con ventana deslizante si el runtime lo soporta.
- GPUs recomendadas: A100 40/80 GB o H100 80 GB para trabajar sin restricciones en contextos largos; RTX 4090 (24 GB) para contextos medios; RTX 3060 12 GB o RTX 4060 Ti 16 GB para cuantizacion IQ3_M/IQ4_XS con contexto normal.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB o mas de VRAM para pesos, teniendo en cuenta el coste adicional de contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (segun la model card) y servidores compatibles con GGUF mediante `--jinja`.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Spark-X2.6-4B-i1-GGUF (este repo) | 4,11B | 1.048.576 | apache-2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Cuantizacion iMatrix con Q8_0 en tensores criticos |
| XHToken/Spark-X2.6-4B | 4,11B | 1.048.576 | apache-2.0 | safetensors (modelo base) | Modelo original sin cuantizar |
| ggufvault/Spark-X2.6-4B-GGUF | 4,11B | 1.048.576 | apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | K-quants estandar, repo complementario |

No se identifican en la informacion disponible otros modelos de 4B con contexto de 1M tokens comparables directamente; la comparativa se limita a las variantes del propio Spark-X2.6-4B. Alternativas genericas como cualquier modelo 3-4B tipo instruct no se tabulan por falta de datos de rendimiento.

## Limitaciones y advertencias

- No hay benchmarks publicados, por lo que el rendimiento cualitativo del modelo base no se puede verificar con la informacion proporcionada.
- Soporte de idiomas limitado a ingles y chino; no se menciona castellano ni otros idiomas.
- Contexto declarado de 1.048.576 tokens, pero el coste real de memoria y la calidad de recuperacion a longitudes extremas no estan documentados.
- La cuantizacion IQ3_M introduce perdida de precision notable; para produccion sensible conviene IQ4_XS o IQ4_NL, o bien las K-quants del repo complementario.
- Riesgo de alucinacion no cuantificado en la model card; no hay evaluaciones de fidelidad.
- La plantilla de chat usa `reasoning_effort` con restriccion a `low` y `high`: valores distintos lanzan excepcion.
- La licencia apache-2.0 permite uso comercial y modificacion, pero el modelo es una cuantizacion derivada; verificar el aviso de licencia del modelo base XHToken/Spark-X2.6-4B si el despliegue es comercial.
- El contexto KV-cache extremadamente grande puede ser inviable en GPU de gama media.
- Dependencia de `--jinja` en llama.cpp para obtener el comportamiento completo de la plantilla; versiones antiguas pueden no soportarla.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ggufvault/Spark-X2.6-4B-i1-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Linea base upstream: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Cuantizaciones K-quant estandar: https://huggingface.co/ggufvault/Spark-X2.6-4B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp

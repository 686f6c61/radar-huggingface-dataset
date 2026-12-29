# ggufvault/gpt-oss-20b-heretic-ara-v3-GGUF

## Resumen

El repositorio `ggufvault/gpt-oss-20b-heretic-ara-v3-GGUF` contiene una coleccion de cuantizaciones GGUF estaticas (Q8_0, Q6_K, Q5_K_M y Q4_K_M) del modelo `p-e-w/gpt-oss-20b-heretic-ara-v3`, una variante "abliterated" o "decensored" de la familia gpt-oss-20b de OpenAI. El modelo original se distribuye bajo arquitectura `GptOssForCausalLM` (`gpt_oss`) con 20.914.757.184 parametros totales segun los metadatos del Hub (la model card del cuantizador indica 1,80B, cifra que no coincide con los metadatos y que probablemente corresponda a parametros activos si el modelo es de mezcla de expertos; el dato no esta confirmado) y una ventana de contexto de 131.072 tokens.

La relevancia de esta ficha radica en que permite ejecutar localmente, mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI, una version del modelo con las capas de rechazo reducidas de forma estadistica: la model card declara 3 rechazos de 100 frente a 98 de 100 del `openai/gpt-oss-20b` original, con una divergencia KL de 0,0554 respecto al modelo base. Esa combinacion de contexto largo, plantilla de chat con soporte de herramientas y cuantizacion K-quant en un unico repositorio de 55,3 GB lo hace atractivo para despliegues on-premise con requisitos de contenido permisivo.

El modelo usa la plantilla de chat Harmony (formato de OpenAI/GPT-OSS) con tokens de parada `<|return|>` y `<|end|>`, y la cuantizacion se ha calibrado con un corpus hibrido de chat, llamadas a herramientas, codigo y cadena de pensamiento (`bartowski_v6`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GptOssForCausalLM (`gpt_oss`), transformer causal |
| Parametros totales | 20.914.757.184 segun metadatos del Hub; la model card declara 1,80B (discrepancia no resuelta) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | GGUF estatico K-Quant: Q8_0, Q6_K, Q5_K_M, Q4_K_M (tags adicionales: 8-bit, mxfp4) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con plantilla Jinja2 embebida en `tokenizer.chat_template` |

## Arquitectura y entrenamiento

La arquitectura declarada es `GptOssForCausalLM`, correspondiente a la familia `gpt_oss` de OpenAI. La model card no detalla el numero de capas, dimensiones de atencion, cabezas ni si se emplea atencion con ventana deslizante o mezcla de expertos, por lo que esos datos deben considerarse no disponibles. El contexto maximo es de 131.072 tokens y la plantilla de chat es Harmony, con canales (`<|channel|>final<|message|>`) y soporte explicito de definiciones de herramientas en formato TypeScript dentro del template, ademas de parametros opcionales como `builtin_tools` (browser, python), `model_identity` y `reasoning_effort`.

El repositorio cuantizado no aporta informacion sobre el corpus de preentrenamiento del modelo base, ni sobre el uso de RLHF, DPO u otras tecnicas de alineacion. Si se documenta el proceso de "abliteration": el modelo base `p-e-w/gpt-oss-20b-heretic-ara-v3` es una variante en la que se ha reducido la direccion de rechazo en los pesos, con una divergencia KL de 0,0554 respecto al `openai/gpt-oss-20b` y 3 rechazos de 100 en la evaluacion del autor frente a 98 de 100 en el original. La cuantizacion se ha realizado con llama.cpp sobre un corpus de calibracion `bartowski_v6` que combina `calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`.

## Capacidades

- Generacion de texto conversacional de un solo turno y multiturno con contexto de hasta 131.072 tokens.
- Razonamiento explicito en estilo cadena de pensamiento, controlable mediante el parametro `reasoning_effort` de la plantilla Harmony (valor por defecto "medium").
- Llamada a funciones y herramientas segun el esquema TypeScript renderizado por la plantilla Harmony.
- Soporte de herramientas integradas declaradas en la plantilla: navegador y Python (`builtin_tools`).
- Generacion de codigo y resolucion de problemas matematicos, reflejado en el corpus de calibracion (codigo Python de Alpaca y problemas de `gsm8k`).
- Modo "ambas" o conversacional: la plantilla distingue canales de razonamiento y de respuesta final (`final`).
- Capacidad multilingue: no disponible (no se declaran idiomas en los metadatos).
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente conversacional on-premise sin filtros editoriales: util para equipos que necesitan un modelo que responda a consultas tecnicas sobre seguridad, red teaming o analisis de contenido sensible sin rechazos sistematicos, usando las cuantizaciones Q4_K_M o Q5_K_M en una GPU de consumo.
- Redaccion y edicion de documentos largos: los 131.072 tokens de contexto permiten procesar informes completos, actas o expedientes en una sola pasada sin fragmentar en trozos, algo relevante para analisis legal o tecnico interno.
- Generacion de codigo asistida con tool calling: la plantilla Harmony permite declarar herramientas (por ejemplo, ejecutores de codigo o consultas a repositorios) y obtener respuestas estructuradas que se pueden integrar en flujos de CI/CD o en agentes de refactorizacion.
- Agentes autonomos multi-paso: el canal de razonamiento junto con `reasoning_effort` configurable permite ajustar el presupuesto de computo entre tareas rapidas (low) y analisis complejos (high).
- Evaluacion de robustez y sesgos en investigacion: al combinar la variante abliterated con su contrapartida original, se puede medir la deriva en calidad y rechazo introducida por la ablacion, usando los datos de KL (0,0554) como referencia.
- Despliegue en entornos sin conexion: al distribuirse en GGUF con licencia Apache 2.0, se puede empaquetar en imagenes de Ollama o servidores llama.cpp en entornos air-gapped sin dependencias externas.
- Analisis de cadenas de texto largas (logs, trazas): la ventana de 128K tokens y las cuantizaciones Q6_K/Q8_0 ofrecen un equilibrio razonable entre fidelidad y consumo de VRAM para tareas de resumen y extraccion estructurada.

## Benchmarks y rendimiento

Los unicos datos numericos publicados en la informacion disponible son los del modelo base, copiados de la model card de `p-e-w/gpt-oss-20b-heretic-ara-v3`. No hay resultados de MMLU, HumanEval, GSM8K u otros benchmarks estandar para esta cuantizacion.

| Metrica | Este modelo (via modelo base) | Modelo original (`openai/gpt-oss-20b`) |
|---|---|---|
| Divergencia KL respecto al original | 0,0554 | 0 (por definicion) |
| Rechazos (de 100) | 3 | 98 |

Estos valores describen el impacto de la ablacion en el modelo base, no la perdida adicional por cuantizacion, que no se ha publicado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa y no verificada, un modelo de 20,9B parametros en Q4_K_M suele ocupar del orden de 12-13 GB de pesos, en Q5_K_M alrededor de 14-15 GB, en Q6_K alrededor de 16-17 GB y en Q8_0 aproximadamente 21-22 GB, a lo que se suma la KV cache segun el contexto elegido (con 131.072 tokens puede ser muy elevada).
- GPUs recomendadas: no disponibles en la documentacion. Por tamano, las cuantizaciones Q4_K_M y Q5_K_M encajan previsiblemente en GPUs de consumo de 24 GB (RTX 3090, RTX 4090) con contexto moderado; Q8_0 requeriria A100 40GB, H100 o dos GPUs de consumo.
- Cabe en GPU de consumo: previsiblemente si en el rango Q4_K_M/Q5_K_M sobre 24 GB, aunque el dato no esta confirmado por el autor.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; los tags incluyen tambien vllm.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/gpt-oss-20b-heretic-ara-v3-GGUF (este) | 20,9B segun Hub (1,80B segun card) | 131.072 | 3/100 rechazos, KL 0,0554 frente al original | Apache 2.0 | GGUF en Hugging Face, 2.650 descargas |
| p-e-w/gpt-oss-20b-heretic-ara-v3 (base) | 20,9B segun metadatos del cuantizador | 131.072 | Igual que el anterior (es la fuente) | Apache 2.0 | Peso completo en Hugging Face |
| openai/gpt-oss-20b | no disponible | no disponible | 98/100 rechazos (dato aportado por el autor de heretic) | Apache 2.0 | Hugging Face |

No se han identificado en la informacion disponible otras alternativas cuantizadas comparables (por ejemplo, otras variantes de gpt-oss-20b en GGUF); ese dato queda como no disponible.

## Limitaciones y advertencias

- Alucinacion: al tratarse de un modelo abliterated, la reduccion de la direccion de rechazo puede incrementar la probabilidad de respuestas confiadas pero incorrectas en dominios sensibles; la divergencia KL de 0,0554 indica que la distribucion de salida se aleja del original.
- Sesgos: no hay datos sobre sesgos del modelo base ni sobre como la ablacion los afecta.
- Idiomas: no se declaran idiomas soportados; el comportamiento fuera del ingles no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base es una modificacion de `openai/gpt-oss-20b` y cualquier obligacion adicional de la licencia original debe verificarse en el repositorio del modelo base.
- Discrepancia en el numero de parametros: los metadatos del Hub indican 20.914.757.184 y la model card declara 1,80B; conviene verificar la arquitectura real (posible modelo MoE) antes de dimensionar hardware.
- Etiquetas de razonamiento: la plantilla hace uso de etiquetas think en la generacion de cadena de pensamiento; los clientes que no soporten el formato Harmony pueden recibir texto con etiquetas sin procesar.
- Consumo de VRAM con contexto completo: los 131.072 tokens de ventana pueden disparar el uso de memoria KV cache; en GPU de consumo habra que limitar el contexto practico.
- Calidad tras cuantizacion: no se han publicado metricas que cuantifiquen la perdida de calidad de las cuantizaciones Q4_K_M o inferiores frente al modelo en punto flotante.
- Riesgos de contenido: la reduccion deliberada de rechazos implica que el modelo puede generar contenido inapropiado o peligroso; en produccion deben anadirse capas de moderacion externas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gpt-oss-20b-heretic-ara-v3-GGUF
- Modelo base: https://huggingface.co/p-e-w/gpt-oss-20b-heretic-ara-v3
- Modelo original de la familia: https://huggingface.co/openai/gpt-oss-20b
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp (motor de cuantizacion): https://github.com/ggml-org/llama.cpp

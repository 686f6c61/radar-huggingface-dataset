# ggufvault/OmniCoder-9B-i1-GGUF

## Resumen

OmniCoder-9B-i1-GGUF es la version cuantizada en formato GGUF del modelo Tesslate/OmniCoder-9B, un modelo multimodal de tipo imagen-texto a texto con 9,41 mil millones de parametros y arquitectura Qwen3_5ForConditionalGeneration. Lo publica el usuario ggufvault, que genera cuantizaciones con iMatrix (perfiles IQ4_NL, IQ4_XS e IQ3_M) para su uso en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo base deriva de la linea Qwen/Qwen3.5-9B y esta especializado en codigo y flujos de agentes mediante SFT.

La relevancia de esta ficha radica en que ofrece una via de despliegue local de un modelo de ~9B con capacidades de vision y de llamada a herramientas, cuantizado con un corpus de calibracion mixto (chat, tool calling, razonamiento matematico y codigo) que busca preservar el comportamiento en esos dominios tras la cuantizacion. El repositorio ocupa 18,4 GB e incluye tambien los ficheros de proyeccion multimodal (mmproj) necesarios para el procesamiento de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision + texto) |
| Parametros totales | 9,41B (8.953.803.264 en metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (edicion i1-GGUF con iMatrix); las K-quants estaticas Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en un repositorio separado |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj para vision |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que procesa entradas de imagen y texto y genera texto. La plantilla de chat es ChatML (Qwen / Thinking-Ready), con etiquetas think y soporte de `--jinja`, y los tokens de parada/EOS son `<|im_end|>` y `<|im_start|>`. El modelo base Tesslate/OmniCoder-9B procede de Qwen/Qwen3.5-9B y ha sido ajustado mediante SFT para tareas de codigo y agentes.

La cuantizacion se realizo con llama.cpp usando iMatrix ponderado y un corpus de calibracion estratificado denominado bartowski_v6 (GGUFVault v6 Hybrid: chat, tool, codigo y CoT). La composicion del dataset de calibracion incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (~20.480 tokens de calibracion) y un perfil de proteccion de tensores `sota_protect` con corpus de referencia `bartowski_v6`. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base ni sobre si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Razonamiento matematico, respaldado por los resultados reportados en AIME 2025 del modelo base.
- Generacion y asistencia de codigo (el modelo esta especializado en codigo y ajustado con SFT).
- Procesamiento de imagenes (pipeline image-text-to-text) con soporte de mmproj y tokens `<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con argumentos en JSON.
- Soporte de flujos de agente y razonamiento multi-paso (etiquetas think, plantilla "Thinking-Ready").
- Modo de razonamiento (thinking mode) habilitado por la plantilla de chat.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Asistente de programacion local: el modelo puede generar y revisar codigo en ingles con una ventana de contexto no especificada, integrándose en editores o terminales mediante llama.cpp u Ollama para autocompletado y explicacion de fragmentos.
- Agente de automatizacion con herramientas: gracias al soporte de tool calling con bloques `<tool_call>` en JSON, puede encadenar llamadas a funciones externas (busqueda, ejecucion de comandos, consultas a APIs) en pipelines de agentes multi-paso.
- Analisis de capturas y diagramas tecnicos: al ser multimodal, puede recibir imagenes (capturas de pantalla, diagramas de arquitectura) y responder preguntas sobre ellas en tareas de soporte o documentacion.
- Resolucion de problemas matematicos y razonamiento estructurado: el modo thinking y los resultados en AIME 2025 lo hacen adecuado para tareas de razonamiento paso a paso en entornos educativos o de validacion.
- Despliegue en estaciones de trabajo sin GPU de datacenter: las cuantizaciones IQ4_XS e IQ3_M permiten ejecutar el modelo en GPU de consumo o incluso en CPU mediante llama.cpp, Ollama o LM Studio.
- Prototipado de asistentes tecnicos en local: con licencia Apache 2.0 y pesos GGUF, se puede integrar en aplicaciones de escritorio (Jan, Open WebUI) para pruebas de concepto sin depender de APIs en la nube.
- Generacion asistida de scripts de analisis de datos: su ajuste con instrucciones de codigo Python y el soporte de tool calling permiten generar scripts y llamar a funciones de ejecucion en entornos controlados.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible corresponden al modelo base Tesslate/OmniCoder-9B y se refieren a AIME 2025:

| Benchmark | Resultado |
|---|---|
| AIME 2025 (pass@5) | 90 |
| AIME 2025 (pass@3) | 86,4 |
| AIME 2025 (pass@1) | 83,8 |
| AIME 2025 (pass rate) | 28,1 |

No se han publicado resultados de benchmarks especificos para las cuantizaciones IQ4_NL, IQ4_XS o IQ3_M en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; como referencia, un modelo de 9,41B en cuantizacion de 4 bits (IQ4_XS) ocupa aproximadamente 5-6 GB de pesos, y en IQ3_M aproximadamente 4-5 GB, a lo que hay que sumar la memoria del proyector multimodal (mmproj) y la cache KV.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo es compatible con GPU de consumo de 8-12 GB en cuantizaciones IQ4/IQ3, y con GPU de datacenter (A100, H100) para mayor contexto y throughput.
- Cabe en GPU de consumo: si, en cuantizaciones IQ4_XS e IQ3_M (tamano de pesos compatible con GPU de 8 GB o superiores, sujeto a la longitud de contexto).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card; el repositorio incluye ficheros mmproj para el modo vision.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ggufvault/OmniCoder-9B-i1-GGUF (este) | 9,41B | no disponible | apache-2.0 | Cuantizacion iMatrix IQ4_NL/IQ4_XS/IQ3_M, multimodal, tool calling |
| Tesslate/OmniCoder-9B | 9,41B | no disponible | apache-2.0 | Modelo base sin cuantizar; benchmarks AIME 2025 reportados |
| ggufvault/OmniCoder-9B-GGUF | 9,41B | no disponible | apache-2.0 | K-quants estaticas (Q8_0, Q6_K, Q5_K_M, Q4_K_M) del mismo base |
| Qwen/Qwen3.5-9B | 9B (aprox.) | no disponible | no disponible | Linea upstream del modelo |

No se dispone de datos de rendimiento de estos modelos en benchmarks comparativos dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; como en cualquier LLM, existe riesgo en tareas factuales y de codigo.
- Longitud de contexto: no disponible; debe verificarse antes de disenar aplicaciones con contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y cumplimiento de sus condiciones; revisar los terminos del modelo base Tesslate/OmniCoder-9B y de la linea Qwen3.5-9B.
- Cuantizacion: las versiones IQ3_M e IQ4_XS introducen perdida de precision; no hay benchmarks publicados que cuantifiquen la degradacion en codigo, tool calling o vision.
- Vision: requiere cargar los ficheros mmproj junto al GGUF; el soporte puede variar segun la version de llama.cpp o del runtime.
- Fecha de publicacion: el repositorio figura creado el 2026-12-15 y actualizado el 2026-12-21, lo que debe tenerse en cuenta respecto a la disponibilidad y estabilidad de los runtimes compatibles.
- El modelo base esta ajustado mediante SFT; no se documenta si se aplicaron tecnicas de alineacion adicionales (RLHF/DPO), lo que puede afectar a la robustez en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/OmniCoder-9B-i1-GGUF
- Modelo base: https://huggingface.co/Tesslate/OmniCoder-9B
- Linea upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Cuantizaciones K-quants estaticas: https://huggingface.co/ggufvault/OmniCoder-9B-GGUF
- Perfil del autor de cuantizaciones: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp

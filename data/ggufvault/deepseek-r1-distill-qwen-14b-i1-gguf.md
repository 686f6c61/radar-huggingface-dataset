# ggufvault/DeepSeek-R1-Distill-Qwen-14B-i1-GGUF

## Resumen
DeepSeek-R1-Distill-Qwen-14B-i1-GGUF es la version cuantizada en formato GGUF del modelo DeepSeek-R1-Distill-Qwen-14B, un modelo de lenguaje de 14.770 millones de parametros derivado del Qwen2 original y destilado del razonamiento de DeepSeek-R1. La cuantizacion la publica el usuario ggufvault en Hugging Face bajo licencia MIT, con el objetivo de facilitar el despliegue local en herramientas como llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo resuelve el problema de ejecutar un modelo de 14B orientado al razonamiento (con modo de pensamiento y cadenas de razonamiento internas) en hardware de consumo, algo inviable con los pesos completos en precision alta. La cuantizacion emplea metodos no lineales IQ4_NL e IQ4_XS con una matriz de importancia (imatrix) calculada sobre un corpus calibrado, y protege las capas de embedding y salida en Q8_0 para reducir la perdida de calidad.

Su relevancia actual radica en que se trata de un perfil mixto de cuantizacion que combina chat, uso de herramientas, codigo y razonamiento matematico en la calibracion, y en que mantiene una ventana de contexto de 128K tokens (131.072), con una plantilla de chat ChatML compatible con etiquetas think. El repositorio ocupa 18,2 GB en total y acumula 1.117 descargas.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 14.770.033.664 (14,77B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (cuantizacion no lineal con imatrix; tensores de embedding/salida protegidos en Q8_0) |
| Idiomas soportados | no disponible en la model card de la cuantizacion (el modelo base se asocia a ingles y chino) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo base DeepSeek-R1-Distill-Qwen-14B se construye sobre la arquitectura Qwen2ForCausalLM, un transformer decoder-only denso de 14,77B parametros. Se obtiene por destilacion del proceso de razonamiento de DeepSeek-R1 sobre el modelo Qwen2-14B, lo que introduce capacidades de razonamiento de cadena (modo thinking) con etiquetas think en la salida, ademas de un rendimiento reforzado en tareas matematicas y de codigo.

La cuantizacion i1-GGUF de ggufvault se ha generado con llama.cpp usando una matriz de importancia calculada sobre el corpus de calibracion "bartowski_v6 Hybrid" (Chat + Tool + Code + CoT). La composicion de dicho corpus incluye el archivo `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se aplica proteccion de tensores `sota_protect` y se preservan en Q8_0 los tensores de embedding y salida. La plantilla de chat ChatML procede del modelo base y es compatible con el flag `--jinja` de llama.cpp. Los valores de muestreo por defecto del modelo base son `temperature=0.6` y `top_p=0.95`.

## Capacidades
- Generacion de texto conversacional en formato ChatML, compatible con los runtimes de llama.cpp, Ollama, LM Studio y Open WebUI.
- Razonamiento multi-paso en modo thinking, con etiquetas think en la salida.
- Razonamiento matematico de alto nivel: el modelo base obtiene resultados destacados en AIME 2024, MATH-500 y CNMO 2024 (ver tabla de benchmarks del modelo base, no del modelo cuantizado).
- Generacion y depuracion de codigo, incluido el razonamiento de codigo en varias fases.
- Soporte de function/tool calling y de chat multi-turno (incluido en el corpus de calibracion).
- Capacidad de agente con razonamiento multi-paso derivada del modelo base.
- Capacidades multilingues: el modelo base declara ingles y chino; la cuantizacion no detalla el conjunto completo de idiomas.
- Ventana de contexto de 128K tokens para conversaciones largas y documentos extensos.

## Casos de uso
- Asistente de razonamiento en local para desarrolladores: con 14B y cuantizacion IQ4, se puede ejecutar en un portatil con GPU consumer para resolver problemas matematicos, depurar codigo y planificar refactorizaciones sin enviar datos a terceros.
- Generacion de codigo asistida por agentes: el modo thinking y el soporte de tool calling permiten implementar un agente que invoque funciones, consulte documentacion y encadene varios pasos dentro de un flujo de desarrollo.
- Analisis de documentos largos: la ventana de 128K tokens permite cargar contratos, informes o repositorios extensos para resumen, extraccion de requisitos y preguntas sobre el contenido.
- Chat de atencion tecnica: servir un asistente multi-turno mediante Ollama o llama.cpp con el template ChatML, con respuestas razonadas y trazables gracias a las etiquetas think.
- Generacion de codigo en pipelines de CI/CD: integrado como servidor local de llama.cpp o TGI, puede producir tests o parches y validarlos con un paso de razonamiento antes de aplicarlos.
- Tutoria y resolucion de problemas matematicos: util para generar explicaciones paso a paso en herramientas educativas a partir de la destilacion de razonamiento del modelo base.
- Prototipado offline en entornos sin conexion: LM Studio u Ollama permiten desplegar el modelo en equipos aislados para pruebas de concepto, documentacion interna y analisis de datos confidenciales.

## Benchmarks y rendimiento
Los unicos datos de benchmarks disponibles son los del modelo base sin cuantizar DeepSeek-R1-Distill-Qwen-14B, extraidos de la model card original. No se han publicado resultados de evaluacion especificos de la version cuantizada IQ4_NL/IQ4_XS.

| Benchmark (modelo base) | AIME 2024 pass@1 | MATH-500 pass@1 | GPQA Diamond pass@1 | LiveCodeBench pass@1 | CodeForces rating |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-14B | 69,7 | 93,9 | 59,1 | 53,1 | 1481 |

Los datos comparativos del R1 completo (671B/37B activos), Claude-3.5-Sonnet, GPT-4o y o1-mini que sirve el repositorio proporcionan referencia, pero no corresponden al modelo 14B. Para el modelo cuantizado no hay numeros publicados.

## Requisitos de hardware
- VRAM estimada en IQ4_NL/IQ4_XS: aproximadamente 8-10 GB, dependiendo de la variante concreta de cuantizacion y del contexto activo. El modelo completo en FP16 rondaria unos 29-30 GB.
- La variante IQ4_NL/IQ4_XS cabe en GPU consumer con 12-16 GB de VRAM, como RTX 4090, RTX 4080, RTX 3090, RTX 4070 Ti o similares, con ventana de contexto reducida si se sobrepasa la VRAM.
- En GPUs de datacenter (A100, H100, L40S) cabe holgadamente con margen para contextos de 128K tokens.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y servidores compatibles con endpoints GGUF. No se indica soporte de vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponible. La cuantizacion IQ4 acelera la inferencia frente a K-quants de mayor bit, pero la velocidad final depende del hardware y del backend.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ggufvault/DeepSeek-R1-Distill-Qwen-14B-i1-GGUF | 14,77B | 128K | MIT | GGUF (IQ4_NL, IQ4_XS) |
| ggufvault/DeepSeek-R1-Distill-Qwen-14B-GGUF | 14,77B | 128K | MIT | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-14B | 14,77B | 128K | MIT | Safetensors / pesos completos |
| deepseek-ai/DeepSeek-R1 (referencia) | 671B (37B activos) | no disponible | MIT | Pesos completos |

La variante IQ4_NL/IQ4_XS ofrece un tamano menor que las K-quants de mayor precision de la misma coleccion, a cambio de una perdida de calidad controlada por la imatrix. Frente al modelo base sin cuantizar, la ventaja principal es el despliegue en hardware consumer; frente al R1 completo, el 14B es mucho mas ligero pero con menos capacidad de razonamiento.

## Limitaciones y advertencias
- La cuantizacion IQ4_NL/IQ4_XS introduce perdida de precision frente al modelo base sin cuantizar; los benchmarks mostrados corresponden al modelo base, no al cuantizado.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 14B, especialmente en preguntas factuales del mundo real.
- La ventana de contexto de 128K es un limite maximo; en la practica, la calidad degrada con contextos muy largos y los requisitos de VRAM aumentan.
- El modelo base se centra en ingles y chino; el rendimiento en otros idiomas, incluido el castellano, no esta documentado en la informacion disponible.
- Licencia MIT: permite uso comercial, pero conviene revisar los terminos del modelo base y de los datos de entrenamiento por transparencia.
- La informacion de soporte de tool calling y de agentes proviene del modelo base, no esta verificada especificamente en la cuantizacion.
- El modulo de chat depende de una plantilla ChatML concreta; un uso incorrecto de la plantilla o de las etiquetas think puede degradar gravemente la calidad de las respuestas.
- La cuantizacion es de terceros: no hay evaluaciones independientes de calidad del perfil IQ4 publicado.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-14B-i1-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
- Coleccion con K-quants: https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-14B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
- Open WebUI: https://openwebui.com
- Jan: https://jan.ai

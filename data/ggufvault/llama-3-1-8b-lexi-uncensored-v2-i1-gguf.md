# ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-i1-GGUF

## Resumen

Llama-3.1-8B-Lexi-Uncensored-V2-i1-GGUF es la version cuantizada en formato GGUF del modelo Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2, un ajuste fino de Llama 3.1 8B de Meta orientado a conversacion sin las restricciones de rechazo tipicas del modelo original. La cuantizacion la publica ggufvault, un repositorio especializado en distribuir pesos GGUF optimizados para inferencia local con llama.cpp, Ollama, LM Studio y Jan.

El modelo base conserva la arquitectura LlamaForCausalLM de 8.030 millones de parametros y una ventana de contexto de 131.072 tokens, pero sustituye el alineamiento restrictivo de Llama 3.1 por un ajuste que reduce los rechazos ante peticiones sensibles. Esta variante i1-GGUF emplea cuantizaciones no lineales IQ4_NL e IQ4_XS generadas con iMatrix y proteccion de tensores de salida y embeddings en Q8_0, lo que reduce el peso del repositorio a unos 10 GB manteniendo una calidad de generacion cercana a los pesos originales.

Su relevancia practica reside en que permite ejecutar un modelo de 8B con contexto de 128K en hardware de consumo, sin depender de API externas, y con una plantilla de chat Llama 3 que incluye soporte de tool calling. Es una opcion para desarrolladores que necesitan un asistente conversacional local sin filtros de contenido, aunque con las advertencias legales y eticas que implica un modelo "uncensored".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.030.261.312 (8,03B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix, i1-GGUF); Q8_0, Q6_K, Q5_K_M, Q4_K_M en el repo hermano |
| Idiomas soportados | no disponible (el modelo base de Llama 3.1 soporta multilingue, pero la model card no especifica lista) |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA), RoPE y normalizacion RMSNorm, con 8.030 millones de parametros y ventana de contexto nativa de 131.072 tokens. El ajuste fino "Lexi-Uncensored-V2" parte de Llama 3.1 8B Instruct y modifica el comportamiento de rechazo mediante un proceso de alineamiento alternativo del que la model card no detalla datos de entrenamiento (numero de tokens, composicion del dataset ni si se uso RLHF/DPO).

La capa especifica de esta publicacion es la cuantizacion. ggufvault aplica cuantizaciones no lineales IQ4_NL e IQ4_XS con iMatrix, un metodo que optimiza la asignacion de bits por tensor usando una matriz de importancia derivada de un corpus de calibracion. El corpus empleado es "bartowski_v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con 40 chunks de 512 tokens (~20.480 tokens de calibracion). Ademas se protegen los tensores de salida y embeddings en Q8_0 (perfil "sota_protect"), lo que reduce la perdida de calidad en las capas mas sensibles. La plantilla de chat Llama 3 se copia del modelo base e incluye soporte para tool calling con el formato JSON de Llama 3.1.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat Llama 3.
- Razonamiento y matematicas basicas, con soporte de chain-of-thought (el corpus de calibracion incluye gsm8k).
- Generacion de codigo, con datos de calibracion de instrucciones Python.
- Tool calling / function calling mediante el formato JSON de Llama 3.1 (`{"name": ..., "parameters": ...}`).
- Soporte de agentes y razonamiento multi-paso, limitado por el tamano del modelo.
- Capacidad multilingue heredada de Llama 3.1, aunque no cuantificada en la model card.
- Comportamiento "uncensored": menor tasa de rechazo ante peticiones sensibles.
- Contexto largo de hasta 131.072 tokens, util para documentos extensos.
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).

## Casos de uso

- Asistente conversacional local sin filtros: el modelo puede gestionar conversaciones multi-turno con contexto de 128K en un equipo de consumo, usando Ollama o LM Studio, lo que resulta adecuado para prototipos de personajes o simulaciones donde el rechazo del modelo original es un obstaculo.
- Generacion de codigo en pipelines locales: soporta tool calling y puede integrarse en flujos de CI/CD o editores con extensiones que consuman GGUF via llama.cpp, aunque la calidad de codigo es inferior a modelos especializados.
- Analisis de documentos largos: la ventana de 131.072 tokens permite resumir o extraer informacion de contratos, informes o libros completos en una sola pasada, siempre que la VRAM disponible lo permita.
- Investigacion sobre alineamiento y seguridad: el modelo sirve como referencia para estudiar como el ajuste "uncensored" afecta a la tasa de rechazo, la utilidad y los sesgos, comparandolo con Llama 3.1 8B Instruct.
- Prototipado de agentes con tool calling: el formato JSON de Llama 3.1 y la plantilla jinja incluida permiten construir agentes que invocan funciones locales sin depender de APIs de pago.
- Despliegue en entornos aislados (air-gapped): al ser GGUF y ejecutable con llama.cpp, puede correr en maquinas sin conexion a internet, util en entornos industriales o de investigacion con datos sensibles.
- Chatbot de atencion tecnica interna: con cuantizacion IQ4_XS cabe en GPUs de 8-12 GB y ofrece respuestas en varios idiomas, aunque requiere validacion de calidad por el sesgo del ajuste.

## Benchmarks y rendimiento

Los unicos datos disponibles son los reportados por el modelo base upstream (copiados en la model card). No hay benchmarks especificos de la version cuantizada.

| Benchmark | Score |
|---|---:|
| IFEval (0-Shot) (strict accuracy) | 77,92 |
| BBH (3-Shot) (normalized accuracy) | 29,69 |
| MATH Lvl 5 (4-Shot) (exact match) | 16,92 |
| GPQA (0-shot) (acc_norm) | 4,36 |
| MuSR (0-shot) (acc_norm) | 7,77 |
| MMLU-PRO (5-shot) (accuracy) | 30,9 |

Estos resultados corresponden al modelo Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2 sin cuantizar. Las cuantizaciones IQ4_NL e IQ4_XS introducen perdida adicional no medida en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 5 y 6 GB para IQ4_XS/IQ4_NL (pesos ~4,5-5 GB mas overhead de contexto KV); el repo completo ocupa 10 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4; para contexto completo de 128K se necesita mas VRAM por la cache KV (varios GB adicionales).
- Cabe en GPU de consumo: si, en GPUs con 8 GB o mas para contexto moderado (4K-8K tokens); con contexto largo se requiere 16-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien transformers con soporte GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Llama-3.1-8B-Lexi-Uncensored-V2-i1-GGUF (este) | 8,03B | 128K | llama3.1 | GGUF (IQ4_NL, IQ4_XS) | Cuantizacion iMatrix, uncensored |
| Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2 | 8,03B | 128K | llama3.1 | safetensors | Modelo base sin cuantizar |
| ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-GGUF | 8,03B | 128K | llama3.1 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | K-quants estaticos del mismo autor |
| Meta-Llama-3.1-8B-Instruct | 8,03B | 128K | llama3.1 | safetensors | Modelo oficial con alineamiento restrictivo |

La comparativa con otros modelos "uncensored" de 8B (por ejemplo, variantes Dolphin o abliterated) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste "uncensored" reduce los rechazos ante contenido sensible, lo que puede producir respuestas inapropiadas, peligrosas o ilegales; requiere supervision y filtros adicionales en produccion.
- Riesgo de alucinacion: al ser un modelo de 8B, la precision factual es limitada; los benchmarks del modelo base muestran puntuaciones bajas en GPQA (4,36) y MuSR (7,77).
- La cuantizacion IQ4 reduce la calidad respecto a los pesos originales; no hay evaluacion publicada del impacto en tareas concretas.
- La licencia llama3.1 impone restricciones de uso comercial (politica de uso aceptable de Meta) y obligaciones de atribucion; el caracter "uncensored" no exime de cumplirla.
- No se especifican los idiomas soportados en la model card; el rendimiento multilingue es el heredado de Llama 3.1 y no esta verificado.
- El contexto de 128K es teorico: en la practica, la calidad degrada con contextos muy largos y el coste de VRAM de la cache KV es elevado.
- El modelo no incluye vision ni audio; es solo texto.
- La fecha de creacion del repo (2026-12-14) y el numero de descargas (2.614) sugieren una publicacion reciente con poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-i1-GGUF
- Modelo base: https://huggingface.co/Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2
- Repo hermano con K-quants: https://huggingface.co/ggufvault/Llama-3.1-8B-Lexi-Uncensored-V2-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp

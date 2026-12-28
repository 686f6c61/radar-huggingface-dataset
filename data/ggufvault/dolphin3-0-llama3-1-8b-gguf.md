# ggufvault/Dolphin3.0-Llama3.1-8B-GGUF

## Resumen
Dolphin3.0-Llama3.1-8B-GGUF es la version cuantizada en formato GGUF del modelo Dolphin3.0-Llama3.1-8B, desarrollado por el usuario ggufvault a partir del modelo base dphn/Dolphin3.0-Llama3.1-8B, que a su vez deriva de meta-llama/Llama-3.1-8B. El modelo original es un transformer autoregresivo de 8.030 millones de parametros con una ventana de contexto de 128K tokens, orientado a generacion de texto conversacional.

El problema que resuelve esta publicacion es facilitar el despliegue local del modelo en entornos con recursos limitados mediante cuantizaciones estaticas K-Quant generadas con llama.cpp (Q8_0, Q6_K, Q5_K_M y Q4_K_M). Los pesos se distribuyen en archivos GGUF compatibles con Ollama, llama.cpp, LM Studio, Jan y Open WebUI, reduciendo el tamaño desde aproximadamente 16 GB en BF16 hasta 5,36 GB en Q4_K_M.

Su relevancia actual radica en que permite ejecutar un modelo de 8B con contexto largo y plantilla ChatML en GPU de consumo, manteniendo una calidad muy cercana al original en las cuantizaciones altas. El repositorio tiene 2.214 descargas y sigue la licencia llama3.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer autoregresivo, decodificador) |
| Parametros totales | 8.030.277.696 (8.03B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos) |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (generado desde el modelo base en transformers) |

## Arquitectura y entrenamiento
La arquitectura es la de Llama 3.1 de 8B: un transformer de tipo decoder-only con atencion por causal masking, tokenizacion BPE y una ventana de contexto nativa de 128K tokens. El modelo base Dolphin3.0-Llama3.1-8B es un ajuste fino de Llama-3.1-8B realizado por dphn, con una plantilla de conversacion ChatML (etiquetas im_start e im_end) y tokens de parada específicos.

Los datos de ajuste fino citados en la model card incluyen OpenCoder-LLM/opc-sft-stage1, OpenCoder-LLM/opc-sft-stage2, microsoft/orca-agentinstruct-1M-v1, microsoft/orca-math-word-problems-200k, NousResearch/hermes-function-calling-v1 y AI-MO/NuminaMath-CoT. La cuantizacion se realizo con llama.cpp mediante K-Quants estaticos, usando un corpus de calibracion hibrido denominado bartowski_v6 (Bartowski calibration_datav5, OpenHermes-2.5, gsm8k y python_code_instructions_18k_alpaca) que combina chat, llamadas a herramientas, codigo y razonamiento matematico. No se detalla en la informacion disponible el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades
- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento de cadena de pensamiento (CoT), segun los datasets de entrenamiento (NuminaMath-CoT).
- Generacion de codigo y resolucion de problemas de programacion (datos OpenCoder y Python).
- Soporte de function calling / tool calling (dataset hermes-function-calling-v1).
- Razonamiento matematico (orca-math-word-problems-200k, NuminaMath-CoT).
- Capacidad de seguir instrucciones complejas, reflejada en el resultado de IFEval.
- Modo agente y razonamiento multi-paso (datos orca-agentinstruct).
- Contexto largo de hasta 128K tokens para documentos extensos.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso
- Asistente conversacional local: desplegado en Ollama o LM Studio, el modelo mantiene conversaciones multi-turno con la plantilla ChatML y un contexto de hasta 128K tokens, adecuado para usuarios que requieren privacidad sin enviar datos a la nube.
- Generacion de codigo asistida en el IDE: con la cuantizacion Q6_K o Q8_0, el modelo puede completar funciones y explicar codigo en pipelines locales integrados en editores o herramientas de desarrollo.
- Automatizacion de agentes con tool calling: la presencia de datos de function calling permite integrar el modelo en flujos que invocan APIs o herramientas externas mediante llamadas estructuradas.
- Resolucion de problemas matematicos paso a paso: el entrenamiento con NuminaMath-CoT permite obtener razonamientos detallados para aplicaciones educativas o de analisis.
- Procesamiento de documentos largos: la ventana de 128K tokens posibilita resumir o extraer informacion de contratos, informes o documentacion tecnica en una sola pasada.
- Evaluacion y prototipado de investigacion: investigadores pueden ejecutar el modelo en GPU de consumo para estudiar comportamiento, sesgos o rendimiento de cuantizaciones sin infraestructura de datacenter.
- Blogs y generacion de contenido en ingles: el modelo puede redactar borradores y responder preguntas sobre temas generales en entornos sin conexion.

## Benchmarks y rendimiento

Resultados reportados por el modelo base dphn/Dolphin3.0-Llama3.1-8B (pre-cuantizacion):

| Benchmark | Resultado (%) |
|---|---:|
| Average | 24,97 |
| IFEval (0-shot) | 76,21 |
| BBH (3-shot) | 27,63 |
| MATH Lvl 5 (4-shot) | 10,50 |
| GPQA (0-shot) | 4,36 |
| MuSR (0-shot) | 8,97 |
| MMLU-PRO (5-shot) | 22,13 |

No se han publicado resultados de benchmarks específicos para los archivos GGUF cuantizados en la informacion disponible.

## Requisitos de hardware

| Cuantizacion | Tamaño del archivo | RAM/VRAM minima |
|---|---:|---:|
| Q8_0 | 8,54 GB | ~10,4 GB |
| Q6_K | 6,88 GB | ~8,4 GB |
| Q5_K_M | no disponible | no disponible |
| Q4_K_M | 5,36 GB | no disponible (estimado ~6 GB) |

- VRAM estimada para inferencia: entre 5 y 10,4 GB segun la cuantizacion elegida.
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 con contexto completo; RTX 3090, RTX 4080 o GPUs con 12-16 GB para Q6_K y Q4_K_M. En datacenter, A100/H100 sobrados, aunque el modelo es de gama consumo.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB o superiores para Q4_K_M y Q6_K; Q8_0 requiere al menos 12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien transformers para el modelo base en BF16.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato cuantizado |
|---|---:|---:|---|---|
| Dolphin3.0-Llama3.1-8B-GGUF | 8,03B | 128K | llama3.1 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| dphn/Dolphin3.0-Llama3.1-8B | 8,03B | 128K | llama3.1 | safetensors (transformers) |
| Llama-3.1-8B (Meta) | 8,03B | 128K | llama3.1 | safetensors / GGUF comunitario |
| ggufvault/Dolphin3.0-Llama3.1-8B-i1-GGUF | 8,03B | 128K | llama3.1 | GGUF con iQuants (IQ4_NL, IQ4_XS, IQ3_M) |

La comparativa se limita a la familia Llama 3.1 de 8B y a las variantes del mismo modelo; no se dispone de datos de otros modelos de 8B en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de Llama 3.1 puede heredar sesgos de su dataset de preentrenamiento.
- Riesgo de alucinacion: presente en todos los modelos generativos; con 8B y resultados bajos en GPQA (4,36) y MMLU-PRO (22,13) la fiabilidad en tareas de conocimiento experto es limitada.
- Limitaciones de contexto e idioma: solo se declara ingles; el contexto de 128K no garantiza recuperacion perfecta en tareas de long-context.
- Restricciones de licencia: sujeta a licencia llama3.1; su uso comercial requiere cumplir las condiciones de la licencia de Llama 3.1 (incluida la politica de uso aceptable), no es licencia MIT ni Apache.
- Caveats para produccion: las cuantizaciones Q4_K_M y Q5_K_M pueden degradar ligeramente tareas de razonamiento; no hay benchmarks especificos para los GGUF; el modelo es solo texto, sin vision ni audio.
- El repositorio es una cuantizacion de terceros (ggufvault), por lo que la responsabilidad del ajuste y la licencia recae en la cadena base.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/Dolphin3.0-Llama3.1-8B-GGUF
- Modelo base: https://huggingface.co/dphn/Dolphin3.0-Llama3.1-8B
- Linea upstream (Llama-3.1-8B): https://huggingface.co/meta-llama/Llama-3.1-8B
- Variante iQuants: https://huggingface.co/ggufvault/Dolphin3.0-Llama3.1-8B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp

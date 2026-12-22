# ggufvault/Dolphin3.0-Llama3.1-8B-GGUF

## Resumen
Dolphin3.0-Llama3.1-8B-GGUF es una version cuantizada en formato GGUF del modelo Dolphin3.0-Llama3.1-8B, desarrollado por dphn (Cognitive Computations) y derivado del Llama 3.1 8B de Meta. El modelo original es un transformer decoder-only (LlamaForCausalLM) de 8.030.277.696 parametros con una ventana de contexto de 131.072 tokens. Esta version la publica el usuario ggufvault con cuantizaciones estaticas K-Quant generadas con llama.cpp (Q8_0, Q6_K, Q5_K_M y Q4_K_M), pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 8B con contexto de 128K en hardware de consumo, sin depender de infraestructura cloud. El modelo esta orientado a generacion de texto conversacional, con especial enfasis en function calling, matematicas y codigo, segun los datasets de ajuste declarados en la model card.

Es importante senalar que el repositorio tiene un volumen de descargas muy bajo (13 descargas, 0 likes en el momento de la consulta), por lo que se trata de una publicacion reciente y poco validada por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 8.030.277.696 (8,03B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticos); variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (tambien disponible el modelo base en safetensors en dphn/Dolphin3.0-Llama3.1-8B) |

## Arquitectura y entrenamiento
El modelo base es un transformer decoder-only con arquitectura LlamaForCausalLM, heredada de Llama 3.1 8B. No se dispone de informacion detallada en la model card sobre el numero total de tokens de entrenamiento ni sobre la composicion completa del dataset. Los datasets de ajuste supervisado (SFT) declarados en los metadatos son: OpenCoder-LLM/opc-sft-stage1, OpenCoder-LLM/opc-sft-stage2, microsoft/orca-agentinstruct-1M-v1, microsoft/orca-math-word-problems-200k, NousResearch/hermes-function-calling-v1 y AI-MO/NuminaMath-CoT. Esta combinacion indica un ajuste orientado a codigo, instrucciones de agente, problemas matematicos con cadena de pensamiento y function calling.

La cuantizacion se ha realizado con llama.cpp mediante K-Quants estaticos, usando un corpus de calibracion propio denominado bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. La plantilla de chat es ChatML, copiada del modelo base, con tokens de parada `<|im_end|>` y `<|im_start|>`. Los parametros de muestreo por defecto son temperature=0.6 y top_p=0.9. No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades
- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento y resolucion de problemas matematicos, apoyado en el dataset NuminaMath-CoT.
- Generacion y asistencia de codigo, con datasets OpenCoder SFT stage 1 y 2.
- Function calling y tool calling, con el dataset hermes-function-calling-v1 y orca-agentinstruct.
- Razonamiento multi-paso y comportamiento de agente, segun orca-agentinstruct-1M-v1.
- Ventana de contexto de 131.072 tokens, adecuada para documentos largos y conversaciones extensas.
- Capacidad multilingue limitada: solo ingles declarado en los metadatos.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito (thinking mode) en la informacion disponible.

## Casos de uso
- Asistente de programacion local: el modelo puede generar y revisar codigo en ingles con contexto de 128K, integrandose en editores o terminales mediante llama.cpp u Ollama sin enviar datos a la nube.
- Atencion al cliente automatizada: con 131.072 tokens de contexto puede gestionar conversaciones multi-turno extensas y mantener el hilo de tickets largos; su ajuste en function calling permite invocar APIs internas de consulta de pedidos o estado de cuentas.
- Agentes autonomos con herramientas: el ajuste sobre orca-agentinstruct y hermes-function-calling permite construir agentes que encadenan llamadas a funciones en varios pasos, por ejemplo para tareas de automatizacion de soporte tecnico.
- Resolucion de problemas matematicos paso a paso: el entrenamiento con NuminaMath-CoT lo hace adecuado para tutoria o generacion de explicaciones matematicas detalladas en ingles.
- Procesamiento de documentos largos en local: la ventana de 128K permite resumir o extraer informacion de contratos, informes o bases de codigo completas en un solo prompt.
- Despliegue en estaciones de trabajo sin GPU dedicada: las cuantizaciones Q4_K_M (5,36 GB) y Q5_K_M permiten ejecutarlo en CPU con llama.cpp o en GPUs de consumo de 8-12 GB, util para entornos con requisitos de privacidad.
- Generacion de codigo en pipelines de CI/CD: puede integrarse como paso de revision o generacion de tests mediante llamadas locales a la API compatible con OpenAI de Ollama o llama.cpp.

## Benchmarks y rendimiento
Los resultados publicados corresponden al modelo base antes de la cuantizacion, copiados de dphn/Dolphin3.0-Llama3.1-8B. No se han publicado resultados especificos de las versiones GGUF en la informacion disponible.

| Metrica | Valor (%) |
|---|---:|
| Media | 24,97 |
| IFEval (0-shot) | 76,21 |
| BBH (3-shot) | 27,63 |
| MATH Lvl 5 (4-shot) | 10,50 |
| GPQA (0-shot) | 4,36 |
| MuSR (0-shot) | 8,97 |
| MMLU-PRO (5-shot) | 22,13 |

Estos valores son bajos en tareas de razonamiento avanzado (GPQA, MuSR, MATH Lvl 5), lo que sugiere que el modelo esta mas orientado a conversacion, instrucciones y function calling que a razonamiento cientifico o matematico complejo, a pesar de incluir NuminaMath en el ajuste.

## Requisitos de hardware
- VRAM/RAM minima por cuantizacion segun la model card: Q8_0 8,54 GB de archivo y ~10,4 GB minimos; Q6_K 6,88 GB de archivo y ~8,4 GB minimos; Q5_K_M y Q4_K_M con tamanos inferiores (Q4_K_M: 5,36 GB de archivo).
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. Por tamano, caben en GPUs de consumo como RTX 3060 12 GB, RTX 4070 12 GB o RTX 4090 24 GB con Q4_K_M o Q5_K_M; en A100 o H100 se puede usar Q8_0 sin problemas.
- Cabe en GPU de consumo: si, con Q4_K_M (5,36 GB) en tarjetas de 8 GB o superiores, y con Q8_0 en tarjetas de 12 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio declara compatibilidad con endpoints y la libreria transformers para el modelo base.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Dolphin3.0-Llama3.1-8B-GGUF (este) | 8,03B | 131.072 | llama3.1 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Cuantizacion de terceros (ggufvault) |
| dphn/Dolphin3.0-Llama3.1-8B | 8,03B | 131.072 | llama3.1 | safetensors | Modelo base sin cuantizar |
| meta-llama/Llama-3.1-8B | 8,03B | 131.072 | llama3.1 | safetensors | Modelo original de Meta, sin ajuste Dolphin |
| ggufvault/Dolphin3.0-Llama3.1-8B-i1-GGUF | 8,03B | 131.072 | llama3.1 | GGUF iQuant (IQ4_NL, IQ4_XS, IQ3_M) | Variante iQuant del mismo autor para menor huella de memoria |

No se dispone de datos comparativos de rendimiento entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias
- Idioma: solo se declara ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- Riesgo de alucinacion: los benchmarks de razonamiento (GPQA 4,36%, MuSR 8,97%) son muy bajos, lo que indica fiabilidad limitada en tareas de conocimiento cientifico y razonamiento multi-paso.
- Sesgos conocidos: no se documentan sesgos especificos en la model card; al derivar de Llama 3.1 hereda los sesgos del modelo base.
- Licencia llama3.1: impone restricciones de uso comercial y requiere cumplir la politica de uso aceptable de Meta; es necesario revisar los terminos antes de produccion.
- Repositorio poco validado: 13 descargas y 0 likes; no hay evaluaciones independientes de las cuantizaciones publicadas.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo base; para tareas sensibles se recomienda Q6_K o Q8_0.
- El contexto de 128K no implica rendimiento uniforme en toda la ventana; no hay datos publicados sobre degradacion con contextos largos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/Dolphin3.0-Llama3.1-8B-GGUF
- Modelo base: https://huggingface.co/dphn/Dolphin3.0-Llama3.1-8B
- Linea upstream (Llama 3.1 8B): https://huggingface.co/meta-llama/Llama-3.1-8B
- Variante iQuant: https://huggingface.co/ggufvault/Dolphin3.0-Llama3.1-8B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Descarga directa Q4_K_M: https://huggingface.co/ggufvault/Dolphin3.0-Llama3.1-8B-GGUF/resolve/main/Dolphin3.0-Llama3.1-8B-Q4_K_M.gguf

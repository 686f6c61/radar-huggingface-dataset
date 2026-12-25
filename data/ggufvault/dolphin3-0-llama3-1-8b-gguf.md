# ggufvault/Dolphin3.0-Llama3.1-8B-GGUF

## Resumen

Dolphin3.0-Llama3.1-8B-GGUF es la version cuantizada en formato GGUF del modelo Dolphin3.0-Llama3.1-8B, desarrollado originalmente por el equipo Dolphin (dphn) y derivado de la arquitectura Llama 3.1 de 8B de Meta. Esta publicacion concreta corre a cargo de ggufvault, que ofrece conversiones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M) listas para su despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo resuelve el problema de ejecutar un asistente conversacional afinado con instrucciones, codigo y tool calling en hardware de consumo, sin necesidad de GPU de datacenter.

Tecnicamente es un transformer denso de 8.030.277.696 parametros con arquitectura LlamaForCausalLM, ventana de contexto maxima de 131.072 tokens (128K) y plantilla de chat ChatML. El modelo base fue afinado por Dolphin sobre Llama 3.1-8B con un conjunto de instrucciones que combina datos de codigo (OpenCoder SFT stage 1 y 2), agentes (Orca-AgentInstruct-1M), matematicas (Orca-Math y NuminaMath-CoT) y function calling (Hermes function calling).

Su relevancia actual radica en que permite ejecutar un modelo de 8B con 128K de contexto y soporte conversacional completo en una unica GPU consumer, con cuantizaciones que van desde 5,36 GB (Q4_K_M) hasta 8,54 GB (Q8_0), manteniendo calidad muy cercana al BF16 original en los formatos altos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer causal denso) |
| Parametros totales | 8.030.277.696 (8,03B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (GGUF estatico K-Quant); iQuants IQ4_NL, IQ4_XS, IQ3_M disponibles en repo separado i1-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (generado con llama.cpp) |

## Arquitectura y entrenamiento

Arquitectura transformer causal denso estandar de la familia Llama 3.1, con 8,03B de parametros y ventana de contexto extendida hasta 131.072 tokens. No emplea mezcla de expertos ni atencion lineal; es un modelo denso convencional con RoPE escalado para contexto largo, segun la linea Llama 3.1. La plantilla de chat embebida en el GGUF es ChatML (compatible con `--jinja` en llama.cpp) con tokens de parada `<|im_end|>` y `<|im_start|>`.

El proceso de entrenamiento del modelo base Dolphin3.0 incluye un afinado supervisado (SFT) sobre conjuntos publicos: OpenCoder SFT stage 1 y stage 2 (codigo), Microsoft Orca-AgentInstruct-1M (agentes e instrucciones), Orca-Math-Word-Problems-200k y AI-MO NuminaMath-CoT (matematicas con cadena de pensamiento) y NousResearch Hermes-Function-Calling-v1 (llamada a funciones). No se dispone en la informacion proporcionada de detalles sobre RLHF, DPO ni el numero total de tokens de entrenamiento. La cuantizacion de ggufvault emplea un corpus de calibracion hibrido denominado bartowski_v6, compuesto por Bartowski calibration_datav5, OpenHermes-2.5, GSM8K y Python code instructions de Alpaca, orientado a preservar calidad en chat, tool calling, CoT y codigo.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles con contexto de hasta 128K tokens.
- Razonamiento con cadena de pensamiento (CoT), reforzado por los datos NuminaMath y Orca-Math del afinado.
- Generacion y explicacion de codigo, gracias a los conjuntos OpenCoder SFT.
- Tool calling y function calling, entrenado con Hermes Function Calling v1 y Orca-AgentInstruct.
- Razonamiento agentico multi-paso y seguimiento de instrucciones complejas.
- Capacidades matematicas, con enfasis en problemas verbales y soluciones paso a paso.
- Formato conversacional ChatML compatible con plantillas Jinja2 en llama.cpp.
- No se han documentado capacidades de vision, audio ni thinking mode explicito en la informacion disponible.

## Casos de uso

- Asistente local de programacion en el IDE o terminal: el modelo puede ejecutarse via llama.cpp u Ollama en una estacion de trabajo y ofrecer autocompletado, explicacion de codigo y generacion de tests, aprovechando su afinado con OpenCoder SFT.
- Chatbot de atencion al cliente en ingles: los 128K tokens de contexto permiten mantener conversaciones largas con historial extenso y documentacion de referencia inyectada en el prompt.
- Agente de automatizacion con tool calling: entrenado con Hermes Function Calling y Orca-AgentInstruct, puede invocar APIs y encadenar llamadas en pipelines agenticos simples.
- Tutor de matematicas paso a paso: el afinado con NuminaMath-CoT y Orca-Math lo hace adecuado para resolver problemas verbales mostrando el razonamiento intermedio.
- Prototipado rapido de aplicaciones LLM sin coste de API: al poder correr en una GPU consumer en Q4_K_M o Q6_K, sirve para validar prompts y flujos antes de migrar a modelos mayores.
- Procesamiento de documentos largos en local: los 128K tokens permiten analizar informes, contratos o codebases completos en una sola pasada siempre que el hardware soporte el contexto (los requisitos de memoria crecen proporcionalmente).
- Base para fine-tuning ligero o LoRA: al partir de un modelo denso de 8B con licencia llama3.1, es un punto de partida habitual para adaptaciones especificas de dominio.

## Benchmarks y rendimiento

Resultados reportados por el modelo base dphn/Dolphin3.0-Llama3.1-8B (referencia pre-cuantizacion):

| Metrica | Valor (%) |
|---|---:|
| Media | 24,97 |
| IFEval (0-shot) | 76,21 |
| BBH (3-shot) | 27,63 |
| MATH Lvl 5 (4-shot) | 10,50 |
| GPQA (0-shot) | 4,36 |
| MuSR (0-shot) | 8,97 |
| MMLU-PRO (5-shot) | 22,13 |

No se han publicado resultados de benchmarks especificos para las cuantizaciones GGUF de este repositorio en la informacion disponible; los valores anteriores corresponden al modelo base en precision completa.

## Requisitos de hardware

- VRAM/RAM minima segun cuantizacion: Q4_K_M ~5,36 GB de archivo (~6-7 GB en ejecucion con contexto moderado), Q5_K_M, Q6_K ~6,88 GB (~8,4 GB recomendados), Q8_0 ~8,54 GB (~10,4 GB recomendados).
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en Q4_K_M (RTX 3060 Ti, RTX 3070, RTX 4060 Ti 8GB), y en 12-16 GB en Q6_K/Q8_0 (RTX 3060 12GB, RTX 4070, RTX 4080).
- GPU recomendadas de datacenter: A100, H100 o L40S, aunque para un 8B son sobredimensionadas salvo que se busque alto throughput o contextos de 128K completos.
- Contexto de 128K completo: requiere varios GB adicionales de KV cache; en la practica conviene reducir la ventana o usar GPUs con 24 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF; tambien es compatible con endpoints de transformers si se convierte o se sirve a traves de wrappers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Dolphin3.0-Llama3.1-8B-GGUF (este) | 8,03B | 128K | llama3.1 | GGUF en HF (ggufvault) | Cuantizaciones Q8_0 a Q4_K_M |
| Dolphin3.0-Llama3.1-8B (base) | 8,03B | 128K | llama3.1 | Pesos completos en HF (dphn) | Referencia pre-cuantizacion |
| Llama 3.1-8B Instruct (Meta) | 8,03B | 128K | llama3.1 | HF (meta-llama) | Modelo oficial de Meta, base del que deriva |
| Dolphin3.0-Llama3.1-8B-i1-GGUF (ggufvault) | 8,03B | 128K | llama3.1 | GGUF iQuants en HF | Variante con iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M) |

Los datos de rendimiento de los modelos comparables no estan disponibles en la informacion proporcionada; solo se dispone de los benchmarks del modelo base Dolphin3.0 listados en la seccion anterior.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al estar entrenado principalmente con datos en ingles, es esperable sesgo cultural anglosajon y posible fuga de ingles a otros idiomas.
- Riesgo de alucinacion: presente como en cualquier LLM de 8B, especialmente en tareas de conocimiento factual y razonamiento complejo (GPQA 4,36%, MMLU-PRO 22,13%, valores bajos que indican capacidad limitada en dominios cientificos avanzados).
- Limitacion de idioma: el modelo solo declara ingles; el rendimiento en castellano u otros idiomas no esta garantizado ni respaldado por el afinado.
- Contexto de 128K: la ventana efectiva puede degradarse a longitudes muy extensas sin evaluacion especifica; requiere memoria proporcional en el runtime.
- Licencia llama3.1: uso comercial sujeto a la licencia de Llama 3.1 de Meta, con restricciones sobre usuarios con mas de 700 millones de usuarios mensuales activos y requisitos de atribucion; revise los terminos antes de desplegar en produccion.
- Calidad de cuantizacion: Q4_K_M ya introduce perdida medible de calidad; para tareas sensibles se recomienda Q6_K o Q8_0.
- Dependencia del runtime: el formato GGUF limita algunas funciones (por ejemplo, `--jinja` debe activarse explicitamente para que la plantilla ChatML embebida funcione correctamente en llama.cpp).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Dolphin3.0-Llama3.1-8B-GGUF
- Modelo base: https://huggingface.co/dphn/Dolphin3.0-Llama3.1-8B
- Variante iQuants: https://huggingface.co/ggufvault/Dolphin3.0-Llama3.1-8B-i1-GGUF
- Llama 3.1-8B de Meta (linea de ascendencia): https://huggingface.co/meta-llama/Llama-3.1-8B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil de ggufvault: https://huggingface.co/ggufvault

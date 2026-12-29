# ggufvault/LFM2.5-1.2B-Instruct-GGUF

## Resumen

LFM2.5-1.2B-Instruct-GGUF es la version cuantizada en formato GGUF del modelo instructivo LFM2.5-1.2B-Instruct de LiquidAI, publicada por el usuario ggufvault. El modelo base tiene 1.170.340.608 parametros (1,17B) con arquitectura `Lfm2ForCausalLM`, una ventana de contexto maxima de 128.000 tokens y soporte para ocho idiomas (ingles, arabe, chino, frances, aleman, japones, coreano y espanol). La version GGUF permite ejecutar el modelo en local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, incluyendo cuantizaciones estaticas K-Quant en Q8_0, Q6_K, Q5_K_M y Q4_K_M.

El modelo esta orientado a despliegue en el borde (edge) y a entornos con recursos limitados, donde una ventana de 128K tokens en un modelo de menos de 1,2B parametros resulta poco habitual. Los resultados del modelo base publicados por LiquidAI lo situan por delante de Qwen3-1.7B, Granite 4.0-1B, Llama 3.2 1B Instruct y Gemma 3 1B IT en varios benchmarks (GPQA, MMLU-Pro, IFEval, IFBench, Multi-IF, AIME25 y BFCLv3), lo que lo convierte en una opcion relevante para quien busque inferencia local de bajo coste con capacidades conversacionales y de tool calling.

Su relevancia actual radica en la combinacion de tamano reducido, contexto largo, soporte multilingue y disponibilidad en GGUF listo para usar en runtimes locales, con una plantilla de chat ChatML compatible con el ecosistema Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2ForCausalLM (transformer causal basado en la familia LFM2/Liquid) |
| Parametros totales | 1.170.340.608 (1,17B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticas); IQ4_NL, IQ4_XS e IQ3_M disponibles en repositorio separado i1-GGUF |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | other |
| Formato de pesos | GGUF (quantizado desde safetensors del modelo base) |

## Arquitectura y entrenamiento

El modelo base pertenece a la linea LFM2.5 de LiquidAI y se define en los metadatos como `Lfm2ForCausalLM`, un transformer causal denso de 1,17B parametros. La cuantizacion GGUF se ha realizado con llama.cpp mediante conversion estatica K-Quant, generando variantes Q8_0, Q6_K, Q5_K_M y Q4_K_M. La plantilla de chat embebida en el GGUF es ChatML (estilo Qwen), con soporte de modo thinking y de llamadas a herramientas mediante bloques `<tool_call>`; la informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF, DPO u otras tecnicas de alineacion.

El proceso de cuantizacion de ggufvault uso el corpus de calibracion `bartowski_v6`, descrito como GGUFVault v6 Hybrid (Chat + Tool + Code + CoT), compuesto por la calibracion de Bartowski (`calibration_datav5.txt`), `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla busca que los cuantizados conserven rendimiento en chat multi-turno, function calling, razonamiento matematico y codigo. Los tokens de fin de secuencia son `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generacion de texto conversacional en ingles, arabe, chino, frances, aleman, japones, coreano y espanol.
- Razonamiento y matematicas, evaluado en AIME25 y GPQA con el modelo base.
- Codigo, con corpus de calibracion que incluye instrucciones de codigo Python.
- Instrucciones complejas e instrucciones multi-turno (IFEval, IFBench, Multi-IF).
- Tool calling y function calling con formato JSON en bloques `<tool_call>` y plantilla de chat ChatML.
- Razonamiento multi-paso y soporte de modo thinking mediante la plantilla de chat, con etiquetas think.
- Contexto largo de hasta 128.000 tokens para documentos extensos y conversaciones largas.
- Integracion con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente conversacional local: el modelo gestiona dialogos multi-turno con una ventana de 128.000 tokens, adecuado para aplicaciones de escritorio o dispositivos con GPU de gama media.
- Atencion al cliente en entornos con recursos limitados: su pestana de contextos largos permite adjuntar historiales extensos y bases de conocimiento sin perder coherencia.
- Generacion de codigo con tool calling: soporta function calling y puede integrarse en pipelines locales de autocompletado o revision de codigo mediante llama.cpp u Ollama.
- Agentes paso a paso: el formato `<tool_call>` y la compatibilidad con ChatML permiten orquestar llamadas a herramientas en flujos de agentes.
- Procesamiento de documentos en varios idiomas: al soportar ocho idiomas, puede resumir, traducir o extraer informacion de documentos en ingles, espanol, frances, aleman, chino, arabe, japones y coreano.
- Asistente de razonamiento matematico: con un contexto largo y resultados de referencia en AIME25 y GSM8K via calibracion, puede abordar problemas paso a paso en local.
- Despliegue embebido en aplicaciones de escritorio: las cuantizaciones Q4_K_M y Q5_K_M caben en portatiles y mini-PC, permitiendo asistentes sin conexion con Ollama o LM Studio.
- Prototipado en investigacion de agentes: por su bajo coste de inferencia y su compatibilidad con plantillas ChatML, sirve para evaluar arquitecturas de agentes antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados por LiquidAI para el modelo base LFM2.5-1.2B-Instruct (referencia antes de cuantizar), copiados de su model card:

| Modelo | GPQA | MMLU-Pro | IFEval | IFBench | Multi-IF | AIME25 | BFCLv3 |
|---|---|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct | 38,89 | 44,35 | 86,23 | 47,33 | 60,98 | 14,00 | 49,12 |
| Qwen3-1.7B (instruct) | 34,85 | 42,91 | 73,68 | 21,33 | 56,48 | 9,33 | 46,30 |
| Granite 4.0-1B | 24,24 | 33,53 | 79,61 | 21,00 | 43,65 | 3,33 | 52,43 |
| Llama 3.2 1B Instruct | 16,57 | 20,80 | 52,37 | 15,93 | 30,16 | 0,33 | 21,44 |
| Gemma 3 1B IT | 24,24 | 14,04 | 63,25 | 20,47 | 44,31 | 1,00 | 16,64 |

No se han publicado resultados de benchmarks especificos para los archivos GGUF cuantizados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB en Q8_0, 1,2 GB en Q6_K, 1,0 GB en Q5_K_M y 0,9 GB en Q4_K_M; el repositorio ocupa 3,9 GB por contener todas las variantes.
- GPU recomendadas: cualquier GPU de consumo de gama media (RTX 3060, RTX 4060, RTX 4090) ejecuta el modelo con holgura; en entornos de servidor son validas A10, L4, A100 o H100, aunque especialmente indicado para GPUs con menos de 8 GB.
- Cabe en GPU de consumo: si, y tambien en portatiles con GPU integrada y en CPU sola en las cuantizaciones Q4_K_M y Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; tambien puede usar la libreria `transformers` con los pesos originales del modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad GGUF | Rendimiento destacado segun datos disponibles |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct | 1,17B | 128.000 | other | si (este repositorio) | GPQA 38,89; MMLU-Pro 44,35; IFEval 86,23 |
| Qwen3-1.7B (instruct) | 1,7B | no disponible | no disponible | no disponible | GPQA 34,85; IFEval 73,68 |
| Granite 4.0-1B | 1B | no disponible | no disponible | no disponible | IFEval 79,61; BFCLv3 52,43 |
| Llama 3.2 1B Instruct | 1B | no disponible | no disponible | no disponible | GPQA 16,57; IFEval 52,37 |
| Gemma 3 1B IT | 1B | no disponible | no disponible | no disponible | IFEval 63,25; MMLU-Pro 14,04 |

La comparativa de rendimiento se limita a los benchmarks publicados por LiquidAI para el modelo base; los datos de contexto, licencia y versiones GGUF de los modelos de referencia no estan detallados en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al tratarse de un modelo entrenado por LiquidAI no se documentan sesgos especificos en la tarjeta.
- Riesgo de alucinacion: inherente a los modelos de 1,17B parametros; los scores en MMLU-Pro (44,35) y AIME25 (14,00) indican que el razonamiento complejo sigue siendo limitado en tareas dificiles.
- Limitaciones de idioma: se declaran ocho idiomas, pero no se detalla la calidad por idioma; el rendimiento en idiomas de menor representacion (arabe, coreano, japones) puede ser inferior al dela ingles.
- Restricciones de licencia: la licencia es `other`; es obligatorio revisar los terminos del modelo base LiquidAI/LFM2.5-1.2B-Instruct antes de usar comercialmente, ya que GGUF se distribuye solo como requantizacion.
- Caveat de produccion: los benchmarks mostrados corresponden al modelo base sin cuantizar; las cuantizaciones Q4_K_M y Q5_K_M pueden introducir degradacion no medida en tareas de razonamiento o tool calling.
- La plantilla de chat y el tokenizador provienen del modelo base; cambios en ellos pueden alterar el comportamiento del tool calling.
- El creador del repositorio es ggufvault, un tercero, no el autor original del modelo; la procedencia y verificabilidad de los cuantizados deben validarse.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/LFM2.5-1.2B-Instruct-GGUF
- Modelo base en Hugging Face: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Modelo base upstream: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Base
- Repositorio i1-GGUF con cuantizaciones iQuant: https://huggingface.co/ggufvault/LFM2.5-1.2B-Instruct-i1-GGUF
- Organizacion ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp

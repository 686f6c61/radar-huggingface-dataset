# ggufvault/MiniCPM5-15B-A2.5B-SFT-i1-GGUF

## Resumen

MiniCPM5-15B-A2.5B-SFT-i1-GGUF es una coleccion de pesos cuantizados en formato GGUF del modelo openbmb/MiniCPM5-15B-A2.5B-SFT, publicada por ggufvault con cuantizacion IQ4_NL ponderada mediante matriz de importancia (imatrix). El modelo original es un transformer disperso (MoE) de la familia MiniCPM5 de OpenBMB, con 15.002.556.640 parametros totales y una arquitectura denominada MiniCPM5MoEForCausalLM, orientada a generacion de texto conversacional, tool calling y contexto largo.

Su relevancia practica reside en que permite ejecutar un modelo MoE de 15B en equipos locales mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI, sin necesidad de infraestructura de servidor dedicada. La ventana de contexto declarada alcanza 524.288 tokens, lo que lo situa en la gama de modelos de contexto extendido con despliegue en el borde (edge-ai).

La ficha describe el repositorio cuantizado; el modelo base mantiene licencia Apache 2.0 y soporte de los idiomas ingles y chino. La cuantizacion emplea un corpus de calibracion mixto (chat multi-turno, llamadas a herramientas, matematicas con cadena de razonamiento y codigo) con 40 fragmentos de 512 tokens, aproximadamente 20.480 tokens de calibracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM5MoEForCausalLM (minicpm5_moe), transformer disperso (MoE) |
| Parametros totales | 15.002.556.640 (15,00B) |
| Parametros activos | 2,5B (segun el identificador A2.5B del modelo; no se detalla el reparto por capa) |
| Longitud de contexto | 524.288 tokens |
| Tipos de cuantizacion | IQ4_NL con imatrix (corpus bartowski_v6, 40 chunks); cuantizacion de un solo nivel en este repositorio |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); plantilla de chat ChatML embebida en tokenizer.chat_template |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 15,00B de parametros totales y aproximadamente 2,5B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. La arquitectura se identifica en el repositorio como MiniCPM5MoEForCausalLM, con plantilla de chat compatible con ChatML y preparada para modo de razonamiento (etiquetas think), segun la model card. El modelo base es una variante SFT (supervised fine-tuning) de MiniCPM5.

Los datos de entrenamiento declarados en la model card del modelo base son openbmb/Ultra-FineWeb, openbmb/UltraX-Preview, openbmb/Ultra-FineWeb-L3, openbmb/UltraData-Math, openbmb/UltraData-Code y openbmb/UltraData-SFT-2605. No se especifica el numero total de tokens de entrenamiento, la composicion porcentual del dataset ni si se aplicaron etapas de RLHF o DPO. La cuantizacion IQ4_NL de ggufvault utiliza una matriz de importancia calculada sobre un corpus hibrido (Bartowski calibration_datav5, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca) con 40 chunks de 512 tokens y una restriccion de tensor (kaggle_27b_q8).

## Capacidades

- Generacion de texto conversacional multi-turno con formato ChatML.
- Razonamiento en modo thinking (plantilla preparada, etiquetas think).
- Tool calling y function calling mediante bloques XML function y tool_call.
- Soporte de razonamiento multi-paso con cadenas de tool_response.
- Contexto largo de hasta 524.288 tokens para documentos extensos.
- Capacidades matematicas basicas y de codigo, segun los datasets UltraData-Math y UltraData-Code.
- Multilingue limitado a ingles y chino.
- Despliegue en entornos de borde (on-device, edge-ai) gracias al formato GGUF y a la cuantizacion IQ4_NL.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible) y con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Atencion al cliente automatizada en local: el modelo gestiona conversaciones multi-turno con hasta 524.288 tokens de contexto, lo que permite mantener el historial completo de una incidencia larga sin truncar; el despliegue con Ollama evita enviar datos a terceros.
- Agentes locales con tool calling: mediante la plantilla XML embedded, un agente puede invocar funciones (consulta a bases de datos, lectura de ficheros) y encadenar varias llamadas usando tool_response en un flujo multi-paso.
- Asistente de codigo en el IDE: el modelo puede integrarse en pipelines de CI/CD o en extensiones de editor donde llama.cpp expone un endpoint local compatible con la API de chat, reduciendo la latencia frente a modelos remotos.
- Analisis de documentos extensos: la ventana de 512K tokens es adecuada para resumen y preguntas sobre informes, expedientes o logs largos en una sola pasada, sin necesidad de chunking con recuperacion.
- Entornos sin conexion o con requisitos de privacidad: el formato GGUF permite ejecutar el modelo en portatiles o estaciones de trabajo sin GPU dedicada, lo que encaja en uso industrial o sanitario con datos sensibles.
- Prototipado de agentes de investigacion: el razonamiento en modo thinking y la cadena de herramientas permiten construir asistentes academicos que consulten fuentes y sinteticen respuestas, monitorizando el consumo de VRAM segun la cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio cuantizado no incluye metricas (MMLU, HumanEval, GSM8K, etc.) ni comparaciones con otros modelos; unicamente documenta el corpus de calibracion y el metodo de cuantizacion.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 8,9 GB; con cuantizacion IQ4_NL y 15,00B de parametros, la inferencia tipica requiere entre 9 y 11 GB de VRAM, dependiendo de la longitud de contexto y del offload.
- GPU recomendadas: RTX 3090, RTX 4090, RTX A5000 o superiores para inference comoda; A100/H100 si se requiere contexto completo de 524.288 tokens, dado el coste del KV cache.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas (RTX 4070 Ti, 4080, 4090); con 8 GB puede ejecutarse parcialmente con offload de capas a CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio lleva plantilla de chat embebida y generation_config con temperature=1.0 y top_p=0.95.
- Latencia y throughput: no disponibles en la informacion proporcionada. Con 2,5B de parametros activos y cuantizacion IQ4_NL, se espera un throughput alto en GPU modernas, pero no hay medidas publicadas.
- Almacenamiento: 8,9 GB de disco para el repositorio completo.

## Comparativa con modelos similares

No se dispone de datos de rendimiento publicados para este repositorio que permitan una comparacion cuantitativa fiable. A nivel estructural, las alternativas mas cercanas por categoria (MoE de ~15B en GGUF) son:

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-SFT (i1-GGUF) | 15,00B | ~2,5B | 524.288 | Apache 2.0 | Hugging Face, GGUF (llama.cpp, Ollama) |
| Qwen3-30B-A3B (GGUF comunitario) | ~30B | ~3B | 32.768 (ampliable) | Apache 2.0 | Hugging Face, GGUF |
| Mixtral-8x7B-Instruct (GGUF comunitario) | ~46,7B | ~12,9B | 32.768 | Apache 2.0 | Hugging Face, GGUF |
| Mistral-Small (denso, GGUF comunitario) | ~24B | 24B | 32.000 | Apache 2.0 | Hugging Face, GGUF |

La comparacion se limita a parametros, contexto y licencia; no hay datos de benchmark de este repositorio para contrastar calidad. Las cifras de los modelos alternativos corresponden a sus fichas conocidas y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no se declara multilingue general y el rendimiento en castellano no esta verificado.
- El modelo es una variante SFT; no se documenta RLHF ni DPO, por lo que puede presentar menor alineacion que modelos con post-entrenamiento adicional.
- Riesgo de alucinacion inherente a modelos de 15B; las salidas deben validarse, especialmente en tool calling y matematicas.
- La cuantizacion IQ4_NL introduce perdida de precision frente a pesos originales en bf16; para aplicaciones sensibles conviene evaluar una variante de mayor bit-depth.
- La ventana de 524.288 tokens es la maxima declarada, pero no se documenta el rendimiento real (perdida de calidad) a esa longitud; el KV cache consume VRAM adicional proporcional al contexto.
- La plantilla de chat usa XML function y tool_call; el formato esperado por el runtime debe respetarse para evitar respuestas malformadas.
- Licencia Apache 2.0 del modelo base: uso comercial permitido con atribucion; revisar los terminos de los datasets de entrenamiento si se redistribuye el modelo.
- El repositorio cuantizado no tiene descargas ni likes registrados en el momento de la consulta, y no incluye resultados de evaluacion propios.

## Enlaces

- Hugging Face (repositorio cuantizado): https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-SFT-i1-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-SFT
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Corpus de calibracion (imatrix): https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-SFT-i1-GGUF/resolve/main/imatrix.dat
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets de entrenamiento del modelo base: https://huggingface.co/openbmb/Ultra-FineWeb, https://huggingface.co/openbmb/UltraX-Preview, https://huggingface.co/openbmb/Ultra-FineWeb-L3, https://huggingface.co/openbmb/UltraData-Math, https://huggingface.co/openbmb/UltraData-Code, https://huggingface.co/openbmb/UltraData-SFT-2605

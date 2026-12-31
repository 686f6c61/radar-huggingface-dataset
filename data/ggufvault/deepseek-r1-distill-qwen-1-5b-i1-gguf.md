# ggufvault/DeepSeek-R1-Distill-Qwen-1.5B-i1-GGUF

## Resumen

DeepSeek-R1-Distill-Qwen-1.5B-i1-GGUF es un repositorio de pesos cuantizados en formato GGUF del modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un modelo de 1,78 mil millones de parametros derivado del proceso de destilacion de razonamiento de DeepSeek-R1 sobre la base Qwen2. La cuantizacion la publica ggufvault el 21 de diciembre de 2026, con actualizacion el 29 de diciembre de 2026, y se ofrece en tres variantes de cuantizacion no lineal con matriz de importancia (imatrix): IQ4_NL, IQ4_XS e IQ3_M.

El modelo resuelve el problema de ejecutar un modelo de razonamiento con cadena de pensamiento (chain-of-thought) en hardware local, incluidos equipos de consumo, usando llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Su relevancia inmediata esta en que el modelo base tiene 1,78B de parametros, una ventana de contexto declarada de 131.072 tokens y una licencia MIT, lo que facilita su uso tanto en investigacion como en prototipos comerciales sin las restricciones habituales de los modelos de razonamiento de mayor escala.

El repo ocupa 3,5 GB y acumula 4.770 descargas con 0 likes en el momento de redactar esta ficha. Los pesos usan la arquitectura Qwen2ForCausalLM y la plantilla de chat ChatML heredada del modelo original, preparada para las etiquetas think propias del modelo de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (decoder-only transformer) |
| Parametros totales | 1.777.088.000 (1,78B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (imatrix, con proteccion Q8_0 en tensores de salida y embedding) |
| Idiomas soportados | no disponible en los metadatos del repo (el modelo base se presenta como multilingue, con evaluaciones en ingles y chino) |
| Licencia | MIT |
| Formato de pesos | GGUF (quantized, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo cuantizado conserva la arquitectura Qwen2ForCausalLM del modelo base DeepSeek-R1-Distill-Qwen-1.5B: un transformer decoder-only de 1,78B de parametros, con una ventana de contexto declarada de 131.072 tokens y una plantilla de chat ChatML de 2.090 caracteres, lista para `--jinja` y compatible con plantillas de razonamiento (etiquetas think). La cuantizacion se ha realizado con llama.cpp en formato GGUF, aplicando cuantizacion no lineal de la familia IQ con matriz de importancia (imatrix) y proteccion en Q8_0 de los tensores de embedding y de salida, como recoge el perfil `sota_protect` del repositorio.

El calibrado de la imatrix se ha hecho con el corpus `bartowski_v6` (GGUFVault v6 Hybrid, con chat, tool, code y CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla estratificada cubre conversacion multiturno, function calling/tool calling, matematicas con cadena de pensamiento y fragmentos de codigo. No se han detallado en la informacion disponible el numero de tokens de entrenamiento del modelo base ni el detalle de si hubo RLHF o DPO en su destilacion. Los valores de muestreo por defecto del modelo original son temperature=0.6 y top_p=0.95, segun `generation_config.json`.

## Capacidades

- Generacion de texto y razonamiento con cadena de pensamiento (las etiquetas think del modelo heredado permiten respuesta razonada y respuesta final diferenciadas).
- Resolucion de matematicas y problemas que requieren multietapa de razonamiento, con datos de referencia del modelo base en AIME 2024, MATH-500 y CNMO 2024.
- Generacion y explicacion de codigo, con datos de referencia en LiveCodeBench y Codeforces reportados para el modelo base.
- Conversacion multiturno con plantilla ChatML, lista para usarse en herramientas de destino tipo Ollama, LM Studio y Open WebUI.
- Capacidad multilingue: el modelo base tiene evaluaciones en ingles y chino (MMLU, CLUEWSC, C-Eval, C-SimpleQA), aunque la lista exacta de idiomas soportados no esta disponible en los metadatos del repo.
- Uso en pipelines de inferencia locales con llama.cpp, que es el runtime de referencia de los ficheros GGUF publicados.

## Casos de uso

- **Razonamiento local en portatil o mini-PC**: ejecutar el modelo con una cuantizacion IQ4_XS o IQ3_M para tareas de resolucion de problemas y matematicas paso a paso, aprovechando que un modelo de 1,78B en GGUF cabe en los 8-16 GB de RAM/VRAM de un equipo de consumo mediante llama.cpp u Ollama.
- **Asistente de codigo de bajo coste en CI/CD**: usar el modelo como generador de explicaciones, revisiones o pruebas unitarias simples en un pipeline de integracion continua, porque la cuantizacion IQ4_NL protege los tensores de embedding y salida en Q8_0, lo que reduce el impacto de la cuantizacion en tareas de generacion de codigo.
- **Prototipos de razonamiento sobre documentos largos**: emplear la ventana declarada de 131.072 tokens para resumir o hacer preguntas sobre ficheros tecnicos extensos, con el muestreo recomendado (temperature=0.6, top_p=0.95) para mantener la coherencia en cadenas de pensamiento largas.
- **Chatbot de atencion al cliente o asistente personal en local**: desplegar la variante IQ3_M en Ollama o LM Studio con plantilla ChatML para conversaciones multiturno sin enviar datos a la nube, lo que resulta atractivo en entornos con requisitos de privacidad.
- **Generacion de razonamiento sintetico para destilacion de otros modelos**: usar el modelo en modo chain-of-thought para producir trazas de razonamiento etiquetadas con las etiquetas think que luego se filtran para entrenar modelos mas pequenos o para evaluar la calidad de un dataset.
- **Aprendizaje y pruebas de cuantizacion**: comparar el comportamiento de IQ4_NL, IQ4_XS e IQ3_M en un mismo caso de uso (por ejemplo, GSM8K o generacion de codigo) y medir la perdida de calidad frente al modelo original de 1,78B en fp16/bf16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks especificos de las cuantizaciones en la informacion disponible. La model card reproduce una tabla comparativa del modelo base (pre-cuantizacion) junto a Claude-3.5-Sonnet-1022, GPT-4o 0513, DeepSeek V3, o1-mini, o1-1217 y DeepSeek R1; esa tabla no incluye a DeepSeek-R1-Distill-Qwen-1.5B, por lo que no sirve para evaluar el modelo de 1,78B. La segunda tabla de la model card esta truncada y no contiene valores del modelo base. En consecuencia, los datos de referencia disponibles para el base model en la documentacion citada son los de la fila de DeepSeek R1 (MMLU 90,8, LiveCodeBench 65,9, AIME 2024 79,8, MATH-500 97,3, Codeforces 2029), que corresponden a un modelo MoE de 671B y no son comparables con esta destilacion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial en el repo. Como referencia orientativa por tamano, una cuantizacion de ~2 bits (IQ3_M en un modelo de 1,78B) ronda 1 GB de pesos, mientras que IQ4_NL puede rondar 1,1-1,2 GB y el repo total ocupa 3,5 GB con los tres ficheros; no se han publicado cifras verificadas de RAM/VRAM por variante.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano de pesos, cualquier GPU con 4 GB o mas deberia poder cargar IQ4_NL/IQ3_M en llama.cpp.
- Cabe en GPU de consumo: si, previsiblemente en GPUs tipo RTX 3060, RTX 4060, RTX 4090 o equipos Apple Silicon, al tratarse de un modelo de 1,78B cuantizado; no hay valores de rendimiento confirmados.
- Opciones de despliegue: llama.cpp como runtime de referencia, Ollama, LM Studio, Jan, Open WebUI (mencionados en la model card) y endpoints compatibles, segun la etiqueta `endpoints_compatible`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-1.5B-i1-GGUF (este repo) | 1,78B | 131.072 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | MIT | Hugging Face, llama.cpp, Ollama, LM Studio |
| ggufvault/DeepSeek-R1-Distill-Qwen-1.5B-GGUF (mismo autor) | 1,78B | 131.072 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | MIT | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B (modelo base) | 1,78B | 131.072 | safetensors / transformers | MIT | Hugging Face |

No se han incluido otros modelos comparables en la informacion proporcionada; las diferencias entre las dos variantes de cuantizacion de ggufvault son el conjunto de cuantizaciones (imatrix IQ frente a K-quants estandar) y el uso de imatrix con proteccion de tensores.

## Limitaciones y advertencias

- Los resultados de benchmarks de la model card corresponden al modelo DeepSeek R1 original de 671B y no al destilado de 1,78B; no deben extrapolarse.
- El repo no publica evaluaciones de las cuantizaciones IQ4_NL, IQ4_XS e IQ3_M, por lo que no hay evidencia del impacto exacto de la cuantizacion en el razonamiento, el codigo o las matematicas.
- La lista de idiomas soportados no esta disponible en los metadatos; el modelo base tiene evaluacion en ingles y chino, lo cual no garantiza un rendimiento adecuado en castellano.
- Los modelos de razonamiento con etiquetas think pueden generar cadenas de pensamiento extensas que consumen tokens; el muestreo recomendado (temperature=0.6, top_p=0.95) es distinto del habitual en modelos de chat.
- Es un modelo pequeno (1,78B): la probabilidad de alucinacion y de errores factuales es mayor que en los modelos grandes, especialmente en preguntas de conocimiento abierto (el modelo base no tiene evaluaciones detalladas en la tabla del repo).
- La cuantizacion con `sota_protect` protege embedding y salida, pero las capas intermedias siguen cuantizadas de forma agresiva; las variantes IQ3_M son las que mas sacrifican precision.
- Licencia MIT declarada en el repo y en el modelo base: no se recogen restricciones adicionales, aunque conviene revisar los terminos del modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B antes de un despliegue comercial.
- La plantilla de chat es ChatML heredada de Qwen/DeepSeek; usar plantillas distintas puede degradar el formato de la respuesta y las etiquetas think.

## Enlaces

- Repositorio GGUF (este modelo): https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-1.5B-i1-GGUF
- Variante K-quants del mismo autor: https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-1.5B-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Pagina del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp

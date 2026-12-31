# ggufvault/Relic-Y2K-20B-Chat-GGUF

## Resumen

Relic-Y2K-20B-Chat-GGUF es la version cuantizada en formato GGUF del modelo GeneralReasoning/Relic-Y2K-20B-Chat, un modelo de lenguaje conversacional de 20.360 millones de parametros especializado en razonamiento historico y forecasting "point-in-time" orientado al cambio de milenio (Y2K). La cuantizacion la ha realizado el usuario ggufvault usando llama.cpp y esta pensada para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base emplea una arquitectura propia denominada Y2kSwaForCausalLM, derivada de la familia Qwen3, con una ventana de contexto maxima de 131.072 tokens. Se distribuye bajo licencia Apache 2.0 y esta orientado exclusivamente al idioma ingles. El repositorio ofrece cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) calibradas con un corpus hibrido que combina chat multi-turno, tool calling, razonamiento matematico y codigo.

Su relevancia actual radica en que permite ejecutar un modelo de 20B con contexto de 128K en hardware de consumo, algo poco habitual en modelos de este tamano, y en su enfoque especifico para tareas de reconstruccion historica y prediccion con informacion limitada al momento temporal del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Y2kSwaForCausalLM (familia Qwen3) |
| Parametros totales | 20.356.438.400 (20,36B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 9.666 caracteres, compatible con --jinja |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Calibracion | bartowski_v6 (GGUFVault v6 Hybrid: chat + tool + code + CoT) |
| Tamano del repositorio | 58,0 GB |

## Arquitectura y entrenamiento

La arquitectura es Y2kSwaForCausalLM, una variante de la familia Qwen3 que, por el nombre, sugiere el uso de atencion con ventana deslizante (sliding window attention), aunque la model card no detalla la configuracion exacta de capas, cabezas ni mecanismo de atencion. El modelo cuenta con 20,36B de parametros y soporta 131.072 tokens de contexto, lo que lo situa en la categoria de modelos de contexto largo de tamano medio.

No se dispone de informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La model card si documenta la plantilla de chat de entrenamiento ("chat-y2k" o Lightcone-2000), que incluye bloques de razonamiento con etiquetas think, secciones XML de herramientas al estilo de Qwen3-Coder y un formato XML para las llamadas a funciones y sus resultados. La cuantizacion se ha realizado con llama.cpp mediante conversion estatica K-Quant, calibrada sobre un corpus hibrido que combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento explicito mediante bloques think (modo thinking), con parser de razonamiento compatible con Qwen3.
- Tool calling y function calling en formato XML (etiquetas tool_call, function, parameter).
- Soporte de agentes y razonamiento multi-paso, con resultados de herramientas devueltos como bloques tool_response.
- Razonamiento matematico (el corpus de calibracion incluye GSM8K).
- Generacion de codigo (corpus de calibracion con instrucciones de Python).
- Contexto largo de hasta 128K tokens.
- Capacidad especializada en reconstruccion historica y forecasting point-in-time (segun los tags relic, point-in-time, historical, y2k, forecasting).
- Multilingue: limitado al ingles.

## Casos de uso

- Analisis historico con informacion limitada: el modelo puede responder preguntas sobre eventos y tecnologia del entorno del ano 2000 restringiendo el conocimiento al momento temporal del modelo, util para simulaciones y estudios retrospectivos.
- Forecasting point-in-time: para tareas de prediccion donde se requiere que el modelo no utilice informacion posterior a una fecha determinada, evitando fugas de datos en evaluaciones retrospectivas.
- Asistentes conversacionales locales: despliegue en Ollama o LM Studio para chat multi-turno en ingles con contexto de hasta 128K tokens, sin dependencia de la nube.
- Agentes con tool calling: integracion en pipelines que requieren llamadas a funciones en formato XML, con soporte de razonamiento previo a la llamada.
- Generacion de codigo asistida: el corpus de calibracion incluye instrucciones de Python y el modelo soporta tool calling, adecuado para asistentes de programacion en local.
- Razonamiento matematico paso a paso: con modo thinking activado, el modelo puede resolver problemas aritmeticos con cadena de pensamiento explicita.
- Evaluacion de modelos en entornos aislados: al ser GGUF y Apache 2.0, es adecuado para entornos sin conexion o con requisitos de privacidad estrictos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (20,36B de parametros): aproximadamente 22 GB en Q8_0, 17 GB en Q6_K, 14-15 GB en Q5_K_M y 12-13 GB en Q4_K_M, mas overhead de contexto KV cache (que crece con los 128K tokens de ventana).
- GPU recomendadas: A100 40/80GB, H100, RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; para Q8_0 se recomienda A100 o H100.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q4_K_M o Q5_K_M y contexto moderado; en GPUs de 16 GB solo con cuantizaciones mas agresivas (iQuant IQ3_M/IQ4_XS del repositorio i1).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio tambien indica compatibilidad con endpoints.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Relic-Y2K-20B-Chat-GGUF | 20,36B | 131.072 | Apache 2.0 | GGUF | Especializado en Y2K/point-in-time, solo ingles |
| Qwen3-14B | 14B | 128K (segun familia Qwen3) | Apache 2.0 | safetensors/GGUF | Familia base de la arquitectura, multilingue |
| Qwen3-32B | 32B | 128K (segun familia Qwen3) | Apache 2.0 | safetensors/GGUF | Mayor tamano, mayor coste de VRAM |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de fidelidad.
- El enfoque point-in-time puede limitar la utilidad para preguntas sobre eventos posteriores al corte temporal del modelo.
- La arquitectura Y2kSwaForCausalLM es custom_code, lo que puede requerir versiones especificas de transformers o llama.cpp para cargar el modelo base.
- La cuantizacion estatica K-Quant introduce perdida de precision frente al modelo base en safetensors; se recomienda validar en la tarea concreta.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base debe verificarse por separado.
- El contexto de 128K implica un consumo elevado de KV cache; en GPUs de consumo habra que reducir la ventana efectiva.
- El repositorio tiene 0 likes y 2.835 descargas en el momento de la consulta, lo que indica una adopcion limitada y poca validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Relic-Y2K-20B-Chat-GGUF
- Modelo base: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat
- Variantes iQuant: https://huggingface.co/ggufvault/Relic-Y2K-20B-Chat-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp

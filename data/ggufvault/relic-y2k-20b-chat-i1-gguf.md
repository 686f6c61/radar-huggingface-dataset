# ggufvault/Relic-Y2K-20B-Chat-i1-GGUF

## Resumen
Relic-Y2K-20B-Chat-i1-GGUF es la edición cuantizada del modelo Relic-Y2K-20B-Chat desarrollado por GeneralReasoning, empaquetada en formato GGUF por ggufvault. Se trata de un modelo de lenguaje de tipo causal con 20.356 millones de parámetros, etiquetado como "point-in-time" y orientado a tareas de previsión y análisis histórico, con un enfoque conversacional ("chat").

El modelo está diseñado para desplegarse localmente mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Emplea quantización ponderada por matriz de importancia (imatrix), con variantes IQ4_NL, IQ4_XS e IQ3_M, lo que reduce la huella de memoria manteniendo la degradación de calidad controlada gracias a un corpus de calibración multi-dominio (chat, herramientas, código y razonamiento matemático).

Su relevancia actual reside en la ventana de contexto de 131.072 tokens, el formato de chat ChatML compatible con modo de razonamiento ("thinking-ready") y la licencia Apache 2.0, que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Y2kSwaForCausalLM (familia qwen3) |
| Parametros totales | 20.356.438.400 (20,36B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (imatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M disponibles en repo separado |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado; base en pesos completos de GeneralReasoning/Relic-Y2K-20B-Chat) |

## Arquitectura y entrenamiento
La arquitectura es Y2kSwaForCausalLM, un transformador causal de 20,36B parámetros asociado a la familia qwen3. No se dispone de detalle público sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

La edición i1-GGUF se cuantizó con la técnica de matriz de importancia (imatrix) usando un corpus de calibración denominado bartowski_v6 (GGUFVault v6 Hybrid), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Esta combinación estratifica chat multi-turno, llamada a funciones/herramientas, razonamiento matemático en cadena y fragmentos de código. El fichero imatrix.dat se incluye en el repositorio para reproducir la cuantización. La plantilla de chat es ChatML estilo Qwen ("thinking-ready") y admite el modo jinja (--jinja) con tokens de parada `<|im_end|>` y `<|im_start|>`.

## Capacidades
- Generación de texto conversacional multi-turno en inglés.
- Razonamiento con modo "thinking" (etiquetas think), aunque el modelo genera su propio bloque de razonamiento sin forzarlo.
- Soporte de tool calling y function calling mediante el formato XML empleado por Qwen3-Coder (`<tool_call>`, `<function=NAME>`, `<parameter=K>`).
- Soporte de agentes y razonamiento en varios pasos: la plantilla espera una secuencia de turnos `tool_response` agrupados.
- Capacidades de previsión y análisis "point-in-time" o histórico según las etiquetas del modelo (relic, historical, y2k, forecasting).
- Contexto largo de 128K tokens, útil para documentos extensos, registros históricos y conversaciones prolongadas.
- Compatible con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso
- Atención al cliente automatizada en inglés: la ventana de 128K tokens permite mantener conversaciones largas con historial completo sin truncar, y el formato ChatML con tool calling facilita consultar sistemas internos (pedidos, tickets) durante el diálogo.
- Análisis de documentos históricos o registros "point-in-time": el modelo puede ingerir grandes volúmenes de texto y hacer preguntas comparativas o de evolución temporal, aprovechando su orientación a forecasting.
- Asistentes de código con herramientas: gracias al soporte de function calling en XML y a una calibración que incluye instrucciones de Python, puede usarse como componente de un IDE asistido por agentes que ejecutan funciones (linting, ejecución de tests, búsqueda de símbolos).
- Generación de informes financieros o de mercado con datos históricos: integrar datos tabulares en el prompt como texto y pedir resúmenes con series temporales en inglés.
- Despliegue local en estaciones de trabajo para equipos con requisitos de privacidad: la cuantización IQ4_XS permite ejecutar el modelo en GPUs de consumo alto o en CPU con llama.cpp sin salida de datos a la nube.
- Chatbots embebidos en Ollama dentro de pipelines de investigación: uso típico en laboratorios que exploran modelos conversacionales con ventanas largas sin infraestructura cloud.
- Bases de conocimiento conversacionales de tipo RAG con contexto largo: inyectar múltiples fragmentos recuperados en un único prompt y obtener respuestas razonadas con citas internas en la conversación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en IQ4_XS/IQ4_NL: aproximadamente 12-14 GB para pesos, más overhead de contexto KV; con 128K tokens de contexto el overhead crece significativamente (puede superar los 10-15 GB adicionales según batch y configuración).
- IQ3_M reduce la huella a aproximadamente 9-11 GB de pesos, adecuado para GPUs de 12 GB si se limita el contexto efectivo.
- GPU recomendadas: A100 40/80 GB, H100 80 GB y, en consumo, RTX 4090 (24 GB) o RTX 4080/4070 Ti Super (16 GB) para cuantizaciones IQ4 con contexto reducido.
- Cabe en GPUs de consumo como RTX 4090 (24 GB) con IQ4 y contexto medio; IQ3_M es la opción viable para 12 GB. En CPU con llama.cpp es posible si se acepta latencia alta.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; la model card no menciona vLLM ni TGI para esta variante GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Relic-Y2K-20B-Chat (i1-GGUF) | 20,36B | 131.072 | Apache 2.0 | GGUF (este repo) |
| Relic-Y2K-20B-Chat-GGUF (K-quants) | 20,36B | 131.072 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en repo separado |
| GeneralReasoning/Relic-Y2K-20B-Chat (base) | 20,36B | 131.072 | Apache 2.0 | Pesos completos |
| Modelos Qwen3 de ~20B | no disponible | hasta 128K (según variante) | según modelo | disponibilidad pública |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias
- Solo inglés: no se ha entrenado ni validado para castellano ni otros idiomas.
- Riesgo de alucinación inherente a modelos generativos, agravado en tareas de forecasting o históricas si los datos de entrada están incompletos.
- El modo razonamiento depende de la plantilla jinja; si el servidor no usa --jinja o no emplea un parser de razonamiento (por ejemplo, uno compatible con qwen3), las etiquetas think pueden aparecer en la salida o bloquear la respuesta.
- La cuantización IQ3_M degrada calidad de forma apreciable frente a IQ4 o a los pesos originales; no recomendada para pipelines sensibles a la precisión.
- A 128K tokens de contexto, el consumo de VRAM del KV cache puede exceder la capacidad de GPUs de consumo; conviene limitar la longitud efectiva.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base puede arrastrar obligaciones adicionales si su licencia original difiere; verifíquese en el repositorio de GeneralReasoning/Relic-Y2K-20B-Chat.
- La calibración se realizó sobre un corpus mixto que puede sesgar ligeramente la distribución de precisión hacia inglés conversacional y código.
- Sin likes y con descargas moderadas (2.562), el modelo tiene poca validación comunitaria; úsese con evaluación propia antes de producción.

## Enlaces
- Hugging Face (este repositorio): https://huggingface.co/ggufvault/Relic-Y2K-20B-Chat-i1-GGUF
- Modelo base: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat
- Repositorio GGUF con K-quants: https://huggingface.co/ggufvault/Relic-Y2K-20B-Chat-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Fichero de calibración imatrix.dat: https://huggingface.co/ggufvault/Relic-Y2K-20B-Chat-i1-GGUF/resolve/main/imatrix.dat
- llama.cpp: https://github.com/ggml-org/llama.cpp

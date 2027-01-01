# ggufvault/granite-4.2-8b-i1-GGUF

## Resumen
`ggufvault/granite-4.2-8b-i1-GGUF` es una recopilación de cuantizaciones GGUF en formato iMatrix (`IQ4_NL`, `IQ4_XS`) del modelo `ibm-granite/granite-4.2-8b`, publicada por el usuario ggufvault. El modelo base pertenece a la familia Granite 4.2 de IBM y está orientado a generación de texto conversacional con capacidades de razonamiento y llamada a herramientas. Con 8.791.592.960 parámetros (8,79B) y una ventana de contexto de 131.072 tokens, está pensado para despliegue local en entornos con recursos moderados.

La relevancia de esta ficha reside en que permite ejecutar un modelo de 8,79B con contexto de 128K en hardware de consumo mediante cuantizaciones no lineales IQ, manteniendo licencia Apache 2.0 y soporte multilingüe en ocho idiomas (inglés, alemán, español, francés, japonés, portugués, árabe y checo). El repositorio ocupa 10,7 GB e incluye plantilla de chat ChatML compatible con modo de razonamiento y tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer decoder-only) |
| Parametros totales | 8.791.592.960 (8,79B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix, con protección de tensores de salida y embeddings en Q8_0) |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama / LM Studio); repo con librería declarada transformers |

## Arquitectura y entrenamiento
El modelo subyacente es `ibm-granite/granite-4.2-8b`, de arquitectura `GraniteForCausalLM`, un transformer decoder-only de 8,79B parámetros con ventana de contexto de 131.072 tokens. La plantilla de chat es ChatML (compatible con modos de razonamiento y tool calling), con tokens de parada `<|im_end|>` y `<|im_start|>`. Los valores por defecto de muestreo en `generation_config.json` son `temperature=1.0` y `top_p=0.95`.

Esta ficha corresponde a una cuantización, no al entrenamiento del modelo base: no se dispone en la información proporcionada de detalles sobre el corpus de preentrenamiento, número de tokens, composición del dataset ni fases de RLHF/DPO del modelo original. La cuantización se ha realizado con llama.cpp mediante cuantizaciones no lineales IQ con perfil `sota_protect` y corpus de calibración `bartowski_v6` (mezcla de chat multi-turno, llamadas a funciones, código y cadenas de razonamiento: `calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`). Se incluye protección de tensores críticos (salida y embeddings) en Q8_0 para mitigar la pérdida de precisión en cuantizaciones de 4 bits.

## Capacidades
- Generación de texto conversacional multi-turno con ventana de 131.072 tokens.
- Razonamiento en modo thinking mediante plantilla compatible (admite control de esfuerzo de razonamiento y truncado del histórico de razonamiento mediante plantilla Jinja2 embebida en el GGUF).
- Llamada a herramientas y funciones (tool calling) con formato `<tool_call>` en JSON.
- Razonamiento matemático de varios pasos (la calibración incluye cadenas de razonamiento y ejemplos GSM8K).
- Generación de código (calibración con instrucciones de código Python).
- Soporte multilingüe en ocho idiomas: inglés, alemán, español, francés, japonés, portugués, árabe y checo.
- Empaquetado listo para ejecución local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI (`--jinja` listo).

## Casos de uso
- Asistentes de chat local multi-turno: con 131.072 tokens de contexto se pueden mantener conversaciones extensas o procesar documentos largos sin recortar; la cuantización IQ permite ejecutarlo en GPU de consumo.
- Integración con herramientas en flujos de automatización: el soporte de tool calling con `# Tools` y `<tool_call>` permite conectar el modelo a APIs o scripts locales desde llama.cpp u Ollama.
- Generación de código asistida en editor local: la plantilla ChatML y la calibración con código Python permiten usar el modelo en plugins de IDE que hablan con endpoints compatibles (LM Studio, llama.cpp server, Ollama).
- Análisis de documentos multilingües: el modelo cubre ocho idiomas, incluido español, lo que permite extracción y resumen de información en archivos largos por su contexto de 128K.
- Razonamiento con cadena de pasos y verificación: el modo de razonamiento (etiquetas think) y la posibilidad de reducir el esfuerzo de razonamiento en producción permiten ajustar el coste computacional según la tarea.
- Evaluación y prototipado de modelos en investigación: al ser una cuantización IQ4, sirve para comparativas locales de calidad frente a K-quants (`Q4_K_M`, `Q5_K_M`) y para medir degradación de rendimiento con presupuestos estrictos de VRAM.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en cuantización IQ4: aproximadamente entre 4,5 y 6 GB de pesos para `IQ4_XS` (8,79B × ~4 bits + capas de protección Q8_0) más overhead de contexto KV; con contexto muy largo (hasta 131K) el consumo de KV crece de forma significativa y conviene dimensionarlo aparte.
- GPU recomendadas: A100/H100 para producción con contexto largo, L40S o RTX 4090 (24 GB) para cargas altas con contexto extendido, RTX 4060 Ti (16 GB) o similar como mínimo práctico para contexto moderado.
- Cabe en GPU de consumo: RTX 4090, RTX 4080, RTX 4060 Ti 16 GB y GPUs con 8–12 GB en contexto corto/medio.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; también es posible usar los K-quants en `ggufvault/granite-4.2-8b-GGUF` si se prefiere compatibilidad estándar.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán de la GPU y del contexto utilizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/granite-4.2-8b-i1-GGUF (este) | 8,79B | 131.072 | Apache 2.0 | GGUF local (IQ4_NL, IQ4_XS) | Cuantización iMatrix con protección Q8_0 |
| ggufvault/granite-4.2-8b-GGUF | 8,79B | 131.072 | Apache 2.0 | GGUF local (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | K-quants estándar del mismo modelo base |
| ibm-granite/granite-4.2-8b | 8,79B | 131.072 | Apache 2.0 | Pesos originales en el Hub | Modelo base sin cuantizar |

No hay datos de benchmark ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- El repositorio es una cuantización de 4 bits: la pérdida de precisión respecto al modelo original en razonamiento complejo o código sensible no está cuantificada en la información disponible.
- Riesgo de alucinación propio de un modelo de 8,79B en tareas abiertas; conviene verificabilidad externa en producción.
- El modo de razonamiento (etiquetas think) puede aumentar la latencia y el consumo de contexto si no se limita el esfuerzo o se trunca el histórico.
- El contexto de 131.072 tokens no garantiza calidad uniforme en el extremo de la ventana; el consumo de KV crece con la longitud.
- El soporte multilingüe se declara para ocho idiomas, pero no se detalla la calidad por idioma; el español está incluido.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, siempre que se cumplan las atribuciones estándar.
- Prestar atención al fresado de la plantilla Jinja2 embebida: requiere runtimes con soporte `--jinja` (versiones recientes de llama.cpp/Ollama) para tool calling y control de razonamiento.
- El autor de la cuantización es ggufvault, no IBM; la responsabilidad sobre la calidad de la cuantización recae en el publicador.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/granite-4.2-8b-i1-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Lineaje upstream: https://huggingface.co/ibm-granite/granite-4.1-8b-base
- Cuantizaciones K-quant estándar: https://huggingface.co/ggufvault/granite-4.2-8b-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp

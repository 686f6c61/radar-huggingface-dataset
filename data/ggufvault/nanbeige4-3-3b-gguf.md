# ggufvault/Nanbeige4.3-3B-GGUF

## Resumen

Nanbeige4.3-3B es un modelo de lenguaje de 4,17 mil millones de parámetros desarrollado por Nanbeige, distribuido en este repositorio como cuantizaciones GGUF estáticas (K-Quants) generadas por ggufvault con llama.cpp. La arquitectura es `NanbeigeForCausalLM`, un transformer causal con una ventana de contexto máxima de 524.288 tokens, lo que lo sitúa en la categoría de modelos pequeños con contexto muy largo, apto para despliegue local en hardware de consumo.

El modelo está orientado a conversación, razonamiento con etiquetas think y uso de herramientas (tool calling), con plantilla ChatML compatible con Qwen y soporte de `--jinja`. Se publica bajo licencia Apache 2.0 y cubre inglés y chino. Su relevancia actual radica en que permite ejecutar un modelo de ~4B con contexto de 512K en GPU de consumo mediante cuantizaciones Q4_K_M a Q8_0, integrándose en Ollama, LM Studio, llama.cpp y Open WebUI.

Esta ficha describe el repositorio GGUF; los datos de entrenamiento y benchmarks del modelo base no están incluidos en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NanbeigeForCausalLM (transformer causal, `custom_code`) |
| Parametros totales | 4.169.800.704 (~4,17B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 524.288 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticas); variantes iMatrix en repo separado `ggufvault/Nanbeige4.3-3B-i1-GGUF` |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (también safetensors en el modelo base) |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), `--jinja` |
| Tokens de parada / EOS | `<|im_end|>`, `<|im_start|>` |
| Muestreo por defecto | temperature=0.6, top_p=0.95, top_k=20 |
| Tamaño del repositorio | 14,4 GB |
| Modelo base | Nanbeige/Nanbeige4.3-3B (linaje: Nanbeige4.2-3B) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal denominada `NanbeigeForCausalLM`, con 4,17B de parámetros y una ventana de contexto de 524.288 tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

En cuanto al proceso de cuantización de este repositorio, ggufvault emplea conversión estática K-Quant mediante llama.cpp con el corpus de calibración `bartowski_v6` (GGUFVault v6 Hybrid: chat + tool + code + CoT). La mezcla combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con parámetros `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibración). El objetivo declarado es una mezcla estratificada multidominio que cubra conversación multiturno, function/tool calling, razonamiento matemático y fragmentos de código.

La plantilla Jinja2 incrustada en el GGUF gestiona contenido multimodal (imagen, vídeo, audio) devolviendo un aviso de que el modelo no tiene capacidad de entrada multimodal, lo que confirma que se trata de un modelo exclusivamente de texto.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento con modo thinking (la plantilla se describe como "Thinking-Ready").
- Soporte de tool calling / function calling mediante bloques `<tool_call>` en formato XML o JSON, con firmas de herramientas declaradas en `<tools>`.
- Uso en flujos de agentes y razonamiento multi-paso, con instrucciones de sistema específicas para encadenar llamadas a funciones.
- Generación de código, reforzada por la inclusión de instrucciones de código Python en el corpus de calibración.
- Razonamiento matemático de tipo chain-of-thought (GSM8K presente en la calibración).
- Contexto largo de hasta 524.288 tokens para conversaciones o documentos extensos.
- No dispone de capacidades de visión, audio ni otras modalidades de entrada.

## Casos de uso

- Asistente conversacional local multilingüe (inglés/chino): el modelo puede mantener conversaciones multiturno con la plantilla ChatML y una ventana de 512K tokens, ejecutándose en un portátil o estación de trabajo con GPU de consumo mediante Q4_K_M.
- Agente con tool calling: integrado en pipelines que exponen funciones mediante `<tools>` y esperan respuestas en `<tool_call>`, útil para automatizar consultas a APIs, bases de datos o servicios internos.
- Análisis de documentos largos: gracias a los 524.288 tokens de contexto, permite resumir, extraer información o responder preguntas sobre contratos, informes o repositorios de código extensos sin trocear.
- Generación y revisión de código: el modelo ha sido calibrado con instrucciones de código Python y puede asistir en autocompletado, explicación de fragmentos o generación de tests dentro de editores o pipelines de CI/CD.
- Razonamiento matemático asistido: útil para resolver problemas paso a paso con modo thinking, por ejemplo en herramientas educativas o de cálculo simbólico.
- Chatbot de atención al cliente en chino o inglés: el formato ChatML y el soporte de system prompt permiten definir políticas de negocio y mantener historiales largos sin degradación por truncado.
- Despliegue en entornos sin conexión: al distribuirse en GGUF y ejecutarse con llama.cpp u Ollama, encaja en escenarios con requisitos de privacidad o sin acceso a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye la etiqueta `eval-results`, pero no se detallan métricas concretas (MMLU, HumanEval, GSM8K u otras) ni comparaciones numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia (4,17B parámetros, solo pesos): aproximadamente 4,5 GB en Q4_K_M, 5,5 GB en Q5_K_M, 6,5 GB en Q6_K y 8,5 GB en Q8_0, más overhead de contexto KV (que crece con la longitud de contexto; a 512K tokens el coste de KV puede ser significativo y requerir cuantización de caché).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100 para contextos muy largos o despliegues concurrentes.
- Cabe en GPU de consumo: sí, en cualquier GPU con 8 GB o más para Q4_K_M/Q5_K_M; para Q8_0 se recomienda 12 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y servidores compatibles con endpoints (etiqueta `endpoints_compatible`). También puede cargarse con transformers usando `custom_code`.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Nanbeige4.3-3B (este repo, GGUF) | ~4,17B | 524.288 | en, zh | Apache 2.0 | GGUF (Q4_K_M a Q8_0) | Tool calling, modo thinking, ChatML |
| Nanbeige/Nanbeige4.3-3B (base) | ~4,17B | 524.288 | en, zh | Apache 2.0 | safetensors | Pesos originales, sin cuantizar |
| Nanbeige/Nanbeige4.2-3B | ~3B (según nombre) | no disponible | en, zh | no disponible | safetensors | Generación anterior del linaje |
| ggufvault/Nanbeige4.3-3B-i1-GGUF | ~4,17B | 524.288 | en, zh | Apache 2.0 | GGUF (iMatrix IQ) | Variantes IQ4_NL, IQ4_XS, IQ3_M |

No se dispone de datos de rendimiento comparado con otros modelos de la misma categoría (por ejemplo, Qwen2.5-3B o Llama-3.2-3B) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos del modelo base en la información disponible; al estar entrenado principalmente en inglés y chino, el rendimiento en otros idiomas será limitado.
- Riesgo de alucinación: no hay evaluación publicada; como cualquier modelo de 4B, puede generar contenido plausible pero incorrecto, especialmente en dominios especializados.
- Limitaciones de contexto: aunque la ventana nominal es de 524.288 tokens, no se documenta el rendimiento efectivo en contextos muy largos ni el coste de memoria KV asociado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base `Nanbeige/Nanbeige4.3-3B` por si añade condiciones adicionales.
- Calidad de cuantización: las cuantizaciones K-Quant estáticas pueden degradar ligeramente tareas sensibles (matemáticas, código); para mayor precisión se recomienda Q6_K o Q8_0, o las variantes iMatrix del repo i1.
- Compatibilidad: el modelo requiere `custom_code` en transformers; no todos los runtimes lo soportan de forma nativa fuera de llama.cpp/Ollama/LM Studio.
- Multimodalidad: la plantilla incluye avisos explícitos de que el modelo no acepta entradas de imagen, vídeo o audio.
- Fecha de creación del repositorio: 2026-12-13 (según metadatos del Hub); verificar la vigencia de las versiones publicadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Nanbeige4.3-3B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Linaje anterior: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Variantes iMatrix: https://huggingface.co/ggufvault/Nanbeige4.3-3B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp

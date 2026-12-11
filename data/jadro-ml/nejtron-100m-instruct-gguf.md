# Jadro-ML/Nejtron-100M-Instruct-GGUF

## Resumen

Nejtron-100M-Instruct es un modelo de lenguaje conversacional de 105.404.160 parámetros (aproximadamente 105,4 M) desarrollado por Jadro-ML. Se trata de un modelo entrenado desde cero sobre historias infantiles sencillas (el corpus TinyStories) y posteriormente ajustado mediante instrucciones sobre unos 20.000 chats simples en inglés. El resultado es un modelo capaz de saludar, responder preguntas muy básicas, dar consejos elementales y contar historias cortas, pero sin capacidades de razonamiento complejo.

La ficha que nos ocupa corresponde a la versión cuantizada en formato GGUF del modelo original `Jadro-ML/Nejtron-100M-Instruct`, pensada para su uso con llama.cpp y las aplicaciones construidas sobre él (LM Studio, Ollama y similares). El repositorio incluye prácticamente todas las cuantizaciones que ofrece llama.cpp, desde F16 (211,1 MB) hasta 1 bit (Q1_0, 19,4 MB), con cuatro archivos marcados como recomendados por el autor.

Su relevancia es fundamentalmente educativa y experimental: permite ejecutar un modelo conversacional completo en hardware extremadamente modesto (incluso en CPU o microcontroladores con suficiente memoria) y sirve como banco de pruebas para pipelines de cuantización, plantillas de chat y despliegue local. No está pensado para tareas de producción reales que requieran precisión factual o razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (detalles de capas y dimensiones no disponibles) |
| Parametros totales | 105.404.160 (105,4 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_1, Q5_0, Q4_K_M, Q4_K_S, Q4_1, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, Q2_K, Q2_K_S, Q2_0, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S, Q1_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only entrenado desde cero sobre TinyStories, un corpus de historias infantiles sintéticas diseñado por Ronen Eldan y Yuanzhi Li (paper arXiv:2305.07759) para estudiar el aprendizaje temprano del lenguaje en modelos pequeños. Sobre esa base se realizó un ajuste de instrucciones (fine-tuning) con aproximadamente 20.000 conversaciones simples en inglés, generadas con Qwen3.5-9B (licencia Apache-2.0). No se documenta el uso de RLHF, DPO ni otras técnicas de alineación adicionales, ni el número exacto de tokens de entrenamiento.

La versión GGUF se generó con `convert_hf_to_gguf.py` y `llama-quantize` de llama.cpp. Las cuantizaciones (excepto F16 y Q8_0) se calcularon con una importance matrix derivada de 1.500 de los chats de entrenamiento. La tabla de tokens se mantiene a mayor precisión en todas las variantes, lo que explica que los bits por peso reales superen el nominal del tipo de cuantización. Los archivos incluyen la plantilla de chat y se detienen al final de cada respuesta con el token `<|end|>`; no anteponen el token `<s>` al prompt, tal como se entrenó el modelo. El formato de chat es `<|user|>...<|end|><|assistant|>...` y no existe system prompt.

## Capacidades

- Generación de texto conversacional breve en inglés: saludos, respuestas a preguntas simples y consejos elementales.
- Narración de historias cortas y sencillas, heredada del entrenamiento sobre TinyStories.
- Mantenimiento de conversaciones de pocos turnos con identidad de asistente estable (en cuantizaciones medias y altas).
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- Capacidad multilingüe limitada al inglés; no se documenta soporte de otros idiomas.
- No incluye modo de razonamiento explícito (thinking), visión, audio ni otras modalidades.
- Integración nativa con llama.cpp, LM Studio, Ollama y cualquier cliente compatible con la API estilo OpenAI mediante `llama-server`.

## Casos de uso

- Aprendizaje y docencia sobre LLM: permite mostrar de forma tangible cómo funciona un modelo conversacional completo, inspeccionar la plantilla de chat y comparar el efecto de cada cuantización sobre la calidad de salida con un coste computacional mínimo.
- Despliegue en hardware embebido o muy limitado: con archivos de 30-60 MB en cuantizaciones de 2-4 bits, puede ejecutarse en Raspberry Pi, routers o incluso microcontroladores con memoria suficiente, sirviendo para demos de inferencia local sin GPU.
- Pruebas de pipelines de cuantización: el repositorio cubre desde F16 hasta 1 bit, lo que lo convierte en un banco de pruebas ideal para validar flujos de trabajo con `llama-quantize`, importance matrices y evaluación de degradación por bits.
- Generación de cuentos infantiles simples: adecuado para prototipos de juguetes, aplicaciones de narración o demos educativas donde la coherencia factual no es crítica y el contenido es deliberadamente sencillo.
- Validación de plantillas de chat y servidores compatibles con OpenAI: útil para verificar la integración de `llama-server`, LM Studio u Ollama antes de pasar a modelos mayores, ya que el formato `<|user|>...<|end|><|assistant|>` es fácil de depurar.
- Chatbot de demostración en entornos sin conectividad: al caber en decenas de megabytes, puede distribuirse junto con una aplicación de escritorio o móvil para ofrecer un asistente conversacional básico totalmente offline.
- Experimentación con ajuste fino: al ser un modelo pequeño y con licencia Apache-2.0, sirve como base para probar recetas de fine-tuning o destilación sobre corpus propios sin grandes requisitos de cómputo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las cuantizaciones; los archivos recomendados ocupan entre 64,5 MB (Q4_K_M) y 211,1 MB (F16), por lo que la memoria necesaria para pesos es mínima y el cuello de botella real es el contexto y el runtime.
- GPU recomendadas: cualquier GPU con más de 1 GB de VRAM es suficiente; funciona igualmente en CPU. No requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 2060, RTX 3060, RTX 4090) e incluso en iGPU y CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), LM Studio, Ollama y cualquier runtime compatible con GGUF. No se documenta soporte para vLLM ni TGI en esta versión.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamaño del modelo, la generación en CPU moderna debería ser de decenas a cientos de tokens por segundo, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Nejtron-100M-Instruct (GGUF) | 105,4 M | No disponible | Ingles | Apache-2.0 | GGUF | Entrenado sobre TinyStories + 20k chats |
| TinyStories-33M (Eldan y Li) | ~33 M | No disponible | Ingles | No disponible | safetensors | Solo generacion de historias, sin ajuste conversacional |
| SmolLM-135M-Instruct (HuggingFace) | 135 M | 2.048 tokens (segun model card publica) | Ingles y limitado multilingue | Apache-2.0 | safetensors, GGUF | Entrenado sobre corpus web amplio, capacidades superiores |
| Qwen2.5-0.5B-Instruct | ~494 M | 32.768 tokens | Multilingue | Apache-2.0 | safetensors, GGUF | Modelo conversacional mas capaz, requiere mas recursos |

La comparativa se ofrece como referencia de categoria; los datos de TinyStories-33M, SmolLM-135M y Qwen2.5-0.5B provienen de sus fichas publicas y no de la informacion proporcionada para este modelo.

## Limitaciones y advertencias

- Capacidad lingüística y de conocimiento muy reducida: solo maneja inglés básico y temas simples; fallará en preguntas factuales, matemáticas, código o razonamiento.
- Riesgo elevado de alucinación y de pérdida de coherencia, especialmente en cuantizaciones por debajo de IQ2_XXS; el propio autor documenta que IQ1_M e IQ1_S "olvidan quién es" y que Q2_0 y Q1_0 están rotos (word salad y repetición de una palabra).
- No dispone de system prompt ni de soporte de tool calling, agentes o razonamiento multi-paso.
- Longitud de contexto no documentada; no debe asumirse una ventana amplia.
- Sesgos: el corpus TinyStories es sintético y de temática infantil; los chats se generaron con Qwen3.5-9B, por lo que puede heredar sesgos de ese generador. No se documenta ninguna mitigación.
- Licencia Apache-2.0 permite uso comercial, pero la calidad del modelo hace inviable su uso en producción real salvo en demos o entornos controlados. Los datos de TinyStories están bajo CDLA-Sharing-1.0, lo que conviene revisar si se redistribuye el modelo con fines comerciales.
- El token `<s>` no se antepone al prompt; integrarlo manualmente puede degradar la calidad de las respuestas.
- No apto para contenido sensible, atención al cliente real ni aplicaciones que requieran precisión factual.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/Jadro-ML/Nejtron-100M-Instruct-GGUF
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-100M-Instruct
- Paper de TinyStories (Eldan y Li): https://arxiv.org/abs/2305.07759
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Modelo Qwen3.5-9B (generador de los chats): no disponible en la informacion proporcionada

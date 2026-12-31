# ggufvault/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-GGUF

## Resumen
Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-GGUF es la versión cuantizada a formato GGUF del modelo huihui-ai/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated, preparada por ggufvault para su ejecución local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Hereda la línea de ascendencia Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled, una destilación de razonamiento a partir de modelos tipo Claude 4.6 Opus sobre la base Qwen3.5 de 4B, a la que huihui-ai aplicó una eliminación de rechazos (abliteration) para reducir las negativas del modelo.

La arquitectura es densa (Dense), declarada como `Qwen3_5ForConditionalGeneration`, con 4,66B parámetros según la model card (4.326.350.848 pesos en metadatos del Hub) y pipeline multimodal `image-text-to-text`, es decir, admite entrada de imagen y texto. El repositorio aporta cuantizaciones estáticas K-Quant (`Q6_K`, `Q5_K_M` y `Q4_K_M`) con plantilla ChatML lista para Jinja y soporte de tool calling.

Es relevante porque permite desplegar en hardware de consumidor un modelo de 4B con modo de razonamiento por cadena de pensamiento, capacidad de llamada a herramientas y visión, bajo licencia Apache 2.0, sin depender de APIs propietarias. El repositorio tiene 4.033 descargas y 1 like en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Dense, `Qwen3_5ForConditionalGeneration` |
| Parámetros totales | 4,66B (4.326.350.848 según metadatos del Hub) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF estático K-Quant: Q6_K, Q5_K_M, Q4_K_M (la model card menciona también Q8_0 en el método); variantes IQ4_NL, IQ4_XS, IQ3_M, etc. en el repo i1-GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (incluye mmproj para la parte multimodal), plantilla Jinja de chat |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura transformer densa multimodal de la familia Qwen3.5, con pipeline `image-text-to-text`: el texto se procesa con la torre de lenguaje del modelo y las imágenes se proyectan mediante un codificador visual, cuya parte correspondiente se distribuye en un fichero `mmproj` en formato GGUF. El modelo upstream parte de `Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled`, una destilación de capacidades de razonamiento (cadena de pensamiento, etiquetas think) sobre una base Qwen3.5 de 4B, al que después `huihui-ai` aplicó abliteration para reducir las negativas del modelo.

Sobre el entrenamiento no hay datos de tokens ni composición del dataset en la información disponible. La cuantización la realiza ggufvault con `llama.cpp` mediante K-Quants estáticos calibrados con el corpus `bartowski_v6` (GGUFVault v6 Hybrid: chat, tool, código y CoT), compuesto por `bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La plantilla de chat ChatML incluye marcadores de razonamiento y un bloque de herramientas `[tools]` con llamadas en XML `[tool_call]`.

## Capacidades
- Generación de texto conversacional multi-turno con plantilla ChatML.
- Modo de razonamiento con cadena de pensamiento (etiquetas think) heredado de la destilación de Claude 4.6 Opus.
- Entrada multimodal imagen-texto (`image-text-to-text`, fichero mmproj).
- Tool calling y function calling mediante el formato XML/JSON de la plantilla Jinja.
- Razonamiento multi-paso con soporte de `multi_step_tool` en la plantilla, apto para agentes.
- Generación de código y resolución de problemas matemáticos (el calibrado incluye gsm8k y código Python, lo que indica cobertura de esos dominios).
- Comportamiento abliterated: menor tendencia a rechazar peticiones.
- Compatible con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso
- **Asistente local de escritorio**: ejecutar el modelo Q4_K_M en un portátil con 8-12 GB de VRAM para conversación multi-turno sin conexión a la nube, usando llama.cpp o Ollama con la plantilla ChatML incrustada.
- **Agente con herramientas en local**: el soporte de `[tools]` y `[tool_call]` permite construir pipelines de agentes que llamen a APIs internas o scripts de Python en entornos aislados, sin enviar datos a terceros.
- **Análisis de capturas y diagramas de documentación**: la parte multimodal (`mmproj`) permite consultar imágenes técnicas y obtener resúmenes o descripciones junto con texto en un mismo turno.
- **Automatización de tareas de código**: el calibrado con instrucciones de Python y la generación de código permiten integrar el modelo en scripts de refactorización o generación de tests en entornos de CI, ejecutados con LM Studio o llama-server.
- **Chatbot de atención interna con contenido sensible**: al ser abliterated y ejecutarse en local, es adecuado para prototipos internos donde se quiera evaluar respuestas sobre dominios que los modelos alineados rechazan; requiere revisión humana.
- **Investigación sobre seguridad y alineación**: evaluar el efecto de la abliteration comparando respuestas con el modelo base no abliterated para estudiar tasas de rechazo y calidad de razonamiento.
- **Generación de explicaciones matemáticas paso a paso**: el modo de razonamiento permite desglosar problemas de matemáticas elementales (el calibrado incluye gsm8k) en aplicaciones educativas offline.

## Benchmarks y rendimiento
Los datos publicados proceden del modelo de referencia previo a la cuantización, `Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled`:

| Benchmark | Baseline (4B) | Distilled (4B) |
|---|---|---|
| GPQA Diamond (0-shot) | 33,82 | 38,88 |
| AI2 ARC-Challenge (25-shot) | 64,59 | 66,38 |

No se han publicado resultados de benchmarks específicos de las cuantizaciones GGUF ni del modelo abliterated en la información disponible. Los valores anteriores no reflejan el efecto de la abliteration ni de la cuantización a K-Quants.

## Requisitos de hardware
- **VRAM estimada (inferencia)**: el repo pesa 10,4 GB por incluir varias cuantizaciones y el mmproj; los ficheros Q4_K_M de un 4B suelen quedar en torno a 2,5-3 GB, Q5_K_M en 3,2-3,7 GB y Q6_K en 3,7-4,5 GB, más 0,5-1,5 GB de KV cache y el proyector visual mmproj. Estas cifras son estimaciones cualitativas basadas en el tamaño del modelo y no se han publicado cifras exactas en la información disponible.
- **GPU recomendadas**: con Q4_K_M puede ejecutarse en GPU de consumo de 8 GB (RTX 3060, RTX 4060, RTX 2060); con Q6_K encaja en 16 GB (RTX 4080, RTX 4070 Ti, RTX 4090). En GPUs de centro de datos (A100 40/80 GB, H100, L40S) se puede usar la versión Q8_0 o bf16 con holgura.
- **Consumer GPU**: sí cabe en GPU de consumo; Q4_K_M cabe en 8 GB y Q6_K en 16 GB.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, llama-server con `--jinja`; formato GGUF también compatible con vLLM en modo GGUF (no verificado en esta ficha).
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-GGUF | 4,66B (Dense) | No disponible | Sí (mmproj) | Apache 2.0 | GGUF en Hugging Face |
| huihui-ai/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated | 4,66B (Dense) | No disponible | Sí | Apache 2.0 | Pesos completos en HF |
| Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled | 4B (Dense) | No disponible | No disponible | No disponible | Pesos completos en HF |
| ggufvault/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-i1-GGUF | 4,66B (Dense) | No disponible | Sí | Apache 2.0 | Variantes iMatrix en GGUF |

La diferencia principal entre esta ficha y el modelo i1-GGUF es el método de cuantización: K-Quants estáticos frente a iQuants ponderados (IQ4_NL, IQ4_XS, IQ3_M). La comparativa con modelos de otros fabricantes del mismo tamaño no está disponible con datos verificados en la información proporcionada.

## Limitaciones y advertencias
- El proceso de abliteration reduce los rechazos del modelo, por lo que puede producir contenido sensible o inapropiado; conviene añadir filtros propios en producción.
- Riesgo de alucinación propio de un modelo de 4B: la tasa de errores factográficos tiende a ser superior a la de modelos de mayor tamaño; se recomienda validación humana en dominios críticos.
- La cuantización a Q4_K_M y Q5_K_M introduce pérdida de precisión respecto a los pesos originales; los benchmarks publicados corresponden a la referencia previa a cuantizar y no al GGUF.
- Longitud de contexto e idiomas soportados no están declarados; la cobertura multilingüe debe validarse empíricamente antes de usarla en producción.
- El modelo depende de la plantilla ChatML (Qwen / Thinking-Ready) incrustada; usar una plantilla incorrecta degrada el tool calling y el razonamiento.
- La parte multimodal requiere cargar el mmproj junto con los pesos; algunos backends no gestionan ambos ficheros simultáneamente.
- La licencia Apache 2.0 permite uso comercial, pero debe cumplirse la atribución y los avisos de licencia del modelo base y de sus dependencias (llama.cpp, Qwen3.5).
- El repositorio i1-GGUF y esta versión K-Quant tienen calibración distinta; los resultados de calidad pueden diferir entre cuantizaciones.
- El número de descargas (4.033) y likes (1) es bajo; el ecosistema de pruebas y validaciones comunitarias es reducido.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-GGUF
- Variante i1-GGUF (iQuants): https://huggingface.co/ggufvault/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-i1-GGUF
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated
- Modelo de destilación origen: https://huggingface.co/Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp

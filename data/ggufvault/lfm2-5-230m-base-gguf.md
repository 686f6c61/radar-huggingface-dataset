# ggufvault/LFM2.5-230M-Base-GGUF

## Resumen

LFM2.5-230M-Base-GGUF es una versión cuantizada en formato GGUF del modelo LFM2.5-230M-Base, desarrollado originalmente por LiquidAI y convertido a cuantizaciones estáticas K-Quant por ggufvault. Se trata de un modelo de lenguaje de 230 millones de parámetros (229.693.184 según los metadatos del Hub) orientado a despliegue en el borde ("edge") y en entornos con recursos muy limitados, con una ventana de contexto declarada de 128.000 tokens y arquitectura `Lfm2ForCausalLM`.

El modelo está pensado para generación de texto y conversación multilingüe (inglés, árabe, chino, francés, alemán, japonés, coreano y español), con plantilla de chat ChatML compatible con tool calling y con etiquetas think. Su relevancia actual radica en que permite ejecutar un LLM de contexto largo en hardware de consumo mediante llama.cpp, Ollama, LM Studio o Jan, con cuantizaciones que van desde Q8_0 hasta Q4_K_M.

Esta ficha describe la distribución GGUF de ggufvault; los datos de entrenamiento, benchmarks y detalles arquitectónicos del modelo base no están incluidos en la información disponible y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Lfm2ForCausalLM` (familia LFM2.5, LiquidAI) |
| Parametros totales | 229.693.184 (≈230M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128.000 tokens (125K según badge de la model card) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticas); iQuants ponderadas (IQ4_NL, IQ4_XS, IQ3_M, etc.) en repo separado `ggufvault/LFM2.5-230M-Base-i1-GGUF` |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | other |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI); el repo base usa transformers |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), stop tokens `<|im_start|>` y `<|im_end|>` |
| Metodo de cuantizacion | Conversión estática K-Quant vía llama.cpp |
| Corpus de calibracion | `bartowski_v6` — GGUFVault v6 Hybrid (chat + tool + code + CoT): `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k`, `iamtarun/python_code_instructions_18k_alpaca` |
| Tamano del repo | 0,8 GB |
| Modelo base | LiquidAI/LFM2.5-230M-Base |

## Arquitectura y entrenamiento

El modelo pertenece a la familia LFM2.5 de LiquidAI y se identifica en los metadatos con la clase `Lfm2ForCausalLM`. La información disponible no detalla la arquitectura interna (tipo de atención, capas, dimensiones, uso de SSM o híbridos), el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas del modelo base más allá de la ventana de contexto de 128.000 tokens y su orientación a despliegue en el borde.

Lo que sí está documentado es el proceso de cuantización: ggufvault convierte los pesos del modelo base a cuantizaciones estáticas K-Quant mediante llama.cpp, usando un corpus de calibración híbrido denominado `bartowski_v6` que mezcla conversación multiturno, tool calling, razonamiento matemático (GSM8K) y código Python. La plantilla Jinja2 embebida en el GGUF implementa ChatML con soporte de herramientas (`<|tool_call_start|>` / `<|tool_call_end|>`) y de etiquetas think, con tokens de parada `<|im_start|>` y `<|im_end|>`.

## Capacidades

- Generación de texto en ocho idiomas: inglés, árabe, chino, francés, alemán, japonés, coreano y español.
- Conversación multiturno con plantilla ChatML y soporte de system prompt.
- Tool calling / function calling mediante la plantilla Jinja2 embebida (formato `List of tools` y etiquetas `<|tool_call_start|>` / `<|tool_call_end|>`).
- Modo de razonamiento con etiquetas think (la plantilla incluye el parámetro `preserve_thinking`).
- Procesamiento de contenido multimodal en la plantilla (marcador `<image>`), aunque no se especifica si el modelo base tiene capacidades de visión reales.
- Contexto largo de hasta 128.000 tokens, adecuado para documentos extensos y conversaciones de muchas vueltas.
- Compatibilidad con endpoints y runtimes de inferencia local (`endpoints_compatible`, llama.cpp, Ollama, LM Studio, Jan, Open WebUI).
- No se documentan capacidades de audio, generación de imágenes ni agentes autónomos de múltiples pasos más allá del soporte de tool calling.

## Casos de uso

- Asistente conversacional en el dispositivo: con 230M de parámetros y cuantizaciones Q4_K_M/Q5_K_M, el modelo cabe en móviles, Raspberry Pi o portátiles sin GPU dedicada, gestionando conversaciones multiturno con plantilla ChatML.
- Procesamiento de documentos largos en local: la ventana de 128.000 tokens permite resumir o extraer información de contratos, informes o expedientes sin salir del dispositivo, útil en entornos con requisitos de privacidad.
- Agentes ligeros con tool calling: la plantilla soporta la declaración de herramientas y la emisión de llamadas en formato estructurado, lo que permite integrarlo en asistentes que consultan APIs o bases de datos locales.
- Generación de código asistida en el editor: el corpus de calibración incluye instrucciones de código Python y el modelo puede integrarse en plugins de autocompletado o explicación de fragmentos con baja latencia.
- Razonamiento matemático básico en el borde: el calibrado con GSM8K y el modo think permiten resolver problemas aritméticos y de varios pasos en aplicaciones educativas offline.
- Atención al cliente multilingüe en kioscos o dispositivos empotrados: el soporte de ocho idiomas y la ejecución con Ollama o llama.cpp facilitan desplegar un bot local sin depender de la nube.
- Filtrado y clasificación de texto en pipelines de datos: su tamaño reducido permite ejecutarlo en CPU como paso previo de etiquetado, moderación o enrutamiento de consultas antes de modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo completo ocupa 0,8 GB, por lo que cada cuantización individual se sitúa en torno a 150-250 MB (Q4_K_M en el extremo inferior, Q8_0 en el superior).
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier tarjeta con 1-2 GB de VRAM libre es suficiente (GTX 1050, RTX 3050, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo actual y en muchos SoC integrados.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF; el modelo base admite transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño (230M) se espera inferencia en tiempo real en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM2.5-230M-Base-GGUF (este) | 230M | 128.000 | other | GGUF | 8 idiomas, tool calling, etiquetas think |
| LiquidAI/LFM2.5-230M-Base | 230M | 128.000 | other | safetensors | Modelo base original, sin cuantizar |
| ggufvault/LFM2.5-230M-Base-i1-GGUF | 230M | 128.000 | other | GGUF (iQuants) | Variante con cuantizaciones IQ4_NL, IQ4_XS, IQ3_M |
| Otros modelos de ~200-300M | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

No se han proporcionado datos de benchmarks que permitan comparar el rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia "other": no se detallan los términos; es imprescindible revisar la licencia del modelo base LiquidAI/LFM2.5-230M-Base antes de cualquier uso comercial.
- Riesgo de alucinación inherente a un modelo de 230M de parámetros; su capacidad de razonamiento y conocimiento factual es limitada en comparación con modelos de mayor tamaño.
- No se documentan sesgos conocidos ni evaluación de seguridad del modelo base.
- La ventana de 128.000 tokens es la declarada, pero no hay datos sobre degradación del rendimiento en contextos muy largos.
- El soporte multilingüe está declarado para ocho idiomas, pero no se aportan métricas por idioma; el rendimiento en español, árabe o coreano puede ser desigual.
- La plantilla admite marcadores de imagen, pero no se confirma que el modelo tenga visión funcional; no asumir capacidades multimodales.
- Es una cuantización de terceros (ggufvault): la calidad puede variar respecto al modelo base según el nivel de cuantización elegido.
- El modelo base es "Base", no una versión instruct; el comportamiento conversacional depende de la plantilla ChatML y del ajuste previo del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/LFM2.5-230M-Base-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M-Base
- Variante con iQuants: https://huggingface.co/ggufvault/LFM2.5-230M-Base-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp

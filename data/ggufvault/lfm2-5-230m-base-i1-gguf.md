# ggufvault/LFM2.5-230M-Base-i1-GGUF

## Resumen

LFM2.5-230M-Base-i1-GGUF es la cuantización en formato GGUF del modelo base LFM2.5-230M-Base de LiquidAI, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje de 229,7 millones de parámetros (clase edge) pensado para generación de texto y despliegue local en dispositivos con recursos limitados, con una ventana de contexto declarada de 128.000 tokens.

La aportación de este repositorio concreto no es el modelo en sí, sino los ficheros cuantizados con el método i1-GGUF, basado en iMatrix y con protección de tensores de salida y embeddings en Q8_0. Esto permite ejecutar el modelo con llama.cpp, Ollama, LM Studio, Jan u Open WebUI sin necesidad de GPU dedicada, manteniendo un equilibrio razonable entre tamaño y calidad tras la cuantización.

Es relevante ahora porque los modelos de tamaño muy reducido con contexto largo se han convertido en la opción preferida para prototipado rápido, asistentes embebidos y pipelines de clasificación o extracción de información en local. El modelo declara soporte para ocho idiomas (inglés, árabe, chino, francés, alemán, japonés, coreano y español) y una plantilla de chat compatible con tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2ForCausalLM (transformer causal, clase LFM2 de LiquidAI) |
| Parametros totales | 229.693.184 (aproximadamente 230M) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (i1-GGUF con iMatrix y protección Q8_0 en salida y embeddings); los K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se distribuyen en otro repositorio |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | other |
| Formato de pesos | GGUF (repo de 0,5 GB); modelo base en safetensors en LiquidAI/LFM2.5-230M-Base |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LFM2 de LiquidAI, implementada en la clase Lfm2ForCausalLM y etiquetada como transformer causal. El repositorio cuantizado no detalla el número de capas, dimensiones ocultas, tipo de atención ni el esquema de normalización, por lo que esos datos figuran como no disponibles. Tampoco se documenta si el modelo base combina atención completa con capas recurrentes o convolucionales, algo habitual en la familia LFM.

Sobre el entrenamiento del modelo base no hay información en la documentación proporcionada: no consta el volumen de tokens, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. Lo que sí se detalla es el proceso de cuantización: los ficheros se generaron con llama.cpp aplicando iMatrix sobre un corpus de calibración denominado bartowski_v6 Hybrid (chat, tool calling, código y chain-of-thought), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. La plantilla de chat es ChatML con etiquetas think, de 4.621 caracteres, copiada del modelo base y lista para usar con la opción --jinja.

## Capacidades

- Generación de texto conversacional en ocho idiomas, con plantilla ChatML y soporte de rol de sistema.
- Tool calling y function calling mediante el formato de herramientas definido en la plantilla y las etiquetas tool_call.
- Razonamiento en modo thinking, habilitado por la plantilla de chat del modelo base.
- Procesamiento de código (Python en el corpus de calibración) y de problemas aritméticos de tipo GSM8K.
- Conversaciones multi-turno aprovechando una ventana declarada de 128.000 tokens.
- Compatibilidad con los ecosistemas llama.cpp, Ollama, LM Studio, Jan y Open WebUI, así como con la librería transformers para carga del modelo base.
- No se documentan capacidades de visión ni de audio en la información disponible.

## Casos de uso

- Clasificación y enrutado de texto en local: con 230M de parámetros y cuantización IQ3_M o IQ4_XS, el modelo cabe en cualquier portátil y puede etiquetar tickets, correos o consultas antes de enviarlos a un modelo mayor.
- Asistente conversacional embebido en aplicaciones de escritorio o móviles: la combinación de ChatML, tool calling y un tamaño de fichero inferior a 0,5 GB permite integrarlo en apps sin depender de la nube.
- Extracción de información estructurada con function calling: el esquema de herramientas de la plantilla permite devolver JSON con campos definidos para pipelines de ETL o formularios.
- Generación asistida de código y autocompletado en editores locales: el corpus de calibración incluye instrucciones de Python, y la baja latencia esperada en CPU favorece la integración en plugins tipo autocomplete.
- Prototipado de agentes multi-paso: la ventana de 128.000 tokens permite mantener el historial de acciones y observaciones en tareas sencillas de planificación con herramientas.
- Baterías de pruebas y evaluación de cuantizaciones: al existir variantes IQ3_M, IQ4_XS e IQ4_NL del mismo modelo base, resulta útil para medir el impacto de la cuantización en calidad antes de decidir el despliegue.
- Demo educativa de despliegue con Ollama o LM Studio: por su tamaño reducido y su repo de 0,5 GB, sirve como ejemplo reproducible de ejecución local con llama.cpp.
- Chat multilingüe ligero para atención al cliente en español, francés, alemán o árabe: el modelo declara ocho idiomas, lo que cubre mercados europeos y asiáticos básicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio cuantizado solo describe el corpus de calibración y el método de cuantización, sin métricas de MMLU, HumanEval, GSM8K ni de perplejidad comparada.

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa aproximadamente 0,5 GB, por lo que la inferencia en IQ3_M o IQ4_XS debería situarse en torno a 0,2-0,5 GB de memoria, más la caché KV, que crece de forma lineal con el contexto y puede ser el factor dominante si se usan ventanas cercanas a 128.000 tokens.
- GPU recomendadas: cualquier GPU con más de 1-2 GB de VRAM es suficiente; modelos como RTX 3060, RTX 4060, RTX 4090 o GPUs de datacenter como A100 y H100 funcionan sin problema, aunque estarán ampliamente sobredimensionadas.
- Cabe en GPU de consumo y en CPU: es ejecutable en portátiles sin GPU, Raspberry Pi y dispositivos edge mediante llama.cpp en CPU o en GPUs integradas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio está etiquetado como endpoints_compatible. Para el modelo base original, transformers.
- Latencia y throughput: no disponibles en la documentación proporcionada; a modo de referencia, un modelo de 230M en cuantización de 4 bits suele generar decenas de tokens por segundo en CPU moderna, aunque no hay medición oficial en la información facilitada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| LFM2.5-230M-Base-i1-GGUF (este) | 230M | 128.000 tokens | other | GGUF (IQ3_M, IQ4_XS, IQ4_NL) | Cuantización iMatrix de ggufvault del modelo de LiquidAI |
| LFM2.5-230M-Base-GGUF (ggufvault) | 230M | 128.000 tokens | other | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Mismos pesos con K-quants estándar |
| LiquidAI/LFM2.5-230M-Base | 230M | 128.000 tokens | other | safetensors | Modelo base original en transformers |
| Alternativas de la clase 200-300M | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de modelos comparables en la búsqueda |

## Limitaciones y advertencias

- Es un modelo base de 230M parámetros: la calidad en razonamiento complejo, matemáticas avanzadas y código de producción será limitada en comparación con modelos de varios miles de millones de parámetros.
- Riesgo de alucinación elevado en tareas abiertas y con contextos largos, algo esperable a este tamaño; no se recomienda su uso en dominios sensibles sin validación externa.
- La licencia es "other": no consta el texto exacto de la licencia de LiquidAI en la información proporcionada, así que es imprescindible revisar las condiciones del modelo base antes de un uso comercial.
- La cuantización IQ3_M introduce pérdida de calidad perceptible frente a los K-quants estándar; para producción se recomienda evaluar IQ4_XS o Q4_K_M y comparar con el modelo base.
- La ventana de 128.000 tokens es una capacidad declarada por el modelo, pero en un modelo de 230M el rendimiento efectivo en contextos muy largos no está medido y la caché KV puede consumir más memoria que los propios pesos.
- El soporte multilingüe está declarado en ocho idiomas, pero no hay evaluaciones publicadas por idioma; no se garantiza calidad equivalente en español, árabe o coreano frente a inglés.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no existe validación comunitaria ni evidencia empírica de calidad en este artefacto concreto.
- Al ser un modelo base cuantizado con plantilla de chat copiada del original, conviene verificar la coherencia de la plantilla con el tokenizer antes de integrarlo en producción.

## Enlaces

- Repositorio GGUF cuantizado: https://huggingface.co/ggufvault/LFM2.5-230M-Base-i1-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M-Base
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Repositorio de K-quants estándar: https://huggingface.co/ggufvault/LFM2.5-230M-Base-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Recursos de marca de ggufvault: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png

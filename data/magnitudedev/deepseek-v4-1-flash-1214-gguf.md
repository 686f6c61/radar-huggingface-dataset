# magnitudedev/DeepSeek-V4.1-Flash-1214-GGUF

## Resumen
DeepSeek-V4.1-Flash-1214-GGUF es una cuantización en formato GGUF del modelo base DeepSeek-V4.1-Flash-1214, publicada por magnitudedev para su uso con la aplicación y CLI Magnitude. El modelo base es un transformer MoE de gran escala con 40 capas, 384 expertos enrutados más un experto compartido, enrutamiento top-6, memoria condicional Engram, ventana de contexto de 1M tokens, capacidad de visión y llamada a herramientas en paralelo.

El repositorio empaqueta tres variantes de cuantización (MXFP4 nativa de 4 bits, IQ3_XXS de 3 bits e IQ2_XXS de 2 bits), junto con un borrador especulativo DSpark de 7,94 GB y un proyector de visión BF16 de 971 MB. Los pesos completos declarados en los metadatos del Hub suman 748.495.350.384 parámetros, y el repositorio ocupa 2157,1 GB en total.

La relevancia de esta publicación radica en que permite ejecutar localmente un modelo MoE de casi 750.000 millones de parámetros en configuraciones de memoria muy contenidas gracias a las variantes de 3 y 2 bits, manteniendo el contexto de 1M tokens, la visión y la decodificación especulativa mediante DSpark. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 384 expertos enrutados + 1 compartido, top-6, memoria condicional Engram) |
| Parametros totales | 748.495.350.384 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 (4 bits nativa, 501,4 GB), IQ3_XXS (3 bits, 325,8 GB), IQ2_XXS/IQ1_S mixta (2 bits, 248,8 GB); Q5_K, Q6_K e IQ4_NL en pesos densos y tabla Engram |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento
El modelo base emplea una arquitectura Transformer con mezcla de expertos: 40 capas, 384 expertos enrutados más un experto compartido y enrutamiento top-6. Incorpora memoria condicional Engram y soporta visión y llamada a herramientas en paralelo. La ventana de contexto es de 1M tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

Las cuantizaciones de este repositorio se generaron con Block-GPTQ de 256 columnas en las 40 capas para los expertos enrutados. La variante de 3 bits usa IQ3_XXS de forma uniforme; la de 2 bits mezcla IQ2_XXS e IQ1_S según el error de salida medido por experto. La calibración cubrió código, razonamiento matemático, llamada a herramientas, texto multilingüe, chat multiturno y prosa web/STEM, con 494.592 posiciones de token para el ajuste de 2 bits. Los pesos densos y la tabla Engram usan Q5_K (expansión de query de atención, proyecciones de salida de atención y proyecciones del experto compartido), Q6_K (cabeza LM) e IQ4_NL (tabla Engram de 110,6 GB). Todas las variantes requieren soporte para tensores de escala UE8M0 separados.

Incluye además un borrador especulativo oficial DSpark (7,94 GB) para decodificación especulativa y un proyector de visión BF16 (971 MB).

## Capacidades
- Generación de texto y conversación multiturno con contexto de hasta 1M tokens.
- Razonamiento y matemáticas (el corpus de calibración incluye razonamiento matemático).
- Generación de código (el corpus de calibración incluye código).
- Capacidad de visión: pipeline image-text-to-text y proyector de visión BF16 incluido.
- Llamada a herramientas en paralelo (parallel tool calling).
- Soporte multilingüe (el corpus de calibración incluye texto multilingüe; no se detallan idiomas concretos).
- Decodificación especulativa mediante el borrador DSpark empaquetado.
- Compatibilidad con endpoints OpenAI y Anthropic a través del servidor local de Magnitude (puerto 10100).

## Casos de uso
- Asistente de código en local: el modelo puede integrarse en flujos de desarrollo mediante las conexiones de Magnitude con Pi, OpenCode, Hermes, OpenClaw, Codex, Claude Code, Oh My Pi o Cline, aprovechando la llamada a herramientas en paralelo y el contexto de 1M tokens para analizar repositorios completos.
- Análisis de documentos extensos: con 1M tokens de contexto, es adecuado para resumir, extraer información o responder preguntas sobre libros, informes o bases de código de gran tamaño sin troceado agresivo.
- Atención al cliente automatizada: la ventana de contexto larga y el soporte multiturno permiten mantener conversaciones extensas con historial completo, y la llamada a herramientas facilita consultar sistemas internos.
- Procesamiento de imágenes con texto: el pipeline image-text-to-text y el proyector de visión permiten tareas de descripción, extracción de información de capturas o documentos escaneados combinados con razonamiento textual.
- Inferencia local en estaciones de trabajo con memoria limitada: las variantes IQ3_XXS (325,8 GB) e IQ2_XXS (248,8 GB) reducen el requisito de memoria frente a la MXFP4 (501,4 GB), permitiendo desplegar un MoE de ~748.000 millones de parámetros en servidores con menos VRAM.
- Agentes autónomos multi-paso: la combinación de llamada a herramientas en paralelo, contexto de 1M tokens y decodificación especulativa DSpark favorece bucles de razonamiento y ejecución de acciones encadenadas.
- Servidor de inferencia compatible con OpenAI/Anthropic: mediante `magnitude serve` se expone una API local en los puertos indicados, útil para integrar el modelo en aplicaciones existentes sin cambiar el cliente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: depende de la variante. MXFP4: 501,4 GB de pesos; IQ3_XXS: 325,8 GB; IQ2_XXS: 248,8 GB. Añadir el borrador DSpark (7,94 GB) y el proyector de visión (971 MB), más memoria para el contexto KV.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño de los pesos, se requiere un entorno multi-GPU de alta capacidad (no se especifican modelos concretos).
- Cabe en GPU consumer: no disponible; los tamaños de pesos indicados superan con creces la VRAM de GPU consumer individuales.
- Opciones de despliegue: Magnitude Desktop y Magnitude CLI (`magnitude models pull magnitudedev/DeepSeek-V4.1-Flash-1214-GGUF`), con soporte de Docker y servidor headless; API local compatible con OpenAI y Anthropic en el puerto 10100. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible; Magnitude muestra una estimación de tok/s por hardware antes de la descarga, pero no se publican cifras concretas.
- Ajustes de generación recomendados: temperature=1.0, top_p=1.0, context_window hasta 1M tokens, max_tokens >= 256K.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos comparables.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no disponible; como modelo generativo de gran escala, debe validarse en producción.
- Limitaciones de contexto o idioma: el contexto es de 1M tokens, pero no se detallan los idiomas soportados ni sus niveles de calidad.
- Restricciones de licencia: licencia MIT, que permite uso comercial; no obstante, conviene revisar las condiciones del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214.
- Todas las variantes requieren soporte para tensores de escala UE8M0 separados; un runtime GGUF sin ese soporte no podrá cargarlas.
- Las variantes IQ3_XXS e IQ2_XXS son cuantizaciones con pérdida (compresión de expertos enrutados, proyecciones densas, cabeza LM y tabla Engram), por lo que pueden degradar la calidad frente a la MXFP4 nativa.
- El repositorio ocupa 2157,1 GB en total; el espacio en disco y el ancho de banda de descarga son un factor relevante.
- El empaquetado está orientado a Magnitude; el uso fuera de ese ecosistema no está documentado en la información disponible.

## Enlaces
- Hugging Face: https://huggingface.co/magnitudedev/DeepSeek-V4.1-Flash-1214-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Web de Magnitude: https://magnitude.dev
- Descarga de Magnitude: https://magnitude.dev/download
- Documentación: https://docs.magnitude.dev
- Instalación CLI only: https://docs.magnitude.dev/installation/cli-only
- Instalación con Docker: https://docs.magnitude.dev/installation/docker
- Repositorio GitHub: https://github.com/magnitudedev/magnitude
- Discord: https://discord.gg/EHt48pPWdC
- Twitter/X: https://x.com/usemagnitude

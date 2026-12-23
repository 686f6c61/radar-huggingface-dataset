# ahmedihamdy/Ternary-Bonsai-2-2B-ANE

## Resumen

Ternary-Bonsai-2-2B-ANE es una conversión a Core ML del modelo multimodal Ternary-Bonsai-2-2B, derivado a su vez de Qwen/Qwen3.5-2B y cuantizado en formato ternario (2 bits) por Prism ML. El modelo combina un decodificador de lenguaje de 2.000 millones de parámetros con una torre de visión de 24 bloques y una ventana de contexto nativa de 128K tokens (131.072), y está empaquetado como ML Programs multifunción de Core ML con estado persistente (`MLState`) para ejecutarse íntegramente en el Apple Neural Engine (ANE) de los Mac con Apple Silicon.

Su relevancia radica en la estrategia de despliegue: todos los niveles de contexto (8K, 16K, 32K, 64K y 128K), la cabeza de vocabulario de 248.320 tokens y la torre de visión se compilan para el ANE, de modo que la inferencia no consume GPU ni memoria unificada de GPU/MLX. Según el autor, `MLComputePlan` verifica cero operaciones fuera del ANE usando únicamente API públicas de Core ML. El repositorio ocupa 2,8 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de lenguaje + torre de visión ViT de 24 bloques), compilado como Core ML ML Program multifunción con `MLState` |
| Parametros totales | 2B (modelo base Qwen/Qwen3.5-2B); pesos ternarios de 2 bits |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128K tokens (131.072), con niveles progresivos de 8K, 16K, 32K, 64K y 128K |
| Tipos de cuantizacion | Ternaria (2 bits), formato `mlx-2bit` en el modelo de origen |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlprogram`, multifunción con `ModelDescription.functions`); repo de 2,8 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y pasa por una cuantización ternaria de 2 bits realizada por Prism ML (`prism-ml/Ternary-Bonsai-2-2B-mlx-2bit`), sobre la que ahmedihamdy construye el paquete Core ML. La arquitectura de inferencia se organiza en 30 funciones de decodificador (una por nivel de contexto y capa), una función `output_head` para el vocabulario de 248.320 tokens y tres buckets de visión, todas ellas ML Programs multifunción con encadenado zero-copy mediante IOSurface. El estado persistente (`MLState`) evita recalcular el contexto entre pasos de decodificación.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La innovación técnica destacable es la especialización completa para el Apple Neural Engine: el autor reporta que `MLComputePlan` coloca cero operaciones fuera del ANE, lo que permite ejecutar prefill y decodificación sin tocar la GPU. También se menciona una arquitectura de atención denominada DeltaNet en las etiquetas del repositorio, aunque no se detallan sus características técnicas.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de hasta 128K tokens.
- Comprensión de imágenes (pipeline `image-text-to-text`) mediante torre de visión de 24 bloques ejecutada en ANE.
- Razonamiento con modo de pensamiento colapsable (etiquetas think) según la interfaz de Astronomical.
- Soporte de tool calling y function calling, con integración en agentes de código (`claude`, `codex`, `opencode`, `copilot`, `pi`).
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Ejecución local privada en macOS sobre Apple Silicon, sin uso de GPU ni memoria MLX.
- Contexto largo con escalado progresivo entre niveles de 8K a 128K.

## Casos de uso

- Asistente local privado en macOS: el modelo puede mantener conversaciones multi-turno con hasta 128K tokens de contexto ejecutándose íntegramente en el ANE, lo que permite usar el Mac para otras tareas gráficas (vídeo, juegos, edición) sin competir por la GPU.
- Análisis de documentos largos con imágenes: gracias a la ventana de 128K y a la torre de visión, es adecuado para resumir informes extensos, extraer datos de capturas o revisar documentación técnica con figuras.
- Agente de código en local: el soporte de tool calling y la integración con `astronomical launch claude`, `codex` u `opencode` permiten usarlo como backend de un agente de programación sin salida a la nube.
- Atención al cliente en dispositivos Apple: el modelo puede gestionar conversaciones con contexto largo y entradas de imagen (capturas de error, recibos) de forma local, reduciendo la exposición de datos.
- Procesamiento por lotes de prompts extensos: el autor reporta 1.975 tok/s de prefill sobre un prompt de 6.409 tokens, lo que lo hace viable para ingerir documentos largos en segundos antes de responder.
- Visión por computador en el borde: la torre ViT de 24 bloques en ANE permite clasificación y descripción de imágenes en tiempo real en portátiles Apple Silicon sin consumo de GPU.
- Prototipado de investigación en cuantización ternaria: sirve como referencia reproducible para estudiar el impacto de pesos de 2 bits en modelos multimodales de 2B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí reporta métricas de rendimiento de inferencia:

| Metrica | Valor |
|---|---|
| Decodificacion (chat) | 45-49 tok/s en ANE puro |
| Prefill | 1.975 tok/s (5.888 de 6.409 tokens en 3,0 s) |
| Contexto maximo verificado | 131K tokens |
| Memoria GPU/MLX | 0,0 GB |
| Operaciones fuera del ANE | 0 (segun `MLComputePlan`) |
| Tokens de prompt procesados en telemetria | 88.682 / 88.682 en ANE |

## Requisitos de hardware

- Ejecución exclusiva en Apple Silicon (macOS 15+ con runtime Core ML); no hay soporte para GPU NVIDIA ni CPU x86.
- El modelo se ejecuta en el Apple Neural Engine, por lo que no consume VRAM ni memoria unificada de GPU/MLX (0,0 GB reportados).
- Tamaño del paquete: 2,62 GB de descarga; repositorio de 2,8 GB.
- Requiere pre-especialización en `coreml_model_cache` (Astronomical la realiza automáticamente tras la descarga y tras actualizaciones de macOS).
- Despliegue mediante la aplicación Astronomical (Rust/Swift, Apache 2.0), con API local documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 45-49 tok/s en decodificación y 1.975 tok/s en prefill según el autor; el primer chat arranca en aproximadamente 1 segundo tras la pre-especialización.
- No se especifican modelos concretos de chip (M1, M2, M3, M4) para las cifras reportadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ternary-Bonsai-2-2B-ANE | 2B (ternario 2 bits) | 128K | Core ML (ANE) | Apache 2.0 | Multimodal, 100% ANE, 0 GB GPU |
| prism-ml/Ternary-Bonsai-2-2B-mlx-2bit | 2B (ternario 2 bits) | No disponible | MLX | Apache 2.0 | Modelo de origen, orientado a GPU/MLX |
| Qwen/Qwen3.5-2B | 2B | No disponible | Safetensors | Apache 2.0 | Modelo base sin cuantizar |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo frente a estas alternativas.

## Limitaciones y advertencias

- La cuantización ternaria de 2 bits introduce pérdida de precisión frente al modelo base Qwen/Qwen3.5-2B; no se han publicado evaluaciones que cuantifiquen esa degradación.
- Riesgo de alucinación inherente a modelos de 2B parámetros, especialmente en tareas de razonamiento complejo o contextos muy largos.
- Dependencia total del ecosistema Apple: solo funciona en macOS 15+ con Apple Silicon y Core ML; no es portable a Linux, Windows ni GPU NVIDIA.
- El despliegue práctico está ligado a la aplicación Astronomical; no hay integración documentada con servidores de inferencia estándar.
- No se especifican los idiomas soportados, por lo que el rendimiento multilingüe es incierto.
- El repositorio tiene 140 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- Las cifras de rendimiento (tok/s, 0 operaciones fuera del ANE) proceden del propio autor y no han sido verificadas de forma independiente.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones de los modelos base (Qwen/Qwen3.5-2B y prism-ml/Ternary-Bonsai-2-2B-mlx-2bit) antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/ahmedihamdy/Ternary-Bonsai-2-2B-ANE
- Modelo base MLX: https://huggingface.co/prism-ml/Ternary-Bonsai-2-2B-mlx-2bit
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-2B
- Astronomical (web): https://getastronomical.com/
- Astronomical (GitHub): https://github.com/aosama/astronomical
- Última release macOS: https://github.com/aosama/astronomical/releases/latest
- Documentación de la API local: https://getastronomical.com/local-api.html
- Discord: https://discord.gg/E8a5qmhRhr

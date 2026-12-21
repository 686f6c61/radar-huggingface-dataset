# ahmedihamdy/Ternary-Bonsai-2-2B-MLX-2bit-vision-DFLASH2

## Resumen
Ternary-Bonsai-2-2B-MLX-2bit-vision-DFLASH2 es un empaquetado multimodal derivado de Ternary-Bonsai-2-2B-MLX-2bit de Prism ML (modelo base de 2B parametros en formato ternario de 2 bits) al que se le ha anadido un drafter de decodificacion especulativa DFlash2 de 4 capas (rasyosef/Qwen3.5-2B-DFlash2) pre-cuantizado a 4 bits. El paquete esta orientado a Apple Silicon mediante la libreria MLX y el runtime Astronomical, y combina el modelo objetivo con torre de vision intacta y el drafter en una unica descarga de 1,6 GB en el repositorio.

El objetivo del empaquetado es acelerar la generacion autoregresiva sin perdida de calidad en la salida del modelo objetivo: el drafter propone arboles de tokens (draft-tree, block_size=8) que el modelo de 2B verifica en bloque. Segun las mediciones del autor en Apple Silicon, se alcanzan hasta 434,6 tok/s en modo greedy corto (2,61x sobre decodificacion simple) y 207 tok/s en prompts de codigo de 2K tokens, con una huella total en disco de 1,49 GB.

Es relevante porque demuestra que un modelo ternario de 2 bits con vision puede ejecutarse en Macs de gama consumer con menos de 1 GB de memoria activa y contexto de 262K, usando decodificacion especulativa adaptativa como tecnica de aceleracion en el propio dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con cuantizacion ternaria (2 bits) y torre de vision; drafter DFlash2 de 4 capas (3 sliding de 2048 + 1 full attention) |
| Parametros totales | 2B (modelo objetivo, segun nombre y model card); no se detalla el desglose del drafter |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 262K (segun la model card) |
| Tipos de cuantizacion | 2 bits ternario (modelo objetivo); 4 bits (drafter DFlash2) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento
El modelo objetivo es Ternary-Bonsai-2-2B, una variante de Qwen3.5-2B de 2B parametros cuantizada de forma ternaria a 2 bits por Prism ML, con torre de vision incluida y sin modificar byte a byte en este empaquetado. La cuantizacion ternaria reduce el peso en disco y memoria a unos 1,12 GB para el modelo objetivo, manteniendo 24 capas en RAM con menos de 1 GB de memoria activa segun la telemetria del autor.

Sobre el modelo objetivo se acopla un drafter DFlash2 de 4 capas (3 capas de atencion deslizante de 2048 y 1 de atencion completa) con block_size=8, entrenado sobre 100.000 muestras con vLLM Speculators y pre-cuantizado a 4 bits (0,36 GB). La decodificacion especulativa utiliza una politica adaptativa de verificacion compacta-densa con anchos [1, 4, 8]: selecciona verificacion de 8 filas en rafagas de alta aceptacion y de 4 filas en prompts largos de codigo de 2K, manteniendo la salida del modelo objetivo sin perdida (100% lossless). El motor de inferencia es el de Astronomical con Metal y ordenacion de registros para 2 bits. No se detallan en la informacion disponible los datos de preentrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO).

## Capacidades
- Generacion de texto y razonamiento conversacional en ingles.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text): lectura de texto en imagenes, descripcion visual y preguntas sobre fotos.
- Generacion de codigo (la model card muestra rendimiento especifico en cargas de codigo corto y prompts de 2K).
- Contexto largo de hasta 262K tokens.
- Decodificacion especulativa integrada con drafter DFlash2 (draft-tree de 8 tokens) y verificacion adaptativa [1, 4, 8].
- Ejecucion local en Apple Silicon con MLX y el runtime Astronomical.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso
- Asistente conversacional local en Mac: el modelo responde en ingles con latencias bajas (240-300 tok/s en chat segun la model card) y contexto de 262K, adecuado para un asistente privado sin conexion que mantiene conversaciones largas en memoria.
- Lectura de documentos y recibos en imagen: el pipeline image-text-to-text permite extraer texto de fotos (por ejemplo, "Read the text in this photo" con receipt.png) directamente desde la linea de comandos con `astronomical respond --image`.
- Autocompletado y generacion de codigo en el editor: con 382,7 tok/s en cargas de codigo corto y 207 tok/s en prompts de 2K, es viable como asistente de codigo integrado en flujos locales de desarrollo en Apple Silicon.
- Prototipado rapido de aplicaciones multimodales: al ocupar 1,49 GB en disco y menos de 1 GB de RAM activa, permite iterar sobre pipelines de vision-lenguaje en portatiles sin GPU dedicada.
- Servidor de API local para aplicaciones: Astronomical expone una API local documentada, de modo que el modelo puede servir peticiones de texto e imagen a otras herramientas del equipo.
- Evaluacion de tecnicas de decodificacion especulativa: el paquete incluye drafter y politicas de verificacion adaptativa, util como referencia reproducible para investigar aceleracion de inferencia en modelos cuantizados.
- Procesamiento de contexto muy largo en local: con 262K de contexto y verificacion adaptativa, permite resumir o consultar documentos extensos en un Mac sin depender de la nube.

## Benchmarks y rendimiento
Los unicos datos publicados en la informacion disponible son mediciones de velocidad de decodificacion en Apple Silicon con el motor Metal de Astronomical, comparando decodificacion simple frente a DFlash2 con anchos de verificacion b=7 y b=3:

| Carga de trabajo | Decodificacion 1 token | DFlash2 (b=7) | DFlash2 (b=3) | Aceleracion maxima |
|---|---:|---:|---:|---:|
| Greedy corto (T=0.0) | 166,8 tok/s | 434,6 tok/s (4,58 k/r) | 385,5 tok/s (3,21 k/r) | 2,61x |
| Codigo corto (T=0.7) | 151,6 tok/s | 382,7 tok/s (4,34 k/r) | 349,1 tok/s (3,28 k/r) | 2,52x |
| Codigo largo 2K (T=0.7, 2 seeds) | 159,7 tok/s | 181,8 tok/s (2,48 k/r) | 207,0 tok/s (2,23 k/r, 10,8 ms/r) | 1,30x |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada: el paquete completo ocupa 1,49 GB en disco (1,12 GB modelo objetivo + 0,36 GB drafter); la telemetria del autor indica menos de 1 GB de memoria activa con las 24 capas en RAM.
- GPU recomendadas: Apple Silicon (Mac con macOS 14 o superior); el motor es Metal via MLX. No se documentan requisitos para GPU NVIDIA o AMD.
- Cabe en GPU consumer: si, en Macs Apple Silicon de gama consumer; existe ademas una variante hermana (`ahmedihamdy/Ternary-Bonsai-2-2B-ANE`) que ejecuta 128K de contexto integramente en el Apple Neural Engine con 0 GB de GPU.
- Opciones de despliegue: runtime Astronomical (aplicacion de escritorio, CLI y API local); libreria MLX. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 434,6 tok/s en greedy corto, 382,7 tok/s en codigo corto y 207,0 tok/s en codigo largo de 2K con DFlash2 b=3 (10,8 ms por ronda).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2-2B-MLX-2bit-vision-DFLASH2 | 2B (2 bits) + drafter 4 capas | 262K | Hasta 434,6 tok/s con DFlash2 en Apple Silicon | Apache 2.0 | Hugging Face (MLX, Astronomical) |
| prism-ml/Ternary-Bonsai-2-2B-mlx-2bit | 2B (2 bits) | No disponible | Decodificacion simple (~150-167 tok/s segun mediciones del paquete) | Apache 2.0 | Hugging Face |
| ahmedihamdy/Ternary-Bonsai-2-2B-ANE | 2B (2 bits) | 128K | Ejecucion en Apple Neural Engine, 0 GB GPU | Apache 2.0 | Hugging Face |
| rasyosef/Qwen3.5-2B-DFlash2 | Drafter de 4 capas | No disponible | Drafter de decodificacion especulativa | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- Idioma: solo ingles; no se declara soporte multilingue.
- Alcance del recuento de parametros sin verificar: el tamano de 2B proviene del nombre y la model card, no de un recuento verificado; no debe inferirse VRAM a partir de ese dato.
- Dependencia de plataforma: el paquete esta empaquetado para MLX y Apple Silicon; no es directamente usable en CUDA ni en CPU generica sin reconversion.
- Dependencia de runtime: las aceleraciones medidas (hasta 434,6 tok/s) corresponden al motor Metal de Astronomical con politicas de verificacion adaptativa; otros runtimes MLX pueden no reproducir esas cifras.
- Riesgo de alucinacion: no se documentan evaluaciones de calidad ni tasas de alucinacion; al ser un modelo de 2B cuantizado a 2 bits, cabe esperar precision limitada en tareas complejas de razonamiento o matematicas.
- Sesgos: no se documentan analisis de sesgos en la informacion disponible.
- Uso comercial: licencia Apache 2.0, permisiva; deben respetarse las atribuciones de los modelos base (Prism ML y rasyosef).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: el soporte de la comunidad y el mantenimiento son limitados.
- La cuantizacion ternaria de 2 bits puede degradar tareas sensibles a precision numerica; la model card no publica comparativas de calidad frente al modelo en precision completa.

## Enlaces
- Hugging Face: https://huggingface.co/ahmedihamdy/Ternary-Bonsai-2-2B-MLX-2bit-vision-DFLASH2
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-2B-mlx-2bit
- Drafter: https://huggingface.co/rasyosef/Qwen3.5-2B-DFlash2
- Variante Apple Neural Engine: https://huggingface.co/ahmedihamdy/Ternary-Bonsai-2-2B-ANE
- Astronomical (web): https://getastronomical.com/
- Astronomical (repositorio): https://github.com/aosama/astronomical
- Releases de macOS: https://github.com/aosama/astronomical/releases/latest
- Documentacion de API local: https://getastronomical.com/local-api.html
- Discord: https://discord.gg/E8a5qmhRhr

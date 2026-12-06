# assetsart/lokal-n1-18B-A3B

## Resumen

lokal-n1-inkling-2-mini es una destilación cuantizada y compactada del modelo Inkling 2 Mini de Thinking Machines Lab, publicada por el usuario independiente assetsart bajo licencia Apache 2.0. El modelo original es un transformer de tipo mezcla de expertos (MoE) con 24 capas, de las cuales las 12 centrales se ejecutan tres veces por token (diseño en bucle), 128 expertos por capa y 8 activos por token, con una ventana de contexto de hasta 1 millón de tokens. La aportación de lokal-n1 es reducir el peso en disco de 19,5 GB a 6,5 GB manteniendo la totalidad de los 3.072 expertos, mediante cuantización agresiva y destilación sobre datos públicos de uso de herramientas, agentes y código.

El modelo está orientado a tareas de agentes: llamadas a herramientas (tool calling), generación de código en varios lenguajes (Rust, TypeScript, Python, HTML, CSS, JavaScript), desarrollo web (React + TypeScript + Tailwind, Three.js) y flujos multi-paso. Incorpora además tres "habilidades" aprendidas durante la destilación (karpathy-guidelines, vibe-arch y bun) que el modelo original recibía inyectadas en el contexto y que lokal-n1 ha internalizado en sus pesos. Según el autor, cabe en una única GPU NVIDIA con aproximadamente 8 GB de VRAM más el contexto, o en un Mac con Apple Silicon de 16 GB mediante MLX.

Es relevante ahora porque demuestra que es posible destilar y cuantizar un MoE de grano fino conservando todos los expertos (no solo los más usados) y obtener un artefacto de 6,5 GB desplegable en hardware de consumo, con decodificación especulativa compatible y un servidor compatible con la API de OpenAI. No obstante, conviene señalar una discrepancia importante: la model card afirma "26,1B de parámetros en las formas de Inkling 2 Mini" y "unos 2,6B usados por token", mientras que el recuento real de safetensors del repositorio es de 6.222.355.968 parámetros; el identificador del modelo ("18B-A3B") tampoco coincide con ninguna de las dos cifras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (24 capas, las 12 centrales repetidas 3 veces por token), 128 expertos por capa, 8 activos por token; codigo de modelo propio `lokal_n1` |
| Parametros totales | 6.222.355.968 (recuento real de safetensors); la model card declara 26,1B "en las formas de Inkling 2 Mini" y el ID sugiere 18B: cifras contradictorias |
| Parametros activos | Aproximadamente 2,6B por token segun la model card (no verificado de forma independiente) |
| Longitud de contexto | Hasta 1.000.000 de tokens (heredado de Inkling 2 Mini) |
| Tipos de cuantizacion | Formato propio: 24 expertos por capa a 3 bits, 104 expertos como matrices binarias de bajo rango (~1,75 bits por peso en las 12 capas en bucle, 1,0 bits en el resto); atencion, tablas de tokens y codificador de vision a 4 bits; KV cache configurable a 4 bits (`--kv-bits 4`) |
| Idiomas soportados | Ingles (declarado); los datos de destilacion incluyen tambien tailandes (Wikipedia), pero no se declara soporte oficial |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout propio, no compatible con Transformers estandar ni con el codigo de Inkling 2) |

## Arquitectura y entrenamiento

La arquitectura sigue el diseño "loop" de Inkling 2 Mini: 24 capas en total, de las cuales las 12 intermedias se ejecutan tres veces por token, lo que multiplica la profundidad efectiva sin aumentar el numero de parametros almacenados. Cada capa es un MoE con 128 expertos y 8 activos por token, lo que da un total de 3.072 expertos en el modelo. La cuantizacion es heterogenea: los 24 expertos mas utilizados de cada capa se guardan a 3 bits, mientras que los otros 104 se representan como matrices binarias de bajo rango al estilo LittleBit (W ≈ diag(h)·sign(U)·diag(l)·sign(V)ᵀ·diag(g)), con un coste medio de aproximadamente 1,75 bits por peso en las capas en bucle y 1,0 bits en el resto. Atencion, tablas de tokens y codificador de vision se almacenan a 4 bits. El resultado pasa de 19,5 GB a 6,5 GB.

El entrenamiento consiste en una destilacion desde el modelo original: en cada posicion el modelo aprende la distribucion del siguiente token del profesor, sobre datos publicos de uso de herramientas, agentes y codigo (Rust, TypeScript, Python, HTML, CSS, JavaScript), transcripciones multiagente generadas por el modelo original, datos de desarrollo web (aplicaciones React + TypeScript + Tailwind, HTML/CSS, preguntas de frontend, componentes Tailwind, escenas Three.js) y texto general (Wikipedia en ingles y tailandes, chat, preguntas de trivia y puzles de busqueda multi-paso). No se menciona RLHF ni DPO. La innovacion destacable es la conservacion de todos los expertos con precision mixta y la incorporacion en pesos de tres habilidades que el profesor recibia por contexto (karpathy-guidelines, vibe-arch y bun).

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1M de tokens.
- Razonamiento con modo de "pensamiento" configurable mediante `reasoning_effort` (valores de 0 a 0,99 o etiquetas none, minimal, low, medium, high, xhigh, max); el autor recomienda medium (0,6).
- Llamadas a herramientas (tool calling) y function calling, expuestas en el servidor compatible con OpenAI de lokal.
- Flujos de agente y razonamiento multi-paso, incluidos dialogos multiagente.
- Generacion de codigo en Rust, TypeScript, Python, HTML, CSS y JavaScript.
- Desarrollo web: aplicaciones React + TypeScript + Tailwind, componentes, escenas Three.js.
- Capacidades de vision (pipeline image-text-to-text, codificador de vision cuantizado a 4 bits).
- Habilidades internalizadas: karpathy-guidelines (explicitar supuestos, codigo mas simple, cambios quirurgicos), vibe-arch (requisitos primero, luego stack y carpetas) y bun (TypeScript sobre Bun, no Node/npm).
- Soporte de streaming, imagenes y razonamiento en el servidor lokal.
- Capacidades multilingues limitadas: ingles declarado; tailandes presente en los datos de destilacion sin garantia de calidad.

## Casos de uso

- Agentes de codigo en produccion: el modelo puede integrarse en pipelines que requieran generacion y modificacion de codigo en Rust, TypeScript o Python, con soporte de tool calling para invocar compiladores, linters o tests, y con la habilidad karpathy-guidelines internalizada para producir cambios quirurgicos y explicitar supuestos.
- Asistente de desarrollo frontend: generacion de aplicaciones React + TypeScript + Tailwind y componentes a partir de requisitos, usando la habilidad vibe-arch para estructurar primero requisitos, stack y carpetas; adecuado por el entrenamiento especifico en este dominio.
- Automatizacion de tareas de navegacion y web work: el modelo puede gestionar flujos multi-paso con llamadas a herramientas (busqueda, extraccion, escritura de ficheros) gracias a su entrenamiento en transcripciones de agentes y a la ventana de 1M de tokens para mantener el estado de la tarea.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo (hasta 1M de tokens) que permiten mantener historial extenso y documentos de referencia sin truncar; el modo de razonamiento configurable permite ajustar latencia frente a calidad.
- Procesamiento de documentos con imagen: al ser un modelo image-text-to-text, puede extraer informacion de capturas, diagramas o interfaces y responder preguntas sobre ellas en un flujo conversacional.
- Prototipado en hardware de consumo: desarrolladores con una unica GPU NVIDIA de 8-16 GB o un Mac de 16 GB pueden desplegar el modelo localmente con lokal o MLX para experimentar con agentes y generacion de codigo sin coste de API.
- Evaluacion de tecnicas de cuantizacion: util como caso de estudio de destilacion con conservacion total de expertos y precision mixta para investigadores que trabajen en compresion de MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo proporciona mediciones de velocidad:

| Runtime | Hardware | 1 peticion (tok/s) | 8 peticiones (tok/s) | 32 peticiones (tok/s) |
|---|---|---|---|---|
| lokal | GPU Colab G4 | 182 | 882 | 2.085 |
| lokal `--draft` (DFlash2) | GPU Colab G4 | 597 | 1.910 | 3.354 |
| vLLM (fork) | GPU Colab G4 | 133 | 819 | 2.050 |

Lectura de prompts: aproximadamente 12.000 tok/s (1K tokens) y 15.700 tok/s (4K) con lokal; 12.600 y 16.200 con vLLM. En conversaciones largas con lokal y KV a 4 bits: 125 tok/s tras un prompt de 12K tokens, 111 tras 49K y 103 tras 73K. La ganancia del drafter depende de la previsibilidad del texto: en respuestas de chat una peticion pasa de 172 a 386 tok/s.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8 GB en GPU mas el espacio para el contexto (segun el autor); 7,6 GB en Mac con MLX.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 8-10 GB de VRAM; el autor ha medido en una GPU Colab G4 (equivalente a una NVIDIA T4/L4 de gama profesional). No se han publicado mediciones en A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 4070 en adelante), siempre que se reserve memoria para el contexto.
- Mac: si, en Apple Silicon con 16 GB mediante MLX.
- Opciones de despliegue: lokal (binario con kernels CUDA propios, servidor compatible con OpenAI y chat de terminal), vLLM (requiere un fork especifico), MLX en Mac. No se menciona soporte de llama.cpp, Ollama ni TGI, y el layout de pesos propio impide usarlos directamente.
- Latencia y throughput: ver tabla de la seccion anterior; la decodificacion especulativa con el drafter DFlash2 de Inkling 2 Mini multiplica por aproximadamente 3 el throughput en una peticion y por mas de 1,5 en regimen de muchas peticiones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| lokal-n1-inkling-2-mini | 6,2B reales (26,1B declarados en formas del original; ~2,6B activos) | 1M | Apache 2.0 | safetensors con layout propio; lokal, vLLM (fork), MLX | Destilado y cuantizado desde Inkling 2 Mini; 6,5 GB en disco |
| Inkling 2 Mini (thinkingmachines) | 26,1B (segun la model card) | 1M | Apache 2.0 | safetensors estandar | Modelo original; 19,5 GB en disco; requiere mas VRAM |
| Otros MoE de ~6-8B con contexto largo | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos verificados en la informacion proporcionada |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo con alternativas de la misma categoria; la comparacion anterior se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Discrepancia de cifras: el recuento real de safetensors (6,22B) no coincide con los 26,1B declarados en la model card ni con el "18B-A3B" del identificador; conviene verificar el comportamiento real antes de confiar en las cifras de parametros activos.
- La cuantizacion a 3 bits y a matrices binarias de bajo rango, junto con la destilacion, puede degradar la calidad respecto al modelo original; no se han publicado evaluaciones que cuantifiquen esa perdida.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la destilacion sobre datos generados por el propio profesor.
- Idiomas: solo se declara ingles; el soporte de castellano no esta garantizado y el tailandes aparece en los datos sin declaracion oficial.
- Temperatura 0 desaconsejada: el autor advierte que respuestas largas en modo greedy pueden entrar en bucle; se recomienda temperatura entre 0,6 y 1,0.
- El layout de pesos es propio y requiere el codigo `lokal_n1` o un fork de vLLM; no es compatible con el ecosistema Transformers estandar, llama.cpp, Ollama ni TGI.
- El proyecto no esta afiliado ni respaldado por Thinking Machines Lab; es un trabajo de un autor independiente con 225 descargas y 3 likes en el momento de la consulta, lo que implica poca validacion comunitaria.
- Licencia Apache 2.0 permite uso comercial, pero al ser un derivado conviene revisar las condiciones del modelo base (tambien Apache 2.0 segun la informacion disponible).
- El rendimiento medido corresponde a una GPU Colab G4; el throughput en otras GPU puede variar significativamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/assetsart/lokal-n1-inkling-2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio lokal: https://github.com/AssetsArt/lokal
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- LittleBit (tecnicas de cuantizacion binaria de bajo rango): https://github.com/mgiachetti/little-bit
- Habilidad karpathy-guidelines: https://github.com/multica-ai/andrej-karpathy-skills
- Habilidad vibe-arch: https://github.com/AssetsArt/vibe-arch

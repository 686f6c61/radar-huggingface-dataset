# master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF

## Resumen

Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF es una cuantizacion en formato GGUF de un modelo multimodal de 9B parametros derivado de Qwen/Qwen3.5-9B, publicado por el usuario master-is-six. Se trata de un fine-tuning orientado a computer-use y GUI grounding (localizacion de elementos en pantallas), con un post-entrenamiento que combina SFT y RL, y con las restricciones de seguridad del modelo base eliminadas (de ahi la etiqueta "Uncensored"). El resultado es un VLM capaz de tomar una captura de pantalla y devolver coordenadas de elementos de interfaz, ademas de mantener capacidades de texto, matematicas y codigo.

El modelo es relevante porque cubre un nicho concreto: agentes que operan interfaces graficas. Con 8.953.803.264 parametros reales y una ventana de contexto propia de la familia Qwen3.5, ofrece grounding de alta precision (94,42 en ScreenSpot-v2) en un tamano que cabe en GPUs de consumo si se cuantiza de forma agresiva. La distribucion en GGUF con cuantizaciones imatrix lo hace desplegable en llama.cpp, LM Studio y Ollama sin necesidad de infraestructura de servidor.

La ficha se basa exclusivamente en la informacion publicada en Hugging Face. El acceso al repositorio esta restringido (gated) y requiere aceptar condiciones. Los benchmarks declarados por el autor no estan verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) derivado de Qwen3.5; vision + lenguaje |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizaciones generadas mediante imatrix (niveles concretos no especificados en la informacion disponible) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 49,1 GB con multiples cuantizaciones) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal de la familia Qwen3.5 que procesa entradas de imagen y texto (pipeline image-text-to-text). Sobre esa base, el autor aplica un post-entrenamiento propio que combina SFT (supervised fine-tuning) y RL (reinforcement learning), segun las etiquetas del repositorio. El objetivo declarado del ajuste es el computer-use y el GUI grounding: el modelo aprende a interpretar capturas de pantalla y a emitir coordenadas o acciones sobre elementos de interfaz.

La innovacion principal no esta en la arquitectura, sino en el pipeline de datos y en el proceso de cuantizacion. Las cuantizaciones GGUF se generan con imatrix (importance matrix), lo que permite preservar mejor la calidad en niveles bajos de bits. El autor tambien publica una variante sin cuantizar (master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored) como modelo base del GGUF. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni el algoritmo de RL empleado.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento matematico: resolucion de problemas tipo GSM8K con un 87,95 de exact match segun el autor.
- Generacion de codigo: Pass@1 de 74,39 en HumanEval+.
- Seguimiento de instrucciones: 78,19 en prompt-level strict de IFEval.
- Razonamiento cientifico/multiple choice: 93,86 en ARC-Challenge (extraccion tipo chat).
- Computer-use y GUI grounding: localizacion de elementos de interfaz sobre capturas de pantalla, con 94,42 en ScreenSpot-v2 y 52,56 en ScreenSpot-Pro.
- Entrada multimodal image-text-to-text: acepta imagenes junto con texto.
- Compatibilidad con endpoints (etiqueta endpoints_compatible) y despliegue en llama.cpp, LM Studio y Ollama.
- Modo "uncensored": se han eliminado las restricciones de rechazo del modelo base, lo que amplia el rango de respuestas pero elimina salvaguardas.
- No se documenta soporte explicito de tool calling ni de audio en la informacion disponible.

## Casos de uso

- Agentes de automatizacion de escritorio: el modelo recibe una captura de pantalla y devuelve las coordenadas del boton o campo objetivo; su 94,42 en ScreenSpot-v2 lo hace adecuado para pipelines de clic automatizado en entornos controlados.
- Testing de interfaces graficas: integrado en suites de QA, el modelo puede localizar elementos por descripcion en lenguaje natural y validar que la UI renderiza lo esperado, reduciendo el mantenimiento de selectores fragiles.
- Asistentes de soporte tecnico con captura de pantalla: el usuario envia una imagen de su pantalla y el modelo identifica el menu o la opcion relevante, aprovechando la entrada image-text-to-text.
- Extraccion de informacion de documentos escaneados o capturas: al ser multimodal, puede leer texto en imagenes y responder preguntas sobre el contenido en ingles o chino.
- Generacion de codigo en pipelines de desarrollo: con 74,39 en HumanEval+ y contexto conversacional, sirve para autocompletar funciones y responder dudas tecnicas en local.
- Tutoria de matematicas y razonamiento: el 87,95 en GSM8K permite usarlo como asistente de resolucion de problemas paso a paso en despliegues sin conexion.
- Prototipado de agentes computer-use en investigacion: al estar en GGUF y con licencia Apache 2.0, se puede ejecutar en estaciones de trabajo con GPU de consumo para experimentar con politicas de accion sobre GUI.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Metrica | Resultado |
|---|---|---|
| ScreenSpot-v2 (Full 1.272) | Grounding accuracy | 94,42 |
| ScreenSpot-Pro (Full 1.581) | Grounding accuracy | 52,56 |
| GSM8K (Full 1.319) | Exact match | 87,95 |
| IFEval (Full 541) | Prompt-level strict | 78,19 |
| EvalPlus HumanEval+ (Full 164) | Pass@1 (Plus) | 74,39 |
| ARC-Challenge (Full 1.172, chat-extract) | Accuracy | 93,86 |

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 18 GB solo para pesos; en cuantizaciones GGUF de 4-5 bits, el peso baja a unos 5-6 GB, mas el overhead del proyector de vision y el contexto KV.
- GPU recomendadas: A100 40/80 GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16 ajustado o cuantizaciones altas; RTX 3090/4080 (16-24 GB) para cuantizaciones de 5-6 bits.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB usando cuantizaciones GGUF de 4 bits (Q4_K_M o similares), aunque el componente de vision anade memoria adicional.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (etiquetas del repo), y servidores compatibles con endpoints. No se confirma soporte de vLLM ni TGI para la variante GGUF multimodal.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF | ~8,95B | no disponible | VLM + GUI grounding, sin censura | Apache 2.0 | GGUF, acceso gated |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | VLM generalista con alineamiento de seguridad | Apache 2.0 (segun base) | Pesos safetensors |
| Modelos GUI-grounding de 7-9B (familia general) | 7-9B | variable | Grounding de pantalla | variable | variable |

La comparativa cuantitativa con alternativas concretas no esta disponible en la informacion proporcionada; los unicos datos numericos son los benchmarks declarados por el autor frente al modelo base, que no se incluyen en el repositorio.

## Limitaciones y advertencias

- Los benchmarks son autodeclarados y no estan verificados (campo verified: false); deben tomarse como orientativos.
- El modelo es "uncensored": se han eliminado las salvaguardas del modelo base, por lo que puede generar contenido inapropiado, peligroso o ilegal. No es apto para produccion orientada al publico sin filtros externos.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- El acceso esta restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede complicar la automatizacion de descargas en CI/CD.
- La licencia Apache 2.0 permite uso comercial, pero el caracter "uncensored" traslada al desplegador la responsabilidad legal y de moderacion.
- Riesgo de alucinacion en coordenadas de GUI: un fallo de grounding puede provocar clics en elementos incorrectos en entornos reales.
- No se documentan la longitud de contexto, el numero de tokens de entrenamiento ni la composicion del dataset, lo que dificulta evaluar la robustez fuera de los benchmarks declarados.
- El rendimiento en ScreenSpot-Pro (52,56) es notablemente inferior al de ScreenSpot-v2, lo que sugiere dificultades en interfaces densas o de alta resolucion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF
- Modelo base sin cuantizar (autor): https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset ScreenSpot-v2: https://huggingface.co/datasets/OS-Copilot/ScreenSpot-v2
- Dataset ScreenSpot-Pro: https://huggingface.co/datasets/likaixin/ScreenSpot-Pro
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset IFEval: https://huggingface.co/datasets/google/IFEval
- Dataset HumanEval+: https://huggingface.co/datasets/evalplus/humanevalplus
- Dataset ARC: https://huggingface.co/datasets/allenai/ai2_arc

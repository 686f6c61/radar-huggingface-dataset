# infosave/Embryo-340M-cmf

## Resumen

Embryo-340M-cmf es un modelo de lenguaje compacto de 340 millones de parametros desarrollado por infosave, disenado especificamente para function calling, uso de herramientas (tool use) y consultas sobre tablas en lenguaje natural sin acceso a red ni dependencias externas. Se ejecuta mediante el motor propio **cortiq** (implementado en Rust, con binarios para Linux, macOS y Windows), y se distribuye como un unico archivo de 1.010 MB en formato CMF (un cuantizado q8_2f), no como pesos de tipo safetensors.

El modelo destaca por su enfoque de "memoria constante": el estado de una conversacion se mantiene en unos 20,1 MB independientemente de que la ventana de contexto vaya de 512 a 131.072 tokens, gracias a mecanismos propietarios de atencion (o1-attention) y enrutamiento (resonance-routing, task-router). Ademas, incorpora una "capa de memoria de tablas" que permite ensenar al modelo un metodo nuevo con un solo ejemplo y guardarlo dentro del propio archivo CMF (crece unos 300 bytes por metodo).

Es relevante ahora porque propone una alternativa verificable y ligera frente a LLMs de gran tamano para tareas acotadas de agentes: con solo 340M de parametros consigue 50,5% en BFCL v4 (function calling) y 267/300 pasos exactos en llamadas de herramienta de Hermes Agent, con velocidad de generacion de 768 tok/s en RTX 3060. Es un experimento abierto (Apache 2.0) con articulo en arXiv.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mejoras propietarias: o1-attention, resonance-routing, task-router y capa de memoria CMF; memoria de estado constante (no crece con el contexto) |
| Parametros totales | 340 millones (340M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 512 a 131.072 tokens (estado de ~20,1 MB constante) |
| Tipos de cuantizacion | Formato CMF cuantizado q8_2f (cortiq); no se listan otras cuantizaciones disponibles |
| Idiomas soportados | Ingles y ruso (la model card anade que responde sobre identidad en siete idiomas distintos del par principal) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (un unico archivo .cmf de 1.010 MB); no compatible con cargadores Transformers |

## Arquitectura y entrenamiento

Embryo-340M-cmf es un transformer de 340 millones de parametros **(segun la informacion disponible no se detallan el numero de capas ni redes de atencion concretas mas alla de que la model card menciona una "soft mask on all 16 layers", lo que sugiere 16 capas)**. Incorpora dos componentes destacados: *o1-attention* (mecanismo de atencion orientado a razonamiento de tipo o1) y *resonance-routing* con un *task-router* que seleccionan dinamicamente rutas de procesamiento segun la tarea. Ademas, un "soft mask" de 245 KB sobre las neuronas de las 16 capas distingue tres tipos de cantidades ("cuantas filas", "cuantas por fila", "cuantas en total"); segun la model card, en 80 preguntas sobre temas no vistos obtiene 63 aciertos, 4 errores y 13 rechazos.

El entrenamiento se orienta a tres tareas concretas: function calling (BFCL v4 con 1.298 tareas), resolucion de preguntas sobre tablas combinando modelo + motor aritmetico externo, y generacion de llamadas de herramienta para el agente Hermes. La model card menciona cifras de ablation ("el archivo antes: 37,9% en BFCL; 13/300 en Hermes") que muestran experimentos comparativos entre versiones del mismo modelo. **No se publican en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si se empleo RLHF o DPO.** Una innovacion destacable es la capa de memoria de tablas: permite almacenar metodos (sumar, minimo, maximo, agrupar, producto, etc.) en el propio archivo, sin modificar pesos, y aplicarlos a tablas nuevas.

## Capacidades

- Generacion de texto en ingles y ruso, con salida greedy por defecto y bloque de razonamiento separado (etiquetas think que devuelven en el campo `reasoning_content`).
- Function calling / tool calling orientado a BFCL v4 (50,5% de acierto).
- Uso de agentes y multi-step reasoning, con soporte especifico para llamadas de herramienta de Hermes Agent (267/300 pasos exactos).
- Consultas en lenguaje natural sobre tablas CSV: el modelo selecciona operacion y columna, y el motor cortiq realiza la aritmetica exacta.
- Metodos de agregacion soportados: sum, smallest, largest, which has the least, which has the most, agrupacion, unidades por grupo y producto.
- Aprendizaje en un disparo de metodos nuevos sobre tablas ("show one example"), guardado en el propio archivo CMF (~300 bytes por metodo).
- Memoria de estado constante en conversaciones largas (512 a 131.072 tokens con ~20,1 MB de estado).
- Identidad: responde quien es y quien lo creo en siete idiomas no vistos durante el entrenamiento (283/322 correctas).
- Deteccion de condiciones no aplicables: rechaza explicitamente preguntas con condiciones en las que la tabla no puede aplicarse (86/86 rechazos).

## Casos de uso

- Analisis de tablas en lenguaje natural sin Python ni pandas: el usuario envia la tabla en CSV y una pregunta como "¿que colegio tiene mas alumnos en total?", y el modelo selecciona la operacion; perfecto para integrarlo en notebooks, formularios o bots de consulta donde no se quiere ejecutar codigo arbitrario.
- Atencion al cliente y asistentes sobre catalogos tabulares: gracias al estado constante de ~20 MB y ventana de hasta 131.072 tokens, sirve para consultas multi-turno sobre inventarios, tarifas o listados con miles de filas sin que la memoria crezca.
- Agentes que llaman funciones en produccion: por su soporte de BFCL v4 y compatibilidad con Hermes Agent, encaja en pipelines de orquestacion donde las herramientas son operaciones de negocio concretas y se requiere baja latencia.
- Despliegue en edge / on-premise: 340M y un unico archivo de 1.010 MB permiten ejecutar inferencia local en portatiles o equipos con GPU consumer (RTX 3060, Apple M4) a 225-768 tok/s, util para entornos aislados o sin red.
- Servidor local compatible con OpenAI: el subcomando `cortiq serve` expone un endpoint `/v1` compatible con clientes tipo Hermes, lo que permite conectar asistentes existentes a un backend sin dependencias Python.
- Formacion de metodos sobre tablas propias en dominios verticales (panaderias, hoteles, colegios, teatros, huertos): se muestra un ejemplo por metodo y el modelo reutiliza ese metodo en nuevas tablas y en el otro idioma (ingles/ruso).
- Deteccion de preguntas invalidas antes de ejecutar: el modelo declina preguntas fuera de su dominio (por ejemplo, con filtros o condiciones que la tabla no permite) para evitar respuestas erroneas.
- Identidad y catalogacion multi-idioma: por sus respuestas consistentes sobre identidad en siete idiomas, se puede usar como componente de enrutado en asistentes multilingues.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Tarea | Resultado |
|---|---|
| Preguntas nuevas sobre tablas tras un ejemplo por metodo | 204/234 correctas, 30 rechazadas, ninguna incorrecta |
| Preguntas con condicion no aplicable | 86/86 rechazadas |
| BFCL v4 (1.298 tareas) | 50,5% (version anterior: 37,9%) |
| Identidad en 7 idiomas (322 preguntas) | 283 correctas; 0 de 1.400 comandos tomados por identidad |
| Llamadas de herramienta Hermes Agent (300 pasos) | 267/300 exactos (version anterior: 13) |
| Estado de dialogo, 512-131.072 tokens | 20,1 MB constantes |
| Velocidad de generacion | 768 tok/s (RTX 3060), 342 tok/s (M4 GPU), 225 tok/s (M4 CPU) |
| Skill de cantidades (80 preguntas sobre temas no vistos) | 63 correctas, 4 errores, 13 rechazos |

No se han publicado en la informacion disponible resultados en benchmarks genericos como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- El archivo pesa 1.010 MB en cuantizacion q8_2f; por tanto cabe holgadamente en cualquier GPU consumer con ≥2 GB de VRAM efectiva (probablemente incluso en iGPU con GPU offload).
- Ejecucion en CPU soportada (modo `CMF_GPU=0`) y en GPU via Vulkan (wgpu), Apple Metal (M4) y NVIDIA CUDA.
- GPU recomendadas: RTX 3060 (referencia medida en la model card, 768 tok/s), Apple M4 (342 tok/s en GPU, 225 tok/s en CPU); cualquier GPU con ≥2 GB VRAM deberia servir.
- Despliegue: motor `cortiq` (CLI y servidor compatible OpenAI). **No se indica soporte para vLLM, llama.cpp, Ollama ni TGI**; la model card advierte explicitamente que el archivo no se cargue con Transformers, solo con `cortiq`.
- Latencia y throughput: 768 tok/s en RTX 3060, 342 tok/s en M4 GPU y 225 tok/s en M4 CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| Embryo-340M-cmf | 340M | 512-131.072 (estado constante) | Apache 2.0 | CMF (q8_2f) | Enfocado a function calling y tablas; requiere motor cortiq |
| Qwen2.5-0.5B-Instruct | ~500M | 32.768 | Apache 2.0 | safetensors, GGUF | Transformer generalista, amplio ecosistema |
| SmolLM2-360M-Instruct | ~360M | ~8.192 | Apache 2.0 | safetensors, GGUF | Generalista, sin function calling nativo destacable |
| Phi-3-mini (3.8B) | 3,8B | 4.096-128k | MIT | safetensors, GGUF | Escala superior; mayores requisitos de hardware |

Los datos de Qwen2.5, SmolLM2 y Phi-3 se incluyen como referencia de categoria; no se dispone de comparativa publicada por el autor frente a ellos. El eje diferencial de Embryo-340M es la memoria constante, el soporte de function calling y la memoria de tablas persistida en archivo; a cambio, pierde portabilidad (formato CMF propietario).

## Limitaciones y advertencias

- **No compatible con Transformers ni con GGUF**: solo funciona con `cortiq`; cualquier pipeline que dependa de Hugging Face Transformers, vLLM, llama.cpp u Ollama no puede cargar este archivo directamente.
- **Limitado a tareas de tablas y function calling**: rechaza explicitamente cualquier pregunta con condiciones ("plazas rojas", "en los dos primeros colegios"), y declina dominios no entrenados (13/80 rechazos en el test de cantidades).
- **Idiomas principales restringidos a ingles y ruso**; el soporte de otros idiomas se limita a identidad, no a generacion libre.
- **Capa de memoria modificable**: la model card advierte que los archivos CMF con memoria de tablas guardan nombres y metodos en texto plano; no se deben publicar copias con nombres privados.
- **Anclaje al motor**: la aritmetica exacta la hace el motor, no el modelo; la calidad de las respuestas sobre tablas depende de que el modelo elija bien la operacion y la columna (en el test publicado, 30/234 se rechazaron sin error).
- **Caveat de confianza**: los benchmarks son auto-reportados por el autor (mencion de "archivo antes: 37,9%" y "13/300"), sin comparativa publica independiente ni articulo en conferencia verificable localmente (el arXiv citado, 2612.17348, es de diciembre de 2026 y su contenido no esta disponible en la informacion proporcionada).
- **Salida greedy por defecto**: la model card indica salida greedy y salida separada de bloques think; puede limitar la creatividad en generacion abierta.
- **Cuantizacion unica publicada**: solo q8_2f bajo el formato CMF; no se anuncian versiones de menor precision para hardware extremadamente restringido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Embryo-340M-cmf
- Pagina de autor en Hugging Face: https://huggingface.co/infosave
- Demo en navegador: https://infosave-embryo-340m.hf.space/?lang=en
- Descarga directa del archivo: https://huggingface.co/infosave/Embryo-340M-cmf/resolve/main/embryo-340m-alpha-tools-q8_2f.cmf
- Documentacion de la memoria de tablas: https://github.com/infosave2007/cmf/blob/master/docs/hf/embryo-340m/FIELD.md
- Configuracion, servidor y formato: https://github.com/infosave2007/cmf/blob/master/docs/hf/embryo-340m/ONE.md
- Repositorio principal: https://github.com/infosave2007/cmf
- Binarios precompilados (releases): https://github.com/infosave2007/cmf/releases
- Crate de Rust cortiq-core: https://crates.io/crates/cortiq-core
- Articulo arXiv: https://arxiv.org/abs/2612.17348

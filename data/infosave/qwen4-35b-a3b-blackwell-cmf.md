# infosave/Qwen4-35B-A3B-Blackwell-cmf

## Resumen
Qwen4-35B-A3B-Blackwell-cmf es una cuantizacion en formato CMF del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario infosave y orientada especificamente a tarjetas NVIDIA Blackwell (compute capability 12.0). Empaqueta el modelo base como un unico fichero CMF en el que los expertos de la mezcla se almacenan en NVFP4, el formato de 4 bits que los tensor cores de Blackwell multiplican directamente, junto con dos drafters para decodificacion especulativa (DFlash 2 y la cabeza MTP del propio modelo) y el codificador de vision, lo que habilita el procesamiento de imagen y texto.

El modelo base es un Mixture-of-Experts de 35.000 millones de parametros totales con 3.000 millones activos, capaz de leer imagenes y de trabajar con ventanas de contexto de hasta 131.072 tokens. La relevancia de esta publicacion radica en que demuestra la ejecucion de un MoE de ese tamano sobre hardware consumer Blackwell con solo 16 GB de VRAM, paginando desde RAM los expertos que no caben en la tarjeta. El motor de inferencia es cortiq, una implementacion en Rust sin dependencias de Python que expone una API compatible con OpenAI.

El repositorio ocupa 34,8 GB y se distribuye bajo licencia Apache 2.0. El autor reporta velocidades de decodificacion de entre 444 y 921 tokens por segundo en una RTX PRO 6000 Blackwell de 96 GB, y de 465 tokens por segundo de media con solo 16 GB libres de la misma tarjeta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y codificador de vision (ViT de 27 bloques) |
| Parametros totales | 35 000 millones aproximados (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3 000 millones aproximados |
| Longitud de contexto | 131 072 tokens (CMF_MAX_SEQ) |
| Tipos de cuantizacion | NVFP4 / FP4 para los expertos; el fichero hermano Qwen4-35B-A3B-cmf ofrece q8_2f y q4tp |
| Idiomas soportados | en, ru, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (fichero unico `qwen4-35b-a3b-nvfp4.cmf`), vision en `qwen4-35b-a3b.vision.cmf` |

## Arquitectura y entrenamiento
El modelo base es un Mixture-of-Experts de Qwen con aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token. La variante publicada por infosave no reentrena el modelo: lo cuantiza y lo reempaqueta en un unico contenedor CMF pensado para cargarse con el motor cortiq. Los expertos se almacenan en NVFP4, un formato de 4 bits con escala por bloque que los tensor cores FP4 de Blackwell consumen de forma nativa, evitando el coste de descomprimir a FP16 o BF16 durante la multiplicacion.

Junto al peso principal el paquete incluye tres componentes adicionales: dos drafters para decodificacion especulativa (DFlash 2 y la cabeza MTP del propio modelo), una tabla de n-gramas de 11,4 GB que permanece en RAM y un perfil de enrutamiento de expertos. Tambien incorpora el codificador de vision, un ViT de 27 bloques almacenado en `qwen4-35b-a3b.vision.cmf`. El autor no detalla el volumen ni la composicion del corpus de entrenamiento del modelo base, ni si se aplicaron fases de RLHF o DPO; esa informacion no esta disponible en la documentacion proporcionada.

## Capacidades
- Generacion de texto autoregresiva con modo de razonamiento configurable (`enable_thinking`, `reasoning_effort`, `--no-think` y `--greedy`).
- Comprension de imagenes y respuesta sobre ellas: elf pipeline declarado es `image-text-to-text` y el codificador de vision procesa imagenes como una de 1600x1200 en 0,48 s.
- Generacion de codigo, incluida la capacidad de mantener el ritmo tras prompts largos (746 tok/s tras 27 200 tokens y 689 tok/s tras 91 400 tokens en la medicion del autor).
- Generacion de JSON estructurado y continuacion de prompts mediante los endpoints `/v1/chat/completions` y `/v1/completions`.
- Decodificacion especulativa integrada mediante DFlash 2 y la cabeza MTP, que acelera la generacion de forma transparente al usuario.
- Multilinguismo limitado a ingles, ruso y chino segun los metadatos del modelo.
- Compatibilidad con la API de OpenAI, incluido streaming de respuestas (`stream: true`).
- Inferencia en CPU disponible en cortiq 0.9.47 sin CUDA, a 8-13 tok/s medidos en 16 GB de RAM.

## Casos de uso
- Atencion al cliente multilingue: el modelo cubre ingles, ruso y chino y mantiene ventanas de hasta 131 072 tokens, lo que permite conservar el historial completo de una conversacion larga sin truncar contexto.
- Generacion de codigo en produccion: el autor reporta 847 tok/s en tareas de codigo y perplejidad de 2,947 sobre codigo fuente, lo que lo hace adecuado para autocompletado y generacion de funciones dentro de pipelines de desarrollo.
- Asistente de documentacion tecnica con imagenes: al incorporar un ViT de 27 bloques puede leer capturas de pantalla, diagramas o esquemas y responder preguntas sobre ellos con una latencia de 0,48 s por imagen de 1600x1200.
- Extraccion de datos estructurados: los 921 tok/s medidos en JSON lo posicionan para tareas de conversion de texto libre a JSON en procesos batch o de integracion de datos.
- Despliegue en estaciones de trabajo con una sola GPU Blackwell de 16 GB: el modo de paginacion de expertos desde RAM permite servir el modelo en tarjetas RTX 50 o RTX PRO Blackwell sin adquirir hardware de centro de datos.
- Servidor interno compatible con OpenAI: `cortiq serve` expone `/v1/chat/completions`, `/v1/models` y `/healthz`, de modo que cualquier cliente que use el SDK de OpenAI puede conectarse cambiando unicamente la URL base, sin capa de traduccion.
- Prototipado de agentes con decodificacion especulativa: la inclusion de dos drafters reduce la latencia por token, algo relevante en bucles de razonamiento de varios pasos donde el tiempo de respuesta es critico.

## Benchmarks y rendimiento
El autor publica mediciones de velocidad y perplejidad, pero no resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras declaradas, obtenidas con cortiq 0.9.74 en una RTX PRO 6000 Blackwell de 96 GB con `cortiq serve`, una peticion a la vez, temperatura 0,7 y modo thinking desactivado, son las siguientes:

| Metrica | Tarjeta completa (96 GB) | 16 GB libres |
|---|---|---|
| Decodificacion media | 600 tok/s | 465 tok/s |
| Decodificacion en codigo | 847 tok/s | 680 tok/s |
| Decodificacion en JSON | 921 tok/s | 764 tok/s |
| Decodificacion en prosa | 457 tok/s | 364 tok/s |
| Decodificacion en ruso | 444 tok/s | 318 tok/s |
| Decodificacion greedy | 623 tok/s | no disponible |
| Prefill de 27 200 tokens | 1,0 s | 1,7 s |
| Prefill de 91 400 tokens | 3,6 s | no disponible |
| Perplejidad wikitext-2 | 6,787 | no disponible |
| Perplejidad codigo fuente | 2,947 | no disponible |
| Imagen 1600x1200 (leer y responder) | 0,48 s | 0,79 s |

La perplejidad se compara con el fichero `q4tp` del mismo proyecto, que obtiene 6,818 en wikitext-2 y 2,960 en codigo fuente, valores ligeramente peores que los del fichero NVFP4. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Tarjeta compatible: NVIDIA Blackwell con compute capability 12.0 (RTX 50 y RTX PRO Blackwell). Solo se ha medido el modelo en una RTX PRO 6000 Blackwell.
- VRAM minima: 16 GB. Por debajo de 26 GB el motor conserva en la tarjeta los expertos mas usados y lee el resto desde RAM, con un pico medido de 15,7 GB de VRAM en una tarjeta de 16 GB.
- VRAM con todos los expertos en tarjeta: 24-25 GB para prompts de hasta 33 000 tokens; aproximadamente 29 GB si se cachea la ventana completa de 131 072 tokens.
- Memoria de sistema: la tabla de n-gramas de 11,4 GB reside siempre en RAM; en tarjetas de menos de 26 GB se suman los expertos paginados con memoria bloqueada, con un pico medido de 36 GB de RAM en una configuracion de 16 GB de VRAM.
- CUDA: se requieren NVRTC y cuBLAS del CUDA Toolkit 12.8 o superior (12.9 o superior para los tensor cores FP4). En Linux, `libnvrtc` y `libcublas` en el path de librerias; en Windows, `nvrtc64_120_0.dll` y `cublas64_12.dll` de un toolkit 12.x en el PATH.
- Motor: cortiq 0.9.74 o superior para las velocidades declaradas, 0.9.47 o superior para ejecutar, compilado con `--features cuda`, y 0.9.48 o superior para el procesamiento de imagenes.
- Opciones de despliegue: `cortiq run` para generacion puntual y `cortiq serve` como API HTTP compatible con OpenAI con pagina web en el mismo puerto. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento en CPU: 8-13 tok/s en 16 GB de RAM con cortiq 0.9.47 sin CUDA.
- Primera ejecucion: la compilacion de kernels GPU tarda algo mas de un minuto y se cachea en `~/.cache/cortiq/cuda`; los arranques posteriores la omiten.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Harware objetivo |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Blackwell-cmf | 35B totales / 3B activos | 131 072 | NVFP4 / FP4 | Apache 2.0 | NVIDIA Blackwell, 16 GB+ |
| Qwen4-35B-A3B-cmf | 35B totales / 3B activos | 131 072 | q8_2f, q4tp | Apache 2.0 | Otras GPU, Mac y CPU |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 131 072 | pesos sin cuantizar | Apache 2.0 | GPU de mayor VRAM |

La alternativa mas directa es el fichero hermano Qwen4-35B-A3B-cmf del mismo autor, que sacrifica el rendimiento en Blackwell a cambio de portabilidad: su variante `q8_2f` alcanza 190 tok/s en dos Tesla V100, segun la documentacion. El modelo base sin cuantizar ofrece las mismas capacidades pero requiere VRAM muy superior a la del fichero NVFP4. No se han encontrado en la informacion disponible otros modelos comparables de terceros con datos de rendimiento verificables.

## Limitaciones y advertencias
- El modelo solo se ha medido en una tarjeta concreta (RTX PRO 6000 Blackwell de 96 GB); las cifras con 16 GB corresponden a esa misma tarjeta limitada por memoria, no a una RTX 50 de consumo, por lo que el rendimiento real en tarjetas de gama consumer puede diferir.
- Dependencia fuerte de CUDA Toolkit 12.8 o superior (12.9 para tensor cores FP4). En Windows, cortiq 0.9.47 no carga las DLL de la version 13.x del toolkit.
- Idiomas limitados a ingles, ruso y chino segun los metadatos; el espanol no figura entre ellos, por lo que la calidad en castellano no esta respaldada por la documentacion del autor.
- El modelo base presenta perplejidad de 6,787 en wikitext-2, pero no hay evaluaciones de sesgos, alucinacion o seguridad publicadas.
- El servidor no comprueba API key y por defecto escucha en todas las interfaces; si se expone fuera de localhost debe aislarse por red. El propio autor recomienda `--host 127.0.0.1` para uso local.
- Riesgo de alucinacion no cuantificado y entrenamiento del modelo base no documentado en la informacion disponible.
- Los expertos paginados consumen hasta 36 GB de RAM en configuraciones de 16 GB de VRAM, lo que puede ser limitante en equipos con poca memoria de sistema.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones de la cuantizacion dependen del repositorio CMF, cuyo detalle no se incluye en la informacion disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/infosave/Qwen4-35B-A3B-Blackwell-cmf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fichero hermano para otras GPU, Mac y CPU: https://huggingface.co/infosave/Qwen4-35B-A3B-cmf
- Proyecto CMF en GitHub: https://github.com/infosave2007/cmf
- Crate cortiq-core en crates.io: https://crates.io/crates/cortiq-core
- Perfil del autor en Hugging Face: https://huggingface.co/infosave

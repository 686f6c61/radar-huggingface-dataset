# jjwsl/qwen4-35b-a3b-llamafile

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Qwen (Alibaba). Con aproximadamente 35 mil millones de parametros totales y unos 3 mil millones activos por token, ofrece un equilibrio entre capacidad y eficiencia computacional que permite su ejecucion en CPU. El modelo soporta entrada de imagen y texto (pipeline image-text-to-text), dispone de una ventana de contexto nativa de 1.048.576 tokens y un modo de razonamiento configurable.

Esta ficha documenta el repositorio `jjwsl/qwen4-35b-a3b-llamafile`, una compilacion no oficial en formato llamafile de un solo archivo, empaquetada con la cuantizacion UD-Q4_K_M. El autor (jjwsl) no tiene vinculacion con Qwen ni con Mozilla. La build incluye un motor parcheado de llamafile 0.10.7 que incorpora el soporte de Qwen4 retroportado desde llama.cpp (PR #33626), ya que la version estandar de llamafile falla con el error `unknown pre-tokenizer type: 'qwen4'`.

La relevancia de este artefacto es practica: permite ejecutar un modelo MoE de 35B con capacidades multimodales y de razonamiento en hardware de consumo (CPU x86-64 con AVX, o GPU via Vulkan/CUDA) mediante un unico archivo ejecutable, sin necesidad de instalar un stack de inferencia completo. El repositorio ocupa 36,6 GB y esta publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en transformer; detalles internos de la arquitectura no disponibles |
| Parametros totales | Aproximadamente 35 mil millones |
| Parametros activos | Aproximadamente 3 mil millones por token |
| Longitud de contexto | 1.048.576 tokens nativos; por defecto 32.768 en el bundle |
| Tipos de cuantizacion | UD-Q4_K_M (unica incluida en este repositorio); proyector de imagen en F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Llamafile (ejecutable con GGUF embebido), GGUF, proyector de imagen GGUF F16 |
| Tamano del repositorio | 36,6 GB |
| Backends de GPU | CUDA (compute capability 7.5 o superior) y Vulkan; ROCm no incluido |
| Modo de razonamiento | Activo por defecto; niveles xhigh, high, low, off |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con aproximadamente 35B parametros totales y unos 3B activos por token, lo que reduce el coste computacional por token y permite inferencia viable en CPU. El pipeline declarado es image-text-to-text, por lo que integra un proyector visual (mmproj en F16) que habilita la entrada de imagenes junto al texto. La informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron fases de RLHF o DPO.

La innovacion tecnica principal de este repositorio no reside en el modelo sino en el empaquetado: un motor llamafile 0.10.7 parcheado que retroporta el soporte de Qwen4 desde llama.cpp (PR #33626), con backends CUDA y Vulkan embebidos en el ejecutable para Windows y disponibles como bibliotecas `.so` en Linux. El bundle incorpora los dos archivos GGUF de la cuantizacion UD-Q4_K_M (modelo y tabla de n-gram), el proyector de imagen y ajustes por defecto. La tabla de n-gram ocupa 11,5 GB, un dato relevante para la planificacion de memoria.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable (niveles xhigh, high, low, off); la salida de razonamiento se devuelve en el campo `reasoning_content`, separada de la respuesta final.
- Comprension de imagenes: entrada image-text-to-text mediante el proyector F16 incluido en el bundle.
- Tool calling y salida con esquema JSON, verificados por el autor en sus pruebas.
- Conversaciones multi-turno con contexto muy largo (hasta 1.048.576 tokens nativos).
- API compatible con OpenAI y con un estilo de API similar a Anthropic, segun las pruebas del autor.
- Interfaz de chat en terminal y UI web en el puerto 8080.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de razonamiento en estaciones de trabajo sin GPU dedicada: al tener unos 3B parametros activos, el modelo se ejecuta a velocidad util en CPU x86-64 con AVX, lo que permite desplegar un asistente local con modo de pensamiento en equipos de sobremesa.
- Analisis de documentos e imagenes combinados: el proyector F16 permite pasar capturas, diagramas o fotos junto a preguntas de texto, util para extraer informacion de documentacion tecnica escaneada o interfaces de usuario.
- Procesamiento de contextos extensos: con 1.048.576 tokens nativos, el modelo puede ingerir repositorios de codigo, expedientes completos o transcripciones largas en una sola pasada, aunque en la practica el bundle arranca con 32.768 tokens por defecto por consumo de memoria.
- Automatizacion con tool calling: la salida JSON validada y el soporte de llamadas a funciones permiten integrar el modelo en flujos de agentes que consultan APIs o bases de datos, con la API compatible con OpenAI como interfaz de integracion.
- Prototipado rapido y demos portables: al ser un unico archivo ejecutable con pesos embebidos, se puede distribuir un entorno funcional a equipos de investigacion sin instalar dependencias, lo que simplifica la reproducibilidad de experimentos.
- Despliegue en Windows con GPU AMD: la ruta Vulkan documentada (`--gpu vulkan -ngl 999 -ot per_layer_token_embd=CPU`) permite aprovechar la GPU en equipos Windows con graficas AMD, manteniendo la tabla de n-gram en RAM del sistema.
- Evaluacion comparativa de cuantizaciones: el bundle sirve como referencia para medir la calidad de UD-Q4_K_M frente a otras cuantizaciones del mismo modelo base en tareas de texto y vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta pruebas funcionales en un Ryzen AI MAX+ 395 (Radeon 8060S, 128 GB) bajo Windows 11 y WSL Ubuntu 24.04: carga sin flags de workaround, resultados correctos en texto, tool calling, salida con esquema JSON, multi-turno, API estilo Anthropic e imagen, y coincidencia de conteo de tokens de prompt con llama.cpp b12977 en 5 de 6 peticiones (una diferencia de un token, 245 frente a 244, en un seguimiento con resultado de herramienta).

## Requisitos de hardware

- RAM: aproximadamente 40 GB de RAM o RAM mas VRAM; los pesos se mapean en memoria desde el archivo.
- CPU: x86-64 con AVX; Windows 10/11 o Linux.
- GPU NVIDIA: CUDA con compute capability 7.5 o superior (RTX 20 / GTX 16 en adelante); el autor indica que CUDA no esta probado con esta build.
- GPU AMD u otras con Vulkan: backend Vulkan incluido; en Windows el driver AMD limita un buffer de GPU a 2 GiB, por lo que la tabla de n-gram de 11,5 GB permanece en RAM del sistema mediante `-ot per_layer_token_embd=CPU`.
- GPU de consumo: cabe en equipos con 128 GB de memoria unificada como el Ryzen AI MAX+ 395 probado; en GPUs discretas de consumo la viabilidad depende de la VRAM disponible frente a los 36,1 GB del bundle.
- Despliegue: llamafile (motor parcheado incluido), con UI web y API compatible con OpenAI; no se documentan opciones con vLLM, TGI u Ollama en este repositorio.
- Latencia y throughput: no disponibles; el autor solo afirma velocidad util en CPU gracias a los 3B parametros activos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este bundle, jjwsl) | ~35B totales, ~3B activos | 1.048.576 tokens | Apache 2.0 | Llamafile / GGUF UD-Q4_K_M | Build no oficial con motor parcheado; vision y thinking |
| Qwen/Qwen4-35B-A3B (oficial) | ~35B totales, ~3B activos | 1.048.576 tokens | Apache 2.0 | Pesos originales (formato no detallado) | Modelo base oficial; requiere stack de inferencia propio |
| Alternativas de tamano y tarea similares | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- Build no oficial: no esta hecha ni respaldada por Qwen ni por Mozilla; el soporte de Qwen4 en llamafile es un parche retroportado y podria divergir del comportamiento de llama.cpp upstream.
- El motor estandar llamafile 0.10.7 no puede ejecutar este modelo (`unknown pre-tokenizer type: 'qwen4'`); es imprescindible usar el motor incluido.
- En Windows el bundle supera los 4 GB y no se puede ejecutar directamente; hay que lanzarlo a traves de `llamafile-qwen4.exe` y pasar el primer GGUF tras `@`.
- Al ejecutar mediante el motor en Windows, los ajustes por defecto del bundle no se leen; es necesario especificar manualmente contexto y parametros de muestreo.
- El escaner de Hugging Face puede marcar los archivos como sospechosos por ser ejecutables; el autor recomienda verificar los hashes SHA-256 antes de ejecutarlos.
- CUDA y el uso de GPU en Linux estan sin probar segun el autor; ROCm no esta incluido.
- La tabla de n-gram de 11,5 GB condiciona el despliegue en GPU AMD bajo Windows y obliga a mantenerla en RAM.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones especificas en la informacion disponible.
- Idiomas soportados no declarados; no se puede garantizar calidad multilingue sin evaluacion propia.
- Licencia Apache 2.0 permite uso comercial, pero el caracter no oficial de la build traslada al usuario la responsabilidad de validacion en produccion.
- En WSL puede aparecer `Invalid argument` si la interoperabilidad de Windows captura el archivo; requiere registrar el cargador APE segun la documentacion de llamafile.

## Enlaces

- Repositorio del bundle: https://huggingface.co/jjwsl/qwen4-35b-a3b-llamafile
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fork del motor parcheado: https://github.com/thejjw/llamafile/tree/feat/qwen4-35b-a3b
- PR de llama.cpp con soporte Qwen4: https://github.com/ggml-org/llama.cpp/pull/33626
- Proyecto llamafile: https://github.com/mozilla-ai/llamafile
- Documentacion de llamafile: https://docs.mozilla.ai/llamafile
- Backends GPU de referencia: https://huggingface.co/mozilla-ai/llamafile_0.10

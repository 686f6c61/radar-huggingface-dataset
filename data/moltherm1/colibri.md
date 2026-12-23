# moltherm1/colibri

## Resumen

colibri es un motor de inferencia escrito en C, sin dependencias de GPU, disenado para ejecutar modelos de lenguaje de arquitectura mixture-of-experts (MoE) de gran tamano (cientos de miles de millones de parametros) en equipos de consumo. Su enfoque consiste en mantener en RAM unicamente la parte del modelo que se activa por token y leer los expertos restantes desde disco cuando el modelo los solicita, reduciendo drasticamente los requisitos de memoria frente a una carga completa de pesos.

El proyecto lo mantiene el usuario JustVugg (publicado en Hugging Face bajo el identificador moltherm1/colibri) y se distribuye como codigo abierto con un unico fichero C por familia de modelos. La version 2.4.0 documentada en la model card soporta trece motores: diez para modelos de lenguaje (GLM-5.2/5.3, GLM-5.3-Flash, Inkling, Kimi K3 y K3.1 Pro, DeepSeek V4 Flash y V4.1 Flash, MiMo-V2.6 Flash y Pro, Qwen3.8-Flash-Next, Qwen4-35B-A3B, Qwen3.6, Qwen3-Coder, Qwen3.8-27B, Flint, Muse Spark Open, LFM3-VL y OLMoE), uno de generacion de imagenes (Qwen-Image-2.1) y dos de decision (Laya y GLiNER2.5-Decide), mas Clef sobre el motor Qwen3.6.

Es relevante porque propone una alternativa practica al despliegue de modelos MoE masivos sin infraestructura de GPU: requiere un minimo de 8 GB de RAM (16 GB recomendado), 22 GB de disco libre para el modelo mas pequeno y conexion a internet, con soporte opcional de aceleracion por Vulkan y CUDA. El repositorio de Hugging Face asociado tiene un tamano de 0.0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia en C para modelos MoE (transformer mixture-of-experts); no es un modelo unico sino un runtime multi-familia |
| Parametros totales | No disponible (depende del modelo cargado; la model card cita ejemplos de 744B MoE para GLM-5.2) |
| Parametros activos | No disponible (los modelos MoE soportados activan solo una fraccion por token, sin cifra concreta publicada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int4 (citado en el ejemplo de ejecucion de GLM-5.2); soporte de ficheros GGUF ya publicados |
| Idiomas soportados | No disponible (la documentacion del proyecto esta traducida a 13 idiomas, pero no se especifican los idiomas del modelo) |
| Licencia | No disponible |
| Formato de pesos | GGUF (lectura directa de ficheros GGUF publicados) |

## Arquitectura y entrenamiento

colibri no es un modelo entrenado, sino un motor de inferencia. Su diseno se apoya en la naturaleza dispersa de los modelos mixture-of-experts: en cada paso de decodificacion solo se activa un subconjunto de expertos, por lo que el motor mantiene residente en RAM la parte densa y los expertos activos, y lee del disco los expertos restantes bajo demanda. El proyecto esta implementado en C puro, con un fichero por familia de modelos, y no requiere GPU para funcionar.

El motor soporta ejecucion en CPU, aceleracion por Vulkan en GPUs x86-64 Linux y Windows, y CUDA en tarjetas NVIDIA en Linux cuando el toolkit esta instalado. El instalador mide el ancho de banda de la RAM, la memoria y el ancho de banda de cada GPU y el tipo de disco, y estima la velocidad de decodificacion de cada modelo en el backend que usaria (todo en GPU, mitad GPU y mitad RAM, todo en RAM o streaming desde disco). No se dispone de informacion sobre datos de entrenamiento, RLHF/DPO ni innovaciones de atencion, ya que el proyecto no entrena modelos propios.

## Capacidades

- Ejecucion de modelos de lenguaje MoE de gran tamano (GLM, Kimi, DeepSeek, MiMo, Qwen, OLMoE) en equipos sin GPU.
- Lectura directa de ficheros GGUF publicados, sin necesidad de conversion.
- Generacion de imagenes mediante el motor Qwen-Image-2.1.
- Modelos de decision y clasificacion (Laya, GLiNER2.5-Decide, Clef).
- Servidor compatible con las APIs de OpenAI (`/v1`) y Anthropic, con interfaz web de chat en el navegador.
- Aceleracion opcional por Vulkan y CUDA.
- Instalador con deteccion automatica de hardware y recomendacion del modelo mas capaz que decodifica con fluidez.
- Descarga de modelos con reanudacion.
- Soporte de modelos con capacidad de vision (LFM3-VL) y de codigo (Qwen3-Coder).
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Ejecucion local de modelos MoE masivos en estaciones de trabajo sin GPU: el motor mantiene en RAM solo los expertos activos y lee el resto desde disco, permitiendo cargar modelos de cientos de miles de millones de parametros en equipos con 16 GB de RAM o mas.
- Prototipado y evaluacion de modelos de lenguaje en portatiles: con 8 GB de RAM y 22 GB de disco libre se puede arrancar el modelo mas pequeno y conversar via la interfaz web integrada en `http://127.0.0.1:8000/`.
- Integracion como backend compatible con OpenAI: el servidor expone `http://127.0.0.1:8000/v1`, por lo que aplicaciones existentes que usan la API de OpenAI pueden apuntar a colibri sin cambios de codigo.
- Integracion como backend compatible con Anthropic: la URL base `http://127.0.0.1:8000` permite conectar clientes que hablan el protocolo de Anthropic.
- Generacion de imagenes local con Qwen-Image-2.1: el motor dedicado permite crear imagenes sin depender de servicios en la nube, siempre que el equipo cumpla los requisitos de memoria.
- Clasificacion y toma de decisiones automatizada: los motores Laya, GLiNER2.5-Decide y Clef estan orientados a tareas de decision, utiles para filtrado, enrutado o extraccion de entidades en pipelines locales.
- Asistencia de codigo en local con Qwen3-Coder: el motor Qwen3.6 tambien ejecuta Qwen3-Coder, permitiendo autocompletado y generacion de codigo sin salir de la maquina.
- Despliegue en entornos con GPU NVIDIA: cuando hay CUDA disponible, el instalador compila para la GPU y reparte el modelo entre VRAM y RAM para acelerar la decodificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una estimacion cualitativa de velocidad de decodificacion calculada por el instalador segun el hardware, sin cifras concretas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- RAM minima: 8 GB (16 GB o mas recomendado).
- Disco: 22 GB libres para el modelo mas pequeno.
- GPU: opcional. Soporte de Vulkan en x86-64 Linux y Windows; CUDA en NVIDIA bajo Linux si el toolkit esta instalado.
- Modelos MoE de gran tamano (por ejemplo, GLM-5.2 de 744B en int4): la model card cita un ejemplo con 9.9 GB residentes en RAM y arranque en 32 segundos mediante streaming desde disco en CPU.
- Opciones de despliegue: ejecutable nativo `coli` con subcomandos `chat`, `status` y `stop`; servidor HTTP con API compatible con OpenAI y Anthropic; interfaz web en el navegador.
- Backends de ejecucion: CPU, Vulkan y CUDA. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles mas alla del ejemplo citado (arranque de 32 s y 9.9 GB residentes para GLM-5.2 en int4 con streaming CPU).

## Comparativa con modelos similares

| Motor | Enfoque | Requisito de GPU | Formatos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| colibri | Runtime C para MoE con streaming desde disco | No (opcional Vulkan/CUDA) | GGUF | No disponible | GitHub y Hugging Face |
| llama.cpp | Runtime C/C++ para modelos GGUF | No (opcional) | GGUF | MIT (segun proyecto) | GitHub |
| vLLM | Servidor de inferencia de alto rendimiento | Si (GPU) | safetensors, GGUF | Apache 2.0 | GitHub |
| Ollama | Gestor y runtime de modelos locales | No (opcional) | GGUF | MIT | Web y GitHub |

La comparativa se limita a caracteristicas generales conocidas de esos proyectos; no se dispone de datos de rendimiento de colibri frente a ellos en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio de Hugging Face no contiene pesos (tamano 0.0 GB) y no registra descargas ni likes; el proyecto se distribuye principalmente via GitHub.
- La licencia no esta indicada en la informacion disponible, por lo que no se puede confirmar si permite uso comercial.
- No se especifican los idiomas soportados por los modelos que ejecuta.
- No hay datos publicados de benchmarks, latencia ni throughput mas alla del ejemplo cualitativo de la model card.
- El rendimiento depende criticamente del ancho de banda de la RAM y del disco; el streaming desde disco puede introducir latencias altas en modelos muy grandes.
- El soporte CUDA se limita a Linux con el toolkit instalado; en Windows y macOS la aceleracion GPU se reduce a Vulkan o CPU.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- Los nombres de modelos citados (GLM-5.2, Kimi K3, DeepSeek V4, Qwen3.8, etc.) corresponden a la model card del autor y no se han verificado de forma independiente en esta ficha.
- El proyecto depende de un unico mantenedor y de compilacion local en C; la disponibilidad de binarios precompilados se limita a CPU y Vulkan en x86-64 Linux y Windows.

## Enlaces

- Hugging Face: https://huggingface.co/moltherm1/colibri
- Web del proyecto: https://justvugg.github.io/colibri
- Repositorio GitHub: https://github.com/JustVugg/colibri
- Releases: https://github.com/JustVugg/colibri/releases
- Discord: https://discord.gg/RXV83nSZdk
- Documentacion GGUF: https://github.com/JustVugg/colibri/blob/main/docs/gguf.md
- README en espanol: https://github.com/JustVugg/colibri/blob/main/README.es.md
- Apoyo al proyecto: https://www.buymeacoffee.com/justvugg
- Articulos referenciados en los tags: arXiv:2404.05019 y arXiv:2512.03927 (no se detalla su relacion con el proyecto en la informacion disponible)

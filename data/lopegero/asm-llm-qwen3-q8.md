# lopegero/asm-llm-qwen3-q8

## Resumen

`lopegero/asm-llm-qwen3-q8` es un paquete publicado en Hugging Face que combina un ejecutor de LLM escrito en ensamblador x86-64 puro (`asm-llm`, binario ELF estatico de 18 KB) con dos ficheros de pesos Qwen3 convertidos a un formato propietario denominado `.asmbin` en cuantizacion Q8_0: Qwen3 0.6B (643 MB) y Qwen3 1.7B (1,8 GB). El objetivo del proyecto es ejecutar modelos Qwen3 en CPU x86-64 sin GPU, sin CUDA y sin dependencias de librerias compartidas, lo que reduce el despliegue a un binario y un fichero de pesos.

El modelo subyacente es la familia Qwen3 de Alibaba, en sus variantes de 0,6 y 1,7 mil millones de parametros, orientadas a tareas de generacion de texto y razonamiento ligero en entornos con recursos limitados. El valor diferencial de este repositorio no esta en el modelo en si, sino en el runtime: un motor de inferencia minimo en ensamblador con requisitos de CPU muy concretos (AVX2, FMA y F16C) y una pasarela Python opcional compatible con la API de OpenAI.

Es relevante para desarrolladores interesados en inferencia de LLM en entornos sin acelerador, en tecnicas de optimizacion a bajo nivel y en despliegues embebidos o aislados donde no se quiere arrastrar stacks como PyTorch o llama.cpp. El repositorio no incluye model card tecnica detallada del modelo, solo instrucciones de descarga y ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3); detalles de capas y atencion no disponibles en la informacion proporcionada |
| Parametros totales | 0,6B y 1,7B (dos variantes incluidas en el repositorio) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 2048 tokens en el ejemplo de la pasarela (`--ctx 2048`); maximo del modelo no disponible |
| Tipos de cuantizacion | Q8_0 (unica cuantizacion incluida en el repositorio) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | `.asmbin` (formato propio del proyecto `asm-llm`); no se incluyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del modelo Qwen3 subyacente ni su proceso de entrenamiento; los datos disponibles se refieren exclusivamente al runtime. Qwen3 es una familia de transformers decoder-only publicada por Alibaba, pero en esta ficha no se dispone de informacion sobre numero de capas, dimensiones de atencion, ventana de contexto nativa, volumen de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de este paquete es el runtime `asm-llm`: un binario ELF estatico de 18.144 bytes escrito en ensamblador x86-64 puro que ejecuta la inferencia completa en CPU, sin GPU, sin CUDA y sin librerias compartidas. Requiere un procesador Linux x86-64 con los conjuntos de instrucciones AVX2, FMA y F16C. Los pesos se distribuyen en ficheros `.asmbin` con cuantizacion Q8_0 (aproximadamente un byte por peso mas metadatos). Se incluye ademas `webcil_asm_qwen_bridge.py`, un servidor HTTP en Python que expone una API compatible con OpenAI (`GET /health`, `GET /v1/models`, `POST /v1/chat/completions`) en el puerto 8783 y lanza un proceso hijo `asm-llm` por cada peticion.

## Capacidades

- Generacion de texto autoregresiva en CPU mediante el binario `asm-llm`, con parametros de prompt (`-p`), numero de tokens a generar (`-n`) y numero de hilos (`-t`).
- Razonamiento y generacion de codigo heredados de la familia Qwen3, aunque no se documentan evaluaciones especificas en este repositorio.
- Ejecucion multihilo configurable (`--threads` en la pasarela, `-t` en el binario).
- Exposicion mediante API compatible con OpenAI a traves de `webcil_asm_qwen_bridge.py`, lo que permite integrarla con clientes que hablan el protocolo de chat completions.
- Soporte de ventana de contexto configurable en la pasarela (ejemplo con 2048 tokens).
- No se documenta soporte de tool calling, function calling, modo agente, vision, audio ni modo de razonamiento explicito en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia en servidores sin GPU: el binario estatico `asm-llm` permite ejecutar Qwen3 0.6B o 1.7B en un servidor Linux x86-64 con AVX2 sin instalar CUDA, PyTorch ni librerias compartidas, lo que simplifica el despliegue en entornos aislados o con politicas estrictas de dependencias.
- Entornos embebidos o edge con CPU x86-64: para aplicaciones que necesitan generacion de texto local (asistentes de documentacion, resumenes cortos) en equipos sin acelerador, el modelo de 0,6B en Q8_0 ocupa unos 643 MB y puede residir en disco o memoria de un equipo modesto.
- Integracion con clientes OpenAI: mediante `webcil_asm_qwen_bridge.py` se puede exponer el modelo en `127.0.0.1:8783` y conectarlo a herramientas que ya consumen la API de OpenAI, como interfaces de chat o scripts de automatizacion, sin reescribir el cliente.
- Experimentacion en Google Colab: la model card incluye un flujo de descarga con `huggingface_hub` o `wget` pensado para ejecutarse en Colab, util para probar el runtime en una CPU x86-64 con AVX2 sin aprovisionar infraestructura.
- Investigacion en runtimes de bajo nivel: el proyecto sirve como base para estudiar tecnicas de inferencia en ensamblador, comparar el rendimiento de kernels AVX2/FMA/F16C frente a implementaciones en C o Rust, y medir el coste de la cuantizacion Q8_0 en CPU.
- Generacion de texto por lotes en pipelines internos: la pasarela lanza un proceso hijo por peticion, lo que encaja en scripts que procesan prompts de forma secuencial o en tareas de generacion de contenido de baja concurrencia donde no se requiere un servidor de alto rendimiento.
- Evaluacion de modelos pequenos para tareas de clasificacion o extraccion: Qwen3 0.6B y 1.7B son adecuados para prototipos de extraccion de informacion o generacion de respuestas cortas donde la latencia y el coste de infraestructura son prioritarios frente a la calidad maxima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de throughput o latencia del runtime `asm-llm`.

## Requisitos de hardware

- CPU: Linux x86-64 con AVX2, FMA y F16C obligatorios; no se soporta ARM ni CPUs sin estas extensiones.
- GPU: no se requiere ni se soporta GPU; el runtime es exclusivamente CPU.
- VRAM: no aplica; la memoria necesaria es RAM del sistema. Como referencia, los ficheros de pesos ocupan 643 MB (Qwen3 0.6B Q8_0) y 1,8 GB (Qwen3 1.7B Q8_0), a lo que hay que sumar la memoria de trabajo del runtime y la cache KV para el contexto configurado (2048 tokens en el ejemplo).
- Cabe en cualquier equipo x86-64 moderno con AVX2; no hay dependencia de GPU consumer ni de aceleradores.
- Opciones de despliegue: binario `asm-llm` en linea de comandos, o `webcil_asm_qwen_bridge.py` como servidor HTTP compatible con OpenAI en el puerto 8783. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; el binario permite fijar el numero de hilos (`-t` / `--threads`), pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lopegero/asm-llm-qwen3-q8` (Qwen3 0.6B / 1.7B Q8_0) | 0,6B y 1,7B | 2048 en el ejemplo de la pasarela; maximo no disponible | `asm-llm` en ensamblador x86-64, solo CPU | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen3 0.6B / 1.7B original (Alibaba) | 0,6B y 1,7B | No disponible en esta ficha | Transformers, llama.cpp, vLLM, Ollama | Apache 2.0 | Ampliamente disponible |
| Qwen2.5 0.5B / 1.5B | 0,5B y 1,5B | No disponible en esta ficha | Transformers, llama.cpp, vLLM, Ollama | Apache 2.0 (segun version) | Ampliamente disponible |

La comparativa se limita a la familia Qwen porque el repositorio no menciona alternativas. Frente a los pesos originales de Qwen3, este paquete cambia el runtime (ensamblador estatico en lugar de frameworks habituales) y el formato (`.asmbin` en lugar de safetensors o GGUF), con lo que pierde compatibilidad con el ecosistema estandar a cambio de un despliegue minimo en CPU.

## Limitaciones y advertencias

- El repositorio no incluye model card tecnica del modelo Qwen3 subyacente: no hay informacion sobre datos de entrenamiento, sesgos conocidos, idiomas soportados ni evaluaciones de calidad.
- Riesgo de alucinacion: inherente a modelos de 0,6B y 1,7B parametros; no se han publicado evaluaciones que lo cuantifiquen.
- La cuantizacion Q8_0 introduce perdida de precision frente a pesos en FP16/BF16; no se documenta el impacto medido en calidad.
- El formato `.asmbin` es propietario del proyecto `asm-llm` y no es compatible con llama.cpp, vLLM, Ollama ni Transformers; solo se puede usar con el binario incluido.
- El runtime exige Linux x86-64 con AVX2, FMA y F16C; no funciona en ARM, en CPUs antiguas ni en macOS o Windows sin capa de compatibilidad.
- La pasarela `webcil_asm_qwen_bridge.py` lanza un proceso hijo por peticion, lo que limita la concurrencia y anade latencia de arranque en cada llamada; no esta pensada para cargas de produccion de alto rendimiento.
- El contexto del ejemplo es de 2048 tokens; no se documenta el maximo soportado ni el coste de memoria de la cache KV.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia de los pesos originales de Qwen3 antes de redistribuir o desplegar en produccion.
- No se documenta soporte de tool calling, agentes, vision ni modo de razonamiento, por lo que no es adecuado para flujos que dependan de esas capacidades.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lopegero/asm-llm-qwen3-q8
- Descarga directa del binario: https://huggingface.co/lopegero/asm-llm-qwen3-q8/resolve/main/asm-llm
- Descarga de pesos Qwen3 1.7B Q8_0: https://huggingface.co/lopegero/asm-llm-qwen3-q8/resolve/main/qwen3-1.7b-q8_0.asmbin
- Descarga de pesos Qwen3 0.6B Q8_0: https://huggingface.co/lopegero/asm-llm-qwen3-q8/resolve/main/qwen3-0.6b-q8_0.asmbin
- Pasarela OpenAI-compatible: https://huggingface.co/lopegero/asm-llm-qwen3-q8/resolve/main/webcil_asm_qwen_bridge.py

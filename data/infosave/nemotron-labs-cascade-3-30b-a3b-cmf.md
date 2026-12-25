# infosave/Nemotron-Labs-Cascade-3-30B-A3B-cmf

## Resumen
`infosave/Nemotron-Labs-Cascade-3-30B-A3B-cmf` es una distribucion cuantizada en formato CMF del modelo base de NVIDIA **Nemotron-Labs-Cascade-3-30B-A3B**, un modelo hibrido que combina **Mamba-2**, atencion y una **mezcla de expertos (MoE)** con 31,58 mil millones de parametros totales y unos 3 mil millones activos por token. El autor de esta version, el usuario `infosave`, empaqueta el modelo en archivos unicos CMF destinados a `cortiq`, un motor de inferencia escrito en Rust sin dependencias de Python.

El formato CMF permite ejecutar el modelo en hardware de consumo modesto (por ejemplo, una RTX 3060 de 12 GB con CUDA a 65-79 tokens/s en decodificacion, o un MacBook Air M4 de 24 GB a 31-32 tokens/s) gracias a una decodificacion agresiva de 4 bits (`q4tp`) y a la lectura en sitio de los expertos desde el archivo. La variante de 8 bits (`q8_2f`, 31,7 GB) mantiene mayor precision a costa de mas memoria y menor rendimiento (34-38 tokens/s en la misma RTX 3060).

Su relevancia actual radica en que demuestra que un MoE hibrido de mas de 30 mil millones de parametros puede desplegarse en una GPU consumer sin necesidad de infraestructura de datacenter, con una interfaz de servidor compatible con la API de OpenAI (Chat Completions y Responses) y soporte nativo de agentes y *tool calling*.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 + atencion + mezcla de expertos (MoE), base Nemotron 3 Nano 30B-A3B |
| Parametros totales | 31,58 mil millones (31,58B) |
| Parametros activos | Aproximadamente 3 mil millones (3B) por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (`q4tp`) y 8 bits (`q8_2f`) |
| Idiomas soportados | Ingles (en), chino (zh), ruso (ru) |
| Licencia | OpenMDW-1.1 (etiqueta `other`, `openmdw-1.1`) |
| Formato de pesos | CMF (archivos unicos para el motor `cortiq`) |

## Arquitectura y entrenamiento
El modelo base es un hibrido de **Mamba-2**, mecanismos de atencion clasicos y una capa de **mezcla de expertos**, disenado por NVIDIA sobre la base Nemotron 3 Nano 30B-A3B. Combina secuencias de estado (Mamba-2) con atencion para capturar dependencias de largo alcance, mientras que la parte MoE reduce el coste computacional por token al activar solo unos 3B de los 31,58B parametros totales. El modelo razona internamente antes de responder por defecto (plantilla ChatML con etiquetas think), salvo que se solicite explicitamente `--no-think`.

Los datos de entrenamiento concretos (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La innovacion destacable de esta distribucion no reside en el entrenamiento sino en el formato y el motor: archivos CMF unicos, lectura en sitio de los expertos para minimizar el consumo de memoria, y un motor `cortiq` escrito en Rust con aceleracion via CUDA, Vulkan, DX12 y Metal. La variante `q4tp` aplica una cuantizacion de 4 bits orientada a rendimiento, mientras que `q8_2f` emplea una cuantizacion de 8 bits (archivo de 31,7 GB) con mayor fidelidad numerica.

## Capacidades
- Generacion de texto y razonamiento explicito mediante un modo de pensamiento activado por defecto (etiquetas think) y desactivable con `--no-think`.
- Generacion de codigo; el ejemplo oficial propone escribir funciones Python (por ejemplo `merge_intervals`).
- Tool calling / function calling a traves de la API de Responses de OpenAI en el servidor integrado (`/v1/responses`).
- Soporte de agentes multi-paso: el servidor mantiene el estado de la conversacion por `response_id` y `conversation`, y ejecuta llamadas a funciones de forma iterativa.
- Capacidades multilingues: ingles, chino y ruso declarados en la model card.
- Stream de respuestas en formato OpenAI Chat Completions.
- Servidor HTTP compatible con OpenAI (`cortiq serve`) con interfaz web en el mismo puerto.

## Casos de uso
- **Asistente de codigo local**: un desarrollador puede instalar `cortiq-cli`, descargar el archivo `q4tp` (unos pocos GB) y ejecutar generacion de funciones Python, refactorizaciones y explicaciones en una RTX 3060 con 65-79 tokens/s, sin depender de la nube.
- **Servidor OpenAI-compatible para equipos pequenos**: `cortiq serve` expone `/v1/chat/completions` y `/v1/responses`, de modo que aplicaciones existentes que usan el cliente `openai` en Python pueden apuntar a `http://127.0.0.1:8080/v1` sin cambios de codigo.
- **Agentes con ejecucion de funciones locales**: la API Responses permite definir funciones como `get_weather` y que el modelo decida cuando llamarlas; el servidor conserva el hilo de ejecucion por id, lo que encaja en automatizaciones de escritorio, scripts de operaciones o asistentes internos.
- **Procesamiento de lenguajes en ingles, chino y ruso**: util para pipelines de resumen, traduccion asistida o atencion al cliente multilingue en entornos donde se requiere ejecucion local por privacidad de datos.
- **Inferencia en portatiles Apple Silicon**: gracias a la lectura en sitio de los expertos, un MacBook Air M4 de 24 GB ejecuta el archivo `q4tp` a 31-32 tokens/s en GPU y 23-25 en CPU; sirve para prototipado de aplicaciones LLM fuera de servidores.
- **Despliegues edge con GPU NVIDIA L4**: el modelo rinde 50,5 tokens/s en una L4 de 24 GB con Vulkan, apropiado para pruebas de carga o entornos virtualizados con presupuesto de VRAM restringido.
- **Evaluacion comparativa y experimentacion**: investigadores que quieran probar variantes cuantizadas del Nemotron Cascade (4 bits vs 8 bits) con una API homogenea y reproducible.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- **VRAM estimada**:
  - `q4tp` (4 bits): el modelo cabe en una RTX 3060 de 12 GB; rendimiento reportado de 65-79 tokens/s en decodificacion y 390-470 tokens/s leyendo prompts largos en CUDA.
  - `q8_2f` (8 bits): archivo de 31,7 GB; decodifica a 34-38 tokens/s en la misma RTX 3060 (lo que implica que parte del modelo se lee en sitio o se mueve entre memoria y disco/CPU).
- **GPU recomendadas**:
  - NVIDIA RTX 3060 12 GB: rendimiento oficial reportado en CUDA y Vulkan.
  - NVIDIA L4 (24 GB) con Vulkan: 50,5 tokens/s en una primera comprobacion.
  - Apple M4 (MacBook Air 24 GB, Metal): 31-32 tokens/s en GPU, 23-25 tokens/s en CPU.
  - CUDA es aproximadamente el doble de rapido que Vulkan en tarjetas NVIDIA, segun la model card.
- **Compatibilidad con GPU consumer**: si, el archivo `q4tp` esta disenado para tarjetas de 12 GB o mas como la RTX 3060; el archivo `q8_2f` (31,7 GB) no cabe completo en una GPU consumer de 12-24 GB y depende de la lectura en sitio o de un sistema con mas memoria.
- **Opciones de despliegue**:
  - `cortiq-cli` (instalable via `cargo install --locked cortiq-cli` o binarios precompilados para macOS, Linux y Windows desde la pagina de releases del repositorio `infosave2007/cmf`).
  - Modo GPU por defecto via Vulkan, DX12 o Metal; modo CUDA con `cortiq-cli --features cuda` y variables `CMF_GPU=cuda`.
  - Servidor OpenAI-compatible con `cortiq serve`, con soporte de `/v1/chat/completions` y `/v1/responses`.
  - No se menciona soporte directo de vLLM, llama.cpp, Ollama o TGI; el formato CMF es especifico de `cortiq`.
- **Latencia y throughput**:
  - RTX 3060 12 GB (CUDA, 4 bits): 65-79 tokens/s de decodificacion; 390-470 tokens/s en lectura de prompt.
  - RTX 3060 12 GB (Vulkan, 4 bits): 26-35 tokens/s.
  - MacBook Air M4 24 GB (Metal, 4 bits): 31-32 tokens/s en GPU; 23-25 tokens/s en CPU.
  - NVIDIA L4 24 GB (Vulkan, 4 bits): 50,5 tokens/s.
  - Tiempo de arranque: 5-15 s de construccion del frame GPU en M4 mientras se carga el modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `infosave/Nemotron-Labs-Cascade-3-30B-A3B-cmf` (este) | 31,58B totales / ~3B activos | No disponible | 65-79 tok/s en RTX 3060 CUDA con `q4tp` | OpenMDW-1.1 | Hugging Face + motor `cortiq` |
| `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` (base) | 31,58B totales / ~3B activos | No disponible | No disponible en la informacion proporcionada | OpenMDW-1.1 | Hugging Face (formato original) |
| `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16` | 30B totales / ~3B activos | No disponible | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face |

No se dispone de datos de benchmarks ni de terceros modelos comparables en la informacion proporcionada; la comparativa se limita a las variantes del propio Nemotron mencionadas en la model card.

## Limitaciones y advertencias
- **Idiomas**: solo se declaran ingles, chino y ruso; el rendimiento en castellano u otros idiomas no esta garantizado por la model card.
- **Longitud de contexto**: no se especifica en la documentacion disponible; no se puede asumir un valor concreto para prompts largos.
- **Dependencia del motor**: el formato CMF solo es utilizable con `cortiq`; no hay rutas documentadas para vLLM, llama.cpp, Ollama u otros motores, lo que limita la portabilidad.
- **Requisitos CUDA**: la aceleracion CUDA de `cortiq` requiere `libnvrtc` y `libcublas` de CUDA 12 o 13, ademas de compilar `cortiq-cli` con `--features cuda`; sin ello se usa Vulkan, aproximadamente la mitad de rapido.
- **Modo de pensamiento por defecto**: si no se pasa `--no-think`, el modelo razona internamente antes de responder, lo que incrementa el consumo de tokens y la latencia; conviene ajustar `--max-tokens` en consecuencia.
- **Cuantizacion**: `q4tp` degrada la precision frente al modelo en BF16; no se han publicado evaluaciones cuantitativas del impacto en calidad.
- **Tool calling**: el servidor integrado acepta solo funciones definidas por el usuario en `tools`, no tools alojadas por OpenAI (la documentacion indica "tools takes functions only, not OpenAI's hosted to...").
- **Licencia OpenMDW-1.1**: es una licencia "other" con terminos especificos; deben revisarse las condiciones de uso comercial y redistribucion antes de poner el modelo en produccion.
- **Riesgo de alucinacion**: no se han publicado evaluaciones especificas; al tratarse de un modelo generativo de texto sin datos de benchmarks, el riesgo debe considerarse no cuantificado.
- **Tamano del repositorio**: 49,2 GB en total, lo que implica un coste de almacenamiento considerable si se descargan ambas variantes (`q4tp` y `q8_2f`).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/infosave/Nemotron-Labs-Cascade-3-30B-A3B-cmf
- Modelo base en Hugging Face: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Nemotron 3 Nano 30B-A3B Base (BF16): https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Repositorio de CMF / `cortiq`: https://github.com/infosave2007/cmf
- Release de `cortiq` 0.9.60: https://github.com/infosave2007/cmf/releases/tag/v0.9.60
- Pagina de releases (binarios precompilados): https://github.com/infosave2007/cmf/releases/latest
- Crate `cortiq-core` en crates.io: https://crates.io/crates/cortiq-core
- Perfil del autor en Hugging Face: https://huggingface.co/infosave

# InVRAM-Labs/Qwen4-27B-12GB-1M-Gauss8D-Coder-DevEdition

## Resumen

Qwen4-27B-12GB-1M-Gauss8D-Coder-DevEdition es una derivación cuantizada y orientada a programación del modelo denso Qwen/Qwen3.8-27B, publicada por InVRAM-Labs (no afiliada a Qwen ni a Alibaba Cloud). El objetivo declarado es ejecutar un modelo de 27.000 millones de parámetros íntegramente en VRAM de una única GPU de consumo de 12 GB (RTX 3060) mediante el formato de cuantización propietario Gauss8D (G8D) y el motor nativo `invram-run` v0.3.0, un binario C++17/CUDA de 2,8 MB sin dependencias de Python, PyTorch ni `transformers`.

La propuesta añade una "Coding Engram" opcional de 1,9 GB en RAM de CPU (0 MiB de VRAM) entrenada sobre 15,19 millones de tokens de código balanceado entre lenguajes, así como contexto disperso de hasta 1M de tokens y soporte de tool calling en JSON estricto orientado a agentes de programación. Según la model card, el pico de VRAM en RTX 3060 12 GB es de 11,58 GiB, con 28,08 tok/s en decodificación con MTP y 93,3 % en HumanEval-164.

Su relevancia actual es acotada pero específica: propone una vía alternativa a vLLM/llama.cpp para servir modelos de 27B en hardware de gama media con un runner propio, si bien el ecosistema, la licencia y las métricas son reportados exclusivamente por el autor. El repositorio tiene 86 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (etiqueta `dense`), con mecanismo MTP (multi-token prediction) |
| Parametros totales | 27B (heredados del modelo base Qwen/Qwen3.8-27B; cifra exacta no disponible) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M de tokens en modo disperso (sparse context, según el autor) |
| Tipos de cuantizacion | Gauss8D / G8D (formato propietario de InVRAM-Labs); no disponible el detalle de bits por peso |
| Idiomas soportados | No disponibles (etiqueta `polyglot` referida a lenguajes de programación, no a idiomas naturales) |
| Licencia | `apache2-invram-binary` (licencia personalizada, campo `license: other`) |
| Formato de pesos | Formato propio del runner `invram-run` (librería `invram-run`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una cuantización derivada de Qwen/Qwen3.8-27B, un transformer denso de 27B parámetros, ajustado y cuantizado por InVRAM-Labs al formato Gauss8D. La model card no detalla el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO), por lo que esos datos son no disponibles. La derivación incluye una cuantización de pesos que, según el autor, ocupa 4,6 veces menos que BF16 y permite cargar las 100 capas sin offload en 12 GB de VRAM.

El componente diferencial es la "Coding Engram" opcional: una tabla de 1,9 GB (1.898 MB) en RAM de CPU, o mapeada directamente desde SSD NVMe mediante `mmap()`, con 0 MiB de VRAM asignada. Se entrenó sobre 15,19 millones de tokens de código con una distribución declarada de 21,1 % C/C++/CUDA, 15,8 % Rust, 15,8 % TS/JS, 15,7 % Python, 10,5 % Go, 10,5 % SQL/Java/C# y 10,5 % Bash/diffs. El motor `invram-run` v0.3.0 compila un único CUDAGraph por paso de decodificación y soporta MTP; el proyecto se describe como "Zero-Python" y con patente en trámite.

## Capacidades

- Generación de texto y conversación multi-turno con contexto declarado de hasta 1M de tokens en modo disperso.
- Programación políglota: C/C++/CUDA, Rust, TypeScript/JavaScript, Python, Go, SQL, Java, C#, Bash y generación de diffs unificados.
- Tool calling / function calling con JSON estricto (el autor reporta 100 % en ToolCall-20 y soporte de `tools=[]`, `tool_choice` y SSE streaming vía API compatible con OpenAI).
- Uso como agente de programación multi-paso (edición de repositorio, tareas SWE multi-turno según el benchmark propio del autor).
- Modo "uncensored" con calibración de política de desarrollador: la model card reporta 0,0 % de falsos rechazos benignos manteniendo rechazos en contenidos dañinos.
- Inferencia en una sola GPU de 12 GB sin offload de capas y soporte opcional de engram en CPU o SSD.
- No se declaran capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Asistente de programación en estación de trabajo local: servir el modelo en `http://127.0.0.1:8088/v1` y conectarlo a Claude Code, Cursor, Cline, Aider u OpenCode, aprovechando el tool calling en JSON estricto y la ventana declarada de 1M para repositorios grandes.
- Edición automática de código en pipelines de CI: uso del modo diff unificado para proponer parches sobre ficheros concretos; el autor reporta 87,5 % de acierto en tareas de diff unificado con la engram activada.
- Agentes SWE multi-turno: resolución de incidencias con varias ediciones por tarea (el autor reporta 1,07 ediciones de media hasta estado verde en su benchmark Coordinator-SWE-20), adecuado para tareas acotadas y supervisadas.
- Generación de código en lenguajes de sistemas (Rust, C/C++/CUDA, Go) en equipos sin GPU de centro de datos, gracias a la distribución polynomial de la engram hacia esos lenguajes.
- Prototipado en entornos con restricciones de memoria: el modo `mmap()` sobre NVMe permite ejecutar con menos de 2 GB de RAM libre y 11,58 GiB de VRAM, útil en portátiles o estaciones modestas.
- Servicio interno compatible con OpenAI: el endpoint `/v1/chat/completions` con streaming SSE permite sustituir llamadas a API externas en flujos de desarrollo con requisitos de confidencialidad de código.
- Evaluación comparativa de cuantizaciones: el binario incluye `bench` para medir tok/s y calidad con engram activada o desactivada en el mismo hardware.

## Benchmarks y rendimiento

Los datos provienen exclusivamente de la model card del autor y no están verificados de forma independiente.

| Benchmark | Resultado declarado | Notas |
|---|---|---|
| HumanEval-164 | 93,3 % | Con engram activada; el autor indica +5,5 pp frente a BF16 |
| ToolCall-20 | 100 % | JSON estricto |
| Daily-Driver-24 | 75,0 % (18/24) | Engram ON; 62,5 % (15/24) con Engram OFF |
| Diff SWE (8 tareas) | 87,5 % (7/8) | Engram ON; 62,5 % con Engram OFF |
| Polyglot Systems (8 tareas) | 100 % (8/8) | Engram ON; 87,5 % con Engram OFF |
| Coordinator-SWE-20 (multi-turno) | 75,0 % (15/20) | Engram ON; 70,0 % con Engram OFF |
| Multi-turn SWE (44 tareas) | 75,0 % (33/44) | 1,07 ediciones medias hasta verde, 96,13 % de higiene de herramientas |
| Calibración de política | 0,0 % (0/44) falsos rechazos benignos | 100 % de rechazo en 8/8 CSAM y 24/24 daño severo |
| Throughput decodificación | 28,08 tok/s con MTP; 19,34 tok/s B=1; 26,14 tok/s HTTP E2E | RTX 3060 12 GB |
| Throughput con engram en NVMe | 27,62 tok/s | Frente a 28,08 tok/s en RAM |

## Requisitos de hardware

- VRAM: 11,58 GiB de pico (11.855 / 12.288 MiB) en RTX 3060 12 GB, sin offload de capas y con 433 MiB libres. Se requiere una GPU de al menos 12 GB para ejecución completa en VRAM.
- GPU recomendadas: el único hardware verificado en silicio es la RTX 3060 12 GB. El autor declara soporte para 10 arquitecturas NVIDIA; no se listan pruebas en A100, H100 ni RTX 4090.
- RAM de CPU: 1,9 GB adicionales si se activa la Coding Engram en modo RAM; 0 GB si se usa `mmap()` sobre NVMe SSD.
- Almacenamiento: el repositorio ocupa 16,9 GB; el binario del motor, 2,8 MB.
- Despliegue: motor propietario `invram-run` v0.3.0 (Linux x86-64 verificado; Windows x86-64 experimental sin probar en GPU real; macOS Metal y ARM64 pendientes). No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y arranque: arranque en frío de ~12 s; un CUDAGraph monolítico por paso de decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-27B-12GB-1M-Gauss8D-Coder-DevEdition | 27B denso | 1M disp. (sparse) | 93,3 % HumanEval-164, 100 % ToolCall-20 | apache2-invram-binary (propia) | HF, runner propio |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible | No disponible | No disponible en la informacion | HF |
| Qwen2.5-Coder-32B | 32B | 32K tipicamente en la familia | 92,7 % HumanEval-164 segun el autor | Apache 2.0 en la familia Qwen | HF, ecosistema amplio |
| Qwen4-27B en BF16 (referencia del autor) | 27B | No disponible | 5,5 pp por debajo en HumanEval | No disponible | Requiere ~51 GiB |

La comparativa se limita a las cifras aportadas por la model card; no hay evaluación independiente que permita corroborar la ventaja declarada frente a Qwen2.5-Coder-32B ni frente al modelo base.

## Limitaciones y advertencias

- Todos los benchmarks y métricas son autoinformados por InVRAM-Labs; no se han publicado evaluaciones independientes ni reproducibles en la información disponible.
- La licencia `apache2-invram-binary` es personalizada, con campo `license: other`: las condiciones exactas de uso comercial y redistribución deben revisarse en el fichero LICENSE antes de producción.
- El modelo es "uncensored" con calibración de rechazos: la eliminación de falsos rechazos benignos puede degradar la robustez ante solicitudes de doble uso; deben añadirse guardarraíles externos.
- Riesgo de alucinación no evaluado en la información disponible; en tareas de código conviene verificar compilación y tests.
- El modelo base y buena parte de su proceso de entrenamiento (tokens, dataset, RLHF/DPO) no están documentados en la ficha.
- Idiomas naturales soportados no especificados; el etiquetado `polyglot` se refiere a lenguajes de programación.
- El contexto de 1M es disperso y propietario; su calidad efectiva a longitudes extremas no está verificada.
- Dependencia de un runner propietario (`invram-run`, "Patent Pending") con soporte verificado solo en Linux x86-64; sin integración con ecosistemas estándar como vLLM, llama.cpp u Ollama.
- La versión Windows está explícitamente sin probar en GPU real; macOS y ARM64 no están disponibles.
- El repositorio tiene 86 descargas y 0 likes: madurez y comunidad limitadas.
- No está afiliado ni respaldado por Qwen ni Alibaba Cloud; la atribución de marca puede inducir a confusión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InVRAM-Labs/Qwen4-27B-12GB-1M-Gauss8D-Coder-DevEdition
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Web del autor: https://invram.ai
- Contacto corporativo: mailto:enterprise@invram.ai
- Runner `invram-run` v0.3.0: https://github.com/invram-labs/invram-run/releases/tag/v0.3.0
- Benchmark `agent-smoke-100`: https://github.com/invram-labs/agent-smoke-100

# Maximilian228/Agent-Venus-125BA6B-NVFP4-GPTQ-Strata

## Resumen

Agent-Venus-125BA6B-NVFP4-GPTQ-Strata es una cuantización en formato NVFP4 (GPTQ) del modelo base inclusionAI/Agent-Venus-125BA6B, un finetune orientado a agentes de Qwen3.8-Flash-Next. La publica Maximilian228 y no modifica capacidades ni datos del modelo original: solo convierte los expertos enrutados (routed experts) a NVFP4 para ejecutarse en el motor Strata NVFP4, un runtime alternativo a transformers, vLLM y llama.cpp.

El modelo base es un transformer MoE de gran tamaño (el repositorio ocupa 128,8 GB y el checkpoint BF16 declara 51.200.245.760 parámetros de pesos en metadatos del Hub). La versión cuantizada empaqueta 48 capas × 512 expertos enrutados en 63,28 GiB a 4,5 bits por peso, e incluye una tabla PLE (per-layer n-gram) en FP8 de 47,68 GiB leída desde SSD, embeddings BF16 de 1,18 GiB y una cabeza MTP propia del modelo para decodificación especulativa.

Es relevante porque demuestra una ruta práctica de despliegue de un MoE agéntico de gran escala en un PC con GPU consumer (RTX 5090 y 128 GB de RAM) a 220-238 tokens/s, con APIs compatibles con OpenAI y Anthropic. El autor advierte de un problema conocido de bucles en razonamiento largo (3 de 12 ejecuciones) y de que no se ha medido precisión frente al BF16 original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen3.8-Flash-Next); finetune agéntico Agent-Venus; incluye cabeza MTP y tabla PLE |
| Parámetros totales | 51.200.245.760 (metadatos Hub del checkpoint); el modelo base se denomina 125BA6B |
| Parámetros activos | no disponible como cifra oficial en la información proporcionada (el nombre 125BA6B sugiere 125B totales y 6B activos, sin confirmar en la ficha) |
| Longitud de contexto | no disponible (se menciona una petición real de 72K tokens en las pruebas del autor) |
| Tipos de cuantización | NVFP4 (GPTQ) en todos los expertos enrutados; Q8_0/BF16 en proyecciones densas y cabeza; FP8 E4M3 en la tabla PLE; BF16 en embeddings; Q2_0 en la cabeza MTP |
| Idiomas soportados | en, zh (el autor menciona comprobaciones de chat en inglés y ucraniano; la model card declara en, zh) |
| Licencia | qwen-community-1.0 (campo `other` con `license_name: qwen-community-1.0`, archivo LICENSE en el repo) |
| Formato de pesos | Strata NVFP4 (`pack/experts.bin`, `dense.bin`, `native_experts.txt`), GGUF (`venus-nvfp4-gptq-dense.gguf`, `ple-fp8.gguf`, `token-embd-bf16.gguf`, `mtp/`); no compatible con transformers, vLLM ni llama.cpp |

Detalle de ficheros relevantes:

| Fichero | Tamaño | Flag Strata | Contenido |
|---|---:|---|---|
| `pack/experts.bin` | 63,28 GiB | `--pack pack` | Expertos enrutados: 48 capas × 512, NVFP4 vía GPTQ |
| `pack/dense.bin`, `pack/index.txt` | 1,43 GiB | (nativo) | Routers, hyper-connections, indexer y otros pesos |
| `venus-nvfp4-gptq-dense.gguf` | 5,58 GiB | `--native`, `--native-dense-gguf` | Metadatos, proyecciones densas (Q8_0/BF16) y cabeza, sin expertos enrutados |
| `ple-fp8.gguf` | 47,68 GiB | `--ple-gguf` | Tabla PLE en FP8 E4M3, leída desde el SSD |
| `token-embd-bf16.gguf` | 1,18 GiB | `--embd-gguf` | Embeddings de token en BF16 |
| `mtp/` | 0,77 GiB | `--mtp mtp` | Cabeza MTP propia para decodificación especulativa (expertos Q2_0) |
| `uncensor/` | 0,3 MB | `--control-vector-scaled` | Máscara opcional de rechazo (control vector) |

## Arquitectura y entrenamiento

La arquitectura del checkpoint es la de Qwen3.8-Flash-Next, un transformer MoE con 48 capas y 512 expertos enrutados por capa, augmented con una tabla PLE (per-layer n-gram) en FP8 que funciona como memoria estadística de contexto largo, hiperconexiones (hyper-connections), un indexer y una cabeza MTP para decodificación especulativa. Sobre esa base, inclusionAI produjo un finetune orientado a agentes, Agent-Venus-125BA6B; esta ficha documenta solo la cuantización publicada por Maximilian228, que no reentrena el modelo. La tabla PLE es la original de Qwen: el autor verificó que uno de los 128 shards BF16 de Agent-Venus coincide con la de Qwen en un rango aleatorio de 16 KiB por shard.

La cuantización se realizó con el script `tools/requant.py` del fork de Strata NVFP4, partiendo del checkpoint BF16 de Agent-Venus (revisión `9a2d2b8b`). El proceso consistió en calibración sobre entradas del MoE en cada capa para unos 57K tokens (texto en ucraniano e inglés, código fuente y respuestas de chat), recogidas a partir de un pack round-to-nearest NVFP4 del mismo checkpoint; después se aplicó GPTQ por experto con Hessianos ponderados por el enrutado y búsqueda de escalas de bloque sobre los pesos actualizados. Todos los expertos enrutados quedan en NVFP4, sin capas en 8 bits. El error relativo cuadrático de la salida de los expertos frente a BF16 es 0,0057, frente a 0,0183 del round-to-nearest (un 31 % del error), y es inferior en las 48 capas; la medición se hizo sobre 16 expertos por capa y con los propios tokens de calibración, por lo que el error en texto nuevo será algo mayor.

## Capacidades

- Generación de texto y razonamiento de tipo agente, heredados del modelo base Agent-Venus (finetune agéntico de Qwen3.8-Flash-Next).
- Soporte de tool calling / function calling: el autor lo indica como "the model's own" y lo ha comprobado en pruebas cortas.
- Ejecución de flujos agénticos de múltiples pasos, incluido el caso de uso de Claude Code (una petición real de 72K tokens).
- Decodificación especulativa mediante la cabeza MTP propia incluida en `mtp/` (expertos Q2_0).
- Razonamiento extendido (thinking) con posibilidad de recuperación ante bucles mediante `"reasoning_loop_recovery": "close"` en Strata NVFP4 0.2.15-nvfp4.10 o superior.
- Capacidad multimodal parcial: el autor probó "una imagen" con el codificador de imagen de Flash-Next; no se detalla el alcance de visión en esta ficha.
- Multilingüe limitado: la model card declara en y zh; el autor ha comprobado chat en inglés y ucraniano.
- Servidor con API compatible con OpenAI y Anthropic y página de chat en `http://127.0.0.1:8080`.
- Plantilla de chat de Agent-Venus sin las etiquetas `{% generation %}` de entrenamiento; los prompts generados coincidieron con los de Flash-Next en 40 de 40 chats de prueba.

## Casos de uso

- Agentes de programación en local: el autor ejecuta una petición real de Claude Code de 72K tokens a 220-238 tokens/s en una RTX 5090 con 128 GB de RAM. La ventana de contexto mencionada en esa prueba y el soporte de MTP lo hacen adecuado para sesiones largas de edición de código sin salir al proveedor de nube.
- Atención al cliente con tool calling: la API compatible con OpenAI y Anthropic permite integrarlo en backends existentes y llamar a herramientas (consultas de pedidos, CRM) en conversaciones multi-turno, con la salvedad de activar la recuperación de bucles en pensamiento.
- Automatización de tareas de escritorio en Windows: el repositorio incluye un release listo para usar (`prepare-model.cmd` y `start-server.cmd`) pensado para ejecutarse en un PC con Windows, ideal para pipelines internos sin infraestructura de GPU de centro de datos.
- Investigación sobre cuantización MoE: el proyecto documenta el error del GPTQ NVFP4 frente a BF16 por capa (0,0057 frente a 0,0183), lo que permite usarlo como referencia reproducible para comparar qué pierde un MoE agéntico a 4,5 bits por peso.
- Despliegue en máquinas con poca VRAM pero mucha RAM: la tabla PLE se lee desde el SSD y los expertos viven en memoria, por lo que el modelo arranca en GPUs NVIDIA RTX 20-50 con 12 GB o más de VRAM y 64 GB o más de RAM.
- Procesamiento de chat bilingüe inglés-chino: ecosistema de Qwen, con plantilla de chat propia de Agent-Venus ajustada a esos idiomas.
- Análisis de imágenes puntual: gracias al codificador de imagen de Flash-Next, puede recoger capturas de pantalla o documentos escaneados en un flujo agéntico, aunque el autor solo lo ha probado en comprobaciones cortas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor declara explícitamente que no ha medido la precisión frente al modelo BF16 ni los benchmarks agénticos de esta cuantización. Como cifras de rendimiento del propio autor, sobre una RTX 5090 con 128 GB de RAM en una petición de Claude Code de 72K tokens, se obtienen 220-238 tokens/s (frente a 219 tokens/s de su cuantización equivalente de Flash-Next).

## Requisitos de hardware

- VRAM: no se especifica un mínimo numérico exacto de VRAM para el modelo; el motor Strata NVFP4 requiere NVIDIA RTX 20-50 con 12 GB de VRAM o más y 64 GB de RAM o más.
- RAM: 128 GB recomendados por el autor para su configuración (RTX 5090 + 128 GB de RAM). Los expertos pesan 63,3 GiB y la tabla PLE 47,7 GiB se lee desde el SSD, lo que explica el peso de la RAM y del almacenamiento.
- Almacenamiento: descarga de 129,7 GB con el codificador de imagen, o 78 GB si ya está presente la cuantización NVFP4 de Flash-Next, porque la tabla n-gram es el mismo fichero. Conviene un SSD por el acceso a la tabla PLE.
- GPU recomendadas: RTX 5090 (demostrada por el autor), RTX 20-50 con 12 GB o más de VRAM; no constan probados A100, H100 ni RTX 4090 en la información proporcionada.
- Despliegue: exclusivamente Strata NVFP4 0.2.15-nvfp4.10 o superior (servidor propio con APIs OpenAI y Anthropic y página de chat). No carga en transformers, vLLM ni llama.cpp.
- Latencia y throughput: 220-238 tokens/s en la petición de 72K tokens descrita; no se dan cifras de latencia ni de throughput para otros contextos.
- Proceso de instalación: release preparado en Windows (`prepare-model.cmd` / `start-server.cmd`) o clonación con `START-HERE.bat --family venus-nvfp4-gptq` (Windows) o `./setup.sh --family venus-nvfp4-gptq` (Linux).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-125BA6B (BF16) | 51.200M de pesos en metadatos | no disponible | referencia sin cuantizar; no disponible | qwen-community-1.0 | HF, coreano: checkpoint original de inclusionAI |
| Qwen3.8-Flash-Next-NVFP4-GPTQ-Strata | mismo tamaño de formato: 63,3 GiB de expertos, 4,5 bits/peso | no disponible | 219 tokens/s en la misma prueba; 0 de 6 bucles en la petición de 72K | qwen-community-1.0 | HF (cuantización del autor, no agéntica) |
| Esta cuantización (Agent-Venus NVFP4 GPTQ Strata) | 63,3 GiB de expertos en NVFP4 | no disponible | 220-238 tokens/s; 3 de 12 ejecuciones con bucles en pensamiento | qwen-community-1.0 | HF |

La comparación más pertinente es con la cuantización de Flash-Next del mismo autor: comparten formato, tamaño, motor y velocidad, pero Agent-Venus añade el finetune agéntico a costa de un comportamiento más inestable en razonamiento muy largo (3/12 frente a 0/6). No se han publicado comparaciones cuantitativas con otras alternativas de la misma categoría (MoE agénticos en cuantización de 4 bits) en la información disponible.

## Limitaciones y advertencias

- Censura heredada: el modelo se distribuye tal como lo entregan sus autores; rechaza lo que rechaza Agent-Venus. Existe una máscara opcional (`uncensor/`, `--control-vector-scaled`) que ni la instalación ni el release utilizan por defecto.
- Bucles en razonamiento largo: en una petición real de Claude Code de 72K tokens y con el muestreo de los autores, repitió los mismos pasajes pensando sin fin en 3 de 12 ejecuciones. El autor no ha determinado si la causa es Agent-Venus o la cuantización, porque el BF16 no cabe en su equipo. Strata NVFP4 0.2.15-nvfp4.10 o superior corrige con `"reasoning_loop_recovery": "close"`, que reduce a 0 de 12 los bloqueos pero no detecta bucles de llamadas repetidas a herramientas.
- Precisión sin medir: no se ha comparado la calidad de esta cuantización frente al BF16 ni se han ejecutado benchmarks agénticos. El 0,0057 de error relativo es sobre los propios tokens de calibración y en texto nuevo será algo mayor.
- Compatibilidad muy restringida: solo funciona en Strata NVFP4; no se puede cargar en transformers, vLLM ni llama.cpp, lo que impide usar ecosistemas estándar de inferencia.
- Idiomas: la model card declara solo inglés y chino; el autor menciona pruebas en ucraniano, pero no hay garantía multilingüe.
- Sesgos: el autor no documenta análisis de sesgos; el comportamiento de rechazo proviene del modelo base, que no describe.
- Riesgo de alucinación: propio de un modelo de lenguaje de este tamaño y de un finetune agéntico, sin mediciones publicadas en esta ficha.
- Licencia: qwen-community-1.0 (`other`), con las obligaciones que establezca el archivo LICENSE del repositorio; revisar antes de uso comercial.
- Plantilla de chat modificada: se han eliminado las etiquetas `{% generation %}` del prompt de entrenamiento, motivo por el que los prompts coinciden con los de Flash-Next en las pruebas del autor, pero podría afectar a otros clientes que esperen la plantilla original.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/Maximilian228/Agent-Venus-125BA6B-NVFP4-GPTQ-Strata
- Modelo base (finetune agéntico): https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Modelo predecesor (Qwen3.8-Flash-Next): https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cuantización equivalente del autor para Flash-Next: https://huggingface.co/Maximilian228/Qwen3.8-Flash-Next-NVFP4-GPTQ-Strata
- Motor Strata NVFP4: https://github.com/sergqwer/strata-nvfp4
- Release listo para Windows: https://github.com/sergqwer/strata-nvfp4/releases/latest

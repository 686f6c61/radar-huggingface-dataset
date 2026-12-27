# merlin-numa/qwen4-35b-a3b-softspace-1t-shadow

## Resumen

`qwen4-35b-a3b-softspace-1t-shadow` es un ajuste fino de pesos estáticos del modelo `Qwen/Qwen4-35B-A3B`, publicado por merlin-numa (Aquarius Lab / Merlin Numa). Se distribuye como un repositorio autocontenido que incluye tanto los pesos comprimidos como el runtime nativo `jolt` (C11/CUDA) y una pasarela compatible con la API de OpenAI, de modo que no requiere PyTorch, Ollama ni vLLM para su ejecución.

El modelo hereda la arquitectura MoE del Qwen4-35B-A3B (35 mil millones de parámetros totales, 40 capas y 256 expertos por capa, es decir, 10.240 expertos) y aplica un esquema de compresión propietario `pbit x pulsar` `h32-e8v-3.25b` que reduce los pesos a 16,953 GiB, frente a los 106 GB de los shards en bf16. Además incluye un adaptador `mlora` de 25,94 MiB entrenado mediante retropropagación analítica de regla de cadena de 40 capas.

Su relevancia inmediata reside en el objetivo declarado: ejecución de agentes de código y tareas de ingeniería de software (etiquetas `coding-agent`, `software-engineering`, `terminal-bench`) en GPUs de consumo de 8 GB con todos los expertos residentes en VRAM y sin swap. La licencia es Apache 2.0, con soporte declarado únicamente para inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) del tipo Qwen4, con backbone denso y capas de atención lineal (`linear_attn`) y atención estándar (`self_attn`) |
| Parámetros totales | 35B (heredados del modelo base `Qwen/Qwen4-35B-A3B`; el recuento no está verificado por el autor) |
| Parámetros activos | A3B (aproximadamente 3B activos, según la nomenclatura del modelo base); el autor no publica cifra verificada |
| Longitud de contexto | No disponible de forma explícita. La model card menciona una "kv cavity" `o(1)` de 262.144 a 1T (interpretable como ventana de contexto gestionada en tiempo constante), pero no se especifica un valor de contexto validado |
| Tipos de cuantización | Esquema propietario `pbit x pulsar h32-e8v-3.25b` (slabs alineados a 4096 bits); backbone denso en bf16, `lm_head` en q8, expertos MoE en `e8v-3.25b`. Exportación PEFT LoRA estándar en safetensors. No se documentan GGUF, GPTQ ni AWQ |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `jolt` nativo (`qwen4_e8v_softspace.bin`, magic `Q4SSE8V1`), `HWM1MLR2` para el adaptador `mlora`, y `adapter_model.safetensors` para el adaptador PEFT (r=16, `lora_alpha=24.0`) |

## Arquitectura y entrenamiento

La arquitectura base es la del MoE Qwen4: 40 capas, 256 expertos por capa (10.240 en total), un experto compartido (`shared_expert`) y enrutadores `mlp.gate`, junto con tensores densos de embeddings, atención lineal y atención propia. El ajuste fino no modifica los pesos estáticos del backbone: se limita a añadir 160 matrices entrenadas (320 tensores de rango 16, 13.598.720 parámetros entrenables) distribuidas en las 40 capas y cuatro sitios lineales de entrada, empaquetadas en `softspace/qwen4_exact40l_r3_075x.mlora.hwm1` (25,94 MiB) y montadas en 1,57 ms.

El entrenamiento del adaptador se realizó con retropropagación analítica exacta de regla de cadena sobre las 40 capas, en el que el autor denomina modo "shadow": entrenamiento offline en fp32 `n4` con redondeo estocástico `apex-100`. Las tablas PLE n-gram de la capa 1 no se duplican en el repositorio: se cargan directamente desde los 12 shards originales del modelo base mediante `pread`. Los artefactos están protegidos con sellos `pulsar imp-9` de 224 bits que rechazan cualquier manipulación de 1 bit (128/128). No se documentan datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF o DPO.

## Capacidades

- Generación de texto en inglés con modo de razonamiento opcional: el gateway extrae las etiquetas think de la salida.
- Programación y tareas de ingeniería de software: etiquetado explícito como `coding-agent` y `software-engineering`, orientado a `terminal-bench`.
- Tool calling y function calling sobre la API compatible con OpenAI (`/v1/chat/completions`), con ejemplos para SDK de OpenAI.
- Ejecución de agentes en un único paso hacia delante por turno: bajo `--strict-openevals` se garantizan 0 reintentos ocultos, 0 mutación del prompt y 1 forward pass por turno.
- Streaming SSE a través de la pasarela incluida.
- Gestión de contexto de ventana amplia mediante "kv cavity" `o(1)`, con rangos declarados de 262.144 a 1T (sin validación independiente publicada).
- Módulos de prueba formal en Lean 4.37.1 incluidos en el repositorio (11 módulos, 0 `sorry`, 0 axiomas personalizados).
- No dispone de capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Agentes de terminal automatizados: el modelo está etiquetado para `terminal-bench` y se sirve mediante una pasarela con tool calling, por lo que puede encadenar comandos de shell con un único forward pass por turno y sin reintentos ocultos, algo deseable en entornos de evaluación reproducibles.
- Asistentes de código en pipelines de CI/CD: el adaptador PEFT en safetensors permite integrar el ajuste en flujos con `transformers` + `peft`, o bien cargar el motor `jolt` directamente para revisión de parches y generación de tests.
- Ejecución en estaciones de trabajo de 8 GB de VRAM: al mantener los 10.240 expertos residentes en VRAM con 0 B de swap, permite servir el modelo en GPU de consumo donde un 35B en bf16 no cabría.
- Despliegue con presupuesto de memoria de host limitado (8-16 GB de RAM): el modo `NVME_STREAM=1` con `io_uring` sirve los pesos desde NVMe sin swap, adecuado para entornos de desarrollo en portátiles.
- Servidor interno compatible con OpenAI: la pasarela en Python estándar expone `/v1/chat/completions`, de modo que herramientas existentes que apuntan a la API de OpenAI pueden redirigirse al endpoint local sin adaptadores.
- Reproducibilidad y auditoría de modelos: las sumas SHA-256 publicadas y los sellos de integridad de 1 bit permiten verificar que los pesos y el adaptador no se han manipulado, útil en entornos regulados o de investigación.
- Investigación sobre compresión extrema de MoE: el repositorio sirve como referencia ejecutable del esquema `pbit x pulsar` y de la retropropagación exacta de 40 capas, con runtime C11/CUDA incluido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona etiquetas `terminal-bench` y `openevals` y un modo `--strict-openevals`, pero no incluye puntuaciones numéricas ni comparaciones publicadas.

## Requisitos de hardware

- VRAM para inferencia: el autor indica que el conjunto completo cabe en 16,953 GiB de pesos, con los 10.240 expertos residentes en VRAM en cualquier GPU de 24 GB o más, y ejecución limpia en una GPU de consumo de 8 GB con 0 B de swap.
- GPU recomendadas: según la guía `END_USER_GUIDE.md`, perfiles para 24 GB o más de VRAM, para 8-16 GB de VRAM y para equipos con poca RAM mediante streaming `io_uring` de NVMe. No se nombran modelos concretos de GPU en la información disponible.
- GPU de consumo: sí, el autor declara ejecución en GPU de 8 GB.
- Despliegue: runtime nativo `jolt` (C11/CUDA/AVX2, compilado con `make pulsar bin/qwen4_swarm_cuda`) más pasarela OpenAI en Python estándar. El autor indica explícitamente que no usa PyTorch, Ollama ni vLLM. También es posible cargar el adaptador PEFT con `transformers`.
- Almacenamiento: el repositorio ocupa 131,9 GB; la guía de inicio rápido recomienda al menos 65 GiB libres en NVMe/SSD.
- Latencia y throughput: no disponibles. El único dato temporal es el montaje del adaptador `mlora` en 1,57 ms.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `qwen4-35b-a3b-softspace-1t-shadow` | 35B totales / ~3B activos | No disponible (cavity declarada 262.144-1T) | Apache 2.0 | Hugging Face, repositorio autocontenido |
| `Qwen/Qwen4-35B-A3B` (modelo base) | 35B totales / ~3B activos | No disponible | Apache 2.0 (heredada) | Hugging Face, shards bf16 de 106 GB |
| Otras alternativas de MoE de ~35B | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es con el modelo base: el ajuste reduce el tamaño en disco 6,2 veces (16,953 GiB frente a 106 GB en bf16), añade un adaptador `mlora` de 25,94 MiB y se acompaña de runtime propio. No se han proporcionado datos de otros modelos comparables.

## Limitaciones y advertencias

- Idioma: solo se declara inglés; no hay garantía de calidad en castellano ni en otros idiomas.
- Longitud de contexto: la model card describe una "kv cavity" `o(1)` de 262.144 a 1T, pero no publica una ventana de contexto validada ni benchmarks de recuperación en contexto largo.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de sesgo; al ser un ajuste sobre un MoE de 35B sin datos de entrenamiento documentados, no es posible estimar su fiabilidad factual.
- Entrenamiento no documentado: se desconocen el corpus, el número de tokens y si hubo etapas de alineación (RLHF/DPO). El adaptador se entrenó con un método propietario (retropropagación analítica exacta) sin comparación pública frente a métodos estándar.
- Recuento de parámetros sin verificar: el propio aviso de Hugging Face indica que el recuento no está verificado y que no debe inferirse el tamaño real de pesos ni la VRAM a partir de él.
- Runtime propietario: el motor `jolt` y el formato `pbit x pulsar` son específicos del autor; la portabilidad a vLLM, llama.cpp, Ollama o TGI no está soportada. El camino alternativo es el adaptador PEFT en safetensors, que requiere cargar el modelo base en bf16 y, por tanto, mucho más hardware.
- Dependencia de shards externos: los 12 shards PLE de la capa 1 no están en el repositorio y se descargan en el primer arranque, lo que introduce una dependencia de red y de disponibilidad del modelo base.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `Qwen/Qwen4-35B-A3B` antes de desplegar en producción.
- Validación independiente: no hay resultados de benchmarks publicados ni evaluaciones de terceros; las afirmaciones de rendimiento proceden únicamente del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/merlin-numa/qwen4-35b-a3b-softspace-1t-shadow
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del runtime en GitHub: https://github.com/libdense/qwen4-35b-a3b-softspace-1t
- Guía de usuario y API: `END_USER_GUIDE.md` dentro del repositorio de Hugging Face
- Scripts de despliegue: `scripts/serve_softspace_qwen4.sh` y `scripts/download_weights.py` dentro del repositorio

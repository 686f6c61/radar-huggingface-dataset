# loom-draft/mradermacher-Qwen3-0.6B-loom

## Resumen

`loom-draft/mradermacher-Qwen3-0.6B-loom` es un paquete de despliegue para AMD Loom (ecosistema `hrx-system` de ROCm) que empaqueta el checkpoint GGUF sin modificar `Qwen3-0.6B.Q4_K_M.gguf` de `mradermacher/Qwen3-0.6B-GGUF`. No es un modelo nuevo ni un fine-tune: es una conversion del GGUF original a programas `.loom` y una tarjeta `model.json`, generada con la herramienta `loom-port` (sin LLM en el bucle). El modelo subyacente es Qwen3-0.6B, un transformer denso de 0,6 mil millones de parametros de la familia Qwen3 de Alibaba.

Su relevancia es de infraestructura, no de capacidad: permite servir Qwen3-0.6B en GPUs AMD (en concreto Strix Halo) mediante `loom-serve` o Lemonade, con una API compatible con OpenAI (`/v1/chat/completions`). El autor publica mediciones comparativas frente a llama.cpp ROCm en el mismo hardware, lo que lo convierte en una referencia util para evaluar el rendimiento del runtime Loom en modelos pequenos.

Advertencia importante: la model card indica explicitamente que se trata de un "draft runtime". Los programas se generaron con `loom-port c78994a957` contra `ROCm/hrx-system 4804a0259e`, y las versiones publicadas de `hrx-loom 0.3.0` y Lemonade todavia no pueden servirlos; es necesario compilar `loom-serve` desde ese mismo commit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-0.6B); el paquete Loom es un artefacto de despliegue, no una arquitectura nueva |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado: `Qwen3-0.6B.Q4_K_M.gguf`) |
| Idiomas soportados | no disponible (la model card no los declara) |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, convertido a programas `.loom` + `model.json` |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen3-0.6B, es un transformer denso de la familia Qwen3. La informacion proporcionada no incluye detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; estos datos no estan disponibles en la model card del paquete Loom ni en los resultados de busqueda.

La innovacion tecnica de este repositorio no esta en el modelo sino en el runtime: `loom-port` compila el GGUF a programas `.loom` ejecutables sobre `hrx-system` (ROCm), con kernels generados y un pool de memoria de respaldo fijo (`--pool_backing=fixed`) o elastico. La model card menciona ademas un modo de espera activa para finalizacion de GPU (`completion_spin_ns=4294967295`), que consume CPU mientras hay trabajo en vuelo en la GPU y que se uso en todas las mediciones de rendimiento. No hay cabezal MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa queda marcada como no aplicable.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI.
- Contexto de hasta 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida maxima de 4.096 tokens por respuesta (limite del preset).
- Concurrencia limitada a una peticion simultanea.
- Tool calling: no determinado (la model card lo marca como "not determined").
- Razonamiento / modo thinking: no determinado (la model card lo marca como "not determined").
- Decodificacion especulativa: no aplicable (sin cabezal MTP ni drafter).
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Muestreo: no determinado.

## Casos de uso

- Servicio de chat local en GPU AMD Strix Halo: el paquete se sirve con `loom-serve --device=amdgpu://...` y expone `/v1/chat/completions`, por lo que encaja en un asistente personal o en un prototipo de aplicacion conversacional que deba ejecutarse integramente en hardware AMD sin depender de la nube.
- Evaluacion comparativa de runtimes: al ser el mismo GGUF que usa llama.cpp ROCm, permite medir de forma controlada el rendimiento de Loom frente a llama.cpp (decode y prefill a distintos tamanos de contexto) en el mismo runner y con las mismas prompts.
- Procesamiento de documentos de hasta 32k tokens: con 40.960 tokens de contexto y un prefill medido de 3.391,7 tok/s a 32k, es adecuado para resumir, extraer informacion o responder preguntas sobre documentos largos en un entorno local.
- Generacion de texto en pipelines por lotes con presupuesto de memoria muy bajo: al ser un modelo de 0,6B en Q4_K_M, cabe en GPUs integradas y de gama baja, lo que permite clasificacion, etiquetado o generacion de borradores sin GPU dedicada.
- Integracion en Lemonade: el paquete se instala con `lemonade pull loom-draft/mradermacher-Qwen3-0.6B-loom`, lo que facilita su uso dentro del ecosistema de servidores locales de AMD (sujeto a la limitacion de version del runtime descrita en la model card).
- Banco de pruebas para desarrollo de kernels: los gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) permiten usar este modelo como caso de prueba para validar kernels generados por `loom-port` frente a las implementaciones de referencia de llama.cpp.
- Prototipado de agentes conversacionales de un solo hilo: con concurrencia de 1 peticion y 40.960 tokens de contexto, sirve para validar flujos de conversacion largos antes de escalar a un modelo mayor.

## Benchmarks y rendimiento

La model card publica mediciones de rendimiento frente a llama.cpp ROCm (`llamacpp-rocm/b1411`) en AMD DevLab Dispatch Strix Halo a 85 W, con el mismo GGUF, el mismo runner y las mismas prompts. Valores medianos de 6 sesiones; margen frente al mejor llama.cpp (ROCm o Vulkan):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 287,5 | +4 % |
| Decode tok/s, contexto 2k | 229,6 | +11 % |
| Decode tok/s, contexto 32k | 44,6 | -12 % |
| Prefill tok/s, documento 1k | 10.612,5 | -16 % |
| Prefill tok/s, documento 2k | 10.871,7 | -11 % |
| Prefill tok/s, documento 8k | 6.769,9 | -15 % |
| Prefill tok/s, documento 16k | 4.967,5 | +4 % |
| Prefill tok/s, documento 32k | 3.391,7 | +18 % |
| 4 streams, decode agregado tok/s | no medido | no disponible |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia relevante: Loom se sirve con el preset del paquete y espera activa; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1` y sus valores por defecto, sin barrido de ajuste en ninguno de los dos motores. Un margen dentro de +-3 % se considera empate (ruido del mismo runner). Las mediciones se realizaron el 2026-12-18 en un runner X2-LA03-S01-D01 con Linux, `hrx-loom` `loom-serve` desde `loom-port c78994a957` (hrx-system `4804a02`). El techo roofline no se calculo.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los gates de correctitud de la model card (`kernel_tests`, `golden`, `compare`, `kl`) aparecen como "no evidence" en el texto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 0,6B parametros en Q4_K_M el peso del checkpoint es de unos cientos de MB, pero la model card no publica la huella de memoria del pool de Loom.
- GPU recomendadas: el paquete esta orientado a AMD Strix Halo (APU con memoria unificada); las mediciones se hicieron en runners AMD DevLab Dispatch Strix Halo a 85 W.
- Compatibilidad con GPU de consumo: no se documenta soporte para NVIDIA ni para GPUs AMD de escritorio; el runtime es especifico de ROCm/hrx-system. No hay datos sobre si cabe en una RTX 4090 o similar.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`), Lemonade (`lemonade pull loom-draft/mradermacher-Qwen3-0.6B-loom`) y compilacion manual de `loom-serve` desde `loom-port c78994a957` con Bazel (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`).
- Latencia y throughput estimados: decode de 287,5 tok/s con prompt corto, 229,6 tok/s a 2k y 44,6 tok/s a 32k; prefill de 10.612,5 tok/s a 1k y 3.391,7 tok/s a 32k (Strix Halo, 85 W).
- Limitacion de version: las versiones publicadas de `hrx-loom 0.3.0` y Lemonade no pueden servir estos programas todavia; hay que compilar `loom-serve` desde el commit indicado.

## Comparativa con modelos similares

No hay datos de calidad (benchmarks) del modelo en la informacion proporcionada, por lo que la comparativa se limita a aspectos de despliegue y licencia.

| Modelo / artefacto | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/mradermacher-Qwen3-0.6B-loom` (este) | 0,6B | 40.960 tokens | MIT | `.loom` + `model.json` (desde GGUF Q4_K_M) | Hugging Face, runtime Loom draft |
| `mradermacher/Qwen3-0.6B-GGUF` (modelo base) | 0,6B | no disponible | MIT | GGUF | Hugging Face, ejecutable en llama.cpp y otros |
| Qwen3-0.6B original | 0,6B | no disponible | MIT (segun el paquete) | safetensors (no confirmado en la informacion) | no disponible en la informacion proporcionada |
| llama.cpp ROCm (`llamacpp-rocm/b1411`) | no aplica (motor) | 65.536 tokens configurados en el benchmark | no disponible | GGUF | usado como referencia de rendimiento |

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron con `loom-port c78994a957` y no funcionan con `hrx-loom 0.3.0` ni con Lemonade publicados; es necesario compilar `loom-serve` desde ese commit.
- Correctitud no verificada: los gates `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card, por lo que no hay evidencia publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Concurrencia de 1 peticion: no apto para cargas con multiples usuarios simultaneos sin escalar instancias.
- Salida maxima de 4.096 tokens por respuesta (preset `max_tokens`), lo que limita respuestas largas.
- Tool calling, modo thinking y muestreo no determinados: no se debe asumir soporte de function calling ni de razonamiento explicito.
- Rendimiento inferior a llama.cpp en prefill de 1k a 8k (-11 % a -16 %) y en decode a 32k (-12 %); superior en decode corto (+4 %), decode 2k (+11 %), prefill 16k (+4 %) y prefill 32k (+18 %).
- Sin decodificacion especulativa: no hay cabezal MTP en el GGUF ni drafter publicado para este modelo.
- Riesgo de alucinacion y sesgos: no hay informacion proporcionada sobre evaluaciones de sesgo o tasas de alucinacion para este paquete ni para el modelo base.
- Idiomas soportados no disponibles: no se puede confirmar el soporte multilingue a partir de la informacion dada.
- Licencia MIT: permite uso comercial, pero el usuario debe verificar las obligaciones de atribucion y las condiciones del modelo base Qwen3-0.6B.
- El benchmark se midio en un unico tipo de hardware (Strix Halo, 85 W) y los runners varian entre sesiones; los margenes dentro de +-3 % se consideran empate.
- Los resultados de busqueda web devueltos corresponden a Loom (la herramienta de grabacion de video) y a la marca de ropa Loom, no al runtime AMD Loom; no aportan informacion tecnica relevante.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen3-0.6B-loom
- Modelo base GGUF: https://huggingface.co/mradermacher/Qwen3-0.6B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local AMD): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50200766007
- Fichero de datos de rendimiento: `info.json` dentro del repositorio de Hugging Face

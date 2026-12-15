# loom-draft/ggml-org-Qwen2.5-VL-3B-Instruct-loom

## Resumen

`loom-draft/ggml-org-Qwen2.5-VL-3B-Instruct-loom` es un paquete de despliegue para el runtime Loom (ROCm/hrx-system) que empaqueta el checkpoint GGUF sin modificar `Qwen2.5-VL-3B-Instruct-Q4_K_M.gguf` de `ggml-org/Qwen2.5-VL-3B-Instruct-GGUF`. El modelo subyacente es Qwen2.5-VL-3B-Instruct, un modelo multimodal de vision-lenguaje de 3.000 millones de parametros desarrollado por Alibaba Qwen, aqui convertido a un formato propietario `.loom` (programas `.loom` mas un `model.json`) mediante la herramienta `loom-port`, sin intervencion de ningun LLM en el proceso de generacion.

El interes de esta ficha no reside en el modelo base, bien conocido, sino en el runtime: Loom es un motor de inferencia alternativo orientado a GPUs AMD (en concreto Strix Halo) que compite directamente con llama.cpp ROCm. El paquete esta marcado explicitamente como "draft runtime": los programas generados dependen de una revision concreta de `loom-port` (`40c6eb6cf9`) y de `hrx-system` (`4804a0259e`), y no son servibles con `hrx-loom 0.3.0` publicado ni con Lemonade sin recompilar `loom-serve`.

Es relevante ahora porque documenta el estado temprano de un ecosistema de inferencia para GPUs AMD fuera de CUDA, con mediciones reproducibles frente a llama.cpp en hardware Strix Halo a 85 W. Conviene advertir de entrada que, aunque el modelo base es multimodal, **este paquete no soporta entrada de imagen**: Loom no implementa vision, por lo que en la practica se comporta como un modelo de texto de 3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-VL, base del checkpoint GGUF); el paquete es un artefacto de runtime Loom, no una arquitectura nueva |
| Parametros totales | 3.000 millones (3B, segun el nombre del checkpoint base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); el modelo base soporta mas |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF Q4_K_M empaquetado como programas `.loom` + `model.json` |
| Modelo base | ggml-org/Qwen2.5-VL-3B-Instruct-GGUF |
| Runtime | Loom (ROCm/hrx-system), `loom-serve` de `loom-port` 40c6eb6cf9 |
| API | OpenAI-style `/v1/chat/completions` |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Hardware objetivo | AMD Strix Halo (amdgpu) |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen2.5-VL-3B-Instruct, es un transformer multimodal de Qwen (Alibaba) con encoder de vision y decoder de lenguaje, afinado para instrucciones. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; esos datos corresponden a la model card original de Qwen2.5-VL, que no se incluye en esta ficha.

Lo especifico de este paquete es la capa de runtime. `loom-port` traduce el GGUF a programas `.loom` (kernels generados) mas una tarjeta `model.json`, sin bucle de LLM en la generacion. El paquete se sirve con `loom-serve` sobre `amdgpu://` con dos ajustes relevantes: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elastico). No hay decodificacion especulativa: el GGUF no tiene cabeza MTP y no existe drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto en formato conversacional via API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento y comprension de lenguaje del modelo base Qwen2.5-VL-3B-Instruct (capacidades heredadas del checkpoint, no verificadas en este runtime).
- **Entrada de imagen: NO soportada por Loom**, pese a que el modelo base es vision-lenguaje. En este paquete es, a efectos practicos, un modelo de solo texto.
- Tool calling / function calling: no aplicable en este runtime.
- Modo de razonamiento / thinking: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada o salida de audio: no aplicable.
- Multilingue: no disponible en la informacion proporcionada.
- Muestreo: estado no determinado en la model card.

## Casos de uso

- **Evaluacion de runtimes de inferencia en AMD**: el caso de uso principal real es medir Loom frente a llama.cpp ROCm/Vulkan sobre el mismo GGUF y el mismo hardware. Sirve para validar rendimiento de prefill y decode en Strix Halo antes de adoptar el runtime en produccion.
- **Prototipado de servidores compatibles con OpenAI en GPUs AMD**: `loom-serve` expone `/v1/chat/completions`, de modo que se puede conectar un cliente existente (por ejemplo, un SDK de OpenAI) apuntando a `127.0.0.1:8080` para probar flujos de chat sin cambiar codigo de aplicacion.
- **Chat de texto de baja latencia en local**: con 92,1 tok/s de decode en prompt corto a 85 W, es adecuado para asistentes de texto interactivos de un solo usuario en un equipo Strix Halo, siempre que no se requiera vision ni concurrencia.
- **Procesamiento de documentos largos (hasta ~40k tokens)**: el prefill medido (1.391 tok/s con 32k tokens) permite resumir o extraer informacion de documentos extensos en una unica peticion, aunque con degradacion respecto a llama.cpp en contextos largos (-11 % a 32k).
- **Integracion via Lemonade**: el paquete se puede traer con `lemonade pull loom-draft/ggml-org-Qwen2.5-VL-3B-Instruct-loom`, lo que facilita desplegarlo en entornos que ya usan Lemonade como gestor de modelos locales (con la salvedad del runtime draft).
- **Banco de pruebas de correctitud de kernels**: las puertas `kernel_tests`, `golden`, `compare` y `kl` descritas en la model card sirven como marco para validar que los kernels generados reproducen el comportamiento de llama.cpp; util para ingenieros que desarrollan o auditan el runtime.
- **Reproduccion de benchmarks**: el paquete incluye `info.json` con throughput bruto y fuentes de medicion, y enlaza la ejecucion de CI (`DevLab Dispatch run 49486108485`), lo que permite reproducir las cifras en el mismo tipo de runner.

## Benchmarks y rendimiento

Mediciones del autor en AMD DevLab Dispatch Strix Halo a 85 W, Loom frente a llama.cpp ROCm `llamacpp-rocm/b1408` con el mismo GGUF y los mismos prompts (mediana de 6 sesiones):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 92,1 | +0 % |
| Decode tok/s, contexto 2k | 85,3 | -5 % |
| Decode tok/s, contexto 32k | no medido | no medido |
| Prefill tok/s, documento 1k | 3.261,4 | +5 % |
| Prefill tok/s, documento 2k | 2.993,2 | +5 % |
| Prefill tok/s, documento 8k | 2.476,2 | +1 % |
| Prefill tok/s, documento 16k | 1.969,6 | -5 % |
| Prefill tok/s, documento 32k | 1.391,1 | -11 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

Notas de metodologia: margen de +-3 % considerado empate; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; Loom con espera activa; sin barrido de ajuste en ninguno de los dos motores; roofline no calculado. No hay resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explicita; para un GGUF Q4_K_M de 3B el peso ronda los ~2 GB, mas overhead de contexto y pool fijo, pero la cifra exacta no se publica.
- **GPU objetivo**: AMD Strix Halo (APU con memoria unificada), medido en runners DevLab Dispatch (`X2-LA03-S01-D01`).
- **GPU recomendadas**: no se documentan alternativas; el paquete esta orientado a `amdgpu://` via ROCm/hrx-system. No hay datos para NVIDIA ni para GPUs consumer discretas.
- **Cabe en GPU consumer**: no confirmado; el diseno apunta a APUs AMD con memoria unificada, no a GPUs discretas.
- **Opciones de despliegue**: `loom-serve` (compilado desde `loom-port` 40c6eb6cf9) o Lemonade (con la limitacion del runtime draft). No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato `.loom`.
- **Latencia y throughput**: 92,1 tok/s decode (prompt corto), 85,3 tok/s a 2k de contexto, 3.261,4 tok/s de prefill a 1k y 1.391,1 tok/s a 32k, a 85 W en Strix Halo.
- **Compilacion requerida**: `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve` hasta que exista una release de hrx-loom con la revision necesaria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| loom-draft/ggml-org-Qwen2.5-VL-3B-Instruct-loom | 3B | 40.960 (preset Loom) | `.loom` / Loom (AMD) | MIT | Solo texto en este runtime; runtime draft |
| ggml-org/Qwen2.5-VL-3B-Instruct-GGUF | 3B | el del modelo base | GGUF / llama.cpp, Ollama, etc. | MIT | Modelo base; soporta vision en runtimes que la implementan |
| Qwen2.5-VL-3B-Instruct (original) | 3B | el del modelo base | safetensors / transformers, vLLM | MIT (segun el paquete) | Version de referencia multimodal |

La comparativa de rendimiento relevante es contra llama.cpp ROCm sobre el mismo GGUF: Loom empata en decode corto (+0 %), gana ligeramente en prefill hasta 8k (+1 a +5 %) y pierde en contextos largos (-5 % a 16k, -11 % a 32k). No hay datos de benchmarks de calidad (MMLU, HumanEval, etc.) para ninguno en la informacion disponible.

## Limitaciones y advertencias

- **Runtime en estado draft**: los programas dependen de `loom-port` 40c6eb6cf9 y `hrx-system` 4804a0259e; `hrx-loom 0.3.0` publicado y Lemonade no pueden servirlos sin recompilar `loom-serve`. No es apto para produccion sin asumir ese riesgo.
- **Sin vision**: aunque el modelo base es Qwen2.5-VL, Loom no soporta entrada de imagen; el pipeline declarado en Hugging Face (`image-text-to-text`) no se corresponde con lo que el runtime ofrece.
- **Sin tool calling ni modo de razonamiento**: no aplicable en este runtime, lo que descarta flujos de agentes y function calling.
- **Concurrencia limitada a 1 peticion** y maximo de 4.096 tokens de salida por preset.
- **Correctitud no evidenciada**: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card; no hay garantia publicada de que los kernels generados reproduzcan exactamente llama.cpp.
- **Rendimiento inferior en contextos largos** frente a llama.cpp (-11 % en prefill a 32k).
- **Sesgos y alucinacion**: no hay informacion especifica en la ficha; son los inherentes al modelo base Qwen2.5-VL-3B-Instruct, no evaluados aqui.
- **Idiomas**: no disponible; no se documenta cobertura multilingue en este paquete.
- **Licencia MIT**: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen2.5-VL-3B-Instruct en su repositorio original.
- **Muestreo no determinado**: la model card marca el estado de sampling como "?"; puede afectar a la reproducibilidad.
- **Hardware restringido**: solo validado en AMD Strix Halo; sin datos para otras GPUs.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/ggml-org-Qwen2.5-VL-3B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen2.5-VL-3B-Instruct-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark en CI: https://github.com/loom-fun/loom-port/actions/runs/49486108485

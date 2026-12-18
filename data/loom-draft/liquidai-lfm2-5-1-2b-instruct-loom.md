# loom-draft/LiquidAI-LFM2.5-1.2B-Instruct-loom

## Resumen

LiquidAI-LFM2.5-1.2B-Instruct-loom es un paquete de despliegue en formato Loom (`.loom` y un `model.json`) generado por el usuario `loom-draft` a partir del checkpoint GGUF sin modificar `LiquidAI/LFM2.5-1.2B-Instruct-GGUF` (concretamente la cuantizacion `Q4_K_M`). No es un modelo nuevo ni un fine-tuning: es una conversion de formato orientada a ejecutar el modelo de LiquidAI sobre GPUs AMD mediante el runtime Loom (repositorio `ROCm/hrx-system`), con soporte especifico para AMD Strix Halo.

El paquete se genero con la herramienta `loom-port` (sin intervencion de un LLM en el proceso) y expone una API compatible con OpenAI en `/v1/chat/completions`. Su relevancia es de infraestructura: permite servir un modelo de 1.2B parametros en hardware AMD integrado con un rendimiento comparable a llama.cpp ROCm en decodificacion y superior en prefill de documentos largos (hasta +42 % en documentos de 8k tokens), aunque el runtime es una version draft no publicada en hrx-loom 0.3.0.

Al tratarse de un paquete de despliegue, la informacion sobre arquitectura, entrenamiento, idiomas y capacidades del modelo subyacente no esta disponible en la model card proporcionada; los datos tecnicos de esta ficha se refieren al paquete Loom y a las mediciones publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del GGUF base LFM2.5-1.2B-Instruct) |
| Parametros totales | 1.2B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen), empaquetado como `.loom` + `model.json` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Runtime | Loom (`hrx-loom`, build draft desde loom-port `c78994a957`) |
| Dispositivo objetivo | AMD Strix Halo (amdgpu) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo subyacente LFM2.5-1.2B-Instruct ni su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo unico documentado es el proceso de empaquetado: `loom-port` (commit `c78994a957`) genera los programas `.loom` y el `model.json` a partir del GGUF `LFM2.5-1.2B-Instruct-Q4_K_M.gguf` sin modificarlo, compilando kernels contra `ROCm/hrx-system` (`4804a0259e`) con backports de runtime.

Como innovacion tecnica del paquete destaca la espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`), que consume CPU mientras hay trabajo en vuelo en la GPU y con la que se realizaron las mediciones de rendimiento, y el uso de `--pool_backing=fixed` para reservar el pool de memoria del preset de forma anticipada en lugar de un crecimiento elastico. No se aplica decodificacion especulativa: el GGUF no incluye cabeza MTP ni hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con salida maxima de 4.096 tokens.
- Servicio de una unica peticion concurrente (1 stream).
- Tool calling / function calling: no determinado en la model card del paquete.
- Modo de razonamiento / thinking: no aplicable segun la model card.
- Entrada de imagen: no aplicable. Entrada/salida de audio: no aplicable.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Muestreo: no determinado.

## Casos de uso

- Procesamiento de documentos largos en GPU AMD: con 40.960 tokens de contexto y un prefill de 10.292,6 tok/s en documentos de 8k tokens (+42 % frente al mejor llama.cpp), el paquete es adecuado para resumir, extraer informacion o responder preguntas sobre documentos extensos en equipos Strix Halo.
- Asistente conversacional local en hardware integrado AMD: la decodificacion de 224,8 tok/s en prompt corto permite respuestas interactivas de baja latencia sin GPU dedicada.
- Prototipado de aplicaciones con API OpenAI-compatible: el endpoint `/v1/chat/completions` permite reutilizar clientes y SDK existentes sin cambios de codigo, sustituyendo solo la URL base.
- Evaluacion de rendimiento frente a llama.cpp ROCm: el paquete incluye metodologia y resultados comparativos en el mismo runner y con los mismos prompts, util para decidir el motor de inferencia en produccion.
- Despliegue con Lemonade: `lemonade pull loom-draft/LiquidAI-LFM2.5-1.2B-Instruct-loom` simplifica la instalacion en entornos gestionados por Lemonade (sujeto a la limitacion de version del runtime descrita abajo).
- Banco de pruebas de kernels y runtime Loom: util para desarrolladores que quieran validar el runtime draft en Strix Halo antes de que se publique en una release oficial de hrx-loom.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en AMD DevLab Dispatch Strix Halo, limite de potencia de 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF y los mismos prompts (mediana de 6 sesiones; margen dentro de +-3 % considerado empate):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 224,8 | -4 % |
| Decode tok/s, contexto 2k | 216,7 | -2 % |
| Decode tok/s, contexto 32k | 123,0 | -22 % |
| Prefill tok/s, documento 1k | 9.798,7 | +24 % |
| Prefill tok/s, documento 2k | 9.503,3 | +18 % |
| Prefill tok/s, documento 8k | 10.292,6 | +42 % |
| Prefill tok/s, documento 16k | 7.543,0 | +27 % |
| Prefill tok/s, documento 32k | 3.249,1 | -34 % |
| 4 streams, decode agregado | no medido | no aplicable |
| Decodificacion especulativa (tokens aceptados) | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El techo roofline no fue calculado.

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo (dispositivo `amdgpu`), medido en runners AMD DevLab Dispatch X2-LA03-S01-D02.
- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de 1.2B parametros y el preset reserva un pool de memoria fijo (`--pool_backing=fixed`) cuyo tamano no se detalla.
- GPU recomendadas: AMD Strix Halo; no hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en APUs AMD Strix Halo; no hay datos para GPUs de consumo NVIDIA.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde loom-port `c78994a957`), Lemonade. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI para el formato `.loom`.
- Latencia y throughput: decodificacion de 123,0 a 224,8 tok/s segun longitud de contexto; prefill de 3.249,1 a 10.292,6 tok/s segun tamano del documento, en Strix Halo a 85 W.
- Ajustes relevantes: `completion_spin_ns=4294967295` (espera activa, usa CPU) y `--pool_backing=fixed`.

## Comparativa con modelos similares

No hay datos suficientes para comparar con modelos de la misma categoria. La unica comparativa publicada es de motor de inferencia (Loom frente a llama.cpp ROCm) sobre el mismo modelo, resumida en la seccion de benchmarks. Respecto a otros paquetes del mismo modelo base:

| Aspecto | Paquete Loom (este) | GGUF original (LiquidAI) |
|---|---|---|
| Formato | `.loom` + `model.json` | GGUF Q4_K_M |
| Runtime | Loom / hrx-loom (draft) | llama.cpp, Ollama, etc. |
| Hardware | AMD Strix Halo | CPU/GPU multiples |
| Licencia | MIT | MIT (segun el paquete) |
| Contexto en servicio | 40.960 tokens | no disponible |
| Tool calling | no determinado | no disponible |

## Limitaciones y advertencias

- Runtime draft: los programas se generaron con loom-port `c78994a957` contra `ROCm/hrx-system` `4804a0259e`; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos todavia. Hasta que una release incluya esa revision hay que compilar `loom-serve` desde el mismo commit de loom-port.
- Correctness sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card; no hay verificacion publicada de que las salidas coincidan con la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion; no apto para cargas con multiples usuarios simultaneos sin escalado horizontal.
- Rendimiento inferior a llama.cpp en decode con contexto de 32k (-22 %) y en prefill de documentos de 32k (-34 %).
- Tool calling y muestreo no determinados: no se debe asumir soporte de function calling en produccion.
- Sesgos y riesgo de alucinacion del modelo subyacente: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar calidad en castellano.
- Licencia MIT en el paquete; las condiciones del modelo base deben consultarse en la ficha de `LiquidAI/LFM2.5-1.2B-Instruct-GGUF`.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU, lo que puede afectar a despliegues con CPU compartida.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/LiquidAI-LFM2.5-1.2B-Instruct-loom
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50125130857

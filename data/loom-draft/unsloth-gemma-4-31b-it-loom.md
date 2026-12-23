# loom-draft/unsloth-gemma-4-31B-it-loom

## Resumen

`loom-draft/unsloth-gemma-4-31B-it-loom` es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `unsloth/gemma-4-31B-it-GGUF`, en su cuantizacion `gemma-4-31B-it-UD-Q4_K_XL.gguf`. Lo genera la herramienta `loom-port` (sin LLM en el bucle) y lo publica la organizacion `loom-draft`, orientado a la pila de ejecucion Loom sobre GPUs AMD (ROCm/hrx-system), en concreto a los equipos Strix Halo.

No es un modelo nuevo ni un fine-tune de pesos: es un artefacto de despliegue que traduce el grafo del modelo a kernels y programas Loom para ejecutarlo con `loom-serve`. Su relevancia es de infraestructura: demuestra la ejecucion de un modelo de 31B en un APU AMD Strix Halo con un servidor compatible con la API de OpenAI (`/v1/chat/completions`) y con mejoras de rendimiento medidas frente a llama.cpp ROCm (hasta +34 % en prefill de 1k y +9 % en decode a 2k de contexto).

El paquete es un borrador de runtime: requiere una revision concreta de `hrx-loom` (construida desde el commit de `loom-port` `85a695125d`) y no funciona todavia con la version publicada `hrx-loom 0.3.0` ni con Lemonade.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base Gemma 4; el paquete solo contiene el grafo Loom) |
| Parametros totales | 31B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | UD-Q4_K_XL (unsloth Dynamic 4-bit) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`); repo de 0,1 GB |

## Arquitectura y entrenamiento

El paquete no define arquitectura ni entrenamiento propios: reutiliza el checkpoint GGUF `gemma-4-31B-it-UD-Q4_K_XL.gguf` de `unsloth/gemma-4-31B-it-GGUF` sin modificar los pesos. La capa anadida es de compilacion y ejecucion: `loom-port` genera kernels y programas `.loom` a partir del grafo del modelo, apuntando a la pila ROCm/hrx-system en AMD.

Datos concretos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) no disponibles en la informacion proporcionada. La model card indica que el paquete no usa todavia el "classified dflash drafter" para decodificacion especulativa, por lo que no hay drafting activo en las mediciones.

## Capacidades

- Generacion de texto conversacional mediante API estilo OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, con decodificacion medida hasta ~32k de contexto.
- Salida maxima de 4.096 tokens (valor de `max_tokens` en el preset).
- Concurrencia: 1 peticion simultanea.
- Tool calling / function calling: no determinado ("not determined" en la model card).
- Razonamiento / modo thinking: no determinado.
- Razonamiento con esfuerzo configurable: no aplicable en este runtime.
- Vision (entrada de imagen): no soportada por Loom, aunque el modelo upstream si la tiene.
- Audio (entrada/salida): no soportado por Loom, aunque el modelo upstream si lo tiene.
- Decodificacion especulativa: no aplicable en este paquete.
- Muestreo: no determinado.

## Casos de uso

- Servidor local de chat en un APU AMD Strix Halo: con `loom-serve --device=amdgpu://...` y `--pool_backing=fixed` se expone un endpoint compatible con OpenAI para clientes y herramientas existentes, sin depender de GPUs NVIDIA.
- Procesamiento de documentos largos: el contexto de 40.960 tokens y los 207-359 tok/s de prefill medidos entre 1k y 32k permiten resumir, extraer y responder preguntas sobre documentos extensos en un solo paso.
- Prototipado de agentes con contexto amplio: aunque tool calling no esta determinado, el contexto de 40k y la API estandar permiten integrar el modelo en orquestadores que gestionan herramientas desde el cliente.
- Evaluacion de la pila Loom frente a llama.cpp: el paquete incluye metodologia reproducible (mismo GGUF, mismo runner, mismas prompts) util para ingenieros que comparan backends ROCm.
- Despliegue en entornos con memoria unificada: al estar en Q4_K_XL y disenado para Strix Halo, es adecuado para equipos de escritorio o nodos compactos con memoria compartida CPU/GPU.
- Investigacion de compilacion de grafos de inferencia: los programas `.loom` generados por `loom-port` sirven para estudiar la traduccion de un GGUF a kernels especificos de dispositivo.
- Integracion en Lemonade: la model card documenta `lemonade pull loom-draft/unsloth-gemma-4-31B-it-loom`, pensado para flujos de gestion de modelos locales (pendiente de compatibilidad con la version publicada del runtime).

## Benchmarks y rendimiento

Mediciones de la model card en AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1413` con el mismo GGUF y las mismas prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 11,4 | +5 % |
| Decode tok/s, contexto 2k | 10,8 | +9 % |
| Decode tok/s, contexto 32k | 9,3 | +8 % |
| Prefill tok/s, documento 1k | 350,3 | +34 % |
| Prefill tok/s, documento 2k | 358,7 | +27 % |
| Prefill tok/s, documento 8k | 322,0 | +17 % |
| Prefill tok/s, documento 16k | 271,7 | +11 % |
| Prefill tok/s, documento 32k | 207,2 | +3 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | n/a | n/a |

Metodologia: mediana de 3 sesiones (cada sesion, mediana de sus muestras; 4 muestras para decode_2k y 1 para el resto), sin barrido de ajuste en ninguno de los dos motores, llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`, Loom con espera activa (`completion_spin_ns=4294967295`). Margen dentro de +-3 % se considera empate. Medicion del 2026-12-20 en el runner X2-LA05-S01-D04. Roofline no calculada. No hay resultados de MMLU, HumanEval, GSM8K ni similares en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma explicita; el checkpoint es un 31B en Q4_K_XL (repo de 0,1 GB solo con los programas Loom, no con los pesos), por lo que los pesos deben descargarse aparte.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), medido en runners AMD DevLab Dispatch a 85 W.
- Compatibilidad con GPU consumer NVIDIA: no disponible; la pila Loom de este paquete apunta a `amdgpu://` via ROCm/hrx-system.
- Despliegue: `loom-serve` (con `hrx-loom[hf]==0.3.0` para descarga, pero el servidor debe compilarse desde el commit `85a695125d` de `loom-port` con Bazel) o Lemonade (`lemonade pull`), aunque la version publicada de hrx-loom 0.3.0 y Lemonade todavia no pueden servir estos programas.
- Throughput medido: 9,3-11,4 tok/s de decode y 207-359 tok/s de prefill segun contexto, en un unico flujo.
- Latencia: no disponible de forma directa; se deduce de las cifras de throughput anteriores.
- Concurrencia maxima del preset: 1 peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/unsloth-gemma-4-31B-it-loom` | 31B | 40.960 | Loom (`.loom` + `model.json`) | MIT | Borrador de runtime, solo AMD/ROCm, sin vision ni audio |
| `unsloth/gemma-4-31B-it-GGUF` | 31B | no disponible | GGUF | no disponible | Modelo base del paquete; ejecutable con llama.cpp/Ollama y otros |
| llama.cpp ROCm `b1413` sobre el mismo GGUF | 31B | 65.536 (configurado `-c 65536`) | GGUF + llama.cpp | MIT (llama.cpp) | Referencia de rendimiento: Loom le supera entre +3 % y +34 % segun metrica |

Otras alternativas de la misma categoria (31B en 4 bits para hardware consumer) no estan documentadas en la informacion disponible.

## Limitaciones y advertencias

- Es un borrador de runtime: los programas provienen de `loom-port 85a695125d` y no los sirven `hrx-loom 0.3.0` publicado ni Lemonade; hay que compilar `loom-serve` desde ese commit.
- Solo soporta 1 peticion concurrente y un maximo de 4.096 tokens de salida en el preset.
- Sin vision ni audio, pese a que el modelo upstream si los soporta.
- Tool calling, modo thinking y muestreo figuran como "not determined": no hay garantia de comportamiento en produccion.
- Puertas de correccion sin evidencia: `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence", por lo que no esta verificado que la salida coincida token a token con la referencia de llama.cpp.
- Sin decodificacion especulativa activa en este paquete.
- Rendimiento medido unicamente en Strix Halo a 85 W; no hay datos para otras GPUs.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Licencia MIT declarada en el paquete; las condiciones del modelo base Gemma 4 no se detallan en la informacion proporcionada, por lo que conviene revisar la licencia del checkpoint original antes de uso comercial.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/unsloth-gemma-4-31B-it-loom
- Modelo base GGUF: https://huggingface.co/unsloth/gemma-4-31B-it-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Pila ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50662777694

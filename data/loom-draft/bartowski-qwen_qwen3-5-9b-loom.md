# loom-draft/bartowski-Qwen_Qwen3.5-9B-loom

## Resumen

`loom-draft/bartowski-Qwen_Qwen3.5-9B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `bartowski/Qwen_Qwen3.5-9B-GGUF` en cuantizacion Q4_K_M. Lo publica el usuario `loom-draft` y su proposito no es entrenar un modelo nuevo, sino portar el GGUF original al runtime Loom de ROCm/hrx-system para ejecutarlo sobre GPUs AMD, en concreto las APUs Strix Halo.

El modelo subyacente es Qwen3.5-9B, un transformer denso de aproximadamente 9.000 millones de parametros de la familia Qwen3.5, del que este repositorio solo redistribuye los binarios portados y las mediciones de rendimiento. La relevancia del paquete es que demuestra una via alternativa a llama.cpp para servir modelos GGUF en hardware AMD integrado, con mejoras medidas de prefill de entre el 24 % y el 43 % frente al mejor backend de llama.cpp ROCm/Vulkan, a costa de una caida de entre el 22 % y el 25 % en decode.

Se trata de un runtime en estado de borrador (draft): la propia model card advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servir estos programas y que es necesario compilar `loom-serve` desde un commit concreto de loom-port.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5-9B); el paquete redistribuye el GGUF original sin modificar |
| Parametros totales | ~9.000 millones (derivado del nombre del modelo; no se detalla en la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); llama.cpp se ejecuto con `-c 65536` en el benchmark |
| Tipos de cuantizacion | Q4_K_M (unico formato incluido en este paquete) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen_Qwen3.5-9B-Q4_K_M.gguf) empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El paquete no incluye informacion sobre el entrenamiento del modelo base. La model card solo identifica el checkpoint de origen (`bartowski/Qwen_Qwen3.5-9B-GGUF`, cuantizacion Q4_K_M) y describe el proceso de portado: los programas `.loom` se generaron con `loom-port` en el commit `c78994a957`, compilado contra ROCm/hrx-system `4804a0259e` con backports de runtime, y sin ningun LLM en el bucle de generacion. No se indica numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica relevante esta en el runtime, no en el modelo: Loom compila kernels especificos para la GPU destino y expone un servidor compatible con la API de OpenAI (`/v1/chat/completions`). El paquete activa espera activa de finalizacion de GPU (`completion_spin_ns=4294967295`) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`), que son los ajustes usados en las mediciones de rendimiento. No hay cabezal MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa queda marcada como no aplicable.

## Capacidades

- Generacion de texto y conversacion multi-turno a traves de una API estilo OpenAI.
- Contexto de hasta 40.960 tokens por peticion, con 1 peticion concurrente y un maximo de 4.096 tokens de salida definido en el preset.
- Tool calling: estado no determinado en la model card.
- Razonamiento / modo thinking: estado no determinado en la model card.
- Esfuerzo de razonamiento (reasoning effort): no aplicable.
- Decodificacion especulativa: no aplicable (sin cabezal MTP ni drafter).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada y salida de audio: no aplicable.
- Multilingue: no disponible (los idiomas del modelo no se detallan en la informacion proporcionada).

## Casos de uso

- Servir un asistente conversacional local en una APU AMD Strix Halo: el preset expone `/v1/chat/completions` con 40.960 tokens de contexto, suficiente para sesiones largas de chat o analisis de documentos en un equipo de sobremesa sin GPU dedicada.
- Procesamiento de documentos largos en local: el prefill medido de 1.143 a 1.461 tokens/s en documentos de 1k a 32k tokens permite indexar o resumir contratos, informes o expedientes sin salir del equipo.
- Evaluacion comparativa de runtimes en hardware AMD: el paquete incluye metodologia reproducible (mismos prompts, mismo runner DevLab, medianas de 3 sesiones) util para decidir entre Loom y llama.cpp ROCm en un despliegue concreto.
- Prototipado de aplicaciones con API compatible OpenAI: al responder en el esquema estandar, se puede apuntar cualquier cliente existente a `http://127.0.0.1:8080` sin reescribir integraciones.
- Investigacion sobre portado de modelos GGUF a runtimes alternativos: el repositorio documenta el flujo `loom-port` -> `loom-fetch` -> `loom-serve`, util como referencia para portar otros checkpoints.
- Generacion de codigo y texto en entornos con requisitos de licencia permisiva: el paquete se distribuye bajo MIT, lo que facilita su inclusion en productos comerciales internos siempre que se respete la licencia del modelo base.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom frente al mejor backend de llama.cpp ROCm `llamacpp-rocm/b1410`:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 28,5 | -25 % |
| Decode tok/s, contexto 2k | 28,1 | -24 % |
| Decode tok/s, contexto 32k | 24,5 | -22 % |
| Prefill tok/s, documento 1k | 1.434,3 | +43 % |
| Prefill tok/s, documento 2k | 1.461,7 | +41 % |
| Prefill tok/s, documento 8k | 1.427,4 | +36 % |
| Prefill tok/s, documento 16k | 1.320,8 | +31 % |
| Prefill tok/s, documento 32k | 1.143,5 | +24 % |
| 4 streams, decode agregado | No medido | No medido |
| Decodificacion especulativa | No aplica | No aplica |

Metodologia: medianas de 3 sesiones, mismo GGUF, mismo runner y mismos prompts; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; margenes dentro de ±3 % se consideran empate. No se publican resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) aparecen como "sin evidencia" en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de 9B ocupa aproximadamente 5-6 GB de pesos, a lo que se suma el pool de memoria fijo del preset y la cache KV para 40.960 tokens.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), dispositivo usado en las mediciones (runner X2-LA03-S01-D02).
- Compatibilidad con GPU consumer: no hay datos para NVIDIA ni para GPUs AMD dedicadas; el paquete esta construido contra ROCm/hrx-system y el backend `amdgpu://`.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar el paquete y Lemonade (`lemonade pull loom-draft/bartowski-Qwen_Qwen3.5-9B-loom`), aunque la model card advierte de que la version publicada de Lemonade todavia no puede servir estos programas.
- Latencia y throughput: decode de 24,5 a 28,5 tokens/s y prefill de 1.143 a 1.462 tokens/s segun longitud de contexto, medidos a 85 W en Strix Halo.
- Nota de compilacion: hasta que una release de hrx-loom incluya el commit `c78994a957`, hay que compilar `loom-serve` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B (bartowski GGUF Q4_K_M) | ~9B | 65.536 en llama.cpp (`-c 65536`) | MIT | GGUF | Checkpoint de origen; ejecutable con llama.cpp ROCm y Vulkan |
| loom-draft/bartowski-Qwen_Qwen3.5-9B-loom | ~9B | 40.960 por peticion | MIT | `.loom` + `model.json` | Mismo GGUF portado a Loom; +24-43 % prefill, -22-25 % decode frente a llama.cpp |
| Qwen3.5-9B en otras cuantizaciones (Q5_K_M, Q6_K, Q8_0) | ~9B | Segun runtime | MIT | GGUF | No disponibles en este paquete; mayor calidad y mayor huella de memoria |

No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit indicado.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia", por lo que no hay garantia publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion simultanea y maximo de 4.096 tokens de salida por peticion.
- Contexto efectivo de 40.960 tokens en el preset, inferior a los 65.536 configurados en llama.cpp para el benchmark.
- Sin soporte de entrada de imagen en Loom, aunque el modelo upstream si la soporta.
- Tool calling y modo thinking sin determinar; no deben asumirse en produccion sin validacion previa.
- Decodificacion especulativa no disponible (sin cabezal MTP ni drafter para este modelo).
- Rendimiento de decode inferior al de llama.cpp en todas las longitudes de contexto medidas (entre el 22 % y el 25 %).
- Mediciones realizadas en un unico tipo de dispositivo (AMD Strix Halo a 85 W); la extrapolacion a otras GPUs no esta respaldada por datos.
- Sesgos y riesgo de alucinacion: no se documentan en la informacion proporcionada; al tratarse de un modelo de lenguaje de 9B cabe esperar el comportamiento habitual de la familia, pero no hay evaluaciones publicadas en este paquete.
- Licencia MIT en el paquete; conviene verificar la licencia del modelo base Qwen3.5-9B antes de uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen_Qwen3.5-9B-loom
- Modelo base (GGUF): https://huggingface.co/bartowski/Qwen_Qwen3.5-9B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50038868244
- Fichero de metricas: https://huggingface.co/loom-draft/bartowski-Qwen_Qwen3.5-9B-loom/blob/main/info.json

# loom-draft/unsloth-DeepSeek-R1-Distill-Qwen-7B-loom

## Resumen

`loom-draft/unsloth-DeepSeek-R1-Distill-Qwen-7B-loom` es un paquete de despliegue para AMD Loom, un runtime de inferencia sobre ROCm/hrx-system, que empaqueta el checkpoint GGUF `DeepSeek-R1-Distill-Qwen-7B-Q4_K_M.gguf` de la organizacion unsloth. El modelo subyacente es un destilado de DeepSeek-R1 sobre la base Qwen-7B, orientado a razonamiento paso a paso y generacion de codigo y matematicas. El paquete no modifica los pesos: anade programas `.loom` y un `model.json` generados automaticamente con la herramienta `loom-port`, sin intervencion de un LLM en el proceso.

La relevancia de esta ficha es que documenta un artefacto de despliegue experimental (marcado como draft runtime) para hardware AMD Strix Halo, no un modelo nuevo. El autor publica mediciones comparativas frente a llama.cpp ROCm en el mismo GGUF y el mismo runner, lo que permite evaluar el estado del runtime Loom mas que las capacidades del modelo en si. El modelo base Qwen-7B destilado de R1 es una opcion conocida para entornos con 8-16 GB de VRAM, y esta variante anade una ruta de ejecucion especifica para APUs AMD con memoria unificada.

La informacion disponible sobre el modelo subyacente es limitada en esta ficha: la model card se centra en el empaquetado, el rendimiento del runtime y las limitaciones de la version draft, sin detallar datos de entrenamiento ni benchmarks del propio modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen-7B destilada de DeepSeek-R1); detalles de capas no disponibles |
| Parametros totales | 7B (segun el nombre del checkpoint; no se detalla en la card) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por peticion (limite configurado en el preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como `.loom` (programas y `model.json`) |
| Modelo base | unsloth/DeepSeek-R1-Distill-Qwen-7B-GGUF |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API expuesta | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

El modelo subyacente es un destilado de DeepSeek-R1 sobre Qwen-7B, una familia de transformers decoder-only con atencion completa. La model card de este paquete no documenta la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el destilado; esos datos corresponden a la model card original de DeepSeek-R1-Distill-Qwen-7B y no se reproducen aqui.

La innovacion tecnica de este artefacto no esta en los pesos sino en el empaquetado: `loom-port` genera programas `.loom` y un `model.json` a partir del GGUF sin modificar el checkpoint, y el runtime `hrx-loom` los sirve sobre ROCm. El paquete incluye un preset con pool de memoria fijo (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`), que consume CPU mientras hay trabajo en vuelo en la GPU. La version publicada es un draft runtime: hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia, y es necesario compilar `loom-serve` desde el commit `85a695125d` de loom-port.

## Capacidades

- Generacion de texto y razonamiento paso a paso, heredados del destilado de DeepSeek-R1.
- Generacion de codigo y resolucion de problemas matematicos (capacidades tipicas del modelo base, no verificadas en esta card).
- API compatible con OpenAI en `/v1/chat/completions`.
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens por peticion.
- Tool calling: no aplicable segun la tabla de features del paquete.
- Modo de razonamiento o thinking: no aplicable segun la tabla de features del paquete.
- Decodificacion especulativa: no aplicable (el GGUF no tiene cabeza MTP y no hay drafter publicado para este modelo exacto).
- Entrada de imagen o audio: no aplicable.
- Concurrencia: 1 peticion simultanea.
- Muestreo: estado no determinado en la card.

## Casos de uso

- Inferencia local en APUs AMD Strix Halo: el paquete esta disenado para ejecutarse con `loom-serve` sobre `amdgpu://` con memoria unificada, lo que permite servir el modelo Q4_K_M en equipos sin GPU dedicada de gran VRAM. Es adecuado cuando el objetivo es medir o usar el runtime Loom en hardware AMD.
- Evaluacion comparativa de runtimes: las mediciones publicadas (decode y prefill frente a llama.cpp ROCm b1413 con el mismo GGUF y el mismo runner) permiten usar este paquete como banco de pruebas para decidir entre Loom y llama.cpp en un despliegue concreto.
- Asistente de razonamiento en local para tareas de codigo y matematicas: el modelo base destilado de R1 esta orientado a cadenas de razonamiento; con 40.960 tokens de contexto se pueden pasar documentos largos y pedir analisis paso a paso, siempre que la latencia de prefill sea aceptable.
- Procesamiento de documentos de hasta 32k tokens: el benchmark de prefill muestra 159,5 tok/s a 32k en Loom, lo que hace viable el analisis de documentos largos en un unico turno aunque con tiempos de espera notables (un prompt de 32k tardaria del orden de 200 segundos solo en prefill).
- Prototipado de endpoints compatibles con OpenAI: el servidor expone `/v1/chat/completions`, por lo que se puede integrar con clientes existentes que esperen la API de OpenAI para pruebas internas.
- Desarrollo y validacion de kernels ROCm: la seccion de correctitud de la card incluye gates (`kernel_tests`, `golden`, `compare`, `kl`) pensados para verificar los kernels generados frente a implementaciones de referencia y frente a llama.cpp; util para ingenieros que trabajen en el runtime.
- Despliegue experimental con Lemonade: la card documenta `lemonade pull loom-draft/unsloth-DeepSeek-R1-Distill-Qwen-7B-loom`, aunque advierte que la version publicada de Lemonade todavia no sirve estos programas draft.

## Benchmarks y rendimiento

La card publica mediciones de rendimiento del runtime Loom frente a llama.cpp ROCm b1413 en AMD DevLab Dispatch Strix Halo a 85 W, con el mismo GGUF y los mismos prompts. No se publican benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 47,9 | +2 % | no calculado |
| Decode tok/s, contexto 2k | 45,8 | +4 % | no calculado |
| Decode tok/s, contexto 32k | 28,3 | +30 % | no calculado |
| Prefill tok/s, documento 1k | 1331,4 | -7 % | no calculado |
| Prefill tok/s, documento 2k | 1124,2 | -21 % | no calculado |
| Prefill tok/s, documento 8k | 523,6 | -59 % | no calculado |
| Prefill tok/s, documento 16k | 297,4 | -74 % | no calculado |
| Prefill tok/s, documento 32k | 159,5 | -83 % | no calculado |
| 4 streams, decode agregado | no medido | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica | no aplica |

Metodologia resumida: mediana de 3 sesiones (cada sesion, mediana de sus muestras; 4 muestras para `decode_2k`, una muestra para el resto), medicion del 2026-12-20 en un runner AMD DevLab Dispatch Strix Halo (X2-LA05-S01-D03), Linux, `loom-serve` de loom-port `85a695125d` sobre hrx-system `cffb8e5`. llama.cpp ejecutado con `-ngl 99 -cram 0 -c 65536 -np 1` y sus valores por defecto. Sin barrido de tuning en ninguno de los dos motores. El margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. Un margen dentro de ±3 % se considera empate. El roofline no se calculo.

En la seccion de correctitud, los gates `kernel_tests`, `golden`, `compare` y `kl` figuran sin evidencia en el momento de publicar la card.

## Requisitos de hardware

- VRAM estimada: el checkpoint es Q4_K_M de 7B, lo que sitúa el peso en torno a 4-5 GB; con contexto de hasta 40.960 tokens y el pool fijo del preset, la huella total depende de la configuracion, pero no se publica una cifra exacta en la card.
- Hardware medido: AMD Strix Halo (APU con memoria unificada) en runners AMD DevLab Dispatch a 85 W.
- GPU recomendadas: el paquete esta orientado a AMD con ROCm/hrx-system; no se documentan GPUs NVIDIA ni configuraciones de consumer GPU concretas en la informacion disponible.
- Cabe en consumer GPU: el tamano del checkpoint Q4_K_M sugiere que si en GPUs con 8 GB o mas de VRAM, pero el runtime Loom documentado aqui es especifico de AMD (amdgpu) y no se ha validado en otras plataformas.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0, o compilado desde loom-port `85a695125d` para esta version draft), Lemonade (con `lemonade pull`, aunque la version publicada no sirve estos programas todavia). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en este paquete.
- Latencia y throughput: segun la tabla anterior, decode entre 28,3 y 47,9 tok/s segun contexto, y prefill entre 1331,4 y 159,5 tok/s segun tamano del documento.
- Concurrencia: 1 peticion concurrente; el benchmark de 4 streams no se midio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/unsloth-DeepSeek-R1-Distill-Qwen-7B-loom | 7B | 40.960 tokens (preset Loom) | Q4_K_M GGUF | MIT | HF, paquete `.loom` para AMD Loom |
| unsloth/DeepSeek-R1-Distill-Qwen-7B-GGUF | 7B | depende del runtime | GGUF (varias) | MIT | HF, ejecutable con llama.cpp y otros |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7B | no disponible en esta ficha | safetensors | MIT | HF, checkpoint original |

El paquete Loom se diferencia del resto por el runtime y el formato de empaquetado, no por los pesos; el modelo base y el checkpoint GGUF de unsloth son las alternativas directas para quien no necesite el runtime Loom o no tenga hardware AMD. No se dispone de comparativas de calidad con otros modelos de 7B en la informacion proporcionada.

## Limitaciones y advertencias

- Draft runtime: los programas se generaron con loom-port `85a695125d` contra hrx-system `cffb8e5e85`; hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia. Hay que compilar `loom-serve` desde ese commit con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Correctitud sin evidencia: los gates `kernel_tests`, `golden`, `compare` y `kl` figuran sin evidencia en la card, por lo que no hay verificacion publicada de que la salida coincida con la referencia de llama.cpp ni con la matematica exacta del modelo.
- Concurrencia limitada a 1 peticion; no apto para cargas concurrentes sin cambios en el runtime.
- Sin decodificacion especulativa: el GGUF no tiene cabeza MTP y no hay drafter publicado para este modelo exacto.
- Prefill lento a contextos largos en Loom: -59 % a 8k, -74 % a 16k y -83 % a 32k frente a llama.cpp, lo que penaliza el analisis de documentos largos.
- Tool calling y modo de razonamiento marcados como no aplicables en la tabla de features del paquete, aunque el modelo base este orientado a razonamiento; conviene verificar el comportamiento real antes de usarlo en produccion.
- Muestreo no determinado en la card.
- Idiomas soportados no disponibles en la informacion proporcionada.
- Licencia MIT, permisiva para uso comercial, pero el paquete es experimental y no tiene validacion de produccion.
- Riesgo de alucinacion y sesgos: no documentados en la card de este paquete; corresponden al modelo base DeepSeek-R1-Distill-Qwen-7B.
- Hardware: validado solo en AMD Strix Halo a 85 W; no hay datos de rendimiento en otras GPUs.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-DeepSeek-R1-Distill-Qwen-7B-loom
- Modelo base GGUF: https://huggingface.co/unsloth/DeepSeek-R1-Distill-Qwen-7B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch con los benchmarks: https://github.com/loom-fun/loom-port/actions/runs/50656578089

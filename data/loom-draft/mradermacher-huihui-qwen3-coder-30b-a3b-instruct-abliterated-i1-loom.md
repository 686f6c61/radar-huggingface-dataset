# loom-draft/mradermacher-Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated-i1-loom

## Resumen

Este repositorio no contiene un modelo entrenado, sino un paquete de despliegue en formato Loom (`.loom` y un `model.json`) generado con loom-port a partir del checkpoint GGUF `Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated.i1-Q4_K_M.gguf` de mradermacher. El modelo subyacente es una variante "abliterated" (eliminacion de rechazos mediante intervencion en los pesos) del Qwen3-Coder-30B-A3B-Instruct de Alibaba, un transformer de mezcla de expertos con 30.000 millones de parametros totales y 3.000 millones activos por token, orientado a generacion de codigo.

La relevancia practica de este paquete concreto es que permite servir ese GGUF en GPUs AMD Strix Halo (APU con memoria unificada) mediante el runtime hrx-loom, con un preset de inferencia medido y comparado frente a llama.cpp ROCm en el mismo hardware. Es un artefacto experimental (etiquetado como "draft runtime") con 98 descargas y cero likes, publicado en diciembre de 2026, que no debe confundirse con un modelo nuevo ni con una version oficial de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), segun el modelo base Qwen3-Coder-30B-A3B-Instruct |
| Parametros totales | 30.000 millones (30B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado en este repo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programa Loom (`.loom`) con tarjeta `model.json` |

## Arquitectura y entrenamiento

El modelo base es Qwen3-Coder-30B-A3B-Instruct, un transformer MoE con 30B parametros totales y 3B activos, disenado por Alibaba para tareas de codigo y agentes. Sobre el se ha aplicado una tecnica de "abliteration" (modificacion de pesos para suprimir direcciones de rechazo) y una cuantizacion a Q4_K_M, produciendo el checkpoint de mradermacher. No se dispone en la informacion proporcionada de datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

El artefacto de este repositorio es un port generado mecanicamente con loom-port (commit `c78994a957`) contra ROCm/hrx-system (`4804a0259e`), sin LLM en el bucle. Incluye kernels generados para AMD Strix Halo y un preset de ejecucion con `completion_spin_ns=4294967295` (espera activa en el GPU) y `--pool_backing=fixed` (pool de memoria reservado por adelantado). No incorpora decodificacion especulativa: el GGUF no tiene cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto y codigo (el modelo base esta especializado en programacion).
- Razonamiento multi-paso y resolucion de problemas de codigo, heredado de Qwen3-Coder.
- Servidor compatible con la API OpenAI `/v1/chat/completions`.
- Contexto de hasta 40.960 tokens por peticion segun el preset.
- Salida maxima de 4.096 tokens (`max_tokens` del preset).
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "no determinado" en la model card.
- Modo thinking / etiquetas think: no aplicable segun la model card.
- Entrada de imagen y audio: no aplicable.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local sobre APU AMD Strix Halo: el paquete esta disenado para servir el modelo con `loom-serve` o Lemonade en hardware AMD con memoria unificada, con 85,2 tok/s de decodificacion en prompt corto, lo que permite autocompletado y chat de codigo interactivo sin GPU dedicada.
- Revision de codigo en documentos largos: con 40.960 tokens de contexto por peticion, el modelo puede analizar ficheros o diffs extensos en una sola pasada; el prefill medido es de 1.438,5 tok/s para 1k tokens y 616 tok/s para 32k.
- Generacion de codigo en pipelines de CI/CD: el endpoint OpenAI-compatible permite integrarlo con clientes existentes mediante `curl` o SDKs, aunque la concurrencia de 1 peticion limita el uso en paralelo.
- Prototipado de agentes de codigo en entornos experimentales: el modelo base Qwen3-Coder esta orientado a agentes y el formato Loom expone la API de chat, si bien el soporte de tool calling no esta verificado en este paquete.
- Evaluacion comparativa de runtimes AMD: el repositorio incluye benchmarks frente a llama.cpp ROCm b1411 en el mismo runner, util para decidir entre motores de inferencia en Strix Halo.
- Investigacion sobre modelos "abliterated": permite probar en local una variante sin rechazos del modelo de codigo, con fines de estudio de comportamiento y seguridad.
- Despliegue en entornos sin NVIDIA: al estar empaquetado para ROCm/Strix Halo, cubre un nicho de hardware donde las alternativas CUDA no son aplicables.

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 85,2 | +9 % |
| Decode tok/s, contexto 2k | 74,7 | +4 % |
| Decode tok/s, contexto 32k | 25,8 | -29 % |
| Prefill tok/s, documento 1k | 1.438,5 | -10 % |
| Prefill tok/s, documento 2k | 1.490,6 | -8 % |
| Prefill tok/s, documento 8k | 1.325,9 | -7 % |
| Prefill tok/s, documento 16k | 932,5 | -17 % |
| Prefill tok/s, documento 32k | 616,0 | -23 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia: misma GGUF, mismo runner y mismos prompts; Loom con espera activa; mediana de 3 sesiones; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin barrido de ajuste en ninguno de los dos motores. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria: el checkpoint Q4_K_M de un modelo de 30B ocupa del orden de 18-19 GB, por lo que necesita al menos ~20 GB de memoria unificada o VRAM; el paquete esta medido en Strix Halo con memoria compartida.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada) es el objetivo declarado; no hay datos de rendimiento en A100, H100 ni RTX 4090 en la informacion proporcionada.
- Cabe en GPU de consumo: si, en APUs Strix Halo con suficiente memoria unificada; en GPUs discretas de 24 GB (RTX 4090) cabria por tamano pero no esta verificado.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde loom-port `c78994a957` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), Lemonade (`lemonade pull loom-draft/...`), y el GGUF original puede servirse con llama.cpp ROCm o Vulkan.
- Latencia y throughput: 85,2 tok/s de decode en prompt corto, 25,8 tok/s con 32k de contexto, prefill de 1.490,6 tok/s a 2k y 616 tok/s a 32k (medidos a 85 W).
- Advertencia de despliegue: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; hace falta el build del commit indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este paquete (Qwen3-Coder-30B-A3B abliterated, Q4_K_M en Loom) | 30B totales / 3B activos | 40.960 tokens (preset) | MIT | Hugging Face, 98 descargas |
| Qwen3-Coder-30B-A3B-Instruct original | 30B totales / 3B activos | no disponible en la informacion | no disponible en la informacion | Hugging Face (oficial) |
| GGUF de mradermacher (modelo base de este paquete) | 30B totales / 3B activos | no disponible | MIT (segun este repo) | Hugging Face |
| llama.cpp ROCm b1411 sirviendo el mismo GGUF | 30B totales / 3B activos | 65.536 tokens configurados | MIT | Runtime generico |

La comparativa de calidad frente a otros modelos de codigo (por ejemplo, variantes de Qwen2.5-Coder o DeepSeek-Coder) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un runtime en estado draft: hrx-loom 0.3.0 y Lemonade publicados no sirven estos programas; hay que compilar `loom-serve` desde el commit de loom-port indicado.
- Correctness sin evidencia: las puertas `kernel_tests` y `golden` figuran como "no evidence" en la model card, por lo que la fidelidad numerica de los kernels generados no esta verificada.
- El modelo es "abliterated": se han suprimido los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido inapropiado o inseguro; no es apto para produccion sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de codigo y a la cuantizacion Q4_K_M, que degrada precision numerica y de razonamiento.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens en el preset.
- Tool calling, sampling y otros parametros figuran como "no determinado".
- El rendimiento cae significativamente con contexto largo: -29 % en decode a 32k frente a llama.cpp y -23 % en prefill a 32k.
- No hay datos de idiomas soportados ni de sesgos conocidos en la informacion disponible.
- La licencia MIT figura en el repo, pero la del modelo base Qwen3-Coder deberia verificarse antes de uso comercial.
- El repo ocupa 0,0 GB segun la metadata de Hugging Face, lo que sugiere que los pesos pueden no estar subidos o que la metadata no refleja el contenido real.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/mradermacher-Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated-i1-loom
- Modelo base GGUF: https://huggingface.co/mradermacher/Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated-i1-GGUF
- Repositorio hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50191584307

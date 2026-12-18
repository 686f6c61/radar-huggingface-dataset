# loom-draft/mradermacher-Huihui-Qwen3.6-35B-A3B-abliterated-loom

## Resumen

`loom-draft/mradermacher-Huihui-Qwen3.6-35B-A3B-abliterated-loom` es un paquete de despliegue para el runtime Loom de AMD (ecosistema HRX, orientado a GPUs ROCm como Strix Halo) que empaqueta el checkpoint GGUF `Huihui-Qwen3.6-35B-A3B-abliterated.Q4_K_M.gguf` de mradermacher, a su vez una version "abliterated" (sin rechazos) del modelo Qwen3.6-35B-A3B. El paquete contiene programas `.loom` y un `model.json` generados automaticamente con `loom-port`, sin intervencion de un LLM en el proceso.

El modelo subyacente es un transformer de tipo Mixture-of-Experts con 35B parametros totales y unos 3B activos por token (nomenclatura A3B), cuantizado en Q4_K_M para caber en memoria unificada de APUs/GPUs de gama alta como Strix Halo. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`) a traves de `loom-serve` o Lemonade, con 40.960 tokens de contexto por peticion y 4.096 tokens maximos de salida.

Su relevancia es acotada pero concreta: es un artefacto de borrador (draft) que demuestra el rendimiento del runtime Loom frente a llama.cpp ROCm en hardware AMD Strix Halo, con cifras de decodificacion de hasta 71,7 tok/s en prompt corto y prefill de hasta 1.719,1 tok/s en documentos de 8k. No es un modelo nuevo ni un fine-tune: es un empaquetado de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (derivada de Qwen3.6-35B-A3B; detalles finos no disponibles) |
| Parametros totales | 35B (segun nomenclatura del modelo base) |
| Parametros activos | ~3B (segun nomenclatura A3B) |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado en programas `.loom` + `model.json` |
| Tamano del repo | 0,1 GB |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Backend | Loom (ROCm/hrx-system), GPU AMD |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen3.6-35B-A3B, es un transformer con arquitectura Mixture-of-Experts: 35B parametros totales con aproximadamente 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. La variante "abliterated" de Huihui aplica una tecnica de edicion de pesos (abliteration) que elimina o atenua las direcciones de activacion asociadas al rechazo, de modo que el modelo responde a peticiones que el modelo original rechazaria. mradermacher publica la conversion a GGUF y la cuantizacion Q4_K_M.

Sobre el entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF/DPO) no hay informacion en la documentacion disponible; corresponde al modelo base Qwen3.6 y no se detalla aqui. El paquete Loom en si no entrena nada: `loom-port` genera los programas `.loom` a partir del GGUF sin LLM en el bucle. No hay cabezal MTP ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no esta disponible.

## Capacidades

- Generacion de texto conversacional via API compatible con OpenAI.
- Razonamiento y modo "thinking": el paquete lo marca como "not determined" (no determinado); el modelo base Qwen3.6 soporta etiquetas think, pero no hay evidencia en este paquete de que se activen o funcionen.
- Tool calling / function calling: "not determined" en la documentacion del paquete.
- Capacidades de agente y razonamiento multi-paso: no determinadas.
- Capacidades multilingues: no disponibles (idiomas no listados).
- Vision: el modelo upstream la soporta, pero Loom no la soporta en este paquete (marcado como no soportado).
- Audio: no aplicable.
- Contexto largo: hasta 40.960 tokens por peticion, con prefill medido hasta 32k.
- Concurrencia: limitada a 1 peticion simultanea en el preset.

## Casos de uso

- Asistente conversacional local en hardware AMD Strix Halo: el modelo cabe en memoria unificada en Q4_K_M y sirve a 71,7 tok/s en prompt corto, suficiente para chat interactivo en una APU de gama alta sin GPU dedicada.
- Procesamiento de documentos largos: con 40.960 tokens de contexto y prefill de 1.469-1.719 tok/s en documentos de 8k-16k, es adecuado para resumir o extraer informacion de contratos, informes o articulos extensos en una sola pasada.
- Prototipado de aplicaciones con API OpenAI: al exponer `/v1/chat/completions`, permite sustituir un endpoint en desarrollo por un servidor local sin cambiar el codigo cliente.
- Evaluacion de runtime Loom frente a llama.cpp: el paquete incluye benchmarks reproducibles (DevLab Dispatch) que sirven para comparar throughput de decodificacion y prefill en ROCm y Vulkan sobre el mismo GGUF.
- Generacion de contenido sin filtros de rechazo: la variante abliterated es util en escenarios de investigacion sobre seguridad de modelos, red-teaming o generacion creativa donde el modelo original rechaza peticiones.
- Inferencia en entornos sin NVIDIA: para equipos con GPUs AMD o APUs Strix Halo que no pueden usar CUDA, Loom ofrece una via de despliegue nativa ROCm con API estandar.
- Experimentacion con cuantizacion Q4_K_M: permite medir el impacto de la cuantizacion 4-bit en calidad y velocidad sobre un MoE de 35B en memoria unificada.

## Benchmarks y rendimiento

Rendimiento del runtime Loom frente a llama.cpp ROCm `llamacpp-rocm/b1411` sobre el mismo GGUF, en AMD DevLab Dispatch Strix Halo a 85 W (medido el 2026-12-18):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 71,7 | +0 % |
| Decode tok/s, contexto 2k | 69,2 | -1 % |
| Decode tok/s, contexto 32k | 51,0 | -12 % |
| Prefill tok/s, documento 1k | 1.421,8 | +7 % |
| Prefill tok/s, documento 2k | 1.688,3 | +21 % |
| Prefill tok/s, documento 8k | 1.719,1 | +20 % |
| Prefill tok/s, documento 16k | 1.469,1 | +12 % |
| Prefill tok/s, documento 32k | 1.187,1 | +3 % |
| 4 streams, decode agregado | no medido | no aplicable |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia resumida: mediana de 3 sesiones, sin drafting en ninguno de los dos motores (no hay cabezal MTP ni drafter para este modelo), llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`, Loom con espera activa (`completion_spin_ns=4294967295`) y `--pool_backing=fixed`. Un margen dentro de +-3 % se considera empate. Roofline no calculado.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las puertas de correctitud del paquete (`kernel_tests`, `golden`, `compare`) figuran como "no evidence" o sin evidencia registrada.

## Requisitos de hardware

- VRAM/memoria: el GGUF Q4_K_M de un modelo de 35B ocupa aproximadamente 20-22 GB; en Strix Halo se ejecuta en memoria unificada. El repo del paquete ocupa solo 0,1 GB porque referencia el GGUF subyacente.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada) es el objetivo declarado y el hardware de los benchmarks; el runtime es ROCm/hrx-system, por lo que se orienta a GPUs AMD.
- GPU consumer: no hay datos de ejecucion en RTX 4090 u otras GPUs NVIDIA en la documentacion; el paquete Loom es especifico de ROCm/AMD.
- Despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-draft/mradermacher-Huihui-Qwen3.6-35B-A3B-abliterated-loom`) o compilacion desde el commit de loom-port `c78994a957`. La version publicada de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; es necesario compilar `loom-serve` desde ese commit.
- Latencia y throughput: 71,7 tok/s de decode en prompt corto, 51,0 tok/s a 32k de contexto; prefill entre 1.187 y 1.719 tok/s segun longitud del documento, a 85 W en Strix Halo.
- Concurrencia: 1 peticion simultanea en el preset; el benchmark de 4 streams no se midio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Huihui-Qwen3.6-35B-A3B-abliterated, Q4_K_M, Loom) | 35B totales / ~3B activos | 40.960 tokens (preset Loom) | 71,7 tok/s decode, 1.719 tok/s prefill (Strix Halo) | MIT | Hugging Face (repo Loom, 67 descargas) |
| Mismo GGUF en llama.cpp ROCm b1411 | 35B / ~3B | 65.536 tokens (`-c 65536`) | Referencia: decode ~71,7 tok/s, prefill hasta ~1.430 tok/s (inferido de los margenes) | MIT | GGUF publico en mradermacher |
| Qwen3.6-35B-A3B original (sin abliterar) | 35B / ~3B | no disponible en esta ficha | no disponible | no disponible | Hugging Face (modelo base) |
| Modelos densos de ~30B en Q4_K_M | ~30B | variable | inferiores en tok/s por menor eficiencia MoE | variable | variable |

La comparativa con modelos de la misma categoria fuera del ecosistema Loom no esta disponible en la informacion proporcionada; los datos de rendimiento solo existen para el par Loom vs llama.cpp sobre el mismo GGUF.

## Limitaciones y advertencias

- Paquete en estado de borrador (draft runtime): requiere compilar `loom-serve` desde el commit `c78994a957` de loom-port; hrx-loom 0.3.0 y Lemonade no lo sirven todavia.
- Correctitud no verificada: las puertas `kernel_tests`, `golden` y `compare` no tienen evidencia registrada; no hay garantia de equivalencia token a token con llama.cpp.
- La variante abliterated elimina los mecanismos de rechazo del modelo original, lo que aumenta el riesgo de generar contenido danino, sesgado o inapropiado; no es apta para despliegues de cara al publico sin filtros adicionales.
- Tool calling, modo thinking y muestreo figuran como "not determined": no hay evidencia de que funcionen en este paquete.
- Vision no soportada por Loom aunque el modelo upstream la tenga.
- Concurrencia limitada a 1 peticion; el rendimiento agregado con multiples streams no se midio.
- Decodificacion especulativa no disponible (sin cabezal MTP ni drafter).
- Idioma y sesgos no documentados; no hay datos de evaluacion multilingue ni de calidad.
- Licencia MIT declarada en el paquete, pero las condiciones del modelo base Qwen3.6 y de la edicion abliterated de Huihui no se detallan; verificar antes de uso comercial.
- Los benchmarks se midieron en runners Strix Halo a 85 W con variacion entre sesiones; los margenes dentro de +-3 % son ruido de medida.
- Los resultados de busqueda web encontrados corresponden a Loom (la herramienta de grabacion de video) y a la marca textil Loom, no relacionadas con este runtime; no aportan informacion tecnica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Huihui-Qwen3.6-35B-A3B-abliterated-loom
- GGUF base: https://huggingface.co/mradermacher/Huihui-Qwen3.6-35B-A3B-abliterated-GGUF
- Modelo original de Huihui: https://huggingface.co/huihui-ai/Huihui-Qwen3.6-35B-A3B-abliterated
- Runtime HRX/Loom: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmarks DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50196622962

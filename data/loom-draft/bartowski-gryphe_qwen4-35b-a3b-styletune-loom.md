# loom-draft/bartowski-Gryphe_Qwen4-35B-A3B-StyleTune-loom

## Resumen

`loom-draft/bartowski-Gryphe_Qwen4-35B-A3B-StyleTune-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF `Gryphe_Qwen4-35B-A3B-StyleTune-Q4_K_M.gguf`, originalmente publicado por bartowski. El modelo subyacente es un Qwen4 de 35B de parametros totales con arquitectura Mixture of Experts (A3B indica aproximadamente 3B de parametros activos), afinado por Gryphe con StyleTune y cuantizado en Q4_K_M.

El paquete lo genera loom-port, la herramienta de portado de Loom, y esta orientado a la ejecucion sobre GPUs AMD Strix Halo (APUs con memoria unificada) mediante el runtime `hrx-loom` y el servidor `loom-serve`. Su relevancia actual es que ofrece un camino de inferencia alternativo a llama.cpp en hardware AMD, con un rendimiento de decodificacion ligeramente superior (hasta +12 % en contexto de 32k) a costa de un prefill notablemente mas lento (hasta -79 %).

Es importante senalar que el paquete se publica como runtime en borrador: la version publicada de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavia, y las pruebas de correccion (kernels, golden, compare, KL) figuran sin evidencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (inferida de la nomenclatura A3B; no detallada en la informacion disponible) |
| Parametros totales | 35B (segun el nombre del modelo) |
| Parametros activos | ~3B (segun la nomenclatura A3B) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card) |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion empaquetada) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint original) empaquetado como programa `.loom` + `model.json` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen4-35B-A3B mas alla de lo que sugiere su nomenclatura: un transformer de tipo Mixture of Experts con 35B de parametros totales y unos 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso de tamano equivalente. El checkpoint ha sido afinado por Gryphe con la tecnica StyleTune, orientada presumiblemente a ajustar el estilo de generacion, y posteriormente cuantizado a Q4_K_M por bartowski.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica especifica del modelo. En cuanto al paquete Loom, loom-port genera los programas `.loom` a partir del GGUF sin modificar el checkpoint y sin LLM en el bucle, y anade un servidor compatible con la API OpenAI (`/v1/chat/completions`). Segun la model card, el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Concurrencia limitada a 1 peticion simultanea en el preset publicado.
- Maximo de 4.096 tokens de salida (preset `max_tokens`).
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado.
- Razonamiento con esfuerzo configurable: no determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la soporta.
- Audio: no aplica.
- Decodificacion especulativa: no aplica (sin cabeza MTP ni drafter).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente conversacional local en APU AMD Strix Halo: el modelo puede servirse con `loom-serve` y responder por API OpenAI, aprovechando sus 40.960 tokens de contexto para conversaciones largas o documentos extensos en un equipo de escritorio con memoria unificada.
- Procesamiento de documentos largos en local: el contexto de 40k permite resumir o analizar informes, contratos o articulos completos en una sola peticion, siempre que se asuma el coste de prefill (unos 245 tok/s medidos en Strix Halo, entre un 77 % y un 79 % mas lento que llama.cpp).
- Prototipado de aplicaciones de chat: la API compatible con OpenAI permite reutilizar clientes y SDK existentes sin cambios, util para entornos de desarrollo que quieran probar un modelo MoE de 35B en hardware AMD.
- Generacion de codigo asistida en local: al ser un modelo generalista de 35B con afinado de estilo, puede emplearse en tareas de autocompletado y explicacion de codigo, aunque el tool calling no esta verificado y la concurrencia es de una sola peticion.
- Evaluacion de la pila Loom frente a llama.cpp: el paquete incluye mediciones comparativas y un `info.json` con datos brutos, por lo que sirve como caso de prueba para equipos que quieran validar el rendimiento de Loom en Strix Halo antes de adoptarlo.
- Investigacion sobre cuantizacion Q4_K_M en modelos MoE: el checkpoint permite estudiar el impacto de la cuantizacion de 4 bits en un modelo de 35B con 3B activos, comparando calidad y velocidad en un mismo hardware.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su integracion en productos internos o comerciales, siempre que se verifiquen las condiciones del modelo base.

## Benchmarks y rendimiento

Las mediciones disponibles comparan Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` sobre el mismo GGUF, en runners AMD DevLab Dispatch Strix Halo a 85 W. Son medianas de 3 sesiones; margen frente al mejor llama.cpp (ROCm o Vulkan).

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 46,9 | +6 % |
| Decode, contexto 2k | 46,0 | +6 % |
| Decode, contexto 32k | 45,7 | +12 % |
| Prefill, documento 1k | 241,8 | -77 % |
| Prefill, documento 2k | 243,0 | -78 % |
| Prefill, documento 8k | 245,6 | -79 % |
| Prefill, documento 16k | 250,8 | -78 % |
| Prefill, documento 32k | 250,1 | -77 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplica | no aplica |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las pruebas de correccion del paquete Loom (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint Q4_K_M de un modelo de 35B ocupa del orden de 20-22 GB, y el preset de Loom reserva un pool de memoria fijo (`--pool_backing=fixed`).
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), unica plataforma medida en la model card.
- No hay datos de ejecucion en GPUs NVIDIA (A100, H100, RTX 4090) ni en consumer GPU dedicadas.
- Despliegue: `loom-serve` de `hrx-loom` 0.3.0 o, para el runtime en borrador, compilado desde el commit `85a695125d` de loom-port; tambien via Lemonade (`lemonade pull loom-draft/bartowski-Gryphe_Qwen4-35B-A3B-StyleTune-loom`), aunque la model card advierte de que Lemonade no puede servirlo todavia.
- Latencia y throughput: decode de 45,7-46,9 tok/s y prefill de 241,8-250,8 tok/s en Strix Halo a 85 W, segun la tabla anterior.
- Concurrencia: 1 peticion simultanea en el preset publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gryphe_Qwen4-35B-A3B-StyleTune (GGUF, bartowski) | 35B totales / ~3B activos | no disponible en la informacion | referencia para Loom; sin benchmarks de calidad publicados | MIT (segun este paquete) | Hugging Face (GGUF) |
| Mismo GGUF servido con llama.cpp ROCm b1412 | 35B / ~3B | 65.536 configurado en el benchmark (`-c 65536`) | decode ~44,3 tok/s y prefill ~1.100 tok/s (inferido de los margenes) | MIT | llama.cpp ROCm |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con otros modelos MoE de 30-40B (por ejemplo, familias Qwen3-MoE o Mixtral) sin inventar cifras; la unica comparativa medida es frente a llama.cpp sobre el mismo checkpoint.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con loom-port `85a695125d` y requieren compilar `loom-serve` desde ese commit; `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` no tienen resultados, por lo que no hay garantia de que la salida coincida con la referencia de llama.cpp.
- Prefill mucho mas lento que llama.cpp (entre un 77 % y un 79 %), lo que penaliza cargas con prompts largos o documentos extensos.
- Concurrencia de una sola peticion y maximo de 4.096 tokens de salida en el preset, insuficientes para cargas de produccion con varios usuarios.
- Tool calling, modo thinking y esfuerzo de razonamiento no estan determinados; no deben asumirse en produccion.
- La entrada de imagen no esta soportada por Loom aunque el modelo original si la soporte.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas en la informacion disponible.
- Licencia MIT declarada en el paquete, pero conviene verificar las condiciones del modelo base Qwen4 y del afinado StyleTune antes de uso comercial.
- El paquete tiene 101 descargas y 0 likes, sin senales de adopcion ni mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-draft/bartowski-Gryphe_Qwen4-35B-A3B-StyleTune-loom
- Checkpoint GGUF base: https://huggingface.co/bartowski/Gryphe_Qwen4-35B-A3B-StyleTune-GGUF
- Repositorio de loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50526169572

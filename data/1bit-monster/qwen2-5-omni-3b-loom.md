# 1bit-MONSTER/qwen2.5-omni-3b-loom

## Resumen

`qwen2.5-omni-3b-loom` es un paquete de despliegue en formato Loom (ficheros `.loom` y un `model.json`) para el checkpoint GGUF `Qwen2.5-Omni-3B-Q8_0.gguf` de Qwen2.5-Omni-3B, un modelo multimodal (texto, audio, vision y video) de 3B parametros publicado originalmente por el equipo Qwen dentro de la familia Qwen2.5-Omni. No se trata de un fine-tune ni de un modelo nuevo: es un empaquetado para el runtime Loom del mismo GGUF publicado en `ggml-org/Qwen2.5-Omni-3B-GGUF`, realizado por el usuario 1bit-MONSTER sobre una maquina AMD Ryzen AI Max+ 395 ("Strix Halo") con GPU integrada Radeon 8060S.

El interes practico del paquete esta en la seleccion de cuantizacion y en las mediciones de rendimiento. El autor aplica una regla de seleccion precisa: escoger la cuantizacion mas pequena que supere el umbral de 95 % de coincidencia top-1 respecto a la referencia F16. Con esa barra, Q8_0 (3,62 GB, 97,21 ± 0,26 % same top-1) es la elegida, mientras que Q4_K_M (2,10 GB, 82,89 ± 0,59 %) y Q3_K_M (1,72 GB, 71,15 ± 0,71 %) quedan por debajo.

Es relevante ahora porque documenta de forma reproducible la degradacion de calidad por cuantizacion con metrica KLD frente a F16, y porque aporta una comparativa medida de Loom frente a llama.cpp ROCm en el mismo hardware, con margenes de +6 % a +74 % en distintos escenarios y un caso de regresion (-7 % en decodificacion con 32k de contexto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base Qwen2.5-Omni-3B del equipo Qwen) |
| Parametros totales | 3B (segun la denominacion del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible de forma explicita; las mediciones cubren hasta 32k tokens de contexto y prompts de 32k |
| Tipos de cuantizacion | Q8_0 (paquete de esta ficha, 3,62 GB); en la escalera medida aparecen tambien F16 (6,80 GB), Q4_K_M (2,10 GB) y Q3_K_M (1,72 GB) |
| Idiomas soportados | no disponible |
| Licencia | `other`, con `license_name: qwen-research` |
| Formato de pesos | GGUF (base) empaquetado como programa Loom (`.loom` + `model.json`) |
| Modelo base | `ggml-org/Qwen2.5-Omni-3B-GGUF` (`Qwen2.5-Omni-3B-Q8_0.gguf`, sha256 `c7d8b07c…`) |
| Referencia de evaluacion | `Qwen2.5-Omni-3B-f16.gguf` @ `75f1b73b`, sha256 `6c454d5adbbbef3e06519e102f4e58feb3fc100180b09452caf91c70a471f68b`, PPL 11,6837 ± 0,50608 |
| Dispositivo objetivo | AMD Strix Halo (Ryzen AI Max+ 395, Radeon 8060S) |
| Descargas / likes | 153 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-12-02 / 2026-12-28 |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base Qwen2.5-Omni-3B en la informacion disponible: no hay datos sobre tipo de transformer, mecanismo de atencion, datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

La innovacion tecnica documentada de este paquete es de proceso, no de arquitectura: la evaluacion de calidad por cuantizacion mediante divergencia KL con `llama-perplexity --kl-divergence` de un fork propio de llama.cpp (`345dbad3c`), en CPU (`-ngl 0 -t 4`), sobre 16 ventanas de 512 tokens de `wikitext-2-raw` (sha256 `173c87a53759e0201f33e0ccf978e510c2042d7f2cb78229d9a50d79b9e7dd08`). La seleccion de la cuantizacion sigue la regla del "sweet spot": la mas pequena que supere el 95 % de same top-1 respecto a F16.

La escalera medida el 2026-12-16 es la siguiente:

| Fichero | Tamano | KLD medio vs F16 | Same top-1 |
|---|---|---|---|
| `Qwen2.5-Omni-3B-f16.gguf` (referencia) | 6,80 GB | 0,0000 | 100,00 % |
| `Qwen2.5-Omni-3B-Q8_0.gguf` (paquete de esta ficha) | 3,62 GB | 0,0020 | 97,21 ± 0,26 % |
| `Qwen2.5-Omni-3B-Q4_K_M.gguf` (ficha anterior) | 2,10 GB | 0,2074 | 82,89 ± 0,59 % |
| `Qwen2.5-Omni-3B-local-Q3_K_M.gguf` | 1,72 GB | 0,4290 | 71,15 ± 0,71 % |

## Capacidades

- El modelo base es Qwen2.5-Omni-3B, de la familia omni de Qwen; la informacion disponible no detalla la lista de modalidades soportadas, por lo que no se confirman capacidades concretas de vision, audio o video mas alla de la denominacion del modelo.
- Generacion de texto conversacional: el ejemplo de peticion de la model card usa el endpoint `/v1/chat/completions` con un mensaje de usuario "Hello".
- Servicio HTTP compatible con la API de chat completions de OpenAI en `http://127.0.0.1:8080/v1/chat/completions`.
- Procesamiento de prompts largos: las mediciones cubren prefill de documentos de 1k, 2k, 8k, 16k y 32k tokens.
- Concurrencia: soporta 4 peticiones en paralelo con decodificacion agregada medida.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision, audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en equipos AMD Strix Halo: el paquete esta empaquetado y medido especificamente para Ryzen AI Max+ 395 con GPU integrada Radeon 8060S, de modo que un desarrollador con ese hardware puede servir el modelo con `loom-fetch` y `loom-serve` sin recompilar ni convertir pesos.
- Servicio de chat compatible con OpenAI: el endpoint `/v1/chat/completions` permite sustituir llamadas a una API remota por un servicio local en `127.0.0.1:8080`, util en entornos con requisitos de privacidad o sin conectividad.
- Procesamiento de documentos largos: los valores de prefill medidos (3514 tok/s en 1k, 3726 tok/s en 2k, 3422 tok/s en 8k, 2886 tok/s en 16k y 1861 tok/s en 32k) hacen viable analizar documentos de hasta 32k tokens en un equipo de escritorio.
- Evaluacion de cuantizaciones en pipelines de investigacion: la metodologia con `llama-perplexity --kl-divergence` sobre wikitext-2-raw y el criterio de 95 % same top-1 sirven como plantilla reproducible para elegir cuantizacion en otros modelos GGUF.
- Benchmarking de runtimes de inferencia: la comparativa Loom frente a llama.cpp ROCm, con margenes de +33 % a +74 % en prefill, permite justificar la eleccion de motor en un despliegue concreto.
- Servicio multiusuario ligero: con 4 streams en paralelo y 355,7 tok/s agregados en Loom (frente a 258,7 tok/s en llama.cpp, +37 %), es adecuado para un pequeno grupo de usuarios concurrentes en un solo equipo.
- Prototipado de modelos de 3B en cuantizacion Q8_0: al conservar el 97,21 % de coincidencia top-1 con F16 ocupando 3,62 GB en lugar de 6,80 GB, permite iterar sobre el modelo con fidelidad alta y menos memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de evaluacion son los de fidelidad de cuantizacion y los de rendimiento medidos por el autor:

| Metrica | llama.cpp ROCm | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 91,4 | 97,3 | +6 % | 118,5 | 82 % |
| Decode tok/s, contexto 2k | 76,6 | 87,5 | +14 % | 114,1 | 77 % |
| Decode tok/s, contexto 32k | 58,4 | 54,5 | -7 % | 73,5 | 74 % |
| Prefill tok/s, documento 1k | 2636,4 | 3514,4 | +33 % | 7688,9 | 46 % |
| Prefill tok/s, documento 2k | 2266,2 | 3726,9 | +64 % | 7494,9 | 50 % |
| Prefill tok/s, documento 8k | 2126,6 | 3421,9 | +61 % | 6509,4 | 53 % |
| Prefill tok/s, documento 16k | 1662,2 | 2886,1 | +74 % | 5538,4 | 52 % |
| Prefill tok/s, documento 32k | 1249,3 | 1860,6 | +49 % | 4265,8 | 44 % |
| 4 streams, decode agregado tok/s | 258,7 | 355,7 | +37 % | 465,8 | 76 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a | n/a | n/a |

Nota de metodologia: estas cifras se midieron el 2026-12-03 sobre el paquete anterior con Q4_K_M, no sobre el paquete Q8_0 de esta ficha, y no se han vuelto a medir segun la propia model card. El hardware es AMD Ryzen AI Max+ 395 con Radeon 8060S, sistema Puppy 26.04, con carga de la maquina (load average 2,96 al inicio y 4,23 al final sobre 32 nucleos), por lo que los valores son un suelo y no una medicion en maquina silenciosa. La comparativa usa los mismos prompts y sesion, con `completion_spin_ns=4294967295` (espera activa de completaciones GPU) en Loom y sin barrer configuraciones en ningun motor; no se registraron los argumentos del servidor llama.cpp ROCm ni la build. Los margenes dentro de ±3 % se consideran empate.

## Requisitos de hardware

- VRAM/espacio para pesos: 3,62 GB en Q8_0 (paquete de esta ficha); 6,80 GB en F16 de referencia; 2,10 GB en Q4_K_M; 1,72 GB en Q3_K_M.
- GPU objetivo documentada: AMD Radeon 8060S integrada en Ryzen AI Max+ 395 ("Strix Halo"), un equipo de escritorio/portatil con memoria unificada.
- Otras GPU (A100, H100, RTX 4090, etc.): no disponible en la informacion proporcionada; el paquete esta orientado a `amdgpu://` en Loom.
- Cabe en GPU de consumo: si, al menos en Strix Halo con la cuantizacion Q8_0; no hay datos de otras consumer GPU.
- Opciones de despliegue: Loom (`hrx-loom[hf]==0.3.0`, `loom-fetch` + `loom-serve --device=amdgpu://`), y llama.cpp ROCm como alternativa medida; vLLM, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: en Loom Q4_K_M sobre Strix Halo, 97,3 tok/s de decode con prompt corto, 87,5 tok/s con contexto 2k, 54,5 tok/s con contexto 32k, 355,7 tok/s agregados con 4 streams y prefill de 1860,6 a 3726,9 tok/s segun longitud. Sin datos para el paquete Q8_0.
- Notas de configuracion: `--pool_backing=fixed` reserva el pool de memoria por adelantado; `completion_spin_ns=4294967295` activa espera activa en GPU y consume CPU mientras hay trabajo en vuelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `1bit-MONSTER/qwen2.5-omni-3b-loom` (Q8_0, este paquete) | 3B | hasta 32k medidos | 97,21 ± 0,26 % same top-1 vs F16; 97,3 tok/s decode en Q4_K_M | qwen-research (other) | 153 descargas, Loom |
| `ggml-org/Qwen2.5-Omni-3B-GGUF` (F16 y otras cuantizaciones) | 3B | no disponible | referencia F16, PPL 11,68; 91,4 tok/s decode en llama.cpp ROCm | no disponible | publico en Hugging Face |
| Qwen2.5-Omni-3B (modelo original de Qwen) | 3B | no disponible | no disponible | qwen-research | no disponible en la informacion proporcionada |

No se dispone de datos de otros modelos omni de tamano comparable (por ejemplo, de 3B con audio y vision) en la informacion proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Licencia `qwen-research` (`other`): es una licencia de investigacion, no una licencia permisiva comercial; el uso en produccion comercial requiere revisar los terminos de Qwen antes de desplegar.
- El paquete es un empaquetado Loom de un GGUF de terceros; el autor no es el desarrollador original del modelo y no aporta garantias sobre el comportamiento del modelo base.
- Las mediciones de rendimiento corresponden al paquete anterior con Q4_K_M y no se han repetido sobre el Q8_0 de esta ficha.
- Las mediciones se hicieron con la maquina cargada (load average 2,96 a 4,23) y con una sola sesion, por lo que son un suelo y tienen ruido; los margenes de ±3 % se tratan como empate.
- La decodificacion especulativa no esta disponible: no hay cabecera MTP en el GGUF ni drafter para este modelo exacto.
- En decodificacion con 32k de contexto Loom rinde un 7 % por debajo de llama.cpp ROCm, por lo que conviene validar el caso de uso concreto antes de elegir motor en cargas de contexto muy largo.
- El prefill alcanza solo el 44-53 % del roofline teorico, por lo que queda margen de optimizacion en procesamiento de prompts.
- Riesgo de alucinacion, sesgos conocidos y limitaciones de idioma: no disponible en la informacion proporcionada.
- No hay informacion sobre comportamiento multimodal efectivo (audio, vision, video) en el paquete; la model card solo documenta un ejemplo de chat de texto.
- La cuantizacion Q8_0 ocupa 3,62 GB, un 72 % mas que Q4_K_M (2,10 GB); en equipos con memoria muy ajustada puede ser necesario bajar a Q4_K_M asumiendo una caida de fidelidad de 97,21 % a 82,89 % de same top-1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1bit-MONSTER/qwen2.5-omni-3b-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen2.5-Omni-3B-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/

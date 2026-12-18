# loom-draft/OBLITERATUS-Qwen3.8-27B-OBLITERATED-loom

## Resumen

OBLITERATUS-Qwen3.8-27B-OBLITERATED-loom es un paquete de despliegue para el runtime Loom de AMD, publicado por el usuario loom-draft, que empaqueta el checkpoint GGUF Qwen3.8-27B-OBLITERATED en formato Q4_K_M. No es un modelo entrenado desde cero: es una conversión de un GGUF existente (derivado a su vez de Qwen3.8-27B, un transformer denso de 27.000 millones de parametros) a programas `.loom` y una tarjeta `model.json`, generados con la herramienta loom-port sin intervención de un LLM en el bucle.

El paquete esta orientado a hardware AMD Strix Halo (APU con memoria unificada) y al stack ROCm/hrx-system. Su relevancia es practica: permite servir el modelo con una API compatible con OpenAI (`/v1/chat/completions`) y ofrece mediciones comparativas frente a llama.cpp ROCm en el mismo equipo, con mejoras de hasta el 50 % en prefill y un rendimiento de decodificacion practicamente identico.

Se trata de un borrador de runtime: los programas se generaron contra una revision concreta de hrx-system y no son servibles con las versiones publicadas de hrx-loom 0.3.0 ni con Lemonade sin recompilar `loom-serve`. El repositorio tiene 148 descargas, 0 likes y un tamano de 0,0 GB, lo que sugiere que los pesos no estan alojados en el propio repo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3.8-27B; no se detalla en la model card) |
| Parametros totales | 27.000 millones (segun el nombre del modelo) |
| Parametros activos | no aplicable (modelo denso) |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |
| Modelo base | OBLITERATUS/Qwen3.8-27B-OBLITERATED |
| Runtime objetivo | Loom (ROCm/hrx-system) sobre AMD Strix Halo |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` estilo OpenAI |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna ni el proceso de entrenamiento del modelo base: solo indica que se empaqueta el GGUF `Qwen3.8-27B-OBLITERATED-Q4_K_M.gguf` sin modificarlo. Por el nombre y el linaje se infiere un transformer denso de 27.000 millones de parametros de la familia Qwen3.8, pero no hay datos disponibles sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas como atencion lineal o decodificacion especulativa.

Lo que si esta documentado es la capa de despliegue: loom-port genera kernels y programas `.loom` a partir del GGUF, con un preset que fija contexto de 40.960 tokens, `max_tokens` de 4.096 y una sola peticion concurrente. El paquete no incluye cabeza MTP ni drafter, por lo que la decodificacion especulativa queda marcada como no aplicable. El runtime se compilo contra ROCm/hrx-system `4804a0259e` (commit de loom-port `c78994a957`), con backports de runtime propios.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida maxima de 4.096 tokens por respuesta.
- Tool calling: marcado como no aplicable en el paquete Loom.
- Razonamiento o modo thinking: no determinado en la model card.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada y salida de audio: no aplicable.
- Muestreo: no determinado.
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponibles en la informacion del paquete.

## Casos de uso

- Asistente conversacional local en equipos Strix Halo: el modelo puede servir chat multi-turno con hasta 40.960 tokens de contexto a traves de la API OpenAI, lo que permite integrarlo con clientes existentes sin adaptadores.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill de 376 a 517 tokens/s segun el tamano del documento, es viable resumir o extraer informacion de informes de decenas de miles de tokens en hardware de escritorio.
- Prototipado de aplicaciones con API OpenAI: al exponer `/v1/chat/completions`, se puede apuntar cualquier SDK de OpenAI al endpoint local para desarrollar y probar flujos antes de migrar a la nube.
- Evaluacion de rendimiento en APUs AMD: el paquete incluye mediciones frente a llama.cpp ROCm, por lo que sirve como banco de pruebas para comparar motores de inferencia en Strix Halo.
- Inferencia privada sin GPU dedicada: al ejecutarse sobre memoria unificada de una APU, permite desplegar un modelo de 27.000 millones en cuantizacion Q4_K_M sin tarjeta grafica discreta.
- Investigacion sobre cuantizacion y motores alternativos: el checkpoint Q4_K_M y las metricas de prefill y decode documentadas facilitan estudios comparativos entre Loom, llama.cpp ROCm y llama.cpp Vulkan.

## Benchmarks y rendimiento

Mediciones del autor en runners AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF y los mismos prompts (mediana de 3 sesiones):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 13,4 | +2 % |
| Decode tok/s, contexto 2k | 13,2 | +2 % |
| Decode tok/s, contexto 32k | 11,0 | -4 % |
| Prefill tok/s, documento 1k | 504,0 | +50 % |
| Prefill tok/s, documento 2k | 517,4 | +49 % |
| Prefill tok/s, documento 8k | 483,6 | +38 % |
| Prefill tok/s, documento 16k | 447,7 | +32 % |
| Prefill tok/s, documento 32k | 376,7 | +21 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

Margenes dentro de +-3 % se consideran empate segun la metodologia del autor. Las pruebas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia". No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un modelo de 27.000 millones en Q4_K_M ocupa del orden de 16-17 GB de pesos, mas overhead de contexto (40.960 tokens) y buffers del runtime.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), segun las mediciones del autor en runners DevLab Dispatch.
- Cabe en GPU de consumo: no hay datos para RTX 4090 ni otras GPU NVIDIA; el paquete esta construido para el stack ROCm/hrx-system de AMD.
- Despliegue: `loom-serve` (hrx-loom) o Lemonade; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas sin recompilar `loom-serve` desde el commit `c78994a957` de loom-port.
- Latencia y throughput: 13,4 tok/s de decode en prompt corto, 11,0 tok/s a 32k de contexto y 376,7-517,4 tok/s de prefill segun el tamano del documento, medidos a 85 W.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no documentadas para este paquete; el autor compara contra llama.cpp ROCm pero el artefacto distribuido es especifico de Loom.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OBLITERATUS-Qwen3.8-27B-OBLITERATED-loom | 27.000 M (Q4_K_M) | 40.960 tokens | 13,4 tok/s decode, 504 tok/s prefill (Strix Halo) | MIT | Hugging Face (148 descargas) |
| OBLITERATUS/Qwen3.8-27B-OBLITERATED (GGUF original) | 27.000 M | no disponible | Referencia de llama.cpp en las mediciones | MIT (heredada) | Hugging Face |
| Qwen3.8-27B (modelo upstream) | 27.000 M | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de calidad ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Borrador de runtime: los programas `.loom` requieren recompilar `loom-serve` desde el commit `c78994a957` de loom-port; hrx-loom 0.3.0 y Lemonade no los sirven.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia", por lo que no hay garantia publicada de que la salida coincida token a token con llama.cpp.
- Concurrencia limitada a 1 peticion simultanea y 4.096 tokens maximos de salida por respuesta.
- Tool calling no soportado en este paquete; modo thinking no determinado; muestreo no determinado.
- Entrada de imagen no soportada por Loom aunque el modelo upstream si la soporta.
- Sin datos de sesgos, alucinacion ni cobertura idiomatica en la model card.
- Licencia MIT declarada en el paquete; conviene verificar la licencia del modelo base antes de uso comercial.
- Repositorio de 0,0 GB: los pesos no estan en este repo y dependen del GGUF de OBLITERATUS.
- Mediciones de rendimiento realizadas en runners DevLab concretos a 85 W; el rendimiento puede variar entre equipos y sesiones.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/OBLITERATUS-Qwen3.8-27B-OBLITERATED-loom
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen3.8-27B-OBLITERATED
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia DevLab: https://github.com/loom-fun/loom-port/actions/runs/50216669488

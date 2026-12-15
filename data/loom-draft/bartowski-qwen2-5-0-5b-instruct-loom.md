# loom-draft/bartowski-Qwen2.5-0.5B-Instruct-loom

## Resumen

`loom-draft/bartowski-Qwen2.5-0.5B-Instruct-loom` es un paquete de ejecucion para AMD Loom (extensiones `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `bartowski/Qwen2.5-0.5B-Instruct-GGUF`, en concreto el fichero `Qwen2.5-0.5B-Instruct-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y esta orientado a las GPU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y a la clase Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070). No es un modelo nuevo ni un fine-tuning: es un empaquetado de despliegue que traduce un GGUF existente al formato nativo de Loom.

El modelo subyacente es Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,49 mil millones de parametros con 32.768 tokens de contexto y licencia MIT, pensado para tareas de instrucciones ligeras en entornos con recursos muy limitados. La relevancia de este paquete es de infraestructura: permite servir ese modelo en hardware AMD con el runtime `loom-serve` y compara su rendimiento frente a llama.cpp ROCm en el mismo equipo.

El paquete se genero con `loom-port` (commit `40c6eb6cf9`) contra `ROCm/hrx-system` (`4804a0259e`) y se marca explicitamente como "draft runtime": las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo sin recompilar `loom-serve` desde ese commit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), pesos en GGUF Q4_K_M |
| Parametros totales | 0,49 mil millones (0.5B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (contexto nativo de Qwen2.5; el benchmark usa hasta 32k) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete); el repo base de bartowski ofrece otras |
| Idiomas soportados | no disponible en la model card del paquete (Qwen2.5 cubre multitud de idiomas, incluido espanol) |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |
| Hardware objetivo | AMD Strix Halo (gfx1151) y Radeon gfx1201 16 GB (RX 9070 XT, RX 9070) |
| Runtime | `loom-serve` (hrx-loom 0.3.0 o build desde loom-port `40c6eb6cf9`) |
| Descargas / likes | 3 / 0 |
| Fecha de creacion | 2026-12-15 |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-0.5B-Instruct es un transformer decoder-only denso con atencion de contexto completo, normalizacion RMSNorm, activacion SwiGLU y embeddings atados, entrenado por Alibaba Qwen con un pipeline de preentrenamiento multilingue seguido de ajuste supervisado y optimizacion de preferencias para seguir instrucciones. La model card del paquete no aporta datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO), por lo que esos detalles no estan disponibles en la informacion proporcionada.

La innovacion tecnica de este repositorio no esta en el modelo sino en el empaquetado: `loom-port` (el generador, sin LLM en el bucle) compila el GGUF a programas `.loom` con presets de memoria para cada GPU objetivo. El preset de Strix Halo usa `--pool_backing=fixed` y espera activa de completions (`completion_spin_ns=4294967295`); el preset de gfx1201 16 GB fija un presupuesto de memoria de 15.000.000.000 bytes con slabs de estado de 4 MiB y de pesos de 64 MiB. No hay cabezal MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa queda fuera (`n/a`).

## Capacidades

- Generacion de texto y seguimiento de instrucciones conversacionales (formato chat con roles system/user/assistant).
- Razonamiento basico y matematicas elementales, limitado por el tamano de 0,5B.
- Generacion y explicacion de codigo sencillo.
- Capacidades multilingues heredadas de Qwen2.5 (la model card del paquete no enumera idiomas).
- Servidor compatible con la API OpenAI `/v1/chat/completions`, lo que facilita integrarlo con clientes existentes.
- Ejecucion en GPU AMD mediante `loom-serve`, con espera activa de completions para reducir latencia.
- No dispone de vision, audio, tool calling nativo ni modo de razonamiento extendido documentado en la informacion disponible.
- No soporta decodificacion especulativa en este paquete.

## Casos de uso

- Clasificacion y enrutado de peticiones en un pipeline local: con 0,5B parametros y Q4_K_M el modelo cabe en cualquier GPU AMD objetivo y puede etiquetar intenciones o extraer campos de un mensaje antes de pasar a un modelo mayor.
- Asistente de chat embebido en aplicaciones de escritorio o edge: el servidor expone `/v1/chat/completions`, de modo que una app local puede mantener conversaciones cortas sin depender de la nube.
- Generacion de respuestas plantilla y resumenes de textos breves: util para resumir tickets, correos o notas con un coste de computo minimo y latencia baja.
- Prototipado de aplicaciones sobre AMD Strix Halo o RX 9070: permite validar integraciones con la API OpenAI y medir el rendimiento del runtime Loom antes de escalar a modelos mayores.
- Benchmarking de runtimes: el propio paquete incluye comparativas frente a llama.cpp ROCm, por lo que sirve como caso de prueba reproducible para evaluar mejoras de `loom-serve`.
- Educacion y demos offline: un modelo MIT de 0,5B es adecuado para talleres donde se ensena a servir LLMs en hardware consumer AMD sin GPU NVIDIA.
- Filtrado previo en sistemas RAG: decidir si una consulta requiere recuperacion o puede responderse directamente, con un coste de inferencia despreciable.

## Benchmarks y rendimiento

La model card incluye mediciones de rendimiento del runtime Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1408`) en Strix Halo (gfx1151), a 85 W de limite de potencia, con el mismo GGUF y los mismos prompts. Valores medianos de 6 sesiones; margen frente al mejor llama.cpp (ROCm o Vulkan):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 287,9 | -3 % |
| Decode tok/s, contexto 2k | 247,5 | -15 % |
| Decode tok/s, contexto 32k | 102,8 | -39 % |
| Prefill tok/s, documento 1k | 17.449,0 | +16 % |
| Prefill tok/s, documento 2k | 17.549,4 | +15 % |
| Prefill tok/s, documento 8k | 15.518,9 | +23 % |
| Prefill tok/s, documento 16k | 12.239,4 | +38 % |
| Prefill tok/s, documento 32k | 7.887,6 | +40 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | n/a | n/a |

Metodologia resumida: Loom con espera activa y preset del paquete; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin barrido de tuning en ninguno de los dos; medido el 2026-12-15 en runners AMD DevLab Dispatch (job X2-LA03-S04-D06), fuente: run 49469360955 de loom-port. La seccion de gfx1201 16 GB aparece truncada en la informacion disponible, por lo que no hay cifras para RX 9070 XT/RX 9070. No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_M de 0,5B ocupa del orden de 400 MB; el preset de gfx1201 fija un presupuesto de 15.000.000.000 bytes (15 GB) con slabs de estado de 4 MiB y de pesos de 64 MiB, muy por encima de lo que necesita el modelo.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070).
- Cabe en GPU consumer AMD de gama media-alta; no hay soporte documentado para GPU NVIDIA en este paquete.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde loom-port `40c6eb6cf9`) o Lemonade mediante `lemonade pull`, aunque la model card advierte que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no sirven estos programas sin recompilar.
- Throughput medido en Strix Halo: 287,9 tok/s en decode corto, 102,8 tok/s con 32k de contexto y hasta 17.549 tok/s en prefill de 2k.
- Latencia: no se publican valores de latencia extremo a extremo; solo throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct (este paquete, Loom) | 0,49B | 32.768 | MIT | Paquete `.loom` para AMD Strix Halo y gfx1201 | Runtime draft, requiere build especifico |
| Qwen2.5-0.5B-Instruct (bartowski GGUF) | 0,49B | 32.768 | MIT | GGUF generico para llama.cpp y similares | Mismo modelo, sin empaquetado Loom |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 | Apache 2.0 | Amplia, GGUF y safetensors | Mayor calidad, ~3x parametros |
| Llama 3.2 1B Instruct | 1,24B | 131.072 | Llama Community License | Amplia | Contexto mucho mayor, licencia con restricciones |

La comparativa se limita a modelos de la misma familia y rango de tamano; no hay datos de calidad comparativa en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de 0,5B: alta probabilidad de alucinacion en tareas de conocimiento factual, matematicas complejas y razonamiento multi-paso.
- El paquete es un "draft runtime": hrx-loom 0.3.0 publicado y Lemonade no pueden servirlo sin recompilar `loom-serve` desde el commit `40c6eb6cf9`, lo que introduce friccion y riesgo de incompatibilidades.
- Solo se incluye la cuantizacion Q4_K_M; no hay variantes de mayor o menor precision en este repositorio.
- La model card del paquete no documenta los idiomas soportados ni sesgos conocidos; hay que remitirse al modelo base Qwen2.5-0.5B-Instruct.
- El rendimiento en contexto largo cae notablemente en decode (-39 % frente a llama.cpp a 32k), aunque el prefill mejora (+40 %).
- No hay datos de rendimiento para gfx1201 16 GB en la informacion disponible (seccion truncada).
- Licencia MIT: permite uso comercial sin restricciones, pero el modelo base conserva sus propios terminos (MIT en Qwen2.5-0.5B-Instruct).
- Sin soporte de tool calling, vision ni decodificacion especulativa documentados; no apto para agentes complejos sin capas adicionales.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU, lo que puede afectar a despliegues con concurrencia alta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen2.5-0.5B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/bartowski/Qwen2.5-0.5B-Instruct-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/49469360955
- Los resultados de busqueda web sobre "Loom" corresponden a productos no relacionados (grabador de pantalla de Atlassian y una marca de ropa francesa) y no se han utilizado.

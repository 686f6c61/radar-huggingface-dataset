# loom-draft/azukivc-Qwen3.8-27B-Uncensored-loom

## Resumen

`loom-draft/azukivc-Qwen3.8-27B-Uncensored-loom` es un paquete de despliegue para el runtime Loom (ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF `Qwen3.8-27B-Uncensored-Q4_K_M.gguf` del repositorio `azukivc/Qwen3.8-27B-Uncensored-GGUF`. No es un modelo entrenado desde cero ni un fine-tune nuevo: es una conversion del GGUF original a programas `.loom` y una tarjeta `model.json`, generada con la herramienta `loom-port` (sin LLM en el bucle) para ejecutar el modelo sobre GPUs AMD, en concreto los runners Strix Halo.

El interes practico esta en el rendimiento de prefill: segun las mediciones del autor en runners AMD DevLab Dispatch Strix Halo a 85 W, Loom alcanza entre un 25 % y un 45 % mas de tokens/s de prefill que la mejor configuracion de llama.cpp ROCm en documentos de 1k a 16k tokens, con un decode practicamente empatado (13,5 tok/s en prompt corto, 11,0 tok/s con 32k de contexto). El modelo subyacente es un Qwen de 27B en cuantizacion Q4_K_M con una variante "uncensored" (sin los filtros de rechazo habituales), lo que lo hace relevante para quienes necesitan inferencia local sin restricciones de contenido y con buen throughput de lectura de contexto largo.

La ficha describe el paquete tal como se publica: runtime en estado draft, contexto de 40.960 tokens por peticion, una sola peticion concurrente y soporte de API compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8-27B; el paquete solo documenta el formato de despliegue) |
| Parametros totales | 27B (segun el nombre del checkpoint; no se detalla desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programas `.loom` + `model.json` |
| Modelo base | azukivc/Qwen3.8-27B-Uncensored-GGUF |
| Tamano del repo | 0,0 GB (metadatos; los pesos se descargan via `loom-fetch`) |
| Runtime | hrx-loom 0.3.0 (draft, build `loom-port 85a695125d`) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Descargas / likes | 106 / 0 |
| Fecha de creacion | 2026-12-15 |

## Arquitectura y entrenamiento

El paquete no documenta la arquitectura interna del modelo base mas alla de identificarlo como Qwen3.8-27B. El checkpoint de origen es un GGUF cuantizado en Q4_K_M de una variante "Uncensored" del modelo, es decir, un ajuste que elimina o reduce los mecanismos de rechazo del modelo original. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF, DPO u otras etapas de alineamiento.

La innovacion tecnica del repositorio no esta en el modelo sino en el runtime: `loom-port` traduce el GGUF a programas `.loom` ejecutables por `loom-serve` sobre ROCm. El paquete usa dos ajustes relevantes de rendimiento: `completion_spin_ns=4294967295`, que activa espera activa (spin) para las finalizaciones de GPU consumiendo CPU mientras hay trabajo en vuelo, y `--pool_backing=fixed`, que reserva el pool de memoria del preset por adelantado en lugar de crecer de forma elastica. No hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, adecuada para documentos largos y conversaciones extensas.
- Modelo "uncensored": no aplica los filtros de rechazo tipicos del modelo original, lo que amplia el rango de contenido que responde sin negativas.
- Capacidad de vision: el modelo original la tiene, pero Loom no la soporta (marcado como no soportado en la tabla de features).
- Tool calling / function calling: no determinado.
- Razonamiento / modo thinking y esfuerzo de razonamiento: no determinado.
- Muestreo (sampling): no determinado.
- Entrada/salida de audio: no aplica.
- Multilingue: no disponible (idiomas no declarados en el repositorio).
- Decodificacion especulativa: no aplica (sin drafter ni cabeza MTP).

## Casos de uso

- Analisis de documentos largos en local: con 40.960 tokens de contexto y un prefill de 426-508 tok/s entre 1k y 16k tokens, el modelo puede procesar contratos, informes o expedientes completos en una sola peticion sobre una GPU Strix Halo, sin depender de la nube.
- Asistente de codigo sin restricciones de contenido: la variante uncensored responde a peticiones que el modelo original rechazaria; util en entornos de investigacion de seguridad y red-teaming donde se necesita estudiar respuestas del modelo sin filtros.
- Generacion de texto creativo y ficcion: la ausencia de filtros de rechazo permite narrativa con tematicas adultas o controvertidas, siempre que el usuario asuma la responsabilidad legal del contenido generado.
- Prototipado de pipelines de IA generativa en hardware AMD: el paquete sirve como referencia reproducible de despliegue Loom sobre ROCm, con comandos de arranque y mediciones publicadas, para equipos que evaluan el stack frente a llama.cpp.
- Inferencia de un solo flujo en estaciones de trabajo: con 13,5 tok/s de decode en prompt corto y 11,0 tok/s a 32k de contexto, es viable para uso interactivo de un usuario por GPU, no para servicio multiusuario (concurrencia limitada a 1).
- Evaluacion comparativa de runtimes: las tablas de rendimiento y los gates de correccion (kernel_tests, golden, compare, kl) permiten a investigadores reproducir y auditar la fidelidad numerica de Loom frente a la referencia de llama.cpp.

## Benchmarks y rendimiento

Mediciones del autor en runners AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom con llama.cpp ROCm `llamacpp-rocm/b1412` sobre el mismo GGUF y los mismos prompts (mediana de 3 sesiones):

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 13,5 | +2 % |
| Decode, contexto 2k | 13,2 | +1 % |
| Decode, contexto 32k | 11,0 | -4 % |
| Prefill, documento 1k | 488,5 | +44 % |
| Prefill, documento 2k | 508,5 | +45 % |
| Prefill, documento 8k | 505,1 | +43 % |
| Prefill, documento 16k | 426,4 | +25 % |
| Prefill, documento 32k | 300,4 | -5 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplica | no aplica |

Metodologia: Loom con espera activa y preset del paquete; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1` y valores por defecto del build, sin barrido de ajustes en ninguno de los dos. Margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. Medido el 2026-12-19 en el runner X2-LA03-S02-D01. No se calcularon techos de roofline.

Gates de correccion publicados: `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia" en la informacion disponible, es decir, no hay pruebas publicadas de que la salida de Loom coincida token a token con la referencia de llama.cpp.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de 27B ocupa del orden de 15-17 GB en pesos, mas overhead de contexto para 40.960 tokens. El paquete usa `--pool_backing=fixed`, que reserva el pool completo por adelantado.
- GPU objetivo: AMD Strix Halo (runners DevLab Dispatch, limite de 85 W). El runtime es ROCm/hrx-system, por lo que el soporte esta orientado a GPUs AMD con ROCm.
- GPU consumer: no hay datos publicados de ejecucion en GPUs NVIDIA ni en tarjetas AMD consumer; la compatibilidad declarada es con el stack Loom sobre amdgpu.
- Despliegue: `lemonade pull loom-draft/azukivc-Qwen3.8-27B-Uncensored-loom` (Lemonade) o `loom-fetch` + `loom-serve` desde `hrx-loom[hf]==0.3.0`. La version publicada de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia: hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port con Bazel.
- Latencia y throughput: 13,5 tok/s de decode en prompt corto, 11,0 tok/s a 32k de contexto, y 300-508 tok/s de prefill segun longitud del documento, segun las mediciones del autor en Strix Halo.
- Concurrencia: 1 peticion concurrente; no apto para servir a multiples usuarios simultaneos sin replicar instancias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| azukivc-Qwen3.8-27B-Uncensored-loom (este) | 27B | 40.960 tokens (preset Loom) | 13,5 tok/s decode, 488-508 tok/s prefill (Strix Halo) | MIT | Paquete Loom draft; pesos via `loom-fetch` |
| azukivc/Qwen3.8-27B-Uncensored-GGUF (base) | 27B | no disponible | Referencia de llama.cpp en las mismas mediciones | MIT (segun este repo) | GGUF publico en Hugging Face |
| llama.cpp ROCm b1412 sobre el mismo GGUF | 27B | 65.536 configurado (`-c 65536`) | Decode similar (+1-2 % para Loom), prefill 25-45 % inferior en 1k-16k | MIT | Runtime generico, multiplataforma |

La comparativa se limita al mismo checkpoint y al runtime de referencia porque no se dispone de datos de benchmarks de modelos de 27B alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron con loom-port `85a695125d` contra hrx-system `cffb8e5e85`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no los sirven, y hay que compilar `loom-serve` manualmente.
- Sin evidencia de correccion: los gates `kernel_tests`, `golden`, `compare` y `kl` no tienen resultados publicados; no hay garantia de que la salida coincida con la referencia de llama.cpp.
- Modelo "uncensored": no aplica filtros de rechazo, por lo que puede generar contenido danino, ilegal o sesgado; el usuario asume la responsabilidad del uso y del cumplimiento normativo.
- Riesgo de alucinacion: no hay datos de evaluacion de fidelidad factual en la informacion disponible.
- Concurrencia limitada a 1 peticion y salida maxima de 4.096 tokens por preset.
- Vision no soportada en Loom aunque el modelo original la tenga.
- Tool calling, razonamiento y muestreo figuran como "no determinado".
- Idiomas soportados no declarados; no se puede asumir cobertura multilingue sin verificar.
- Licencia MIT en el paquete, pero la licencia del modelo base y del checkpoint original no se detalla en la informacion disponible; conviene verificar antes de uso comercial.
- Rendimiento medido solo en Strix Halo a 85 W; no hay datos para otras GPUs.
- El margen de prefill a 32k es negativo (-5 %) frente a llama.cpp, y el decode a 32k tambien (-4 %).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/azukivc-Qwen3.8-27B-Uncensored-loom
- Modelo base (GGUF): https://huggingface.co/azukivc/Qwen3.8-27B-Uncensored-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de medicion (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50524681846
- `info.json` con throughput bruto y fuentes de medicion: https://huggingface.co/loom-draft/azukivc-Qwen3.8-27B-Uncensored-loom/blob/main/info.json

Nota: los resultados de busqueda web devueltos corresponden a Loom (la aplicacion de grabacion de video) y a la marca de ropa Loom, sin relacion con este paquete; no se han incluido como enlaces relevantes.

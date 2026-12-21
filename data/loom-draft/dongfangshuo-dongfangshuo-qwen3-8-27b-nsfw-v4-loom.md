# loom-draft/dongfangshuo-Dongfangshuo-Qwen3.8-27B-NSFW-v4-loom

## Resumen

`loom-draft/dongfangshuo-Dongfangshuo-Qwen3.8-27B-NSFW-v4-loom` es un paquete de despliegue en formato Loom (`.loom` y un `model.json`) generado por `loom-port` a partir del checkpoint GGUF sin modificar `dongfangshuo/Dongfangshuo-Qwen3.8-27B-NSFW-v4`, en cuantizacion Q4_K_M. No es un modelo nuevo: es un artefacto de portabilidad que traduce el GGUF original a programas ejecutables sobre el runtime `hrx-loom` de ROCm, orientado a aceleradores AMD (en concreto Strix Halo, segun los tags `strix-halo` y `gguf`).

El modelo subyacente es un fine-tune de 27B de parametros de la familia Qwen3.8, con ajuste orientado a contenido NSFW, publicado por el autor `dongfangshuo`. La relevancia de este repositorio es de infraestructura mas que de modelado: permite ejecutar ese GGUF en hardware AMD mediante Loom con un servidor compatible con la API de OpenAI (`/v1/chat/completions`), y publica mediciones comparativas frente a llama.cpp ROCm en runners Strix Halo a 85 W de limite de potencia.

El paquete se publica como borrador de runtime: los programas se generaron con `loom-port` en el commit `85a695125d`, compilado contra `ROCm/hrx-system` en `cffb8e5e85`, y la version publicada `hrx-loom 0.3.0` (asi como Lemonade) todavia no puede servirlos, por lo que hay que compilar `loom-serve` desde ese mismo commit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen3.8; el paquete solo documenta el formato de despliegue) |
| Parametros totales | 27B (segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (tamano de contexto del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint de origen) empaquetado como programas `.loom` + `model.json` para el runtime Loom |

Datos adicionales del paquete: `max_tokens` del preset = 4.096; concurrencia = 1 peticion simultanea; API estilo OpenAI en `/v1/chat/completions`; tamano del repo en Hugging Face: 0,0 GB; descargas: 198; likes: 0; creado el 2026-12-15 y actualizado el 2026-12-19.

## Arquitectura y entrenamiento

La model card de este repositorio no describe la arquitectura ni el proceso de entrenamiento del modelo subyacente: se limita a documentar el empaquetado. Lo unico verificable es que el checkpoint de origen es un GGUF cuantizado en Q4_K_M de un modelo de 27B denominado `Dongfangshuo-Qwen3.8-27B-NSFW-v4`, que a su vez es un fine-tune del autor `dongfangshuo` sobre una base de la familia Qwen3.8, con ajuste orientado a contenido NSFW. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas del modelo.

La parte tecnica destacable de este repositorio es la cadena de herramientas: `loom-port` (commit `85a695125d`) genera los programas `.loom` sin bucle de LLM en el proceso, compilados contra `ROCm/hrx-system` (`cffb8e5e85`) con backports del runtime. El servidor `loom-serve` expone la API de chat y admite dos ajustes relevantes de rendimiento: `completion_spin_ns=4294967295`, que activa espera activa (spin) para las finalizaciones de GPU consumiendo CPU mientras hay trabajo en vuelo, y `--pool_backing=fixed`, que reserva el pool de memoria del preset por adelantado en lugar de crecer de forma elastica. No hay cabezal MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa figura como no aplicable.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con salida maxima de 4.096 tokens segun el preset.
- Concurrencia limitada a 1 peticion simultanea en el preset publicado.
- Tool calling / function calling: estado "no determinado" en la model card del paquete.
- Razonamiento / modo thinking: estado "no determinado"; tampoco se determina el soporte de "reasoning effort".
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la soporta.
- Entrada o salida de audio: no aplicable.
- Muestreo (sampling): no determinado.
- Multilingue: no disponible.
- Decodificacion especulativa: no aplicable (sin cabezal MTP ni drafter).
- Ajuste de contenido NSFW heredado del fine-tune de origen (etiqueta `not-for-all-audiences`).

## Casos de uso

- Despliegue local en equipos AMD Strix Halo: el paquete esta pensado para ejecutarse con `loom-serve` sobre `amdgpu://` en APUs Strix Halo, con un preset ya calibrado (`completion_spin_ns`, `pool_backing=fixed`), lo que evita tener que ajustar llama.cpp ROCm manualmente.
- Servicio de chat compatible con OpenAI en local: al exponer `/v1/chat/completions` en `127.0.0.1:8080`, cualquier cliente que hable el protocolo de OpenAI puede conectarse sin adaptadores, util para prototipos y entornos de desarrollo aislados.
- Procesamiento de documentos largos en el borde: con 40.960 tokens de contexto y un prefill medido de 424,7 tok/s en documentos de 16k y 299,8 tok/s en 32k, es viable resumir o extraer informacion de documentos extensos en hardware de consumo AMD.
- Experimentacion con contenido creativo para adultos: el fine-tune esta ajustado para generacion NSFW, por lo que su uso natural es la generacion de ficcion o roleplay para audiencias adultas, siempre con las advertencias de contenido y licencia aplicables.
- Evaluacion comparativa de runtimes: el repositorio incluye metodologia reproducible (mismos prompts, mismo runner, mismo GGUF frente a llama.cpp ROCm `llamacpp-rocm/b1412`) y enlaces al run de CI, lo que lo hace util como caso de estudio de rendimiento de Loom frente a llama.cpp.
- Integracion en pipelines de investigacion sobre runtimes alternativos: al estar generado por `loom-port` sin LLM en el bucle, sirve para validar el generador de paquetes Loom sobre un GGUF real de 27B y para reproducir los gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`).

## Benchmarks y rendimiento

Mediciones publicadas en la model card para AMD Strix Halo (DevLab Dispatch runner X2-LA03-S01-D03, Linux, limite de potencia 85 W), Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts. Margen = (Loom / max(ROCm, Vulkan) - 1) x 100; un margen dentro de +-3 % se considera empate.

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 13,5 | +2 % |
| Decode, contexto de 2k | 13,2 | +1 % |
| Decode, contexto de 32k | 11,0 | -4 % |
| Prefill, documento de 1k | 484,4 | +43 % |
| Prefill, documento de 2k | 504,3 | +44 % |
| Prefill, documento de 8k | 503,5 | +43 % |
| Prefill, documento de 16k | 424,7 | +25 % |
| Prefill, documento de 32k | 299,8 | -5 % |
| 4 streams, decode agregado | no registrado | no disponible |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Notas de metodologia: valores mediana de 3 sesiones (cada sesion, mediana de sus muestras: 4 muestras para `decode_2k`, una muestra para el resto); Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin drafting en ninguna de las dos partes; medicion del 2026-12-19; roofline no calculado. No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 27B parametros en Q4_K_M (aproximadamente 4,5 bits por peso), el peso del modelo ronda los 15-16 GB, a lo que hay que sumar el pool de memoria del preset y la cache KV para 40.960 tokens; el paquete esta orientado a memoria unificada de Strix Halo, no a VRAM dedicada.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada), segun los runners DevLab Dispatch usados en las mediciones; no se documentan otras GPU.
- GPU de consumo: el objetivo declarado es Strix Halo, que es hardware de consumo/prosumer con memoria unificada; no hay datos para RTX 4090, A100 ni H100.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`) o Lemonade (`lemonade pull loom-draft/dongfangshuo-Dongfangshuo-Qwen3.8-27B-NSFW-v4-loom`), con la salvedad de que la version publicada `hrx-loom 0.3.0` y Lemonade no pueden servir estos programas todavia: hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: decode de 11,0-13,5 tok/s y prefill de 299,8-504,3 tok/s en Strix Halo a 85 W segun la tabla anterior; con 1 peticion concurrente.
- Estado de correctitud: los gates `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia" en la model card, lo que implica que no hay validacion publicada de que la salida coincida con la referencia de llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dongfangshuo-Dongfangshuo-Qwen3.8-27B-NSFW-v4-loom (este) | 27B | 40.960 tokens (preset Loom) | Decode 11,0-13,5 tok/s; prefill 299,8-504,3 tok/s en Strix Halo | MIT | Paquete Loom en HF; requiere `loom-serve` compilado desde commit concreto |
| dongfangshuo/Dongfangshuo-Qwen3.8-27B-NSFW-v4 (base) | 27B | no disponible | no disponible | MIT (segun el paquete derivado) | GGUF en HF; ejecutable con llama.cpp |
| llama.cpp ROCm `llamacpp-rocm/b1412` sobre el mismo GGUF | 27B | 65.536 configurado en la comparativa (`-c 65536`) | Referencia de la comparativa: Loom +43/+44 % en prefill 1k-8k y -4/-5 % en decode 32k y prefill 32k | MIT (herramienta) | Publico y estable |

No se dispone de datos de benchmarks de calidad ni de comparativas con otros modelos de 27B de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido NSFW: el modelo esta ajustado para contenido para adultos y el repositorio lleva la etiqueta `not-for-all-audiences`; no es apto para productos dirigidos a publico general sin filtros adicionales.
- Runtime en estado de borrador: los programas se generaron contra un commit concreto de `hrx-system` (`cffb8e5e85`) y no los sirven `hrx-loom 0.3.0` ni Lemonade; es necesario compilar `loom-serve` desde `loom-port` `85a695125d`, lo que anade friccion y riesgo de incompatibilidades futuras.
- Sin evidencia de correctitud: los gates `kernel_tests`, `golden`, `compare` y `kl` aparecen como "sin evidencia", de modo que no esta demostrado que las salidas coincidan token a token con la referencia de llama.cpp.
- Capacidades sin determinar: tool calling, razonamiento/thinking, reasoning effort y muestreo figuran como "no determinado"; no deben asumirse en produccion.
- Sin vision en Loom: aunque el modelo original soporta entrada de imagen, Loom no la soporta en este paquete.
- Concurrencia de 1 peticion: el preset limita a una peticion simultanea, insuficiente para servicios con trafico concurrente.
- Salida maxima de 4.096 tokens por peticion segun el preset, inferior al contexto de entrada de 40.960 tokens.
- Throughput bajo en decode (11-13,5 tok/s) para uso interactivo exigente; el prefill es competitivo solo hasta 16k y pierde frente a llama.cpp en 32k.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue.
- Sesgos y alucinacion: no hay informacion publicada sobre sesgos ni tasas de alucinacion del fine-tune; al ser un ajuste NSFW, cabe esperar sesgos hacia ese dominio.
- Licencia MIT: permite uso comercial, pero la responsabilidad sobre el contenido generado y sobre el cumplimiento normativo recae en el desplegador.
- Repositorio con 0 likes y 198 descargas: ecosistema muy poco validado por la comunidad; el tamano del repo en HF figura como 0,0 GB, lo que sugiere que los pesos no se alojan aqui sino que se resuelven via `loom-fetch`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/dongfangshuo-Dongfangshuo-Qwen3.8-27B-NSFW-v4-loom
- Modelo base: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen3.8-27B-NSFW-v4
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de CI con las mediciones: https://github.com/loom-fun/loom-port/actions/runs/50548780712

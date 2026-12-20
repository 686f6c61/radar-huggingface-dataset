# loom-draft/bartowski-Qwen4-35B-A3B-loom

## Resumen

`loom-draft/bartowski-Qwen4-35B-A3B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF `Qwen4-35B-A3B-Q4_K_M.gguf` de bartowski, generado con la herramienta `loom-port` (sin intervención de un LLM en el proceso). El modelo subyacente es Qwen4-35B-A3B, un modelo de la familia Qwen con arquitectura MoE de 35.000 millones de parámetros totales y 3.000 millones activos, según la nomenclatura del identificador.

El interés de esta publicación no reside en el modelo en sí, sino en el runtime: Loom es un ecosistema de ejecución para GPUs AMD (ROCm) orientado a Strix Halo, y este paquete demuestra la portabilidad del GGUF sin modificar a ese stack. Las mediciones publicadas muestran una decodificación de 47,5 tok/s en prompt corto (un 8 % por encima del mejor llama.cpp ROCm/Vulkan) y 46,0 tok/s con 32k de contexto (+14 %), a costa de un prefill entre un 76 % y un 78 % más lento que llama.cpp.

Es relevante ahora porque documenta una alternativa de inferencia para hardware AMD integrado (Strix Halo, límite de 85 W) con API compatible con OpenAI, aunque el runtime se encuentra en estado de borrador y no está servido por las versiones publicadas de `hrx-loom` 0.3.0 ni por Lemonade.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según nomenclatura A3B del modelo base); detalles internos no disponibles |
| Parametros totales | 35B (según identificador del modelo base) |
| Parametros activos | 3B (según identificador del modelo base) |
| Longitud de contexto | 40.960 tokens por petición (preset de Loom); el GGUF base admite más según llama.cpp (`-c 65536` en el benchmark) |
| Tipos de cuantizacion | Q4_K_M (checkpoint empaquetado); otras cuantizaciones disponibles en el repo base de bartowski |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como `.loom` + `model.json`) |
| Modelo base | bartowski/Qwen4-35B-A3B-GGUF |
| Runtime | Loom (hrx-loom / loom-serve), ROCm |
| Concurrencia | 1 petición concurrente |
| Max output tokens | 4.096 (preset `max_tokens`) |
| Descargas / likes | 87 / 0 |
| Fecha de creación | 2026-12-17 |

## Arquitectura y entrenamiento

El paquete no incluye información sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineación del modelo Qwen4-35B-A3B subyacente: toda esa información pertenece a la model card del checkpoint base de bartowski y de Qwen, no a esta publicación. Lo que sí se detalla es el pipeline de portabilidad: `loom-port` (commit `85a695125d`) compila el GGUF sin modificar a programas `.loom` ejecutables sobre `hrx-system` (commit `cffb8e5e85`), con backports de runtime propios.

La innovación técnica destacable es el propio runtime Loom: decodificación con espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`, que consume CPU mientras hay trabajo en vuelo) y pool de memoria de respaldo fijo (`--pool_backing=fixed`), que reserva el pool del preset por adelantado en lugar de crecer de forma elástica. No hay decodificación especulativa: el GGUF no incluye cabecera MTP y no existe drafter publicado para este modelo exacto, por lo que la fila correspondiente figura como no aplicable.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición en el preset de Loom.
- Salida limitada a 4.096 tokens por defecto (`max_tokens` del preset).
- Concurrencia de una sola petición simultánea.
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado.
- Esfuerzo de razonamiento (reasoning effort): no determinado.
- Decodificación especulativa: no aplicable (sin cabecera MTP ni drafter).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la soporta.
- Entrada/salida de audio: no aplicable.
- Muestreo (sampling): no determinado.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Inferencia local en equipos AMD Strix Halo: el paquete está optimizado para runners con límite de 85 W y ofrece 47,5 tok/s de decodificación en prompt corto, lo que permite usar un MoE de 35B en un APU sin GPU discreta.
- Servicio de chat con API compatible con OpenAI: `loom-serve` expone `/v1/chat/completions` en `127.0.0.1:8080`, de modo que clientes y frameworks que ya hablan el protocolo de OpenAI pueden apuntar al endpoint sin cambios de código.
- Procesamiento de documentos largos de hasta 32k-40k tokens: el rendimiento de decodificación se mantiene estable (46,0 tok/s a 32k frente a 47,5 en corto), aunque el prefill es lento (unos 255-260 tok/s), por lo que conviene para cargas donde el coste de prefill se amortiza en muchas generaciones.
- Evaluación comparativa de runtimes en ROCm: el paquete incluye `info.json` con throughput bruto, techos de roofline y fuentes de medición, útil para reproducir el benchmark frente a llama.cpp ROCm `b1412` con los mismos prompts y runner.
- Desarrollo y pruebas de `loom-port`: al ser un paquete de borrador generado automáticamente, sirve como caso de prueba para validar la compilación de GGUF a `.loom` y el comportamiento de `loom-serve` con espera activa y pool fijo.
- Despliegue en Lemonade: el flujo `lemonade pull loom-draft/bartowski-Qwen4-35B-A3B-loom` integra el paquete en el gestor de modelos de Lemonade, aunque con la advertencia de que la versión publicada aún no puede servirlo.

## Benchmarks y rendimiento

Mediciones del autor en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S02-D03, Linux, límite de 85 W), Loom frente a llama.cpp ROCm `b1412` con el mismo GGUF, runner, job y prompts. Mediana de 3 sesiones; margen calculado frente al mejor backend de llama.cpp (ROCm o Vulkan).

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 47,5 | +8 % |
| Decode tok/s, contexto 2k | 46,7 | +8 % |
| Decode tok/s, contexto 32k | 46,0 | +14 % |
| Prefill tok/s, documento 1k | 255,4 | -76 % |
| Prefill tok/s, documento 2k | 256,7 | -77 % |
| Prefill tok/s, documento 8k | 254,8 | -78 % |
| Prefill tok/s, documento 16k | 260,1 | -77 % |
| Prefill tok/s, documento 32k | 260,0 | -76 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa | no aplicable | no aplicable |

Notas de metodología: sin drafting en ninguna de las dos partes (no hay cabecera MTP en el GGUF ni drafter publicado); llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; Loom con el preset del paquete y espera activa; un margen dentro de ±3 % se considera empate; roofline no calculado.

Las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran todas como "sin evidencia" en la model card, por lo que no hay validación publicada de que la salida de Loom coincida token a token con la referencia de llama.cpp.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; un GGUF Q4_K_M de 35B ocupa del orden de 20 GB de pesos, pero el paquete no publica el requisito de memoria del preset ni del pool fijo.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), medido en runners de AMD DevLab Dispatch con límite de 85 W.
- Compatibilidad con GPU de consumo: no confirmada; el runtime es específico de ROCm y del dispositivo `amdgpu://`, sin soporte documentado para NVIDIA ni para GPUs AMD discretas.
- Despliegue: `loom-serve` (instalado vía `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull`), o compilación manual con Bazel desde el commit `85a695125d` de `loom-port` (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`).
- Latencia y throughput: 47,5 tok/s de decode en prompt corto, 46,0 tok/s a 32k; prefill de 255-260 tok/s; 4 streams no medido.
- Estado del runtime: borrador; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavía.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| loom-draft/bartowski-Qwen4-35B-A3B-loom | 35B totales / 3B activos | 40.960 (preset Loom) | MIT | Paquete `.loom` para ROCm/Strix Halo, runtime en borrador |
| bartowski/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | según runtime (llama.cpp probado a 65.536) | MIT | Mismo GGUF Q4_K_M; ejecutable en llama.cpp, Ollama y otros; prefill 76-78 % más rápido según el benchmark del autor |
| Qwen4-35B-A3B (upstream) | 35B totales / 3B activos | no disponible | no disponible | Modelo original; soporta entrada de imagen, que Loom no soporta |

La comparación directa más relevante es contra llama.cpp con el mismo checkpoint: Loom gana en decodificación (8-14 %) y pierde claramente en prefill (76-78 %), con la ventaja de un preset fijado y una API OpenAI, y la desventaja de un runtime no publicado y sin validación de corrección.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra una revisión de `hrx-system` no incluida en hrx-loom 0.3.0; hay que compilar `loom-serve` desde el commit de `loom-port` o no funcionarán.
- Sin evidencia de corrección: las cuatro puertas (`kernel_tests`, `golden`, `compare`, `kl`) están sin evidencia, de modo que no hay garantía publicada de equivalencia numérica con la referencia de llama.cpp.
- Prefill muy lento: 255-260 tok/s frente a llama.cpp, lo que penaliza cargas con documentos largos o muchas peticiones con prompts extensos.
- Concurrencia limitada a una petición; los 4 streams no se midieron.
- Sin decodificación especulativa: no hay cabecera MTP en el GGUF ni drafter publicado, así que no se puede acelerar la decodificación por esa vía.
- Sin soporte de imagen en Loom, aunque el modelo upstream sí la admite.
- Tool calling, razonamiento y sampling sin determinar: no se puede asumir su funcionamiento en producción.
- Idiomas soportados no disponibles; no hay información sobre sesgos ni riesgo de alucinación específica de este paquete.
- Licencia MIT declarada en el paquete, pero la licencia del modelo Qwen subyacente no se detalla en esta publicación; conviene verificar los términos del modelo base antes de uso comercial.
- Solo 87 descargas y 0 likes: ecosistema muy poco validado por la comunidad.
- Hardware restringido: ROCm y dispositivo `amdgpu://`, orientado a Strix Halo; no hay ruta documentada para NVIDIA u otras GPUs.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen4-35B-A3B-loom
- Modelo base (GGUF): https://huggingface.co/bartowski/Qwen4-35B-A3B-GGUF
- `info.json` con throughput y fuentes de medición: https://huggingface.co/loom-draft/bartowski-Qwen4-35B-A3B-loom/blob/main/info.json
- Repositorio `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución del benchmark (DevLab Dispatch run 50536858935): https://github.com/loom-fun/loom-port/actions/runs/50536858935

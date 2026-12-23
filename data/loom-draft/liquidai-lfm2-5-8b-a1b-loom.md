# loom-draft/LiquidAI-LFM2.5-8B-A1B-loom

## Resumen

LiquidAI-LFM2.5-8B-A1B-loom es un paquete de ejecucion (formato `.loom`, con programas y una tarjeta `model.json`) publicado por el usuario loom-draft para el runtime Loom, orientado a GPUs AMD (en concreto Strix Halo via ROCm/hrx-system). No es un modelo nuevo: empaqueta el checkpoint GGUF sin modificar `LiquidAI/LFM2.5-8B-A1B-GGUF` en su cuantizacion Q4_K_M (`LFM2.5-8B-A1B-Q4_K_M.gguf`), generado automaticamente con la herramienta `loom-port` sin intervencion de un LLM en el proceso.

El modelo subyacente es LFM2.5-8B-A1B de Liquid AI, un modelo de arquitectura MoE con 8.000 millones de parametros totales y aproximadamente 1.000 millones activos (segun la nomenclatura A1B), distribuido bajo licencia MIT. El interes de este repositorio concreto es servir como banco de pruebas de un runtime alternativo a llama.cpp en hardware AMD Strix Halo, con medidas de rendimiento publicadas frente a llama.cpp ROCm.

Es relevante ahora porque documenta una implementacion incipiente (marcada como "draft runtime") del ecosistema Loom sobre ROCm, con datos de throughput de decodificacion y prefill, y porque muestra el estado de madurez de una via de despliegue alternativa para modelos GGUF en APUs AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (modelo base LiquidAI/LFM2.5-8B-A1B; detalles internos no disponibles en la informacion) |
| Parametros totales | 8B (segun nombre del modelo base) |
| Parametros activos | 1B (segun sufijo A1B; no confirmado en la informacion) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en este paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |
| Modelo base | LiquidAI/LFM2.5-8B-A1B-GGUF |
| Runtime | Loom (hrx-loom / loom-serve), sobre ROCm/hrx-system |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre el entrenamiento del modelo base. Lo que si documenta es el proceso de empaquetado: `loom-port` (commit `85a695125d`) compila el GGUF original a programas `.loom` ejecutables por `loom-serve`, construido contra ROCm/hrx-system (commit `cffb8e5e85`) con backports de runtime propios. El modelo subyacente es un MoE de 8B totales y ~1B activos, segun la nomenclatura del checkpoint de Liquid AI; no se detallan en la informacion proporcionada ni la composicion del dataset, ni si hubo RLHF/DPO, ni innovaciones de atencion o decodificacion especulativa.

Un detalle tecnico relevante del paquete es que no incluye cabeza MTP (multi-token prediction) en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa figura como "no aplicable" en las pruebas. El servidor expone una API compatible con OpenAI (`/v1/chat/completions`) y permite ajustar el comportamiento de espera activa en GPU (`completion_spin_ns`) y el tipo de reserva de memoria (`pool_backing=fixed`).

## Capacidades

- Generacion de texto conversacional via API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con pruebas realizadas hasta 32k tokens.
- Salida maxima de 4.096 tokens por defecto (preset `max_tokens`).
- Tool calling: no determinado en la informacion disponible.
- Razonamiento / modo thinking: no determinado en la informacion disponible.
- Razonamiento con esfuerzo configurable: no aplicable.
- Decodificacion especulativa: no aplicable (sin cabeza MTP ni drafter).
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Multilingue: no disponible.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Evaluacion de runtimes alternativos en AMD Strix Halo: el paquete sirve para comparar Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas prompts, midiendo decode y prefill en condiciones controladas (limite de 85 W). Es util para equipos que quieran validar si un runtime nuevo merece adoptarse en APUs AMD.
- Desarrollo y depuracion de kernels ROCm: al incluir programas `.loom` generados por `loom-port`, permite probar la correccion de kernels generados frente a implementaciones de referencia y frente a llama.cpp (gates `kernel_tests`, `golden`, `compare`, `kl`).
- Prototipado de asistentes conversacionales locales: con 40.960 tokens de contexto y API OpenAI-compatible, se puede montar un chat local en una maquina con Strix Halo sin depender de servicios en la nube, aunque limitado a una peticion concurrente.
- Procesamiento de documentos largos en local: las pruebas de prefill hasta 32k tokens (999-1.132 tok/s) indican que el paquete es viable para resumir o consultar documentos extensos en un unico flujo, siempre que se acepte la latencia de prefill.
- Integracion con Lemonade: el paquete se puede instalar con `lemonade pull loom-draft/LiquidAI-LFM2.5-8B-A1B-loom`, lo que facilita incorporarlo a un entorno de servidor local gestionado por Lemonade (con la caveat del runtime draft).
- Banco de pruebas de cuantizacion Q4_K_M en MoE: permite medir como se comporta una cuantizacion de 4 bits de un MoE 8B/A1B en hardware consumer AMD, dato util para decidir cuantizaciones en despliegues propios.
- Validacion de API compatible con OpenAI: util para comprobar que clientes existentes (curl, SDK de OpenAI, etc.) funcionan contra `loom-serve` antes de migrar cargas de trabajo.

## Benchmarks y rendimiento

Datos publicados en la tarjeta del paquete, medidos en AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y las mismas prompts (mediana de 3 sesiones):

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 161,8 | +5 % |
| Decode, contexto 2k | 156,2 | +4 % |
| Decode, contexto 32k | 106,1 | -10 % |
| Prefill, documento 1k | 1.129,1 | -72 % |
| Prefill, documento 2k | 1.079,5 | -72 % |
| Prefill, documento 8k | 1.132,1 | -73 % |
| Prefill, documento 16k | 1.062,1 | -71 % |
| Prefill, documento 32k | 999,0 | -69 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

Notas de metodologia: llama.cpp se ejecuto con `-ngl 99 -cram 0 -c 65536 -np 1`; Loom con espera activa (`completion_spin_ns=4294967295`) y `pool_backing=fixed`; sin barrido de tuning en ninguno de los dos motores. Los margenes dentro de +-3 % se consideran empate. El margen se calcula como (Loom / max(ROCm, Vulkan) - 1) x 100 %. Medido el 2026-12-20 en un runner X2-LA03-S03-D01 con Linux. La roofline no se calculo.

En resumen: Loom iguala o supera ligeramente a llama.cpp en decodificacion a contexto corto y medio, pierde un 10 % a 32k, y queda muy por detras en prefill (entre 69 % y 73 % por debajo). No hay resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de 8B parametros totales, lo que en la practica ronda los 4-5 GB de pesos, pero la informacion no lo confirma.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), ejecutado via ROCm/hrx-system. Las pruebas se hicieron en runners AMD DevLab Dispatch a 85 W.
- GPU NVIDIA: no disponible (el paquete esta orientado a `amdgpu://` en `loom-serve`).
- Cabe en GPU consumer: si, en APUs AMD Strix Halo; no hay datos para GPUs consumer NVIDIA o AMD discretas.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`), o Lemonade (`lemonade pull`). La tarjeta advierte que la version publicada de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port con Bazel.
- Latencia y throughput: ver tabla de benchmarks (decode 106-162 tok/s; prefill 999-1.132 tok/s en Strix Halo a 85 W).
- Concurrencia: 1 peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| LiquidAI-LFM2.5-8B-A1B-loom (este) | 8B totales / ~1B activos (MoE) | 40.960 tokens | MIT | `.loom` + `model.json`, runtime Loom (ROCm) | Runtime draft; decode competitivo, prefill ~70 % por debajo de llama.cpp |
| LiquidAI/LFM2.5-8B-A1B-GGUF | 8B totales / ~1B activos (MoE) | no disponible | MIT | GGUF, ejecutable en llama.cpp | Checkpoint base sin modificar; referencia de comparacion |
| llama.cpp ROCm (b1412) sirviendo el mismo GGUF | 8B totales / ~1B activos | 65.536 configurado en la prueba | MIT (del modelo) | GGUF, llama.cpp | Mejor prefill; decode ligeramente inferior a Loom en contexto corto |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron contra una revision concreta de ROCm/hrx-system (`cffb8e5e85`) y loom-port (`85a695125d`); las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia. Hay que compilar `loom-serve` desde ese commit.
- Prefill muy inferior a llama.cpp: entre un 69 % y un 73 % por debajo en documentos de 1k a 32k tokens. Para cargas con prompts largos, llama.cpp es claramente preferible.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto.
- Concurrencia limitada a 1 peticion simultanea; el benchmark de 4 streams no se midio.
- Correctitud no verificada: los gates `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la tarjeta; no hay evidencia publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Capacidades sin determinar: tool calling y modo de razonamiento figuran como "not determined"; no asumir que funcionan en produccion.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingue.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como cualquier LLM, requiere validacion en aplicaciones sensibles.
- Sesgos: no documentados.
- Licencia MIT del paquete y del modelo base: permite uso comercial, pero el estado draft del runtime y la falta de verificacion de correctitud desaconsejan produccion sin pruebas propias.
- Hardware restringido: orientado a AMD Strix Halo via ROCm; no hay soporte documentado para otras GPUs.
- Los resultados de rendimiento provienen de runners de DevLab que varian entre sesiones, con una sola muestra en la mayoria de filas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/LiquidAI-LFM2.5-8B-A1B-loom
- Modelo base (GGUF): https://huggingface.co/LiquidAI/LFM2.5-8B-A1B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50576631190

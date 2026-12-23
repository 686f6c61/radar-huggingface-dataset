# loom-draft/bartowski-Qwen2.5-3B-Instruct-loom

## Resumen

`loom-draft/bartowski-Qwen2.5-3B-Instruct-loom` es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `bartowski/Qwen2.5-3B-Instruct-GGUF` en cuantizacion Q4_K_M. No es un modelo nuevo ni un fine-tune: es una reempaquetado del Qwen2.5-3B-Instruct de Alibaba Qwen para el runtime Loom, orientado a GPUs AMD con arquitectura Strix Halo (APU con memoria unificada) mediante ROCm/hrx-system.

El paquete lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (commit `85a695125d`), sin intervencion de un LLM en el proceso. Su relevancia es de infraestructura mas que de modelado: permite servir un modelo de 3B en hardware AMD integrado con un backend alternativo a llama.cpp, con mejoras medidas de prefill de hasta el +48 % y un decode ligeramente superior en contexto corto, aunque con una caida del 19 % en decode a 32k tokens.

La ficha describe el modelo base subyacente (Qwen2.5-3B-Instruct, transformer denso de 3.090 millones de parametros, contexto de 32.768 tokens, licencia MIT) y las particularidades del empaquetado Loom, que se encuentra en estado de borrador y no es servible con las versiones publicadas de hrx-loom 0.3.0 ni con Lemonade sin compilar `loom-serve` desde el commit indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5-3B-Instruct) |
| Parametros totales | 3.090 millones (3B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete Loom sirve el preset incluido |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen2.5-3B-Instruct-Q4_K_M.gguf) empaquetado como programas `.loom` + `model.json` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` en `127.0.0.1:8080` |
| Tamano del repo | 0,0 GB (reportado por Hugging Face) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-3B-Instruct, un transformer decoder-only denso de la familia Qwen2.5 de Alibaba Qwen. La informacion proporcionada no incluye detalles del corpus de entrenamiento, el numero de tokens vistos, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card original de Qwen2.5 y no estan recogidos en esta ficha.

La innovacion tecnica de este paquete no reside en el modelo sino en el runtime. `loom-port` traduce el GGUF a programas `.loom` que ejecuta `loom-serve` sobre ROCm/hrx-system. El paquete expone dos ajustes relevantes: `completion_spin_ns=4294967295`, que activa espera activa (busy-wait) de las finalizaciones de GPU consumiendo CPU mientras hay trabajo en vuelo, y `--pool_backing=fixed`, que reserva de antemano el pool de memoria en lugar de crecerlo de forma elastica. No hay decodificacion especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto. Tampoco se reportan capacidades de razonamiento con etiquetas think (marcadas como "not applicable").

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas del modelo base (la lista concreta de idiomas no esta disponible en la informacion proporcionada).
- Razonamiento y matematicas de nivel moderado, propio de un modelo denso de 3B.
- Generacion de codigo basica; el paquete no documenta evaluaciones especificas.
- Tool calling / function calling: estado "not determined" en la tabla de features del paquete; no hay evidencia de que este habilitado en el runtime.
- Agentes y razonamiento multi-paso: no documentado en el paquete.
- Modo thinking: no aplica (el modelo base no lo soporta).
- Vision y audio: no aplica (modelo solo texto).
- API compatible con OpenAI para chat completions, con un maximo de 4.096 tokens de salida y 1 peticion concurrente.
- Contexto de 32.768 tokens por peticion.

## Casos de uso

- Asistente conversacional local en un APU AMD Strix Halo: el paquete permite levantar un endpoint OpenAI-compatible en `127.0.0.1:8080` sin dependencias de CUDA, adecuado para prototipos de escritorio y demos en hardware AMD integrado.
- Procesamiento de documentos medianos (hasta 32k tokens): el prefill medido de 1.573,5 tok/s a 32k y 4.169,3 tok/s a 1k lo hace viable para resumir o extraer informacion de documentos de decenas de miles de tokens en una sola pasada.
- Evaluacion comparativa de backends de inferencia: el paquete incluye metodologia reproducible (mismo GGUF, mismo runner, mismos prompts frente a llama.cpp ROCm b1412), util para equipos que quieran medir Loom frente a llama.cpp en su propio hardware.
- Chat de soporte con contexto largo en entornos con 1 usuario concurrente: la limitacion a 1 peticion concurrente lo restringe a uso individual o a despliegues con cola, no a servicio multi-usuario.
- Generacion de codigo asistida en IDE local: Qwen2.5-3B-Instruct es un modelo pequeno apto para autocompletado y explicacion de fragmentos, siempre que se acepte la cuantizacion Q4_K_M y la ausencia de tool calling verificado.
- Base para fine-tuning o destilacion: al ser un paquete derivado de un GGUF con licencia MIT, sirve como referencia de despliegue en AMD para modelos de la familia Qwen2.5 de 3B.

## Benchmarks y rendimiento

Rendimiento medido frente a llama.cpp ROCm `llamacpp-rocm/b1412` en runners AMD DevLab Dispatch Strix Halo a 85 W de limite de potencia, con el mismo GGUF, mismos prompts y sin ajuste fino de parametros en ninguno de los dos motores. Valores medianos de 6 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 95,5 | +3 % |
| Decode tok/s, contexto 2k | 91,2 | +3 % |
| Decode tok/s, contexto 32k | 48,4 | -19 % |
| Prefill tok/s, documento 1k | 4.169,3 | +48 % |
| Prefill tok/s, documento 2k | 3.886,5 | +42 % |
| Prefill tok/s, documento 8k | 3.161,4 | +31 % |
| Prefill tok/s, documento 16k | 2.372,8 | +17 % |
| Prefill tok/s, documento 32k | 1.573,5 | +3 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

Notas de metodologia: margenes dentro de +-3 % se consideran empate (ruido del mismo runner). Loom se cronometra desde el cliente y llama.cpp desde su servidor. Argumentos de llama.cpp ROCm: `-ngl 99 -cram 0 -c 65536 -np 1`. Medicion del 2026-12-19 en dispositivo AMD Strix Halo (runner X2-LA03-S01-D04), Linux, hrx-loom `loom-serve` de loom-port `85a695125d` (hrx-system `cffb8e5`). El techo roofline no se calculo. No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el paquete esta disenado para memoria unificada de APU Strix Halo, no para GPU discreta con VRAM separada.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada) mediante ROCm/hrx-system; no se documentan otras GPU.
- Cabe en GPU consumer: si, en APUs AMD Strix Halo; no hay datos para GPU NVIDIA o AMD discretas.
- Opciones de despliegue: `loom-serve` (hrx-loom) y Lemonade (`lemonade pull loom-draft/bartowski-Qwen2.5-3B-Instruct-loom`). Con hrx-loom 0.3.0 publicado y con Lemonade actual no se pueden servir estos programas: hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: decode de 95,5 tok/s en contexto corto y 48,4 tok/s a 32k; prefill de 4.169,3 tok/s a 1k y 1.573,5 tok/s a 32k, medidos a 85 W en Strix Halo.
- Concurrencia: 1 peticion concurrente por defecto en el preset.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Qwen2.5-3B-Instruct (original) | 3.090 M | 32.768 | MIT | safetensors / GGUF | Modelo base; se sirve con vLLM, llama.cpp, TGI, etc. |
| bartowski/Qwen2.5-3B-Instruct-GGUF | 3.090 M | 32.768 | MIT | GGUF (Q4_K_M y otras) | Mismo checkpoint cuantizado; se sirve con llama.cpp |
| loom-draft/bartowski-Qwen2.5-3B-Instruct-loom | 3.090 M | 32.768 | MIT | `.loom` + `model.json` | Paquete Loom en estado de borrador para AMD Strix Halo |
| Llama 3.2 3B Instruct | 3.210 M | 131.072 | Llama 3.2 Community License | safetensors / GGUF | Alternativa de tamano similar; licencia no MIT |

La comparativa de rendimiento con llama.cpp se limita a las metricas de la seccion anterior; no hay datos de calidad (benchmarks academicos) para ninguno de los modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de loom-port `85a695125d` con backports de runtime; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia. Hay que compilar `loom-serve` desde ese commit.
- Correctitud no verificada: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence". No hay evidencia publicada de que los kernels generados coincidan con las implementaciones de referencia ni con la salida de llama.cpp.
- Tool calling no determinado: la tabla de features lo marca como "not determined"; no asumir soporte de function calling en produccion.
- Concurrencia limitada a 1 peticion concurrente y maximo de 4.096 tokens de salida por peticion.
- Decode a 32k un 19 % por debajo de llama.cpp: para cargas con contexto muy largo y generacion larga, llama.cpp puede ser mejor opcion.
- Hardware restringido: disenado para AMD Strix Halo con ROCm/hrx-system; no hay soporte documentado para GPU NVIDIA ni para GPU AMD discretas.
- Sesgos y alucinacion: no hay informacion especifica en la informacion proporcionada; son los riesgos habituales de un modelo de 3B cuantizado a Q4_K_M.
- Restricciones de licencia: MIT, permite uso comercial sin restricciones adicionales conocidas; verificar la licencia del modelo base Qwen2.5-3B-Instruct.
- Idiomas: la lista de idiomas soportados no esta disponible en la informacion proporcionada.
- El paquete no incluye cabeza MTP ni drafter, por lo que no hay decodificacion especulativa disponible.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen2.5-3B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/bartowski/Qwen2.5-3B-Instruct-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50535264903
- Fichero `info.json` del repo (throughput y techos roofline): https://huggingface.co/loom-draft/bartowski-Qwen2.5-3B-Instruct-loom/blob/main/info.json

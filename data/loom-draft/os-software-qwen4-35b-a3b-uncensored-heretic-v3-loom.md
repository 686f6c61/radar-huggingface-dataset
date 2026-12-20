# loom-draft/OS-Software-Qwen4-35B-A3B-Uncensored-Heretic-v3-loom

## Resumen

`loom-draft/OS-Software-Qwen4-35B-A3B-Uncensored-Heretic-v3-loom` es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) generado para el checkpoint GGUF sin modificar `OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF`, en su variante `UD-Q4_K_XL`. El autor del paquete es `loom-draft` y la generacion se realizo con la herramienta `loom-port` (sin LLM en el bucle), apuntando al runtime `ROCm/hrx-system` y orientado a GPUs AMD Strix Halo.

El modelo subyacente es un Qwen4 de 35B parametros totales con arquitectura MoE de 3B parametros activos (segun el nombre `35B-A3B`), en una variante "Uncensored-Heretic-v3" que, por su denominacion, corresponde a un ajuste fino sin las restricciones de alineamiento habituales. La relevancia de este paquete concreto no esta en el modelo en si, sino en que demuestra la ejecucion de ese GGUF sobre el stack Loom para Strix Halo con un rendimiento de decodificacion competitivo frente a llama.cpp ROCm (hasta un +14 % en contexto de 32k), a costa de un prefill mucho mas lento (-75 % a -78 %).

El paquete se publica como borrador de runtime: requiere `hrx-loom` 0.3.0 con backports de `loom-port` o compilar `loom-serve` desde el commit indicado. No hay informacion publicada sobre el modelo base mas alla de su nombre y su origen en el repositorio de `OS-Software`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), segun la nomenclatura `35B-A3B` del checkpoint base; detalles internos no disponibles |
| Parametros totales | 35B (segun nombre del checkpoint base) |
| Parametros activos | 3B (segun nombre del checkpoint base) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programa `.loom` + `model.json` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base: solo se conoce la nomenclatura `Qwen4-35B-A3B`, que indica una familia Qwen4 con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que corresponde a un transformer con mezcla de expertos (MoE). No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. La denominacion "Uncensored-Heretic-v3" sugiere un ajuste fino orientado a eliminar rechazos y filtros de seguridad del modelo original, pero no se documenta el procedimiento.

El paquete Loom en si no modifica los pesos: es una reempaquetacion del GGUF `Qwen4-35B-A3B-Uncensored-Heretic-v3-UD-Q4_K_XL-00001-of-00002.gguf` en programas `.loom` generados por `loom-port` contra `ROCm/hrx-system`. El runtime expone una API compatible con OpenAI (`/v1/chat/completions`), admite una unica peticion concurrente y un maximo de 4096 tokens de salida por defecto. No hay decodificacion especulativa (no existe cabeza MTP en el GGUF ni drafter publicado para este modelo exacto). La tarjeta indica que la entrada de imagen no esta soportada por Loom aunque el modelo original la tenga.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Concurrencia limitada a 1 peticion simultanea en el preset publicado.
- Maximo de 4096 tokens de salida por defecto (`max_tokens` del preset).
- Tool calling: estado "no determinado" en la tarjeta del autor.
- Razonamiento / modo thinking: estado "no determinado" en la tarjeta del autor.
- Entrada de imagen: no soportada por el runtime Loom (el modelo original si la soporta).
- Entrada/salida de audio: no aplica.
- Decodificacion especulativa: no aplica (sin cabeza MTP ni drafter).
- Idiomas: no disponible.

## Casos de uso

- Inferencia local en equipos con AMD Strix Halo: el paquete esta optimizado para GPUs integradas Strix Halo con el stack Loom, ofreciendo 48,5 tok/s de decodificacion en prompt corto y 46,9 tok/s a 32k de contexto, por encima de llama.cpp ROCm en esas metricas.
- Asistentes conversacionales de contexto largo: con 40.960 tokens por peticion el modelo puede mantener conversaciones multi-turno extensas o procesar documentos largos en una sola llamada, aunque el prefill lento (~250 tok/s) penaliza prompts muy grandes.
- Prototipado de aplicaciones con API OpenAI: al exponer `/v1/chat/completions`, se puede integrar con clientes y SDK existentes cambiando unicamente la URL base, sin reescribir la capa de integracion.
- Evaluacion de stacks de inferencia alternativos: el paquete sirve como banco de pruebas para comparar Loom frente a llama.cpp ROCm en el mismo GGUF y el mismo hardware, con metodologia documentada (mediana de 3 sesiones, mismo runner DevLab).
- Investigacion sobre modelos sin censura: la variante "Uncensored-Heretic" permite estudiar comportamientos de modelos sin filtros de rechazo en tareas de generacion abierta, con la advertencia de que no hay documentacion del ajuste.
- Generacion de codigo y texto tecnico en local: un MoE de 35B con 3B activos ofrece un equilibrio entre calidad y coste computacional adecuado para estaciones de trabajo con GPU integrada, siempre que se acepte el coste de prefill.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su redistribucion e integracion en productos comerciales, sujeto a las condiciones del modelo base.

## Benchmarks y rendimiento

La tarjeta del autor publica mediciones de rendimiento del runtime Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` sobre AMD Strix Halo (DevLab Dispatch, limite de 85 W), con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 48,5 | +9 % |
| Decode tok/s, contexto 2k | 47,8 | +10 % |
| Decode tok/s, contexto 32k | 46,9 | +14 % |
| Prefill tok/s, documento 1k | 252,1 | -75 % |
| Prefill tok/s, documento 2k | 253,4 | -76 % |
| Prefill tok/s, documento 8k | 250,7 | -78 % |
| Prefill tok/s, documento 16k | 256,5 | -77 % |
| Prefill tok/s, documento 32k | 256,5 | -76 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplica | no aplica |

Metodologia: mediana de 3 sesiones (4 muestras para decode_2k, 1 muestra para el resto), sin ajuste fino de parametros en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. Medicion del 2026-12-20 en runner X2-LA03-S01-D06. No se publican resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros): "no se han publicado resultados de benchmarks en la informacion disponible".

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_XL de 35B ocupa aproximadamente 18-20 GB en disco, por lo que la inferencia requiere al menos esa cantidad de memoria de GPU o memoria compartida.
- GPU objetivo: AMD Strix Halo (GPU integrada con memoria unificada), segun la tarjeta del autor.
- GPU recomendadas: no se documentan otras; el paquete esta generado contra `ROCm/hrx-system` y no hay evidencia de soporte en NVIDIA u otras plataformas.
- Cabe en GPU consumer: si, en equipos con Strix Halo; no hay datos para RTX 4090 u otras consumer.
- Opciones de despliegue: `loom-serve` (via `hrx-loom` 0.3.0 o compilado desde el commit `85a695125d` de `loom-port`), Lemonade (`lemonade pull ...`), y API OpenAI en `http://127.0.0.1:8080/v1/chat/completions`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: 48,5 tok/s de decode en prompt corto y ~250 tok/s de prefill en Strix Halo a 85 W, segun la tabla anterior.
- Nota de runtime: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavia; es necesario compilar `loom-serve` desde el commit de `loom-port` indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Qwen4-35B-A3B Uncensored-Heretic v3, Loom) | 35B totales / 3B activos | 40.960 tokens | MIT | `.loom` + GGUF | Hugging Face, 240 descargas |
| Checkpoint base `OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF` | 35B totales / 3B activos | no disponible | MIT (segun este paquete) | GGUF | Hugging Face |
| llama.cpp ROCm `b1412` sobre el mismo GGUF | 35B totales / 3B activos | 65.536 tokens (`-c 65536`) | MIT (runtime) | GGUF | GitHub |

La comparativa se limita al mismo modelo en distintos empaquetados y motores, porque no se dispone de informacion sobre otros modelos Qwen4 de 35B-A3B ni sobre alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete es un borrador de runtime: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo; hay que compilar `loom-serve` desde un commit concreto de `loom-port`.
- Prefill muy lento: entre un 75 % y un 78 % por debajo de llama.cpp ROCm en documentos de 1k a 32k tokens, lo que penaliza cargas con prompts largos.
- Concurrencia limitada a 1 peticion simultanea en el preset publicado.
- Maximo de 4096 tokens de salida por defecto.
- Entrada de imagen no soportada por Loom aunque el modelo original la tenga.
- Tool calling, razonamiento/thinking, effort de razonamiento y muestreo figuran como "no determinado" en la tarjeta del autor.
- Puertas de correccion sin evidencia: `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence" en la tarjeta; no hay verificacion publicada de que la salida coincida con la referencia de llama.cpp.
- La variante "Uncensored-Heretic" implica ausencia de filtros de rechazo; en produccion puede generar contenido inapropiado o no alineado con politicas de uso, y no hay documentacion del ajuste realizado.
- No hay datos de sesgos, idiomas soportados ni evaluaciones de calidad del modelo.
- La licencia MIT del paquete cubre el empaquetado; las condiciones del checkpoint base y del modelo Qwen4 original deben verificarse por separado.
- El modelo solo esta validado en AMD Strix Halo con ROCm; no hay evidencia de funcionamiento en otras GPUs.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/OS-Software-Qwen4-35B-A3B-Uncensored-Heretic-v3-loom
- Modelo base: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF
- Repositorio `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Generador `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50623504501
- `info.json` del paquete: https://huggingface.co/loom-draft/OS-Software-Qwen4-35B-A3B-Uncensored-Heretic-v3-loom/blob/main/info.json

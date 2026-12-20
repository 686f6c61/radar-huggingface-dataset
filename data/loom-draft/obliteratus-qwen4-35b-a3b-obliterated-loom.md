# loom-draft/OBLITERATUS-Qwen4-35B-A3B-OBLITERATED-loom

## Resumen

OBLITERATUS-Qwen4-35B-A3B-OBLITERATED-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `OBLITERATUS/Qwen4-35B-A3B-OBLITERATED`, en cuantizacion Q4_K_M. Lo publica el usuario `loom-draft` y su proposito no es entrenar un modelo nuevo, sino portar un GGUF existente al runtime Loom de ROCm (hrx-system) para ejecutarlo sobre GPU AMD, en concreto en plataformas Strix Halo.

El modelo subyacente pertenece a la familia Qwen4-35B-A3B, una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la nomenclatura del identificador. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), ventana de contexto de 40.960 tokens por peticion y un maximo de 4.096 tokens de salida, con una sola peticion concurrente.

Su relevancia es fundamentalmente de infraestructura: demuestra la ejecucion de un MoE de 35B en cuantizacion Q4_K_M sobre Strix Halo con un rendimiento de decodificacion de 55,8 a 57,1 tokens/s, entre un 5 % y un 14 % por encima de llama.cpp ROCm en esas mismas pruebas. No obstante, el propio autor lo marca como runtime en borrador (draft), no servible todavia con hrx-loom 0.3.0 ni con Lemonade, y sin evidencias de validacion de correctitud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de la familia Qwen4; detalles internos no disponibles |
| Parametros totales | 35B (segun el identificador del modelo) |
| Parametros activos | 3B (segun el identificador del modelo) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado en programas `.loom` y `model.json` |
| Modelo base | OBLITERATUS/Qwen4-35B-A3B-OBLITERATED |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Descargas | 171 |
| Likes | 0 |
| Fecha de creacion | 2026-12-17 |
| Ultima actualizacion | 2026-12-20 |

## Arquitectura y entrenamiento

El paquete no modifica el checkpoint original: toma el archivo `gguf/Qwen4-35B-A3B-OBLITERATED-Q4_K_M.gguf` del repositorio `OBLITERATUS/Qwen4-35B-A3B-OBLITERATED` y lo compila a programas Loom mediante la herramienta `loom-port` (commit `85a695125d`), construida contra `ROCm/hrx-system` (commit `cffb8e5e85`) con backports de runtime propios. La generacion se realizo sin LLM en el bucle, es decir, de forma puramente automatica a partir del GGUF.

La arquitectura subyacente es de mezcla de expertos con 35B parametros totales y 3B activos, lo que explica la velocidad de decodificacion obtenida en hardware integrado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base; tampoco se documentan innovaciones tecnicas del checkpoint original en la informacion disponible. El paquete Loom tampoco incorpora cabeza MTP ni drafter, por lo que la decodificacion especulativa queda marcada como no aplicable.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por respuesta (preset `max_tokens`).
- Tool calling: no determinado.
- Razonamiento / modo thinking: no determinado (no se confirma soporte de etiquetas think).
- Decodificacion especulativa: no aplicable (sin cabeza MTP ni drafter publicado para este modelo exacto).
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la admite.
- Entrada o salida de audio: no aplicable.
- Muestreo: no determinado.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Inferencia local en GPU AMD Strix Halo: el paquete esta optimizado para ejecutarse en equipos con memoria unificada mediante `loom-serve` o Lemonade, ofreciendo 55,8-57,1 tokens/s de decodificacion en un modelo de 35B en Q4_K_M, lo que lo hace viable en hardware integrado de gama alta.
- Asistentes conversacionales de contexto largo: con 40.960 tokens por peticion se pueden mantener conversaciones multi-turno o procesar documentos extensos en una sola llamada, aunque limitado a una peticion concurrente.
- Evaluacion de runtimes alternativos a llama.cpp: util para ingenieros que comparan el rendimiento de Loom frente a llama.cpp ROCm en el mismo GGUF y el mismo hardware, con datos de decodificacion y prefill ya publicados.
- Prototipado de servicios compatibles con OpenAI: al exponer `/v1/chat/completions`, se puede integrar en clientes y frameworks existentes sin adaptadores propios, siempre que se acepte la limitacion de una sola peticion concurrente.
- Procesamiento por lotes de documentos de hasta 32k tokens: el prefill medido es estable (162-165 tokens/s entre 1k y 32k), lo que permite procesar documentos largos de forma predecible, aunque el prefill es un 84-86 % mas lento que llama.cpp.
- Entornos de investigacion con licencia permisiva: la licencia MIT del paquete facilita su uso y modificacion en proyectos academicos o internos, siempre que se asuma que el runtime esta en estado de borrador.

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo con limite de potencia de 85 W, comparado con llama.cpp ROCm `llamacpp-rocm/b1412` sobre el mismo GGUF y los mismos prompts (mediana de 3 sesiones, medida el 2026-12-20):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 57,1 | +5 % |
| Decode tok/s, contexto 2k | 55,8 | +5 % |
| Decode tok/s, contexto 32k | 56,1 | +14 % |
| Prefill tok/s, documento 1k | 165,4 | -84 % |
| Prefill tok/s, documento 2k | 164,4 | -85 % |
| Prefill tok/s, documento 8k | 163,8 | -86 % |
| Prefill tok/s, documento 16k | 163,0 | -85 % |
| Prefill tok/s, documento 32k | 162,1 | -85 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Configuracion de llama.cpp: `-ngl 99 -cram 0 -c 65536 -np 1`. Loom se sirvio con espera activa (`completion_spin_ns=4294967295`). Un margen dentro de +-3 % se considera empate. El roofline no se calculo.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de 35B, lo que situa los pesos en torno a 20 GB, aunque el dato exacto no se proporciona.
- GPU objetivo: AMD Strix Halo (medido en runners DevLab Dispatch, dispositivo X2-LA03-S01-D08).
- Compatibilidad con GPU consumer: el paquete esta orientado a GPU AMD con ROCm; no se documenta soporte para NVIDIA ni para GPUs consumer discretas.
- Opciones de despliegue: `loom-serve` (hrx-loom) y Lemonade. Importante: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: decodificacion de 55,8-57,1 tokens/s y prefill de 162,1-165,4 tokens/s en Strix Halo a 85 W.
- Comandos de arranque: `loom-fetch huggingface:loom-draft/OBLITERATUS-Qwen4-35B-A3B-OBLITERATED-loom:chat --output=Qwen4-35B-A3B` y `loom-serve --model=Qwen4-35B-A3B '--device=amdgpu://?completion_spin_ns=4294967295' --pool_backing=fixed`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OBLITERATUS-Qwen4-35B-A3B-OBLITERATED-loom (Q4_K_M) | 35B totales / 3B activos | 40.960 tokens | Decode 55,8-57,1 tok/s; prefill 162-165 tok/s en Strix Halo | MIT | Paquete Loom en HF; runtime en borrador |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED (GGUF original) | 35B totales / 3B activos | no disponible | Referencia de llama.cpp en las pruebas del paquete | no disponible en la informacion | GGUF en HF |
| llama.cpp ROCm `b1412` sirviendo el mismo GGUF | 35B totales / 3B activos | 65.536 tokens configurados (`-c 65536`) | Decode ~5-14 % inferior; prefill ~84-86 % superior | MIT (llama.cpp) | Disponible y estable |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con loom-port `85a695125d` y no pueden servirse con hrx-loom 0.3.0 ni con Lemonade; requieren compilar `loom-serve` desde ese commit.
- Sin evidencias de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence"; no hay validacion frente a la referencia de llama.cpp ni comparacion de log-probs.
- Rendimiento de prefill muy inferior a llama.cpp (entre un 84 % y un 86 % mas lento), lo que penaliza cargas con prompts largos.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de produccion con trafico paralelo.
- Tool calling, modo razonamiento y muestreo no determinados; no se debe asumir su funcionamiento en produccion.
- Entrada de imagen no soportada por Loom, pese a que el modelo original la admite.
- Decodificacion especulativa no aplicable (sin cabeza MTP ni drafter publicado para este modelo exacto).
- Idiomas soportados no documentados; no hay garantia de cobertura multilingue.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de calidad, sesgo o seguridad del modelo base en la informacion disponible.
- Licencia MIT del paquete, pero la licencia y condiciones del modelo base `OBLITERATUS/Qwen4-35B-A3B-OBLITERATED` no se detallan; conviene verificarlas antes de uso comercial.
- Medido unicamente en Strix Halo a 85 W; el rendimiento en otro hardware AMD no esta verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/OBLITERATUS-Qwen4-35B-A3B-OBLITERATED-loom
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmarks (DevLab Dispatch run 50618649403): https://github.com/loom-fun/loom-port/actions/runs/50618649403

# loom-draft/LiquidAI-LFM2.5-VL-450M-loom

## Resumen

LiquidAI-LFM2.5-VL-450M-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `LiquidAI/LFM2.5-VL-450M-GGUF`, en concreto la cuantizacion `LFM2.5-VL-450M-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (sin LLM en el bucle), a partir del ecosistema Loom de ROCm/hrx-system, orientado a GPUs AMD Strix Halo.

El modelo subyacente pertenece a la familia LFM2.5-VL de LiquidAI, con 450 millones de parametros y capacidad de vision en su version original. Esta ficha describe el paquete Loom, que expone el modelo mediante una API compatible con OpenAI (`/v1/chat/completions`) y anade un benchmark de rendimiento frente a llama.cpp ROCm en hardware Strix Halo.

Es relevante ahora porque demuestra una via alternativa de inferencia para modelos pequenos en GPUs AMD integradas de gran ancho de banda, con cifras de decodificacion competitivas frente a llama.cpp (570,5 tok/s en prompt corto, +8 % respecto al mejor llama.cpp) aunque con un prefill notablemente mas lento en documentos largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI LFM2.5-VL; el paquete Loom no detalla la arquitectura interna) |
| Parametros totales | 450M (segun el nombre del checkpoint) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineacion del modelo base en la informacion proporcionada. El paquete Loom no modifica el checkpoint GGUF: genera programas `.loom` y una tarjeta `model.json` a partir de `LFM2.5-VL-450M-Q4_K_M.gguf` mediante `loom-port` (commit `85a695125d`), compilado contra ROCm/hrx-system (`cffb8e5e85`) con backports de runtime.

El runtime Loom ejecuta el modelo con espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`). Se trata de un runtime en estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servirlo, y es necesario compilar `loom-serve` desde el mismo commit de `loom-port`.

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Maximo de 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: no determinado.
- Razonamiento / modo thinking: no determinado.
- Entrada de imagen: no soportada por Loom (el modelo original si la tiene).
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable (sin cabeza MTP en el GGUF ni drafter publicado para este modelo).
- Muestreo: no determinado.

## Casos de uso

- Prototipado de inferencia en GPUs AMD Strix Halo: el paquete permite servir el modelo con `loom-serve` y una API OpenAI, adecuado para experimentar con runtimes alternativos a llama.cpp en hardware integrado AMD.
- Generacion de texto de baja latencia en local: con 570,5 tok/s de decodificacion en prompt corto, es util para asistentes conversacionales locales con respuestas cortas.
- Procesamiento de documentos de hasta 32k tokens en una sola peticion: el contexto de 40.960 tokens permite resumir o consultar documentos largos, aunque el prefill decrece fuertemente con la longitud (744,2 tok/s a 32k).
- Integracion en pipelines con cliente OpenAI: al exponer `/v1/chat/completions`, se puede conectar a librerias y frameworks que hablan el protocolo OpenAI sin adaptadores especificos.
- Evaluacion comparativa de runtimes: el paquete incluye metodologia y resultados frente a llama.cpp ROCm, util para equipos que comparan motores de inferencia en el mismo hardware.
- Despliegue experimental en Lemonade: se puede extraer con `lemonade pull loom-draft/LiquidAI-LFM2.5-VL-450M-loom`, aunque el runtime Loom aun no esta soportado por la version publicada.
- Entorno de pruebas para kernels generados: util para validar la generacion automatica de kernels de `loom-port` frente a implementaciones de referencia.

## Benchmarks y rendimiento

Resultados publicados en la model card (AMD Strix Halo, limite de 85 W, frente a llama.cpp ROCm `b1412` con el mismo GGUF y los mismos prompts):

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 570,5 | +8 % | no disponible |
| Decode tok/s, contexto 2k | 484,8 | +0 % | no disponible |
| Decode tok/s, contexto 32k | 239,3 | -2 % | no disponible |
| Prefill tok/s, documento 1k | 15.150,4 | -34 % | no disponible |
| Prefill tok/s, documento 2k | 10.718,6 | -55 % | no disponible |
| Prefill tok/s, documento 8k | 3.587,6 | -84 % | no disponible |
| Prefill tok/s, documento 16k | 1.704,3 | -91 % | no disponible |
| Prefill tok/s, documento 32k | 744,2 | -94 % | no disponible |
| 4 streams, decode agregado | no medido | no medido | no disponible |
| Decodificacion especulativa | no aplicable | no aplicable | no disponible |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es de 450M de parametros en Q4_K_M, por lo que la huella de pesos es pequena (del orden de unos cientos de MB, estimacion no confirmada en la informacion).
- GPU recomendadas: el paquete esta orientado a AMD Strix Halo; los benchmarks se midieron en runners AMD DevLab Dispatch Strix Halo.
- Cabe en GPU consumer: no hay datos especificos para GPUs NVIDIA o AMD de escritorio; el runtime Loom apunta a `amdgpu`.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit de `loom-port` `85a695125d`), Lemonade (`lemonade pull`), y llama.cpp ROCm como referencia comparada.
- Latencia y throughput: decodificacion de 570,5 tok/s en prompt corto y 239,3 tok/s a 32k de contexto; prefill de 15.150,4 tok/s a 1k y 744,2 tok/s a 32k, medidos en Strix Halo a 85 W.
- Estado de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "sin evidencia" en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LiquidAI-LFM2.5-VL-450M-loom (este) | 450M | 40.960 | `.loom` + GGUF Q4_K_M | MIT | Paquete Loom para AMD Strix Halo, runtime en borrador |
| LiquidAI/LFM2.5-VL-450M-GGUF | 450M | no disponible | GGUF | MIT | Checkpoint base sin modificar, con soporte de imagen en el modelo original |
| llama.cpp ROCm (`b1412`) sirviendo el mismo GGUF | 450M | 65.536 (configurado en el benchmark) | GGUF | MIT | Referencia de rendimiento: prefill mas rapido, decode similar o ligeramente inferior |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit indicado.
- Entrada de imagen no soportada por Loom, aunque el modelo original LFM2.5-VL si la tiene.
- Prefill muy inferior a llama.cpp en documentos largos (hasta -94 % a 32k tokens).
- Concurrencia limitada a 1 peticion simultanea.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` no tienen resultados registrados.
- Tool calling, modo thinking y muestreo no determinados.
- Idiomas soportados no disponibles.
- Licencia MIT, pero el uso comercial depende tambien de las condiciones del runtime Loom y del modelo base.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al ser un modelo de 450M, la fiabilidad en tareas complejas es limitada.
- Los benchmarks se midieron en runners que varian entre sesiones y con una metodologia concreta (mediana de 6 sesiones, sin barrido de ajustes).

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/LiquidAI-LFM2.5-VL-450M-loom
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-450M-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50577732059

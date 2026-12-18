# loom-draft/mradermacher-Qwen3.6-35B-A3B-uncensored-heretic-i1-loom

## Resumen

`loom-draft/mradermacher-Qwen3.6-35B-A3B-uncensored-heretic-i1-loom` es un paquete de despliegue en formato Loom (ficheros `.loom` y un `model.json`) para el checkpoint GGUF cuantizado `Qwen3.6-35B-A3B-uncensored-heretic.i1-Q4_K_M.gguf`, derivado a su vez de `mradermacher/Qwen3.6-35B-A3B-uncensored-heretic-i1-GGUF`. El autor del paquete es `loom-draft` y se ha generado con la herramienta `loom-port` (solo el generador, sin LLM en el bucle) contra ROCm/hrx-system. No es un modelo nuevo: es un empaquetado optimizado para el runtime Loom sobre GPU AMD Strix Halo.

El modelo subyacente pertenece a la familia Qwen3.6 con arquitectura MoE de 35B parametros totales y 3B activos (el sufijo A3B), en una variante "uncensored-heretic" que elimina o relaja las capas de rechazo del modelo original. El paquete declara una ventana de contexto de 40.960 tokens por peticion, un maximo de 4.096 tokens de salida y concurrencia de una sola peticion.

Su relevancia es fundamentalmente de infraestructura: demuestra la ejecucion de un MoE de 35B en un APU AMD Strix Halo con rendimiento comparable (y en prefill superior) a llama.cpp ROCm, lo que interesa a quien quiera servir modelos grandes en hardware de consumo sin GPU dedicada de gran VRAM. Es un paquete en estado de borrador (draft runtime) y con validacion de correctitud incompleta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen3.6; detalles internos no disponibles) |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (segun sufijo A3B) |
| Longitud de contexto | 40.960 tokens por peticion (preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF i1) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado en formato Loom (`.loom` + `model.json`); repo de 0,1 GB |
| Modelo base | mradermacher/Qwen3.6-35B-A3B-uncensored-heretic-i1-GGUF |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) de la familia Qwen3.6, con 35B parametros totales y aproximadamente 3B activos por token, lo que permite un coste de inferencia cercano al de un modelo de 3B pese a la capacidad de almacenamiento de un 35B. La variante "uncensored-heretic" es un ajuste fino que retira las capas de rechazo del checkpoint original; los detalles de ese ajuste (datos, metodo, si hubo DPO o RLHF) no estan disponibles en la informacion proporcionada.

El paquete Loom no modifica los pesos: sirve el mismo GGUF `Q4_K_M` mediante kernels generados por `loom-port` para el backend ROCm/hrx-system. Las innovaciones relevantes son de runtime: espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`), pool de memoria fijo (`--pool_backing=fixed`) y un preset de servido con contexto, concurrencia y maximo de salida predefinidos. No hay cabecera MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no esta disponible.

## Capacidades

- Generacion de texto conversacional en formato chat, servida mediante API compatible con OpenAI.
- Razonamiento y modo "thinking": estado no determinado en la ficha del paquete; el modelo base Qwen3.6 suele incluir etiquetas think, pero no hay confirmacion en este empaquetado.
- Tool calling / function calling: no determinado.
- Soporte de agentes y razonamiento multi-paso: no determinado; limitado por concurrencia de una peticion y maximo de 4.096 tokens de salida.
- Capacidades multilingues: no disponible (idiomas no declarados en el repo).
- Vision: el modelo original tiene entrada de imagen, pero Loom no la soporta en este paquete.
- Audio: no aplicable.
- Muestreo: no determinado.
- Contexto largo: hasta 40.960 tokens por peticion, con prefill medido hasta 32k documentos.

## Casos de uso

- Servicio local de chat en AMD Strix Halo: desplegar el paquete con `loom-serve` o Lemonade permite exponer un endpoint OpenAI en un APU con memoria unificada, sin GPU dedicada de gran VRAM, con 71,7 tok/s de decodificacion en prompt corto.
- Procesado de documentos largos: con 40.960 tokens de contexto y un prefill de 1.179,7 tok/s a 32k, el modelo es adecuado para resumir o extraer informacion de contratos, informes o expedientes que no caben en modelos de contexto corto.
- Analisis de codigo en repositorios medianos: el contexto de 40k permite cargar varios ficheros y hacer preguntas cruzadas; el MoE de 3B activos mantiene la latencia baja frente a un denso de 35B.
- Prototipado de asistentes sin filtros de rechazo: la variante "uncensored-heretic" esta pensada para investigacion sobre comportamiento de modelos y evaluacion de sesgos, no para atencion al cliente en produccion.
- Benchmarking de runtimes: el paquete incluye metodologia y resultados frente a llama.cpp ROCm, util para comparar motores de inferencia en el mismo hardware y con el mismo GGUF.
- Inferencia por lotes de una sola peticion: con concurrencia de 1 y maximo de 4.096 tokens de salida, encaja en tareas secuenciales de generacion (redaccion, resumen, traduccion) mas que en servidores de alta concurrencia.
- Evaluacion de cuantizacion Q4_K_M: permite medir la perdida de calidad de la cuantizacion i1 en un MoE de 35B frente al checkpoint sin cuantizar, siempre que se complete la validacion de correctitud pendiente.

## Benchmarks y rendimiento

Rendimiento del runtime Loom frente a llama.cpp ROCm `b1411` en AMD DevLab Dispatch Strix Halo a 85 W, mismo GGUF y mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 71,7 | +0 % |
| Decode tok/s, contexto 2k | 69,3 | -1 % |
| Decode tok/s, contexto 32k | 50,7 | -12 % |
| Prefill tok/s, documento 1k | 1.427,3 | +9 % |
| Prefill tok/s, documento 2k | 1.669,9 | +20 % |
| Prefill tok/s, documento 8k | 1.705,7 | +19 % |
| Prefill tok/s, documento 16k | 1.462,2 | +11 % |
| Prefill tok/s, documento 32k | 1.179,7 | +3 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

Metodologia: mediana de 3 sesiones, sin ajuste fino de parametros en ninguno de los dos motores, llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`, medicion del 2026-12-18 en runner X2-LA03-S03-D02. Un margen dentro de +-3 % se considera empate. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma explicita; el repo pesa 0,1 GB porque solo contiene los programas `.loom` y el `model.json`, no los pesos. El GGUF Q4_K_M de un MoE de 35B ronda decenas de GB, pero la cifra exacta no aparece en la informacion proporcionada.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), medido en runners DevLab Dispatch a 85 W.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete esta generado para ROCm/hrx-system y no se declara soporte para CUDA.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit `c78994a957` de loom-port), Lemonade (`lemonade pull`), y `loom-fetch` para descargar el paquete. llama.cpp se usa solo como referencia de comparacion, no como motor del paquete.
- Latencia y throughput: 71,7 tok/s de decode en prompt corto, 50,7 tok/s a 32k de contexto, prefill de 1.705,7 tok/s en documentos de 8k.
- Nota de estado: runtime en borrador; la version publicada de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia y requieren compilar `loom-serve` desde el commit indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.6-35B-A3B-uncensored-heretic-i1 (GGUF, mradermacher) | 35B totales / 3B activos | no disponible | MIT (segun este repo) | GGUF para llama.cpp y otros motores |
| Este paquete Loom | 35B totales / 3B activos | 40.960 tokens | MIT | Solo runtime Loom en AMD Strix Halo |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de calidad para comparar el modelo con alternativas de su misma clase; la unica comparacion publicada es de rendimiento del runtime frente a llama.cpp con el mismo GGUF.

## Limitaciones y advertencias

- Paquete en estado de borrador: los programas provienen de un commit concreto de `loom-port` y no funcionan con hrx-loom 0.3.0 ni con Lemonade sin compilar `loom-serve` desde ese commit.
- Validacion de correctitud incompleta: las puertas `kernel_tests`, `golden` y `compare` figuran como "sin evidencia"; no hay garantia de que la salida coincida token a token con la referencia de llama.cpp.
- Variante "uncensored-heretic": el ajuste elimina o relaja los rechazos del modelo original, lo que aumenta el riesgo de contenido inapropiado, dano y alucinacion en dominios sensibles; no es recomendable para atencion al cliente ni para produccion orientada al publico.
- Concurrencia de una sola peticion y maximo de 4.096 tokens de salida: limita el uso en servidores con varios usuarios simultaneos.
- Sin vision en Loom: aunque el modelo original admite imagenes, este paquete no las soporta.
- Sin decodificacion especulativa: no hay cabecera MTP en el GGUF ni drafter publicado, por lo que no se puede acelerar la decodificacion por esa via.
- Idiomas no declarados: no hay confirmacion de cobertura multilingue en este empaquetado.
- Rendimiento en contexto largo inferior a llama.cpp: -12 % en decode a 32k, aunque el prefill es superior.
- Hardware restringido: disenado y medido para AMD Strix Halo; el comportamiento en otras GPU AMD o NVIDIA no esta documentado.
- Licencia MIT declarada en el repo, pero el modelo base y el ajuste "heretic" pueden tener condiciones adicionales no reflejadas aqui; conviene verificar antes de uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen3.6-35B-A3B-uncensored-heretic-i1-loom
- Modelo base GGUF: https://huggingface.co/mradermacher/Qwen3.6-35B-A3B-uncensored-heretic-i1-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50204551112
- Fichero de metricas: `info.json` dentro del repositorio

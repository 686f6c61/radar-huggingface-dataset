# loom-draft/bartowski-Qwen_Qwen3.5-4B-loom

## Resumen

`loom-draft/bartowski-Qwen_Qwen3.5-4B-loom` es un paquete de despliegue en formato Loom (`.loom` y un `model.json`) generado a partir del checkpoint GGUF sin modificar `bartowski/Qwen_Qwen3.5-4B-GGUF`, en su variante `Qwen_Qwen3.5-4B-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y no es un modelo nuevo ni un fine-tune: es una portabilidad del GGUF de Qwen3.5-4B al runtime Loom de ROCm (`hrx-system`), pensada para ejecutarse en GPU AMD Strix Halo (APUs con memoria unificada).

El artefacto se genera con la herramienta `loom-port` (commit `c78994a957`), sin intervencion de un LLM en el bucle, y expone una API compatible con OpenAI (`/v1/chat/completions`) a traves de `loom-serve` o de Lemonade. Su interes practico es que permite servir un modelo de 4B en hardware AMD con un rendimiento de prefill notablemente superior a llama.cpp ROCm (hasta +55 % en documentos de 1k tokens), a costa de un decode algo inferior (-18 % a -23 %).

El modelo subyacente, Qwen3.5-4B, es un transformer denso de ~4.000 millones de parametros de la familia Qwen, con licencia MIT. El paquete Loom tiene un estado de validacion incompleto (las puertas de correctitud aparecen sin evidencia) y depende de un runtime en estado de borrador, por lo que no es apto para produccion sin verificacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.5-4B); empaquetado como programa Loom sobre GGUF |
| Parametros totales | ~4B (segun denominacion del modelo base; cifra exacta no disponible) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); el GGUF base soporta mas, no disponible en la informacion |
| Tipos de cuantizacion | Q4_K_M (unica variante empaquetada en este repo) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (`Qwen_Qwen3.5-4B-Q4_K_M.gguf`) empaquetado como programas `.loom` + `model.json` |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Backend | ROCm / hrx-loom (AMD), con `loom-serve` o Lemonade |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-4B, un transformer denso de la familia Qwen con aproximadamente 4.000 millones de parametros. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas del modelo base (atencion lineal, decodificacion especulativa, modo de razonamiento, etc.) en los materiales disponibles.

El paquete Loom en si no reentrena nada: toma el GGUF Q4_K_M de bartowski y genera programas `.loom` y una tarjeta `model.json` mediante `loom-port`, una herramienta de generacion de codigo sin LLM en el bucle. El runtime Loom de ROCm compila kernels especificos para el dispositivo AMD y sirve el modelo con un pool de memoria fijo (`--pool_backing=fixed`) y espera activa de finalizacion de GPU (`completion_spin_ns=4294967295`). La decodificacion especulativa no esta disponible: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida maxima de 4.096 tokens por respuesta (limite del preset).
- Tool calling / function calling: no determinado en la informacion disponible.
- Razonamiento / modo thinking: no determinado en la informacion disponible.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada y salida de audio: no aplica.
- Concurrencia: 1 peticion simultanea (sin batching paralelo).
- Multilingue: no disponible (no se documentan idiomas soportados).

## Casos de uso

- Inferencia local en APU AMD Strix Halo: el paquete esta optimizado para GPUs con memoria unificada de AMD; permite servir un modelo de 4B en equipos con 85 W de limite de potencia con un prefill de 2.457 tokens/s en documentos de 8k, adecuado para asistentes locales sin GPU dedicada.
- Procesamiento de documentos largos: con 40.960 tokens de contexto y un prefill de 1.675 tokens/s a 32k, el modelo puede resumir o extraer informacion de contratos, informes o articulos extensos en una sola pasada.
- Chat multi-turno local: la API compatible con OpenAI permite integrarlo en clientes existentes (Lemonade, clientes tipo OpenAI) para conversaciones de asistencia general sin salida a la nube.
- Prototipado de pipelines de IA en ROCm: al exponer `/v1/chat/completions`, se puede usar como sustituto de un endpoint OpenAI en pruebas de integracion y desarrollo de aplicaciones sobre hardware AMD.
- Evaluacion comparativa de runtimes: el paquete incluye mediciones frente a llama.cpp ROCm, por lo que sirve como banco de pruebas para comparar motores de inferencia en el mismo GGUF y el mismo hardware.
- Generacion de codigo y tareas tecnicas basicas: el modelo base Qwen3.5-4B es un modelo generalista de 4B apto para autocompletado, explicacion de fragmentos y generacion de scripts, siempre que se valide la calidad porque las puertas de correctitud del paquete no tienen evidencia.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S02-D03, limite de 85 W, Linux, 2026-12-17), comparado con llama.cpp ROCm `llamacpp-rocm/b1410` sobre el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 49,9 | -23 % |
| Decode tok/s, contexto 2k | 48,7 | -22 % |
| Decode tok/s, contexto 32k | 38,7 | -18 % |
| Prefill tok/s, documento 1k | 2.648,5 | +55 % |
| Prefill tok/s, documento 2k | 2.587,7 | +44 % |
| Prefill tok/s, documento 8k | 2.457,5 | +33 % |
| Prefill tok/s, documento 16k | 2.093,7 | +23 % |
| Prefill tok/s, documento 32k | 1.675,8 | +14 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplica | no aplica |

Metodologia: mediana de 3 sesiones (cada sesion, mediana de sus muestras; 4 muestras para decode_2k y 1 muestra para el resto). Loom sirve el preset incluido en el paquete; llama.cpp usa `-ngl 99 -cram 0 -c 65536 -np 1`. Los margenes dentro de +-3 % se consideran empate. El techo roofline no se calculo.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de 4B ocupa del orden de 2,5-3 GB de pesos, mas overhead de contexto. El paquete esta pensado para memoria unificada de Strix Halo.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), medido en runners AMD DevLab Dispatch a 85 W.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el runtime es ROCm/hrx-loom y no se documenta soporte para CUDA.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit `c78994a957` de loom-port) y Lemonade (`lemonade pull loom-draft/bartowski-Qwen_Qwen3.5-4B-loom`). No se documenta soporte en vLLM, Ollama ni TGI.
- Latencia y throughput: decode de 38,7-49,9 tok/s y prefill de 1.675-2.648 tok/s segun longitud de contexto, en Strix Halo a 85 W.
- Nota de runtime: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hace falta compilar `loom-serve` desde el commit de loom-port indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B (GGUF bartowski, Q4_K_M) | ~4B | no disponible | MIT | Hugging Face | Modelo base de este paquete; se sirve con llama.cpp, Ollama, etc. |
| Qwen3.5-4B-loom (este paquete) | ~4B | 40.960 tokens (preset) | MIT | Hugging Face | Mismo GGUF empaquetado para Loom/ROCm; prefill hasta +55 % vs llama.cpp, decode -18 % a -23 % |
| Alternativas de 4B de otras familias | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa relevante es frente al mismo modelo servido con llama.cpp ROCm: Loom gana en prefill (procesamiento de prompts largos) y pierde en decode (generacion token a token). Frente a otros modelos de 4B no hay datos en la informacion disponible.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con loom-port `c78994a957` contra hrx-system `4804a0259e`; hrx-loom 0.3.0 y Lemonade publicados no los sirven todavia. Requiere compilar `loom-serve` desde ese commit.
- Correctitud sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence". No hay verificacion publicada de que la salida coincida con la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de servidor con varios usuarios.
- Sin decodificacion especulativa (no hay cabeza MTP en el GGUF ni drafter publicado).
- Sin soporte de imagen en Loom, aunque el modelo upstream la soporta.
- Tool calling y modo de razonamiento sin determinar; no asumir su funcionamiento en produccion.
- Contexto efectivo limitado a 40.960 tokens por el preset, y salida maxima de 4.096 tokens.
- Rendimiento medido solo en Strix Halo a 85 W; no hay datos para otras GPUs.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; son los propios de un modelo de 4B cuantizado a Q4_K_M.
- Licencia MIT: permite uso comercial, pero el estado de borrador del runtime y la falta de validacion desaconsejan produccion sin pruebas propias.
- El repo aparece con 0,0 GB de tamano en los metadatos, lo que puede indicar que los pesos no estan subidos o que el dato es incorrecto; conviene verificar antes de descargar.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen_Qwen3.5-4B-loom
- Modelo base GGUF: https://huggingface.co/bartowski/Qwen_Qwen3.5-4B-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime ROCm hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50038864411

Nota: los resultados de busqueda web devueltos corresponden a Loom (herramienta de grabacion de video) y Loom (marca de ropa), sin relacion con este paquete; se han descartado.

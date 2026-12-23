# loom-draft/mradermacher-B1-9B-loom

## Resumen

`loom-draft/mradermacher-B1-9B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `mradermacher/B1-9B-GGUF`, en concreto la cuantizacion `B1-9B.Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y se ha producido con la herramienta `loom-port` (solo el generador, sin LLM en el bucle) contra la revision `85a695125d` de ROCm/hrx-system, orientado a GPUs AMD Strix Halo.

El modelo subyacente es B1-9B, un modelo de 9.000 millones de parametros aproximadamente, en su variante cuantizada Q4_K_M. La relevancia de este repositorio no esta en el modelo en si (que es un checkpoint de terceros) sino en el runtime: ofrece una via de ejecucion alternativa a llama.cpp en hardware AMD, con mejoras medidas de prefill de hasta el +59 % en documentos de 1k tokens y paridad en decodificacion.

Se trata de un paquete en estado de borrador (draft runtime): requiere compilar `loom-serve` desde el mismo commit de `loom-port`, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo. El repo ocupa 0.0 GB segun Hugging Face, lo que sugiere que el peso real del GGUF no esta alojado aqui.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base B1-9B; arquitectura no detallada en la informacion proporcionada) |
| Parametros totales | ~9B (segun el nombre del modelo; cifra exacta no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado en programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo B1-9B ni sobre su proceso de entrenamiento (datos, numero de tokens, RLHF/DPO) en la informacion proporcionada. El paquete Loom no modifica el checkpoint: toma el GGUF `B1-9B.Q4_K_M.gguf` de `mradermacher/B1-9B-GGUF` y genera programas `.loom` especificos para el runtime hrx-loom.

La innovacion tecnica destacable es el propio runtime: `loom-port` compila kernels y programas de ejecucion para AMD Strix Halo, con soporte de espera activa en completaciones de GPU (`completion_spin_ns=4294967295`) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`). La model card reporta que el paquete no tiene cabezal MTP en el GGUF ni drafter publicado, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: no determinado segun la model card.
- Razonamiento / modo thinking: no determinado segun la model card.
- Entrada de imagen: no soportada por Loom (el modelo upstream si la tiene, segun la model card).
- Entrada/salida de audio: no aplica.
- Sampling: no determinado.
- Decodificacion especulativa: no aplica (sin drafter ni cabezal MTP).

## Casos de uso

- Inferencia local en GPUs AMD Strix Halo: el paquete esta disenado para ejecutarse en hardware AMD con ROCm, ofreciendo una alternativa a llama.cpp en ese ecosistema.
- Procesamiento de documentos largos: con 40.960 tokens de contexto y un prefill de hasta 1.645 tok/s en documentos de 2k tokens (+53 % frente a llama.cpp), es adecuado para resumir o analizar documentos extensos en local.
- Chat conversacional de un solo usuario: la concurrencia de 1 peticion y la decodificacion de ~39 tok/s lo orientan a asistentes interactivos individuales, no a servidores multiusuario.
- Evaluacion de runtimes alternativos: util para desarrolladores que comparan el rendimiento de Loom frente a llama.cpp ROCm en el mismo GGUF y las mismas condiciones.
- Prototipado de pipelines con API OpenAI-compatible: el endpoint `/v1/chat/completions` permite integrar el modelo en codigo existente sin cambiar el cliente.
- Experimentacion con cuantizacion Q4_K_M en hardware de consumo: el tamano de ~9B en Q4_K_M permite ejecutar el modelo en GPUs con memoria moderada.
- Desarrollo de herramientas del ecosistema Loom: el paquete sirve como ejemplo de referencia para generar y servir paquetes `.loom` con `loom-port`.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (limite de 85 W), comparado con llama.cpp ROCm `llamacpp-rocm/b1412`:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 39,8 | +1 % |
| Decode tok/s, contexto 2k | 38,8 | +0 % |
| Decode tok/s, contexto 32k | 32,5 | -1 % |
| Prefill tok/s, documento 1k | 1.633,7 | +59 % |
| Prefill tok/s, documento 2k | 1.645,1 | +53 % |
| Prefill tok/s, documento 8k | 1.548,2 | +44 % |
| Prefill tok/s, documento 16k | 1.369,1 | +32 % |
| Prefill tok/s, documento 32k | 1.053,2 | +11 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplica | no aplica |

Metodologia resumida: mismo GGUF, mismo runner y mismos prompts; Loom con espera activa; medianas de 3 sesiones; sin ajuste fino de parametros en ninguno de los dos motores; argumentos de llama.cpp `-ngl 99 -cram 0 -c 65536 -np 1`. Un margen dentro de +-3 % se considera empate. Roofline no calculado.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un modelo de ~9B en Q4_K_M suele requerir del orden de 5-6 GB de pesos, pero la informacion proporcionada no lo confirma.
- GPU objetivo: AMD Strix Halo (medido en runners AMD DevLab Dispatch, X2-LA03-S01-D06).
- Compatibilidad con GPU de consumo: no disponible (el paquete esta orientado a AMD Strix Halo via ROCm; no se mencionan otras GPUs).
- Despliegue: `loom-serve` (requiere build desde el commit `85a695125d` de `loom-port`) o Lemonade (`lemonade pull loom-draft/mradermacher-B1-9B-loom`), con la advertencia de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servir el paquete.
- Latencia y throughput: decode de ~39 tok/s en prompt corto y prefill de ~1.634 tok/s en documentos de 1k tokens en Strix Halo a 85 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/mradermacher-B1-9B-loom | ~9B (Q4_K_M) | 40.960 tokens | decode ~39 tok/s, prefill ~1.634 tok/s en Strix Halo | MIT | Hugging Face (paquete Loom, draft) |
| mradermacher/B1-9B-GGUF | ~9B (GGUF) | no disponible | no disponible | no disponible | Hugging Face (checkpoint base) |
| llama.cpp ROCm (motor, mismo GGUF) | ~9B (Q4_K_M) | 65.536 tokens configurados | decode ~39 tok/s, prefill hasta -59 % frente a Loom | MIT (llama.cpp) | GitHub |

La comparativa con otros modelos de 9B (por ejemplo, familias Llama, Qwen o Gemma) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de borrador: el paquete requiere compilar `loom-serve` desde un commit concreto de `loom-port`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no lo sirven todavia.
- Correctitud no verificada: los controles `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card, por lo que no hay garantia publicada de que la salida coincida con la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas multiusuario sin replicas.
- Sin soporte de entrada de imagen en Loom, aunque el modelo upstream la tenga.
- Tool calling y modo thinking: no determinados, no asumir su disponibilidad en produccion.
- Sin decodificacion especulativa (no hay drafter ni cabezal MTP en el GGUF).
- Licencia MIT del paquete; la licencia del modelo base no se detalla en la informacion proporcionada y conviene verificarla antes de uso comercial.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles, por lo que no se puede garantizar calidad multilingue.
- El repo ocupa 0.0 GB en Hugging Face, lo que indica que los pesos no estan alojados en este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-B1-9B-loom
- Checkpoint base GGUF: https://huggingface.co/mradermacher/B1-9B-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark en DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50592586105

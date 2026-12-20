# loom-draft/benthecarman-Qwen4-35B-A3B-uncensored-loom

## Resumen

`loom-draft/benthecarman-Qwen4-35B-A3B-uncensored-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por la herramienta `loom-port` a partir del checkpoint GGUF `benthecarman/Qwen4-35B-A3B-uncensored-GGUF`, en su cuantizacion `Q4_K_M`. No es un modelo entrenado desde cero ni un fine-tune nuevo: es un artefacto de empaquetado que traduce los pesos GGUF a un runtime especifico de AMD (ROCm/hrx-system) para GPUs Strix Halo. El modelo subyacente es un Qwen4 de 35.000 millones de parametros totales con arquitectura MoE y 3.000 millones de parametros activos (de ahi el sufijo A3B), en una variante "uncensored" que elimina o relaja las capas de rechazo del modelo original.

Su relevancia es acotada y muy tecnica: interesa a quienes ejecutan modelos MoE grandes en APUs AMD Strix Halo (Ryzen AI Max) y quieren medir el rendimiento del runtime Loom frente a llama.cpp ROCm. La model card reporta ventajas de decodificacion del 9-15 % frente a llama.cpp en ese hardware, pero penalizaciones severas en prefill (hasta un 79 % por debajo). El paquete se publica como borrador ("draft runtime") y no es servible con las versiones estables de hrx-loom ni con Lemonade.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer, segun la nomenclatura Qwen4-35B-A3B; detalles de capas no disponibles |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El modelo subyacente es un Qwen4-35B-A3B, es decir, un transformer con mezcla de expertos en el que solo se activan aproximadamente 3.000 millones de parametros por token, lo que reduce el coste de inferencia frente a un modelo denso de 35B. El checkpoint ha sido modificado por el autor `benthecarman` para producir una variante "uncensored", presumiblemente mediante ablation o reentrenamiento ligero de las capas de rechazo; no se dispone de detalles sobre el dataset, el numero de tokens de entrenamiento, ni si hubo RLHF o DPO en esa modificacion.

El paquete Loom en si no modifica los pesos: `loom-port` (commit `85a695125d`) genera kernels y programas a partir del GGUF sin intervencion de un LLM en el bucle, compilados contra ROCm/hrx-system (`cffb8e5e85`) con backports de runtime. No hay decodificacion especulativa habilitada: el GGUF no incluye cabeza MTP y no existe drafter publicado para este modelo exacto. El preset fija `max_tokens` a 4.096 y admite una sola peticion concurrente.

## Capacidades

- Generacion de texto y conversacion multi-turno via API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento y codigo: capacidades heredadas del Qwen4-35B-A3B base, aunque no verificadas en este paquete (el estado de "reasoning / thinking" figura como "not determined").
- Tool calling / function calling: no determinado en la model card.
- Modo de razonamiento y esfuerzo de razonamiento: no determinado.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplicable.
- Contexto de 40.960 tokens por peticion y 1 peticion concurrente.
- Decodificacion especulativa: no aplicable (sin cabeza MTP ni drafter).

## Casos de uso

- Evaluacion de rendimiento de runtimes en Strix Halo: el paquete sirve para comparar Loom frente a llama.cpp ROCm con el mismo GGUF y los mismos prompts; la model card documenta metricas de decode y prefill en runners AMD DevLab a 85 W.
- Inferencia local de un MoE de 35B en APU AMD: con cuantizacion Q4_K_M y 3B activos, el modelo cabe en la memoria unificada de un Ryzen AI Max y permite generar texto a unos 45 tokens/s en decodificacion.
- Desarrollo de kernels y backends ROCm: los programas `.loom` generados por `loom-port` son utiles como banco de pruebas para validar kernels frente a implementaciones de referencia.
- Prototipado de asistentes conversacionales sin filtros: la variante "uncensored" puede emplearse en entornos de investigacion donde se necesita estudiar el comportamiento del modelo sin capas de rechazo, con las cautelas legales correspondientes.
- Generacion de codigo y texto tecnico en local: el modelo base Qwen4-35B-A3B es adecuado para tareas de codigo, aunque el paquete no verifica tool calling ni modo thinking.
- Benchmarking de prefill en documentos largos: con contexto de hasta 40.960 tokens, permite medir el coste de procesamiento de prompts de 1k a 32k tokens (236-240 tokens/s en Loom).
- Integracion via API OpenAI-like: el endpoint `/v1/chat/completions` facilita conectar el modelo a clientes existentes, siempre que se use `loom-serve` compilado desde el commit indicado.

## Benchmarks y rendimiento

La model card incluye mediciones de rendimiento del runtime Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) en AMD Strix Halo (DevLab Dispatch, 85 W), con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 45,5 | +10 % |
| Decode tok/s, contexto 2k | 44,7 | +9 % |
| Decode tok/s, contexto 32k | 44,5 | +15 % |
| Prefill tok/s, documento 1k | 236,8 | -76 % |
| Prefill tok/s, documento 2k | 238,0 | -77 % |
| Prefill tok/s, documento 8k | 236,4 | -79 % |
| Prefill tok/s, documento 16k | 240,3 | -78 % |
| Prefill tok/s, documento 32k | 240,0 | -77 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence".

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma explicita; con cuantizacion Q4_K_M de un modelo de 35B se situa en torno a 20-22 GB, aunque la model card no lo confirma.
- GPU objetivo: AMD Strix Halo (APU Ryzen AI Max) con memoria unificada; las mediciones se hicieron en runners AMD DevLab Dispatch.
- Compatibilidad con GPU consumer: no disponible; el runtime Loom esta orientado a AMD ROCm y no se documenta soporte para NVIDIA ni para GPUs consumer discretas.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `85a695125d` de `loom-port` con Bazel) o Lemonade (`lemonade pull`), aunque las versiones estables de hrx-loom 0.3.0 y Lemonade aun no sirven estos programas.
- Latencia y throughput: decode de 44,5-45,5 tokens/s y prefill de 236-240 tokens/s en Strix Halo a 85 W, segun la tabla anterior.
- Ajustes recomendados: `completion_spin_ns=4294967295` (espera activa de completions GPU) y `--pool_backing=fixed`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/benthecarman-Qwen4-35B-A3B-uncensored-loom | 35B totales / 3B activos | 40.960 tokens (preset Loom) | Decode 45,5 tok/s en Strix Halo; sin benchmarks de calidad | MIT | Paquete Loom en HF, runtime en borrador |
| benthecarman/Qwen4-35B-A3B-uncensored-GGUF | 35B totales / 3B activos | no disponible | No medido en la informacion | MIT (heredada) | GGUF en HF |
| Qwen4-35B-A3B (modelo base, no uncensored) | 35B totales / 3B activos | no disponible | No disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de calidad ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de `loom-port` `85a695125d` y no funcionan con hrx-loom 0.3.0 ni con Lemonade; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que no hay garantia de que la salida coincida con la referencia de llama.cpp.
- Penalizacion de prefill: entre un 76 % y un 79 % por debajo de llama.cpp en procesamiento de prompts, lo que limita su uso con documentos largos.
- Variante "uncensored": la eliminacion de capas de rechazo incrementa el riesgo de generar contenido danino o inapropiado; requiere filtros externos en produccion.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no declarados; no se garantiza cobertura multilingue.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens.
- Sin soporte de imagen en Loom, pese a que el modelo upstream si la tiene.
- Tool calling y modo thinking sin determinar: no deben asumirse en produccion.
- Licencia MIT: permisiva para uso comercial, pero el modelo subyacente "uncensored" puede acarrear responsabilidades legales segun el uso.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/benthecarman-Qwen4-35B-A3B-uncensored-loom
- Modelo base GGUF: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de mediciones DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50542826427

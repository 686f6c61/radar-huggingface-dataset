# loom-draft/unsloth-Qwen4-35B-A3B-loom

## Resumen

`loom-draft/unsloth-Qwen4-35B-A3B-loom` es un paquete de despliegue para AMD Loom, el runtime de inferencia de ROCm/hrx-system, que empaqueta el checkpoint GGUF `unsloth/Qwen4-35B-A3B-GGUF` en cuantizacion `UD-Q4_K_XL` sin modificar sus pesos. El modelo subyacente es Qwen4-35B-A3B, un modelo de lenguaje de tipo Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura del identificador. El paquete lo publica el usuario `loom-draft` y esta orientado a GPUs AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El valor de esta ficha no esta en el modelo Qwen4 en si, sino en el formato de empaquetado: en lugar de pesos safetensors o un GGUF servido por llama.cpp, el repositorio contiene programas `.loom` generados automaticamente por la herramienta `loom-port` (sin intervencion de un LLM en el bucle), junto con `model.json`, `tokenizer.json` y `llm_config.json`. El objetivo es ofrecer una via de ejecucion nativa en Loom con API compatible con OpenAI, aunque el propio autor advierte de que se trata de un runtime en estado de borrador.

Es relevante ahora porque documenta el estado incipiente del ecosistema Loom para modelos MoE de gran tamano en hardware AMD consumer, y porque expone con transparencia las limitaciones de madurez: no hay mediciones de rendimiento re-medidas en Strix Halo, las puertas de correccion estan pendientes y la version publicada de hrx-loom 0.3.0 no puede servir estos programas todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) segun nomenclatura A3B; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 35B (segun identificador del modelo) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF, dos shards: `00001-of-00002` y `00002-of-00002`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` y `weights.loom` |
| Tamano maximo de salida | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con 35B de parametros totales y 3B activos por token, distribuido en GGUF con cuantizacion dinamica `UD-Q4_K_XL` de Unsloth. La informacion disponible no detalla el numero de capas, dimensiones ocultas, numero de expertos, funcion de activacion ni el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Tampoco se documenta ninguna innovacion tecnica especifica del modelo base en la model card proporcionada.

La aportacion tecnica de este repositorio concreto es el pipeline de portado: `loom-port` (commit `85a695125d`) genera programas `.loom` a partir del GGUF sin modificar los pesos, compilados contra ROCm/hrx-system (commit `cffb8e5e85`) con backports propios del runtime. El paquete incluye `model.json` con ficheros fuente fijados por sha256, `tokenizer.json`, `llm_config.json` e `info.json` con mediciones y evidencia de puertas. La decodificacion especulativa se marca como "no aplicable" en este paquete.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Generacion limitada a 4.096 tokens de salida por defecto (preset `max_tokens`).
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado"; no se confirma soporte de etiquetas think ni de control de esfuerzo de razonamiento.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada y salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed): estado "no determinado".
- Concurrencia: limitada a 1 peticion simultanea.
- Idiomas: no disponible.

## Casos de uso

- Evaluacion del runtime Loom en Strix Halo: este paquete sirve para probar la ejecucion de un MoE de 35B en una APU AMD Ryzen AI Max+ 395 mediante `loom-serve` o Lemonade, midiendo latencia y consumo de memoria frente a llama.cpp. Es su proposito principal declarado.
- Servidor local de chat con API OpenAI: desplegando `loom-serve` en el puerto 8080 se obtiene un endpoint `/v1/chat/completions` que cualquier cliente compatible con OpenAI puede consumir para conversaciones de un solo usuario, con hasta 40.960 tokens de contexto.
- Procesamiento de documentos largos en local: la ventana de 40.960 tokens permite resumir, extraer informacion o responder preguntas sobre documentos de decenas de miles de tokens sin salir del equipo, siempre que la cuantizacion Q4 quepa en la memoria unificada de la APU.
- Desarrollo y depuracion de kernels Loom: los programas `.loom` generados y las puertas de correccion (`kernel_tests`, `golden`, `kl`, `compare`) permiten a desarrolladores del ecosistema validar la fidelidad numerica del portado frente a la referencia de llama.cpp.
- Integracion en Lemonade: el flujo `lemonade pull loom-draft/unsloth-Qwen4-35B-A3B-loom` facilita incorporar el modelo a un entorno de servidor local gestionado, util para prototipos de aplicaciones de IA en escritorio.
- Banco de pruebas de agentes multi-turno: la puerta `agent` y `agent_think_off` estan disenadas para validar bucles de tool calling con reutilizacion de historial, por lo que el paquete sirve como caso de prueba de agentes una vez que esas puertas se midan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma explicita. Con 35B de parametros en Q4_K_XL (aproximadamente 4,5 bits por peso) el peso del modelo ronda los 19-20 GB, mas overhead de contexto y runtime; en Strix Halo la memoria es unificada, no VRAM dedicada.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unica plataforma mencionada en la model card.
- GPU consumer: el paquete esta pensado para APUs AMD con memoria unificada; no se documenta compatibilidad con GPUs NVIDIA ni con RTX 4090.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit `85a695125d` de loom-port) y Lemonade (`lemonade pull`). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Ajustes de ejecucion documentados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones en GPU, consume CPU) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han re-medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Qwen4-35B-A3B-loom` | 35B totales / 3B activos (MoE) | 40.960 tokens (preset Loom) | Paquete Loom (`.loom` + GGUF subyacente) | MIT | Draft runtime; sin mediciones en Strix Halo |
| `unsloth/Qwen4-35B-A3B-GGUF` (modelo base) | 35B totales / 3B activos (MoE) | no disponible en la informacion | GGUF (incluye UD-Q4_K_XL) | no disponible en la informacion | Checkpoint fuente del paquete |
| Qwen4-35B-A3B servido con llama.cpp | 35B totales / 3B activos (MoE) | no disponible en la informacion | GGUF | no disponible en la informacion | Referencia de correccion usada por Loom |

El paquete Loom no cambia los pesos respecto al GGUF de Unsloth; la diferencia esta en el runtime (Loom frente a llama.cpp) y en la madurez: Loom esta en estado de borrador y sin evidencia de correccion registrada, mientras que llama.cpp es la referencia con la que se compara.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra ROCm/hrx-system `cffb8e5e85` con backports de loom-port `85a695125d`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia y hay que compilar `loom-serve` desde ese commit.
- Sin mediciones de rendimiento ni de correccion: todas las puertas de correccion y los resultados frente a llama.cpp en Strix Halo figuran como "not yet re-measured", por lo que no hay evidencia publicada de fidelidad numerica ni de velocidad.
- Capacidades sin determinar: tool calling, modo de razonamiento (etiquetas think), esfuerzo de razonamiento y muestreo aparecen como "not determined".
- Sin soporte de vision: la model card indica que Loom no soporta entrada de imagen, aunque el modelo upstream si la tiene.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de produccion multiusuario.
- Salida maxima de 4.096 tokens por defecto, insuficiente para tareas que requieran respuestas muy largas sin ajustar el preset.
- Sin datos de sesgos, alucinacion ni idiomas soportados en la informacion proporcionada.
- Licencia MIT en el paquete; las condiciones del checkpoint base de Unsloth no se detallan en la informacion disponible y conviene verificarlas antes de uso comercial.
- El ajuste `completion_spin_ns=4294967295` implica espera activa en CPU durante el trabajo en GPU, con consumo de CPU relevante.
- Sin soporte de decodificacion especulativa en este paquete.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen4-35B-A3B-loom
- Checkpoint base (GGUF): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/

# loom-draft/unsloth-Qwen3-30B-A3B-loom

## Resumen

`loom-draft/unsloth-Qwen3-30B-A3B-loom` es un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF sin modificar `unsloth/Qwen3-30B-A3B-GGUF`, en concreto la cuantizacion `Qwen3-30B-A3B-UD-Q4_K_XL.gguf`. Lo publica el usuario `loom-draft` y se distribuye con licencia MIT. No es un modelo entrenado desde cero ni un fine-tune: es un artefacto de portabilidad que traduce los pesos y la configuracion del modelo base a programas Loom ejecutables sobre el runtime `hrx-system` de ROCm.

El interes practico esta en el runtime objetivo: Loom es una pila de ejecucion para GPUs AMD, y este paquete apunta especificamente a AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), un SoC con memoria unificada que permite cargar modelos MoE de 30B en cuantizacion Q4 sin GPU dedicada de gran VRAM. El modelo subyacente, Qwen3-30B-A3B, es un MoE con 30B parametros totales y 3B activos por token, lo que reduce el coste computacional por token manteniendo la calidad de un modelo grande.

El paquete es un borrador: la model card indica explicitamente que los programas provienen de un commit concreto de `loom-port` con backports del runtime, que las versiones publicadas de `hrx-loom 0.3.0` y Lemonade todavia no pueden servirlos, y que las mediciones de rendimiento y las puertas de correccion no se han vuelto a medir. Su relevancia actual es, por tanto, experimental: sirve para evaluar la viabilidad de Loom sobre Strix Halo, no para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (modelo base Qwen3-30B-A3B); empaquetado como programas Loom generados por `loom-port` |
| Parametros totales | 30B (heredado del modelo base) |
| Parametros activos | 3B (heredado del modelo base) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete) |
| Tipos de cuantizacion | Q4_K_XL (UD-Q4_K_XL, cuantizacion de Unsloth); no se listan otras en este paquete |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Loom (`program/*.loom`, `weights.loom`) generado desde GGUF (`Qwen3-30B-A3B-UD-Q4_K_XL.gguf`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-30B-A3B, un transformer de mezcla de expertos con 30B parametros totales y aproximadamente 3B activos por token. Este paquete no entrena ni modifica el modelo: `loom-port` toma el GGUF de Unsloth (cuantizacion UD-Q4_K_XL) y genera programas Loom junto con un `model.json` que fija los ficheros fuente por sha256. Los detalles de datos de entrenamiento, composicion del dataset y si hubo RLHF o DPO no aparecen en la informacion proporcionada; corresponden a la model card del modelo base Qwen3, no a este paquete.

La innovacion tecnica del paquete es el propio runtime: Loom ejecuta los kernels generados sobre `hrx-system` (ROCm) con opciones especificas como `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU) y `--pool_backing=fixed` (pool de memoria fijado por adelantado en lugar de crecimiento elastico). La model card documenta un conjunto de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) para comparar la salida frente a llama.cpp sobre el mismo GGUF, pero todas figuran como "not yet re-measured" en Strix Halo.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion y maximo de 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia: 1 peticion concurrente.
- Tool calling: estado "not determined" en la model card del paquete.
- Razonamiento / modo thinking: estado "not determined"; el esfuerzo de razonamiento figura como "not applicable".
- Decodificacion especulativa: "not applicable" en este paquete.
- Entrada de imagen y audio: "not applicable".
- Muestreo (temperature, top_k, seed, penalizaciones): "not determined".
- Capacidades multilingues: no disponible.

## Casos de uso

- Evaluacion de Loom sobre Strix Halo: desplegar el paquete con `loom-serve` en un Ryzen AI Max+ 395 para medir latencia, throughput y correccion frente a llama.cpp antes de considerar el runtime en produccion. Es el caso de uso principal declarado por el propio autor.
- Prototipado de asistentes conversacionales en local: la API `/v1/chat/completions` permite conectar clientes compatibles con OpenAI y probar conversaciones multi-turno con hasta 40.960 tokens de contexto en un equipo con memoria unificada.
- Investigacion de cuantizacion Q4_K_XL: el paquete fija el GGUF fuente por sha256 (`d5b1d57`), lo que permite reproducir experimentos de calidad de la cuantizacion UD-Q4_K_XL de Unsloth sobre un runtime alternativo.
- Comparativas de runtime (Loom frente a llama.cpp): las puertas `golden`, `compare` y `kl` estan disenadas para verificar que la salida greedy y las probabilidades coinciden con la referencia de llama.cpp sobre el mismo GGUF; util para validar kernels ROCm.
- Generacion de texto por lotes o resumenes de documentos largos: con 40.960 tokens de contexto y hasta 4.096 de salida, el modelo puede procesar documentos extensos, aunque la concurrencia de 1 peticion limita el throughput en escenarios de servidor.
- Integracion con Lemonade: la model card documenta `lemonade pull loom-draft/unsloth-Qwen3-30B-A3B-loom` como via de despliegue, util para equipos que ya gestionan modelos locales con Lemonade (con la advertencia de que la version publicada de Lemonade todavia no sirve este paquete).
- Banco de pruebas para desarrollo de kernels: el conjunto de puertas de correccion y el `REPORT.md` sirven como plantilla para validar nuevos paquetes Loom generados con `loom-port`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y todas las puertas de correccion figuran como "not yet re-measured".

## Requisitos de hardware

- VRAM/memoria: no disponible de forma explicita; el modelo base tiene 30B parametros en cuantizacion Q4_K_XL, lo que en la practica requiere del orden de 16-18 GB de memoria para pesos mas overhead de contexto y runtime (estimacion, no dato de la model card).
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; es el unico dispositivo mencionado en la model card.
- GPU consumer: el paquete esta orientado a Strix Halo; no se documenta compatibilidad con GPUs NVIDIA ni con otras AMD.
- Despliegue: `loom-serve` (via `hrx-loom[hf]==0.3.0` o compilado desde el commit de `loom-port` `c78994a957`) y Lemonade (aun no soportado en la version publicada). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Opciones de ejecucion documentadas: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles; no se han vuelto a medir en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Qwen3-30B-A3B-loom` | 30B totales / 3B activos | 40.960 tokens | Loom (desde GGUF Q4_K_XL) | MIT | Hugging Face, borrador, 42 descargas |
| `unsloth/Qwen3-30B-A3B-GGUF` | 30B totales / 3B activos | no disponible en la informacion | GGUF (incluye UD-Q4_K_XL) | MIT (heredada) | Hugging Face, modelo base del paquete |
| Qwen3-30B-A3B (modelo original) | 30B totales / 3B activos | no disponible en la informacion | safetensors | MIT | Hugging Face |

La comparativa se limita al propio modelo base y sus derivados, ya que la informacion proporcionada no incluye otros modelos de la misma categoria. El paquete Loom no cambia pesos ni arquitectura respecto a `unsloth/Qwen3-30B-A3B-GGUF`; la diferencia es el runtime y el formato de despliegue.

## Limitaciones y advertencias

- Estado de borrador: la model card advierte que los programas provienen de un commit concreto de `loom-port` (`c78994a957`) con backports del runtime, y que `hrx-loom 0.3.0` y Lemonade publicados no pueden servirlos todavia; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `agent`, `sampling`, etc.) figuran como "not yet re-measured" en Strix Halo; no hay evidencia registrada de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput en Strix Halo para este paquete.
- Funcionalidades sin determinar: tool calling, razonamiento/thinking y muestreo aparecen como "not determined"; no se deben asumir en produccion.
- Concurrencia limitada a 1 peticion simultanea y maximo de 4.096 tokens de salida.
- Sin soporte de vision, audio ni decodificacion especulativa en este paquete.
- Idiomas soportados no disponibles en la informacion del paquete.
- Dependencia de hardware especifico: el paquete esta orientado a AMD Strix Halo (gfx1151); no se documenta funcionamiento en otras GPUs.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card del paquete; son los del modelo base Qwen3-30B-A3B.
- Licencia MIT declarada en el paquete; conviene verificar las condiciones del modelo base y de la cuantizacion de Unsloth antes de uso comercial.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3-30B-A3B-loom
- Modelo base (GGUF de Unsloth): https://huggingface.co/unsloth/Qwen3-30B-A3B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/

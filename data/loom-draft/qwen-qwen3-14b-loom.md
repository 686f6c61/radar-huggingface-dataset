# loom-draft/Qwen-Qwen3-14B-loom

## Resumen

`loom-draft/Qwen-Qwen3-14B-loom` es un paquete de despliegue para AMD Loom que empaqueta el checkpoint GGUF sin modificar `Qwen/Qwen3-14B-GGUF` (concretamente la cuantizacion `Qwen3-14B-Q4_K_M.gguf`) en forma de programas `.loom` y una tarjeta `model.json`. No es un modelo entrenado ni afinado por el autor: se trata de un artefacto de portabilidad generado con la herramienta `loom-port` (commit `40c6eb6cf9`), construida contra `ROCm/hrx-system` (commit `4804a0259e`), para servir el modelo mediante `loom-serve` y, potencialmente, Lemonade.

El modelo subyacente es Qwen3-14B, un transformer denso de 14.000 millones de parametros de la familia Qwen3 de Alibaba, servido aqui en cuantizacion Q4_K_M para hardware AMD (objetivo declarado: Strix Halo, gfx1151). La relevancia de este repositorio es de infraestructura, no de modelado: demuestra el pipeline de generacion automatica de kernels y programas de inferencia para el runtime Loom sobre GPUs AMD con ROCm.

El repositorio esta en estado de borrador: el propio autor advierte que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aun no pueden servir estos programas, que las mediciones de rendimiento en Strix Halo no se han vuelto a realizar y que la mayoria de las puertas de correccion aparecen sin evidencia registrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-14B); el paquete Loom genera programas `.loom` para el runtime hrx-loom |
| Parametros totales | 14B (modelo base Qwen3-14B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta) |
| Tipos de cuantizacion | Q4_K_M (GGUF), unica incluida en el paquete |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (`Qwen3-14B-Q4_K_M.gguf`) empaquetado como `weights.loom` y programas `program/*.loom`; incluye `tokenizer.json`, `llm_config.json`, `model.json` |
| Tamano del repo | 0,0 GB reportados en Hugging Face (metadato; el peso real del GGUF Q4_K_M de 14B ronda los 8-9 GB) |
| Modelo base | `Qwen/Qwen3-14B-GGUF` @ `530227a` |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |

## Arquitectura y entrenamiento

El componente entrenado es Qwen3-14B, un transformer denso de la familia Qwen3. Este repositorio no aporta informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO): la tarjeta solo describe el proceso de portabilidad. Lo que si describe es el pipeline de generacion: `loom-port` (commit `40c6eb6cf9`) produce, sin ningun LLM en el bucle, los programas `.loom` y los kernels asociados a partir del GGUF original, compilados contra `ROCm/hrx-system` (commit `4804a0259e`) con backports del runtime.

La innovacion tecnica relevante es el propio runtime Loom: un stack de inferencia para GPUs AMD que compila kernels especificos por modelo y expone una API compatible con OpenAI (`/v1/chat/completions`). La tarjeta documenta opciones de ejecucion como `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, consumiendo CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). No hay decodificacion especulativa (marcada como no aplicable), ni entrada de imagen o audio.

## Capacidades

- Generacion de texto conversacional mediante API estilo OpenAI en `http://127.0.0.1:8080/v1/chat/completions`.
- Contexto de hasta 40.960 tokens por peticion, segun la tarjeta.
- Salida limitada a 4.096 tokens por defecto (preset `max_tokens`).
- Concurrencia de una sola peticion simultanea.
- Tool calling: estado "no determinado" en la tarjeta; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "no determinado"; el modelo base Qwen3 lo soporta, pero este paquete no lo verifica.
- Sampling (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de la cadena de herramientas Loom: el proposito principal del repositorio es probar `loom-port` + `loom-serve` sobre GPUs AMD. Se usaria para validar que los programas `.loom` generados cargan y responden en gfx1151 antes de integrarlos en un release de hrx-loom.
- Servidor local de chat compatible con OpenAI: con `loom-serve --model=Qwen3-14B` se levanta un endpoint `/v1/chat/completions` al que apuntar clientes existentes (SDKs de OpenAI, interfaces de chat) sin cambiar codigo de aplicacion.
- Procesamiento de documentos largos en local: los 40.960 tokens de contexto permiten resumir o extraer informacion de documentos extensos en una sola peticion, siempre que el hardware AMD tenga memoria suficiente para el Q4_K_M.
- Desarrollo de kernels y portabilidad en ROCm: los ficheros `program/*.loom` y `weights.loom` sirven como referencia reproducible (con `model.json.lock` y comprobacion sha256 por `loom-fetch`) para comparar el comportamiento de Loom frente a llama.cpp sobre el mismo GGUF.
- Integracion via Lemonade: el flujo `lemonade pull loom-draft/Qwen-Qwen3-14B-loom` esta pensado para desplegar el paquete en entornos gestionados por Lemonade, aunque el autor advierte que las versiones actuales aun no pueden servirlo.
- Banco de pruebas de correccion: las puertas `golden`, `compare`, `kl`, `sampling` y `agent` de `loom-benchmark` estan disenadas para ejecutarse contra este paquete y detectar divergencias token a token frente a llama.cpp en documentos de 1k a 32k tokens.
- Prototipado de agentes multi-turno con tool calling: una vez se determine el estado de tool calling y se registre la puerta `agent`, el paquete serviria para validar bucles de llamadas a herramientas con reutilizacion de historial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia del checkpoint subyacente, un GGUF Q4_K_M de 14B ocupa del orden de 8-9 GB de pesos, mas la cache KV para el contexto configurado (hasta 40.960 tokens), que puede anadir varios GB.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- GPU recomendadas: no disponible; el paquete esta generado para el backend ROCm/amdgpu de hrx-loom, por lo que no es directamente ejecutable en GPUs NVIDIA.
- Cabe en GPU de consumo: no confirmado; el autor no ha publicado mediciones en Strix Halo ni en otras GPUs.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, aunque el autor recomienda compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) y Lemonade (`lemonade pull loom-draft/Qwen-Qwen3-14B-loom`). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/Qwen-Qwen3-14B-loom` | 14B (Qwen3-14B, Q4_K_M) | 40.960 tokens | Paquete `.loom` para hrx-loom / Lemonade | MIT | Borrador; gates sin medir |
| `Qwen/Qwen3-14B-GGUF` | 14B | Segun configuracion del GGUF | GGUF para llama.cpp y derivados | Apache 2.0 (modelo base Qwen3) | Publicado y estable |
| `Qwen/Qwen3-14B` (pesos originales) | 14B | Segun configuracion | safetensors para transformers, vLLM, TGI | Apache 2.0 | Publicado y estable |

La diferencia entre este paquete y el GGUF original no esta en el modelo ni en la cuantizacion, sino en el runtime: Loom genera kernels y programas especificos para AMD, mientras que el GGUF original se ejecuta en llama.cpp y ecosistemas compatibles. No hay datos de rendimiento comparativo publicados en la informacion disponible.

## Limitaciones y advertencias

- Estado de borrador: el autor advierte que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port`.
- Sin evidencia de correccion: todas las puertas de `loom-benchmark` aparecen como "not yet re-measured"; no hay pruebas registradas de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput en Strix Halo ni en otras GPUs.
- Funcionalidades sin determinar: tool calling, modo thinking, sampling y penalizaciones figuran como "not determined".
- Concurrencia limitada a una peticion simultanea, lo que descarta cargas de servicio con varios usuarios concurrentes.
- Salida maxima de 4.096 tokens por defecto (preset `max_tokens`), insuficiente para generaciones muy largas sin ajustar la configuracion.
- Dependencia de hardware AMD: el paquete esta generado para el backend amdgpu de hrx-loom y no es portable a CUDA sin regeneracion.
- Licencia MIT del paquete, pero el modelo base Qwen3-14B tiene su propia licencia (Apache 2.0 segun la familia Qwen3); conviene verificar los terminos del checkpoint original antes de uso comercial.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la tarjeta; son los heredados del modelo base Qwen3-14B.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- El tamano de repo reportado (0,0 GB) no refleja el peso real del GGUF; es un metadato de Hugging Face.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen3-14B-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen3-14B-GGUF
- Runtime hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Los resultados de busqueda web devueltos corresponden a Loom (loom.com) y Loom (loom.fr), servicios de grabacion de video y moda, sin relacion con este modelo; no se incluyen.

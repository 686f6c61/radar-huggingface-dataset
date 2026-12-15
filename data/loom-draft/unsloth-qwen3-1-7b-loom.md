# loom-draft/unsloth-Qwen3-1.7B-loom

## Resumen

`loom-draft/unsloth-Qwen3-1.7B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `unsloth/Qwen3-1.7B-GGUF`, en concreto la variante `Qwen3-1.7B-UD-Q4_K_XL.gguf`. Lo publica el usuario `loom-draft` y su proposito no es ofrecer un modelo nuevo, sino empaquetar Qwen3-1.7B para ejecutarlo sobre el runtime Loom de ROCm/hrx-system, orientado a GPUs AMD (la tarjeta menciona explicitamente Strix Halo, gfx1151).

El paquete se genero con la herramienta `loom-port` (commit `40c6eb6cf9`) sin intervencion de un LLM en el bucle, y expone una API compatible con OpenAI (`/v1/chat/completions`). Es relevante ahora porque permite ejecutar Qwen3-1.7B en hardware AMD mediante una pila alternativa a llama.cpp, aunque se trata de un runtime en estado de borrador (draft) y las mediciones de rendimiento y las puertas de correccion aun no se han vuelto a medir.

El modelo subyacente es Qwen3-1.7B, un transformer denso de 1.700 millones de parametros con ventana de contexto de 40.960 tokens por peticion segun la tarjeta. El repositorio tiene un tamano de 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-1.7B); empaquetado como programas Loom generados por loom-port |
| Parametros totales | 1.700 millones (heredados de Qwen3-1.7B; no se detalla en la tarjeta) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF de origen, empaquetado en `weights.loom`) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Loom (`program/*.loom`, `weights.loom`), derivado de GGUF |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Esquema de tarjeta | `loom-card/3` |
| Backend | ROCm/hrx-system (commit `4804a0259e`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-1.7B, un transformer denso de la familia Qwen3. La tarjeta de este repositorio no documenta datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO; esa informacion corresponde a la model card original de Qwen3 y no se reproduce aqui.

La innovacion tecnica de este paquete no esta en el modelo sino en el formato de despliegue: `loom-port` genera programas `.loom` y un `weights.loom` a partir del GGUF `Qwen3-1.7B-UD-Q4_K_XL.gguf` de unsloth, junto con `tokenizer.json`, `llm_config.json`, `model.json` (con `model.json.lock` de hashes sha256 verificados por `loom-fetch`), `info.json` y `REPORT.md`. El runtime `loom-serve` permite dos opciones destacadas: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). La tarjeta indica que la decodificacion especulativa y el razonamiento con esfuerzo variable no aplican a este paquete.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, con salida maxima de 4.096 tokens.
- Tool calling: estado "no determinado" en la tarjeta.
- Razonamiento / thinking: estado "no determinado" en la tarjeta (las etiquetas think de Qwen3 no se han verificado en este empaquetado).
- Sampling (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Entrada de imagen: no aplica.
- Entrada y salida de audio: no aplica.
- Decodificacion especulativa: no aplica.
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio local de chat sobre GPU AMD: el paquete se puede servir con `loom-serve` o con Lemonade (`lemonade pull loom-draft/unsloth-Qwen3-1.7B-loom`) y consumir desde un cliente compatible con OpenAI; es adecuado para entornos donde se quiere evitar CUDA y usar hardware AMD (Strix Halo).
- Prototipado de agentes conversacionales: con 40.960 tokens de contexto y salida de hasta 4.096 tokens, permite mantener conversaciones multi-turno largas en un equipo de escritorio; hay que validar antes el soporte real de tool calling, que figura como no determinado.
- Evaluacion de la pila Loom frente a llama.cpp: el repositorio incluye puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `logits`, `decision`, entre otras) pensadas para comparar token a token la salida con la referencia de llama.cpp; util para ingenieros que quieran medir la madurez del runtime.
- Generacion de texto en aplicaciones de bajo consumo: al estar cuantizado en UD-Q4_K_XL y tener 1.700 millones de parametros, encaja en tareas de resumen, clasificacion y redaccion asistida en local.
- Integracion en pipelines de CI con Lemonade: el flujo `lemonade pull` y la peticion `curl` a `/v1/chat/completions` permiten automatizar pruebas de regresion del propio runtime Loom.
- Investigacion sobre formatos de empaquetado de modelos: el repositorio documenta el esquema `loom-card/3`, los ficheros generados y el proceso de generacion con `loom-port`, lo que sirve como referencia para crear paquetes Loom de otros GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La tarjeta indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" para este paquete, y que todas las puertas de correccion aparecen como "not yet re-measured". Tampoco hay datos de MMLU, HumanEval, GSM8K ni similares en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible en la tarjeta. Como referencia del modelo base, un GGUF Q4_K de 1.700 millones de parametros ocupa del orden de 1 GB de pesos, pero no hay medicion publicada para este paquete.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la tarjeta.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete esta generado contra ROCm/hrx-system y el runtime `loom-serve` usa `--device=amdgpu://`.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch huggingface:loom-draft/unsloth-Qwen3-1.7B-loom:chat --output=Qwen3-1.7B`) o Lemonade (`lemonade pull loom-draft/unsloth-Qwen3-1.7B-loom`).
- Advertencia de version: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit de loom-port `40c6eb6cf9625d77c28349cc395771493739cc54` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles; las mediciones de rendimiento no se han vuelto a medir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Qwen3-1.7B-loom` | 1.700 M (denso) | 40.960 tokens | Loom (desde GGUF UD-Q4_K_XL) | MIT | Runtime Loom sobre ROCm; gates sin re-medir; 1 peticion concurrente |
| `unsloth/Qwen3-1.7B-GGUF` | 1.700 M (denso) | No disponible en esta ficha | GGUF | MIT (heredada) | Checkpoint de origen; ejecutable con llama.cpp y derivados |
| Qwen3-1.7B original | 1.700 M (denso) | No disponible en esta ficha | safetensors | MIT (heredada) | Modelo base de la familia Qwen3 |

La comparativa se limita al modelo base y su GGUF de origen porque la informacion proporcionada no incluye otros paquetes Loom ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no sirven estos programas; es necesario compilar `loom-serve` desde un commit concreto de loom-port.
- Sin evidencia de correccion: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured" en Strix Halo.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput frente a llama.cpp para este paquete.
- Funcionalidades sin determinar: tool calling, razonamiento/thinking y sampling aparecen como "not determined"; no se debe asumir su funcionamiento en produccion sin verificarlo.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe su uso como servidor multiusuario.
- Salida maxima de 4.096 tokens por peticion (preset `max_tokens`).
- Sin soporte de vision, audio ni decodificacion especulativa.
- Idiomas soportados no documentados en la tarjeta.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la tarjeta; son los del modelo Qwen3-1.7B subyacente.
- Licencia MIT: permite uso comercial, pero el modelo base conserva su propia licencia y condiciones.
- Repositorio sin descargas ni likes y con tamano de 0,0 GB en el momento de la consulta; conviene verificar la integridad de los ficheros con `loom-fetch` (sha256 en `model.json.lock`).

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3-1.7B-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3-1.7B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/

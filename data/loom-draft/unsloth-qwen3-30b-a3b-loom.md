# loom-draft/unsloth-Qwen3-30B-A3B-loom

## Resumen

`loom-draft/unsloth-Qwen3-30B-A3B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF `Qwen3-30B-A3B-UD-Q4_K_XL.gguf` de `unsloth/Qwen3-30B-A3B-GGUF`, generado con la herramienta `loom-port` (sin intervencion de un LLM en el proceso). No es un modelo nuevo ni un fine-tuning: los pesos son los del Qwen3-30B-A3B original en cuantizacion UD-Q4_K_XL, empaquetados para el runtime Loom sobre ROCm/hrx-system.

El modelo subyacente, Qwen3-30B-A3B, es un transformer de mezcla de expertos (MoE) de la familia Qwen3 con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. El paquete Loom expone una API compatible con OpenAI (`/v1/chat/completions`) con una ventana de 40.960 tokens por peticion, un maximo de 4.096 tokens de salida y una concurrencia de una peticion simultanea.

Su relevancia es de nicho: sirve para ejecutar Qwen3-30B-A3B en hardware AMD (en concreto Strix Halo, gfx1151) mediante el stack Loom, como alternativa a llama.cpp. Es un runtime en borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aun no pueden servirlo sin compilar `loom-serve` desde un commit concreto de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3-30B-A3B, segun modelo base) |
| Parametros totales | 30.000 millones (segun nombre del modelo base) |
| Parametros activos | Aproximadamente 3.000 millones (segun nombre del modelo base) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`Qwen3-30B-A3B-UD-Q4_K_XL.gguf`), empaquetado como programas `.loom` y `weights.loom` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion simultanea |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre el entrenamiento del modelo subyacente: no se documentan numero de tokens, composicion del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. Lo unico verificable es que los pesos provienen del checkpoint GGUF `unsloth/Qwen3-30B-A3B-GGUF` en su variante `UD-Q4_K_XL`, fijado al commit `d5b1d57`, y que no han sido modificados: `loom-port` solo genera los programas de ejecucion a partir del GGUF.

La innovacion tecnica del paquete es de runtime, no de modelo. `loom-port` (commit `40c6eb6cf9`) genera kernels y programas Loom contra ROCm/hrx-system (`4804a0259e`) con backports propios. El servidor `loom-serve` admite dos opciones relevantes: `completion_spin_ns=4294967295`, que activa espera activa de las finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo, y es la configuracion usada en las mediciones de rendimiento), y `--pool_backing=fixed`, que reserva el pool de memoria del preset por adelantado en lugar de crecer de forma elastica.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI.
- Contexto de 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno.
- Tool calling: estado "no determinado" en la tarjeta del autor.
- Razonamiento / modo thinking: estado "no determinado" en la tarjeta del autor.
- Razonamiento con esfuerzo configurable: no aplicable en este paquete.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed): estado "no determinado".
- Capacidades multilingues: no disponible.
- Concurrencia: una unica peticion simultanea.

## Casos de uso

- Asistente conversacional local en equipos AMD Strix Halo: el paquete expone `/v1/chat/completions` con 40.960 tokens de contexto, de modo que un cliente compatible con OpenAI puede conectarse sin adaptadores y mantener conversaciones largas en local.
- Procesamiento de documentos extensos en local: el limite de 40.960 tokens por peticion permite resumir o extraer informacion de documentos de decenas de miles de tokens sin trocear, con el maximo de 4.096 tokens de salida del preset.
- Evaluacion de la pila Loom frente a llama.cpp: el paquete incluye `REPORT.md` con el metodo de medicion y las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `logits`, entre otras), lo que lo hace util para quien quiera reproducir la comparativa en su propio hardware.
- Desarrollo y depuracion de kernels ROCm: al generar programas `.loom` a partir de un GGUF, sirve como banco de pruebas para validar kernels propios contra las implementaciones de referencia.
- Integracion en Lemonade: el flujo `lemonade pull loom-draft/unsloth-Qwen3-30B-A3B-loom` permite incorporar el modelo a un servidor local, aunque con la caveat de que las versiones actuales de Lemonade no pueden servirlo todavia.
- Despliegue en un unico equipo con GPU integrada: con una sola peticion concurrente y un preset de memoria fijo (`--pool_backing=fixed`), el paquete esta pensado para entornos de usuario individual, no para servir trafico concurrente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta del autor indica explicitamente que los resultados de rendimiento y las puertas de correccion para Strix Halo (gfx1151, Ryzen AI Max+ 395) "no se han vuelto a medir todavia". Las puertas listadas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen todas sin ejecucion registrada, lo que segun el propio autor significa que no hay evidencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El checkpoint es UD-Q4_K_XL de un modelo de 30.000 millones de parametros; el autor no publica cifra de memoria.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la seccion de rendimiento de la tarjeta.
- Compatibilidad con GPU consumer: no disponible; el paquete esta orientado a AMD via ROCm/hrx-system, no se mencionan NVIDIA ni otras plataformas.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, o compilado desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), y Lemonade mediante `lemonade pull`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles; las mediciones para Strix Halo no se han vuelto a realizar.
- Opciones de ejecucion relevantes: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva anticipada del pool de memoria).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Qwen3-30B-A3B-loom` | 30B totales, ~3B activos (MoE) | 40.960 tokens por peticion | GGUF empaquetado en Loom; `loom-serve` / Lemonade | MIT | Borrador; gates sin medir |
| `unsloth/Qwen3-30B-A3B-GGUF` | 30B totales, ~3B activos (MoE) | Segun configuracion del GGUF (no disponible aqui) | GGUF; llama.cpp y derivados | MIT (segun el paquete) | Publicado |
| Qwen3-30B-A3B (original) | 30B totales, ~3B activos (MoE) | No disponible en la informacion proporcionada | Pesos originales; vLLM, TGI, etc. | No disponible en la informacion proporcionada | Publicado |

La comparativa se limita al modelo base y a su GGUF de origen, porque la informacion proporcionada no incluye datos de rendimiento ni de contexto de alternativas. La diferencia practica entre el paquete Loom y el GGUF de unsloth es el runtime: Loom genera programas especificos para ROCm/hrx-system, mientras que el GGUF de unsloth esta pensado para llama.cpp.

## Limitaciones y advertencias

- Runtime en borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de `loom-port`.
- Sin evidencia de correccion: todas las puertas de `loom-benchmark` aparecen como "no se han vuelto a medir", por lo que no hay datos que confirmen la equivalencia de salida frente a llama.cpp en Strix Halo.
- Rendimiento desconocido: no hay mediciones de latencia ni throughput para este paquete en el hardware objetivo.
- Capacidades sin determinar: tool calling, modo thinking y muestreo figuran como "no determinado" en la tarjeta del autor.
- Concurrencia limitada a una peticion simultanea, lo que descarta su uso como servidor multi-usuario.
- Limite de salida de 4.096 tokens impuesto por el preset, inferior al que permite el modelo base.
- Idiomas soportados no documentados en el paquete.
- La licencia MIT figura en los metadatos del paquete; no se detallan restricciones adicionales del modelo base en la informacion proporcionada.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la tarjeta; son los heredados del modelo Qwen3-30B-A3B subyacente, no documentados aqui.
- Dependencia de hardware concreto: el paquete esta orientado a AMD gfx1151 y no se documenta compatibilidad con otras GPU.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3-30B-A3B-loom
- Checkpoint base GGUF: https://huggingface.co/unsloth/Qwen3-30B-A3B-GGUF
- Repositorio de loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/

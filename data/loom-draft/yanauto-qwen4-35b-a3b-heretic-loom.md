# loom-draft/yanauto-Qwen4-35B-A3B-Heretic-loom

## Resumen

`loom-draft/yanauto-Qwen4-35B-A3B-Heretic-loom` es un paquete de despliegue en formato Loom (`.loom` y `model.json`) publicado por el usuario `loom-draft` para ejecutar el checkpoint GGUF `Qwen4-35B-A3B-Heretic-Q4_K_M.gguf`, derivado del modelo base `yanauto/Qwen4-35B-A3B-Heretic`. No es un modelo entrenado desde cero, sino un artefacto de portabilidad generado con la herramienta `loom-port` (commit `85a695125d`) contra ROCm/hrx-system `cffb8e5e85`, sin LLM en el bucle de generacion.

El interes practico del paquete es que permite servir el modelo en GPU AMD mediante el runtime Loom, exponiendo una API compatible con OpenAI (`/v1/chat/completions`) con 40.960 tokens de contexto por peticion, 1 peticion concurrente y un maximo de 4.096 tokens de salida. El modelo subyacente es un Qwen4 de 35B parametros totales con arquitectura MoE y 3B parametros activos, cuantizado en Q4_K_M.

La relevancia actual es limitada pero especifica: se trata de un draft runtime para Strix Halo (gfx1151) que aun no ha sido re-medido y que requiere compilar `loom-serve` desde el commit de loom-port, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo. Es un artefacto experimental, no una opcion de produccion consolidada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun el nombre del modelo base (35B-A3B) |
| Parametros totales | 35B (segun nomenclatura del checkpoint base) |
| Parametros activos | 3B (segun nomenclatura del checkpoint base) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint referenciado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint original) empaquetado en formato Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no incluye informacion sobre el entrenamiento del modelo base `yanauto/Qwen4-35B-A3B-Heretic`: no se documentan numero de tokens, composicion del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento. Por la nomenclatura (35B-A3B) se infiere una arquitectura de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, pero la model card no aporta detalles sobre numero de expertos, top-k, atencion (MHA/GQA/MLA) ni innovaciones tecnicas del modelo base.

Lo que si documenta la model card es la capa de despliegue: los programas Loom se generan con `loom-port` a partir del GGUF sin modificarlo, y se acompanan de `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`. El runtime expone API estilo OpenAI, soporta `pool_backing=fixed` para reservar memoria por adelantado y permite `completion_spin_ns=4294967295` para espera activa de finalizaciones en GPU. No se aplica decodificacion especulativa (marcada como no aplicable) y la concurrencia esta limitada a 1 peticion.

## Capacidades

- Generacion de texto y chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, con hasta 4.096 tokens de salida (preset `max_tokens`).
- Tool calling: estado no determinado (`?`) en la model card.
- Razonamiento / modo thinking: estado no determinado (`?`); el paquete incluye una puerta de correccion `agent_think_off` para el bucle de tool calling con thinking desactivado, pero sin medicion registrada.
- Esfuerzo de razonamiento (reasoning effort): estado no determinado (`?`).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, min_p, penalizaciones): estado no determinado (`?`); existe una puerta `sampling` sin medicion registrada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Servicio de chat local en GPU AMD Strix Halo: el paquete esta pensado para ejecutarse en Ryzen AI Max+ 395 (gfx1151) con `loom-serve`, ofreciendo un endpoint `/v1/chat/completions` para prototipos de asistente conversacional en hardware de escritorio con memoria unificada.
- Evaluacion de la pila Loom frente a llama.cpp: las puertas de correccion (`golden`, `compare`, `kl`, `sampling`, `logits`) estan disenadas para comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF, lo que convierte el paquete en un banco de pruebas para validar kernels generados.
- Pruebas de integracion con Lemonade: el flujo `lemonade pull loom-draft/yanauto-Qwen4-35B-A3B-Heretic-loom` permite verificar la integracion del ecosistema Loom en un cliente de escritorio, aunque el runtime publicado aun no sirve estos programas.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion y hasta 4.096 de salida, el modelo puede resumir o extraer informacion de documentos de decenas de miles de tokens en una sola pasada, siempre que se acepte concurrencia de 1.
- Bucle de tool calling multi-turno (experimental): existe la puerta `agent` para validar renderizado exacto de prompts, reutilizacion de historial y llamadas a herramientas validas frente a llama.cpp, aunque no hay evidencia registrada.
- Investigacion sobre cuantizacion Q4_K_M de modelos MoE: el checkpoint cuantizado permite medir degradacion de calidad frente al modelo en f32 mediante la puerta `kl`, que compara las probabilidades de siguiente palabra de Loom con la matematica exacta del GGUF.
- Base para portar modelos Qwen4 a Loom: al ser un paquete generado automaticamente con `loom-port`, sirve como referencia de como se estructura un paquete `.loom` (programas, `model.json`, `info.json`, `REPORT.md`) para replicar el proceso con otros checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica explicitamente que los resultados para Strix Halo (gfx1151) "no se han re-medido todavia", y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". Tampoco hay comparativa de rendimiento frente a llama.cpp con valores numericos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Un checkpoint Q4_K_M de 35B parametros ronda los 20-22 GB de pesos, pero la model card no publica la cifra exacta ni el consumo del pool de Loom.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada. No se mencionan otras GPU.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que apunta a `--device=amdgpu://`.
- Cabe en GPU de consumo: si, en Strix Halo con memoria unificada, sujeto a que el pool quepa en la memoria asignada a la iGPU; no hay datos de consumo medido.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `loom-fetch` para descargar el paquete y Lemonade como cliente (`lemonade pull`). Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia.
- Latencia y throughput: no disponibles; no se han re-medido en Strix Halo.
- Concurrencia: 1 peticion concurrente.
- Parametros de ejecucion recomendados: `--pool_backing=fixed` y `completion_spin_ns=4294967295` (espera activa, consume CPU mientras hay trabajo en GPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| loom-draft/yanauto-Qwen4-35B-A3B-Heretic-loom | 35B totales / 3B activos | 40.960 tokens | Loom (.loom + GGUF Q4_K_M) | MIT | Draft runtime, sin mediciones |
| yanauto/Qwen4-35B-A3B-Heretic | 35B totales / 3B activos | no disponible | GGUF | no disponible | Checkpoint base |
| llama.cpp sobre el mismo GGUF | 35B totales / 3B activos | no disponible | GGUF | MIT (runtime) | Referencia de correccion del paquete |

No se dispone de datos de rendimiento ni de contexto de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a formato, licencia y estado de madurez.

## Limitaciones y advertencias

- Runtime en estado draft: los programas provienen de loom-port `85a695125d` y requieren compilar `loom-serve` desde ese commit; hrx-loom 0.3.0 y Lemonade publicados no los sirven.
- Sin evidencia de correccion: todas las puertas de correccion aparecen como "not yet re-measured", por lo que no hay garantia registrada de que la salida coincida con llama.cpp.
- Tool calling, razonamiento, esfuerzo de razonamiento y muestreo estan marcados como "not determined"; no deben asumirse en produccion.
- Sin soporte de imagen en Loom, aunque el modelo upstream si la tiene; el paquete no puede usar esa capacidad.
- Concurrencia limitada a 1 peticion, lo que descarta escenarios de alto throughput.
- Maximo de 4.096 tokens de salida por peticion (preset `max_tokens`), aunque el contexto de entrada sea de 40.960.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion del modelo base.
- La licencia MIT del paquete aplica al artefacto de despliegue; la licencia del checkpoint base `yanauto/Qwen4-35B-A3B-Heretic` no se indica en la informacion disponible y debe verificarse antes de uso comercial.
- El paquete esta orientado exclusivamente a AMD (amdgpu/Strix Halo); no hay soporte documentado para NVIDIA ni CPU.
- `completion_spin_ns=4294967295` activa espera activa y consume CPU mientras hay trabajo en GPU.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/yanauto-Qwen4-35B-A3B-Heretic-loom
- Modelo base: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/

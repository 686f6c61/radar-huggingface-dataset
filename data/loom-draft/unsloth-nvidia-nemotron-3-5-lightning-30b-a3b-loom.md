# loom-draft/unsloth-NVIDIA-Nemotron-3.5-Lightning-30B-A3B-loom

## Resumen

`loom-draft/unsloth-NVIDIA-Nemotron-3.5-Lightning-30B-A3B-loom` es un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF cuantizado `unsloth/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF`, en concreto la variante `UD-Q4_K_XL`. No es un modelo entrenado desde cero ni un fine-tune: es una reempaquetadura del checkpoint original para el runtime Loom de AMD (ROCm/hrx-system), orientada a GPUs AMD Strix Halo (gfx1151).

El modelo subyacente es NVIDIA Nemotron-3.5 Lightning 30B-A3B, un transformer de tipo Mixture-of-Experts con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (de ahi el sufijo A3B). Su interes practico reside en que un MoE de ese tamano puede ejecutarse con un coste de computo por token comparable al de un modelo denso de ~3B, lo que lo hace viable en hardware de consumo con memoria unificada.

Este repositorio concreto es un draft de runtime: la propia model card advierte de que los programas generados requieren una revision de `hrx-loom` posterior a la 0.3.0 publicada, por lo que Lemonade y las versiones estables de `loom-serve` todavia no pueden servirlos. Su relevancia es, por tanto, experimental y de nicho: sirve para evaluar el stack Loom sobre AMD Strix Halo, no como sustituto listo para produccion del GGUF original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 30B (segun el nombre del modelo, 30B-A3B) |
| Parametros activos | ~3B (segun el sufijo A3B) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete Loom) |
| Tipos de cuantizacion | UD-Q4_K_XL (unsloth Dynamic 4-bit) en el checkpoint GGUF de origen |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint de origen); empaquetado como programas `.loom` y `weights.loom` en este repo |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 30B parametros totales con ~3B activos, lo que implica un enrutador que selecciona un subconjunto de expertos por token. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, dimensiones ocultas, numero de expertos, datos de entrenamiento (tokens, composicion del dataset) ni si hubo fases de RLHF, DPO o similares.

Lo que si documenta la model card es la capa de despliegue: los programas `.loom` se generaron con `loom-port` (commit `85a695125d`) contra ROCm/hrx-system (`cffb8e5e85`), sin LLM en el bucle de generacion, a partir del GGUF `NVIDIA-Nemotron-3.5-Lightning-30B-A3B-UD-Q4_K_XL.gguf`. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), un limite de 40.960 tokens de contexto por peticion, `max_tokens` por defecto de 4.096 y concurrencia de 1 peticion simultanea. La model card indica que las mediciones de rendimiento para Strix Halo aun no se han vuelto a medir y que las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured", es decir, sin evidencia registrada.

## Capacidades

- Generacion de texto conversacional mediante API estilo OpenAI (`/v1/chat/completions`).
- Razonamiento y modo thinking: la model card marca el soporte como "not determined", no confirmado.
- Tool calling / function calling: marcado como "not determined", no confirmado.
- Agentes y razonamiento multi-paso: existe una puerta de evaluacion especifica (`agent`, `agent_think_off`) pero sin resultados registrados.
- Capacidades multimodales: imagen, audio y vision marcados como "not applicable" en el paquete Loom (la puerta `vision` existe pero no se ha medido).
- Decodificacion especulativa: "not applicable" en este paquete.
- Capacidades multilingues: no disponible.
- Muestreo configurable: la puerta `sampling` (temperature, top_k, seed, penalizaciones) esta definida pero no medida.

## Casos de uso

- Evaluacion del stack Loom sobre AMD Strix Halo: el paquete permite poner a prueba `loom-serve` y las puertas de correccion de `loom-benchmark` en una APU Ryzen AI Max+ 395, comparando la salida token a token contra la referencia de llama.cpp sobre el mismo GGUF.
- Servidor local de chat compatible con OpenAI: con `loom-serve` se expone `/v1/chat/completions` en `127.0.0.1:8080`, util para integrar clientes existentes (por ejemplo, scripts que ya hablan con la API de OpenAI) sin cambiar el codigo.
- Experimentacion con modelos MoE de 30B en memoria unificada: al tener solo ~3B parametros activos, el coste por token es bajo para su tamano, lo que permite probar cargas de trabajo de generacion de texto en un equipo de escritorio con GPU integrada AMD.
- Analisis de documentos de hasta ~32k tokens: la model card menciona pruebas golden con documentos de 1k a 32k tokens y un contexto de 40.960 tokens por peticion, adecuado para resumen y preguntas sobre documentos largos.
- Banco de pruebas de cuantizacion UD-Q4_K_XL: comparar la calidad de la cuantizacion dinamica de unsloth frente a otras variantes del mismo modelo usando las puertas `kl` y `compare`.
- Integracion en Lemonade: el paquete esta pensado para `lemonade pull loom-draft/unsloth-NVIDIA-Nemotron-3.5-Lightning-30B-A3B-loom`, de modo que, una vez que hrx-loom incluya la revision requerida, pueda gestionarse desde el catalogo de Lemonade como cualquier otro modelo local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento para Strix Halo (gfx1151) "are not yet re-measured" y que todas las puertas de correccion figuran como "not yet re-measured", sin evidencia registrada.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible en la informacion proporcionada. Como referencia orientativa, un MoE de 30B en cuantizacion Q4 requiere del orden de 16-20 GB de memoria para los pesos, pero este dato no aparece en la documentacion del repo.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la model card.
- GPU consumer: el paquete esta pensado para memoria unificada de APU AMD; no se documenta soporte para NVIDIA ni para RTX 4090 en esta informacion.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`, aunque la model card advierte de que se necesita una revision posterior) y Lemonade (`lemonade pull loom-draft/unsloth-NVIDIA-Nemotron-3.5-Lightning-30B-A3B-loom`). No se documenta vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Ajustes de ejecucion documentados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| loom-draft/unsloth-NVIDIA-Nemotron-3.5-Lightning-30B-A3B-loom | 30B totales / ~3B activos | 40.960 tokens | MIT | Paquete Loom para AMD Strix Halo (draft) | Requiere revision de hrx-loom posterior a 0.3.0 |
| unsloth/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF | 30B totales / ~3B activos | no disponible | no disponible | GGUF estandar, ejecutable con llama.cpp | Checkpoint de origen del paquete Loom |
| NVIDIA Nemotron-3.5 Lightning 30B-A3B (version original de NVIDIA) | 30B totales / ~3B activos | no disponible | no disponible | no disponible en esta informacion | Modelo base del que deriva el GGUF de unsloth |

No se dispone en la informacion proporcionada de datos de rendimiento ni de contexto de modelos alternativos de la misma categoria (por ejemplo, otros MoE de 30B con ~3B activos), por lo que la comparativa se limita a las variantes derivadas del mismo modelo base.

## Limitaciones y advertencias

- Estado de draft: la model card advierte de que los programas provienen de una revision de `loom-port` no incluida en hrx-loom 0.3.0 publicado, y que Lemonade no puede servirlos todavia; es necesario compilar `loom-serve` desde el commit indicado.
- Sin evidencia de correccion: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured", por lo que no hay garantia documentada de que la salida coincida con la referencia de llama.cpp.
- Tool calling, razonamiento y muestreo sin confirmar: la tabla de caracteristicas los marca como "not determined".
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de servidor con trafico paralelo.
- Limite de 4.096 tokens de salida por defecto (`max_tokens` del preset).
- Multimodalidad no aplicable en este paquete (imagen y audio).
- Idiomas soportados no documentados.
- Licencia MIT declarada en el repo, pero la licencia y condiciones del modelo base de NVIDIA no se detallan en la informacion proporcionada; conviene verificar la licencia del checkpoint original antes de uso comercial.
- Riesgo de alucinacion y sesgos: no disponible; no hay evaluaciones publicadas en la informacion proporcionada.
- El tamano del repo figura como 0.0 GB, lo que sugiere que los pesos no estan alojados directamente en el repositorio y se descargan mediante `loom-fetch` desde el checkpoint de origen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/unsloth-NVIDIA-Nemotron-3.5-Lightning-30B-A3B-loom
- Checkpoint de origen (unsloth): https://huggingface.co/unsloth/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/

# loom-draft/bartowski-Qwen_Qwen3-4B-Instruct-2507-loom

## Resumen

Este repositorio publica un paquete Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `Qwen_Qwen3-4B-Instruct-2507-Q4_K_M.gguf` de bartowski, que a su vez cuantiza el modelo Qwen3-4B-Instruct-2507 de Qwen (Alibaba). El autor del paquete es `loom-draft`, y la generacion se realizo con la herramienta `loom-port` (sin intervencion de un LLM en el bucle) contra el runtime ROCm/hrx-system.

El objetivo no es entrenar ni afinar un modelo nuevo, sino portar un GGUF ya existente al formato ejecutable de Loom para su despliegue sobre GPUs AMD, en concreto la APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151). El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), con 40.960 tokens de contexto por peticion, 4.096 tokens maximos de salida y una sola peticion concurrente.

Es relevante ahora porque demuestra la viabilidad de ejecutar modelos Qwen3 de 4B en hardware AMD integrado mediante un runtime alternativo a llama.cpp, aunque el propio autor advierte de que se trata de un runtime en borrador (draft) y que las mediciones de rendimiento y las puertas de correccion aun no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base Qwen3-4B-Instruct-2507) |
| Parametros totales | 4B (segun el nombre del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Loom (`program/*.loom`, `weights.loom`) derivado de GGUF Q4_K_M; incluye `tokenizer.json`, `llm_config.json`, `model.json` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B-Instruct-2507, un transformer de 4.000 millones de parametros de la familia Qwen3 en su variante instruct. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden a la model card original de Qwen, no incluida aqui.

La innovacion tecnica de este repositorio no esta en el modelo sino en el runtime: `loom-port` traduce el checkpoint GGUF a programas Loom ejecutables sobre ROCm/hrx-system, con soporte de espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`). El paquete declara no tener decodificacion especulativa, ni entrada de imagen o audio, ni "reasoning effort" aplicable; el soporte de tool calling, modo de razonamiento y muestreo figura como "no determinado".

## Capacidades

- Generacion de texto conversacional mediante API estilo OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno.
- Salida maxima de 4.096 tokens por respuesta (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: no determinado en la informacion disponible.
- Razonamiento / modo thinking: no determinado.
- Capacidades multimodales (imagen, audio): no aplicables en este paquete.
- Decodificacion especulativa: no aplicable.
- Idiomas: no disponible.

## Casos de uso

- Asistente conversacional local en equipos con APU Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y responde por HTTP en `127.0.0.1:8080`, lo que permite integrarlo en aplicaciones de escritorio sin depender de la nube.
- Procesamiento de documentos largos: con 40.960 tokens de contexto se pueden resumir o extraer informacion de contratos, informes o articulos de decenas de paginas en una sola peticion.
- Generacion de codigo asistida en IDE: el modelo Qwen3-4B-Instruct-2507 esta orientado a instrucciones y codigo; el endpoint compatible con OpenAI permite conectarlo a extensiones tipo Continue o similares.
- Prototipado de agentes de un solo hilo: aunque el tool calling no esta confirmado, la API permite construir bucles de razonamiento secuenciales con una peticion cada vez.
- Evaluacion de runtimes alternativos: util para ingenieros que comparan Loom frente a llama.cpp en la misma GPU AMD, con las puertas de correccion (`golden`, `compare`, `kl`, `agent`, `sampling`) como criterio.
- Educacion e investigacion en hardware abierto: permite ejecutar un LLM de 4B en una APU de consumo y estudiar el rendimiento de kernels generados frente a implementaciones de referencia.
- Despliegue en entornos sin GPU NVIDIA: al estar construido sobre ROCm/hrx-system, cubre un nicho donde la mayoria de stacks (vLLM con CUDA) no esta disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la informacion disponible. Tampoco hay mediciones de rendimiento del paquete: la model card indica explicitamente que los resultados para Strix Halo (gfx1151) "no se han vuelto a medir", y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured".

## Requisitos de hardware

- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- VRAM estimada: no disponible en la informacion proporcionada; por el tamano del checkpoint Q4_K_M de un modelo de 4B, cabe holgadamente en la memoria unificada de Strix Halo.
- GPU recomendadas: Strix Halo (gfx1151) es la unica plataforma mencionada; no se documentan A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: si, en APUs AMD Strix Halo; no se confirma soporte en otras GPUs.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-draft/bartowski-Qwen_Qwen3-4B-Instruct-2507-loom`) y `loom-fetch` para descargar el paquete. No se menciona vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Nota importante: el paquete es un runtime en borrador; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia, y hay que compilar `loom-serve` desde el commit `c78994a957` de loom-port.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Qwen3-4B-Instruct-2507 en Loom) | 4B | 40.960 tokens | Loom (.loom) | MIT | Hugging Face, runtime en borrador |
| Qwen3-4B-Instruct-2507 (GGUF de bartowski) | 4B | no disponible aqui | GGUF | MIT | Hugging Face, ampliamente soportado |
| Qwen3-4B-Instruct-2507 (original de Qwen) | 4B | no disponible aqui | safetensors | MIT | Hugging Face |

La comparativa se limita al mismo modelo en distintos formatos, ya que la informacion proporcionada no incluye datos de modelos alternativos de otros autores. No se dispone de cifras de rendimiento para comparar.

## Limitaciones y advertencias

- Runtime en borrador: el propio autor advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; es necesario compilar `loom-serve` desde un commit concreto.
- Sin evidencia de correccion: todas las puertas de correccion figuran como "not yet re-measured", por lo que no hay garantia publicada de que la salida coincida con la referencia de llama.cpp.
- Rendimiento no medido: no hay datos de latencia ni throughput en Strix Halo.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de produccion con trafico paralelo.
- Tool calling, modo thinking y muestreo sin determinar: no se recomienda su uso en pipelines de agentes o function calling sin validacion previa.
- Sin soporte multimodal: no hay entrada de imagen ni audio.
- Sesgos y riesgo de alucinacion: no documentados en la informacion disponible; son inherentes al modelo base Qwen3-4B-Instruct-2507.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base y del checkpoint GGUF de origen.
- Dependencia de hardware especifico: orientado a AMD Strix Halo (gfx1151) sobre ROCm/hrx-system; no se documenta compatibilidad con otras plataformas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen_Qwen3-4B-Instruct-2507-loom
- Checkpoint GGUF de origen: https://huggingface.co/bartowski/Qwen_Qwen3-4B-Instruct-2507-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/

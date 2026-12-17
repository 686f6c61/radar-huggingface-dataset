# loom-draft/unsloth-gemma-4-26B-A4B-it-loom

## Resumen

`loom-draft/unsloth-gemma-4-26B-A4B-it-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `gemma-4-26B-A4B-it-UD-Q4_K_XL.gguf` de `unsloth/gemma-4-26B-A4B-it-GGUF`. No es un modelo nuevo ni un fine-tuning: es una reempaquetado del modelo Gemma 4 26B-A4B-it de Google, en su variante instruct y cuantizada en Q4_K_XL, para ejecutarse sobre el runtime Loom de ROCm/hrx-system en hardware AMD, en concreto los APU Strix Halo (gfx1151) como el Ryzen AI Max+ 395.

El modelo subyacente es un transformer con arquitectura Mixture-of-Experts de 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token (de ahi el sufijo A4B), lo que permite inferencia con un coste computacional cercano al de un modelo de 4B pese a tener la capacidad de uno de 26B. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`) con 40.960 tokens de contexto por peticion y un maximo de 4.096 tokens de salida.

Su relevancia es acotada pero especifica: es un borrador (draft) de runtime para llevar modelos grandes a GPUs integradas AMD sin depender de llama.cpp. La propia tarjeta advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servir estos programas, y de que las mediciones de rendimiento y las puertas de correccion no se han vuelto a medir en Strix Halo. El repositorio tiene 0 descargas y 0 likes, y un tamano de 0.0 GB en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (modelo base Gemma 4 26B-A4B-it) |
| Parametros totales | 26B (segun nomenclatura del modelo base) |
| Parametros activos | 4B (segun nomenclatura A4B del modelo base) |
| Longitud de contexto | 40.960 tokens por peticion (limite del runtime Loom; el modelo base puede tener mas) |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Programas `.loom` y `weights.loom` generados desde GGUF; incluye `tokenizer.json`, `llm_config.json`, `model.json`, `info.json` y `REPORT.md` |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre el entrenamiento del modelo base: no se indican tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. Lo que si se documenta es el proceso de generacion del paquete: los programas `.loom` se produjeron con `loom-port` (commit `c78994a957`), compilado contra ROCm/hrx-system `4804a0259e` con backports de runtime de loom-port, a partir del checkpoint GGUF `gemma-4-26B-A4B-it-UD-Q4_K_XL.gguf` de `unsloth/gemma-4-26B-A4B-it-GGUF` en la revision `c099eb4`. La generacion se hizo solo con el generador, sin LLM en el bucle.

El modelo subyacente es un MoE con 26B totales y 4B activos, lo que reduce el coste por token frente a un denso de 26B. El runtime Loom implementa la inferencia sobre AMD gfx1151 con opciones especificas: `completion_spin_ns=4294967295` para espera activa de finalizaciones en GPU (consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` para reservar el pool de memoria por adelantado en lugar de crecimiento elastico. La tarjeta indica que la decodificacion especulativa y el "reasoning effort" no son aplicables en esta configuracion.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion y hasta 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "no determinado" en la tarjeta; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "no determinado"; no hay evidencia registrada.
- Entrada de imagen: no soportada por Loom (el modelo upstream si la tiene).
- Entrada y salida de audio: no soportadas por Loom (el modelo upstream si las tiene).
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Prototipado de inferencia de Gemma 4 en APU AMD Strix Halo: el paquete permite levantar un endpoint compatible con OpenAI en un Ryzen AI Max+ 395 usando `loom-serve` o Lemonade, sin depender de llama.cpp, para validar el runtime Loom en hardware integrado.
- Evaluacion comparativa de runtimes: util para equipos que quieren medir Loom frente a llama.cpp con el mismo GGUF y las mismas puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`), aunque en este paquete las mediciones aun no se han vuelto a medir.
- Integracion en pipelines de CI/CD de motores de inferencia: los programas `.loom` y el `model.json` con ficheros fuente fijados por sha256 permiten verificar reproducibilidad del despliegue con `loom-fetch`.
- Asistente conversacional local con contexto largo: con 40.960 tokens por peticion, el modelo puede gestionar documentos extensos o conversaciones multi-turno en un equipo de escritorio con GPU integrada AMD.
- Desarrollo de herramientas sobre la API OpenAI: al exponer `/v1/chat/completions`, se puede conectar a clientes existentes (SDKs de OpenAI, frameworks de agentes) para probar flujos de chat antes de confirmar el soporte de tool calling, que en esta tarjeta figura como no determinado.
- Analisis de documentos de hasta 32k tokens: las puertas `golden` y `compare` del benchmark de Loom estan definidas precisamente sobre documentos de 1k a 32k tokens, lo que indica que ese es el rango de uso previsto para validar la calidad del runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados para Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correccion figuran como "not yet re-measured". Tampoco hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El checkpoint es Q4_K_XL sobre un MoE de 26B totales; el peso en disco de los pesos cuantizados no se detalla en la tarjeta.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun los tags `strix-halo` y la seccion de rendimiento.
- Compatibilidad con GPU consumer: no disponible; el paquete esta orientado a APUs AMD con ROCm/hrx-system, no a GPUs NVIDIA.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`), o Lemonade (`lemonade pull loom-draft/unsloth-gemma-4-26B-A4B-it-loom`). La tarjeta advierte de que hrx-loom 0.3.0 y Lemonade publicados todavia no pueden servir estos programas; hasta que haya una release con la revision necesaria, hay que compilar `loom-serve` desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `loom-draft/unsloth-gemma-4-26B-A4B-it-loom` | 26B totales / 4B activos (MoE) | 40.960 tokens (runtime Loom) | MIT | Hugging Face, 0 descargas, 0 likes | Paquete Loom para AMD Strix Halo; gates sin re-medir |
| `unsloth/gemma-4-26B-A4B-it-GGUF` | 26B totales / 4B activos (MoE) | no disponible en la informacion | no disponible en la informacion | Hugging Face (modelo base) | Checkpoint GGUF de origen, `gemma-4-26B-A4B-it-UD-Q4_K_XL.gguf` |
| Gemma 4 26B-A4B-it (modelo original de Google) | 26B totales / 4B activos (MoE) | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Modelo upstream con vision y audio; Loom no soporta esas entradas |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas.

## Limitaciones y advertencias

- Es un draft runtime: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde un commit concreto de loom-port.
- Todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured" en Strix Halo; no hay evidencia registrada de correccion.
- Tool calling y modo thinking figuran como "no determinado"; no se debe asumir su funcionamiento en produccion sin validacion previa.
- El muestreo (temperature, top_k, seed, penalizaciones) tambien figura como "no determinado".
- Sin soporte de imagen ni de audio en Loom, aunque el modelo upstream si los tiene.
- Concurrencia limitada a 1 peticion simultanea.
- Contexto limitado a 40.960 tokens por peticion y salida a 4.096 tokens (preset `max_tokens`).
- Hardware restringido a AMD gfx1151 (Strix Halo); no hay soporte documentado para NVIDIA ni para otras GPUs.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada.
- La licencia del paquete es MIT, pero no se detallan restricciones de la licencia del modelo base Gemma 4 en la informacion disponible; conviene verificar los terminos del modelo upstream antes de uso comercial.
- Repositorio sin descargas ni likes y con 0.0 GB de tamano en la consulta: no hay evidencia de uso en comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-gemma-4-26B-A4B-it-loom
- Modelo base GGUF: https://huggingface.co/unsloth/gemma-4-26B-A4B-it-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/

Nota: los resultados de busqueda web devueltos corresponden a Loom (la herramienta de grabacion de pantalla) y a la marca de ropa Loom, y no guardan relacion con el runtime Loom de ROCm; se han descartado por no ser relevantes.

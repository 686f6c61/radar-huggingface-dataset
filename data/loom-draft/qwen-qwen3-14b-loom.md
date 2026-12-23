# loom-draft/Qwen-Qwen3-14B-loom

## Resumen

`loom-draft/Qwen-Qwen3-14B-loom` no es un modelo nuevo, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `Qwen/Qwen3-14B-GGUF` de Qwen, en concreto el fichero `Qwen3-14B-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (commit `85a695125d`), sin ningun LLM en el bucle de generacion, contra `ROCm/hrx-system` (commit `cffb8e5e85`) con backports de runtime propios.

Su relevancia es de infraestructura mas que de modelado: permite ejecutar Qwen3-14B cuantizado en Q4_K_M sobre GPUs AMD mediante el stack Loom/hrx, con una API compatible con OpenAI (`/v1/chat/completions`). El paquete esta marcado explicitamente como "draft runtime": las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo, y hay que compilar `loom-serve` desde el mismo commit de `loom-port`.

El modelo subyacente es Qwen3-14B, un transformer denso de 14.000 millones de parametros de la familia Qwen3. La tarjeta del paquete declara un contexto de 40.960 tokens por peticion, 1 peticion concurrente y un maximo de 4.096 tokens de salida. El repositorio ocupa 0,0 GB y acumula 73 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-14B); el paquete Loom contiene programas `.loom` generados para el checkpoint GGUF |
| Parametros totales | 14B (heredados del modelo base Qwen/Qwen3-14B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta del paquete) |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado: `Qwen3-14B-Q4_K_M.gguf`) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint origen) empaquetado como programas Loom (`program/*.loom`, `weights.loom`) |
| Modelo base | Qwen/Qwen3-14B-GGUF @ `530227a` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Esquema de tarjeta | `loom-card/3`; generador de tarjeta `7742274` |
| Hardware objetivo | AMD (gfx1151, Ryzen AI Max+ 395 "Strix Halo") |

## Arquitectura y entrenamiento

El paquete no aporta entrenamiento propio: reutiliza el checkpoint `Qwen3-14B-Q4_K_M.gguf` de `Qwen/Qwen3-14B-GGUF` sin modificarlo. La capa anadida es de compilacion y empaquetado: `loom-port` traduce el grafo del modelo a programas `.loom` y genera un `model.json` con los metadatos y ficheros fijados por sha256 (`model.json.lock`). El repositorio incluye `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`, que documentan configuracion, mediciones y evidencia de gates.

El runtime objetivo es `hrx-system` de ROCm sobre GPUs AMD, con dos opciones de servicio relevantes: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo; es el ajuste usado en las mediciones de la tarjeta) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elastico). No se documentan en la informacion disponible datos de entrenamiento, composicion del dataset ni etapas de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno.
- Salida limitada a 4.096 tokens por peticion (preset `max_tokens`).
- Tool calling: estado "no determinado" en la tarjeta del paquete.
- Razonamiento / modo thinking: estado "no determinado"; el campo "reasoning effort" figura como "no aplicable".
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen y entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Inferencia local en GPUs AMD Strix Halo: el paquete esta pensado para ejecutar Qwen3-14B Q4_K_M en un Ryzen AI Max+ 395 (gfx1151) mediante `loom-serve`, evitando depender de CUDA. Es el escenario principal declarado por el autor.
- Sustitucion de llama.cpp en entornos ROCm: la tarjeta define gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `logits`) que comparan token a token contra una referencia de llama.cpp sobre el mismo GGUF; util para equipos que quieren validar un runtime alternativo antes de migrar.
- Servicio de chat con API OpenAI: al exponer `/v1/chat/completions`, se puede apuntar un cliente existente (SDK de OpenAI, frameworks de orquestacion) a `http://127.0.0.1:8080` sin cambiar el codigo de integracion.
- Procesamiento de documentos de hasta ~40k tokens: analisis y resumen de contratos, informes o expedientes que caben en la ventana de 40.960 tokens, con respuestas de hasta 4.096 tokens.
- Evaluacion de runtime y no de modelo: los gates de la tarjeta (`kl`, `compare`, `consistency`, `decision`) permiten medir la fidelidad numerica del runtime Loom frente a la matematica exacta del GGUF en f32, util para ingenieros de compiladores y kernels.
- Prototipado en Lemonade: la tarjeta documenta `lemonade pull loom-draft/Qwen-Qwen3-14B-loom`, aunque advierte de que la version publicada de Lemonade todavia no puede servir estos programas; sirve para preparar flujos de trabajo de cara a futuras releases de `hrx-loom`.
- Despliegue de un solo usuario en estacion de trabajo: con 1 peticion concurrente y pool de memoria fijo, encaja en escenarios de asistente personal o herramienta interna de baja concurrencia, no en servicios multi-tenant.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta del paquete no incluye cifras de MMLU, HumanEval, GSM8K ni similares, y la seccion "Performance vs llama.cpp" para Strix Halo (gfx1151) indica que los resultados "not yet re-measured". Todos los gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured", es decir, sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la tarjeta. Para un modelo de 14B en Q4_K_M, el peso ronda los 8-9 GB, a lo que hay que sumar la cache KV para 40.960 tokens de contexto y el pool de memoria fijo que reserva `--pool_backing=fixed`; el total real no esta medido en la informacion proporcionada.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). No se mencionan otras GPU en la documentacion del paquete.
- Compatibilidad con GPU consumer: el paquete esta orientado a APU AMD Strix Halo con memoria unificada; no hay datos de ejecucion en RTX 4090, A100 ni H100, y el stack (`hrx-system`, `hrx-loom`) es especifico de ROCm/AMD.
- Opciones de despliegue: `loom-serve` (compilado desde `loom-port` commit `85a695125d` mientras no haya release con esa revision), `loom-fetch` para descargar el paquete desde Hugging Face, y Lemonade (`lemonade pull loom-draft/Qwen-Qwen3-14B-loom`), con la advertencia de que la version publicada de Lemonade todavia no puede servir estos programas.
- Ajustes de ejecucion documentados: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles; las mediciones de rendimiento frente a llama.cpp no se han vuelto a medir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/Qwen-Qwen3-14B-loom` | 14B (denso) | 40.960 tokens | Programas Loom sobre GGUF Q4_K_M; runtime `loom-serve` (AMD/ROCm) | MIT | Draft runtime; gates sin re-medir |
| `Qwen/Qwen3-14B-GGUF` | 14B (denso) | No disponible en la informacion proporcionada | GGUF; runtime llama.cpp y derivados | No disponible en la informacion proporcionada | Checkpoint origen, publicado por Qwen |
| `Qwen/Qwen3-14B` | 14B (denso) | No disponible en la informacion proporcionada | Pesos originales (safetensors); vLLM, TGI, transformers | No disponible en la informacion proporcionada | Modelo base de la familia |

La comparativa se limita a las variantes de Qwen3-14B porque la informacion proporcionada no incluye datos de modelos alternativos de otros autores. La diferencia entre las tres filas no es de calidad de modelo, sino de empaquetado y runtime: el paquete Loom anade compilacion de kernels y una API OpenAI sobre el mismo checkpoint GGUF.

## Limitaciones y advertencias

- Estado de borrador: la tarjeta advierte de que los programas provienen de un commit concreto de `loom-port` (`85a695125d`) y de que `hrx-loom` 0.3.0 y Lemonade publicados no pueden servirlos; hay que compilar `loom-serve` con Bazel (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`).
- Ausencia de evidencia de correctitud: todos los gates figuran como "not yet re-measured"; no hay mediciones de rendimiento ni comparativa frente a llama.cpp para Strix Halo.
- Funcionalidades sin determinar: tool calling, razonamiento/thinking y muestreo aparecen como "not determined"; no se debe asumir su funcionamiento en produccion.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta despliegues multi-usuario.
- Salida acotada a 4.096 tokens por peticion, independientemente de que el contexto de entrada sea de 40.960 tokens.
- Dependencia de hardware: el paquete esta generado para `amdgpu` y gfx1151; no hay soporte documentado para CUDA ni para otras GPU.
- Consumo de CPU: el ajuste `completion_spin_ns=4294967295` realiza espera activa y consume CPU mientras hay trabajo en GPU en vuelo.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la tarjeta del paquete; son los inherentes al modelo base Qwen3-14B, no evaluados aqui.
- Licencia MIT declarada en el paquete; la licencia del modelo base no aparece en la informacion proporcionada, por lo que conviene verificarla en el repositorio de Qwen antes de uso comercial.
- Idiomas soportados no disponibles: no se puede confirmar el comportamiento multilingue a partir de esta ficha.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen3-14B-loom
- Checkpoint base: https://huggingface.co/Qwen/Qwen3-14B-GGUF (revision `530227a`)
- Repositorio `hrx-system` (ROCm): https://github.com/ROCm/hrx-system (commit `cffb8e5e85`)
- Repositorio `loom-port`: https://github.com/loom-fun/loom-port (commit `85a695125d5336f3c8181ad08d9732ee4263f94f`)
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/

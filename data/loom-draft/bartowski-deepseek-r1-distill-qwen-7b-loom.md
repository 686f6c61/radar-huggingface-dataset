# loom-draft/bartowski-DeepSeek-R1-Distill-Qwen-7B-loom

## Resumen

`loom-draft/bartowski-DeepSeek-R1-Distill-Qwen-7B-loom` es un paquete de despliegue para el runtime Loom (ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF `DeepSeek-R1-Distill-Qwen-7B-Q4_K_M.gguf` de bartowski, derivado a su vez del modelo DeepSeek-R1-Distill-Qwen-7B de DeepSeek. No es un modelo nuevo ni un fine-tuning: los pesos son los originales de la destilacion de R1 sobre la base Qwen2.5-7B, y lo que aporta este repositorio es la conversion a programas `.loom` y una tarjeta `model.json` generada con `loom-port` (sin LLM en el bucle).

El objetivo es ejecutar el modelo sobre GPUs AMD con arquitectura Strix Halo mediante el servidor `loom-serve`, exponiendo una API compatible con OpenAI (`/v1/chat/completions`). La model card reporta ventajas de decodificacion frente a llama.cpp ROCm en contextos largos (hasta +30 % a 32k tokens), a costa de un prefill notablemente mas lento en documentos largos.

Es relevante porque ilustra una via alternativa de despliegue para hardware AMD integrado (APU Strix Halo) con cuantizacion Q4_K_M, aunque el propio autor lo marca como runtime en borrador (draft) y la compuerta de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figura sin evidencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-7B destilada de DeepSeek-R1); detalles finos no disponibles en la informacion proporcionada |
| Parametros totales | 7B (segun nombre del modelo base DeepSeek-R1-Distill-Qwen-7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun preset de Loom); el GGUF base soporta hasta 65.536 en llama.cpp segun los argumentos de referencia |
| Tipos de cuantizacion | Q4_K_M (unica incluida en este paquete) |
| Idiomas soportados | no disponibles en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |
| Modelo base | bartowski/DeepSeek-R1-Distill-Qwen-7B-GGUF |
| Runtime | Loom / hrx-loom (loom-serve), ROCm/hrx-system |
| API | OpenAI-style `/v1/chat/completions` |
| Concurrencia | 1 peticion concurrente |
| Max output tokens | 4.096 (preset `max_tokens`) |
| Tool calling | no soportado en este paquete (marcado "not applicable") |
| Modo razonamiento | no soportado en este paquete (marcado "not applicable") |
| Decodificacion especulativa | no aplicable (sin cabeza MTP en el GGUF ni drafter publicado) |

## Arquitectura y entrenamiento

El modelo subyacente es la destilacion DeepSeek-R1-Distill-Qwen-7B: un transformer decoder-only basado en Qwen2.5-7B afinado con trazas de razonamiento generadas por DeepSeek-R1. Los pesos no se han modificado en este repositorio; el paquete Loom contiene los mismos tensores del GGUF `Q4_K_M` de bartowski, reexpresados como programas `.loom` (kernels generados) y una tarjeta `model.json`.

La innovacion tecnica de este repositorio no esta en el modelo sino en el runtime: `loom-port` (commit `85a695125d`) genera el paquete contra ROCm/hrx-system (`cffb8e5e85`) con backports de runtime. La model card recomienda `completion_spin_ns=4294967295` (espera activa de completions en GPU) y `--pool_backing=fixed` (memoria preasignada) para las mediciones de rendimiento. No se proporcionan datos de tokens de entrenamiento, composicion del dataset ni proceso de RLHF/DPO, ya que corresponden al modelo base y no se detallan aqui.

## Capacidades

- Generacion de texto autoregresiva en un solo flujo (1 peticion concurrente).
- Razonamiento tipo cadena de pensamiento heredado del modelo base (etiquetas think en el modelo original), aunque la tabla de features de este paquete marca "reasoning / thinking" como "not applicable", lo que sugiere que el preset no lo expone como funcionalidad.
- Contexto de hasta 40.960 tokens por peticion (segun preset de Loom).
- Salida maxima de 4.096 tokens por peticion.
- API compatible con OpenAI (`/v1/chat/completions`).
- Tool calling: no soportado en este paquete.
- Agentes / multi-step: no soportado explicitamente; la concurrencia limitada a 1 peticion y la ausencia de tool calling lo hacen poco adecuado para flujos agenticos complejos.
- Multilingue: no disponible en la informacion proporcionada.
- Vision, audio, image input: no aplicable segun la model card.
- Decodificacion especulativa: no aplicable (sin MTP head ni drafter).

## Casos de uso

- Inferencia local en APUs AMD Strix Halo: el paquete esta disenado para ejecutarse con `loom-serve` sobre `amdgpu://` y ofrece un servidor compatible con OpenAI, util para prototipos en hardware integrado AMD con Q4_K_M.
- Asistente de chat de un solo usuario: con 1 peticion concurrente y 40.960 tokens de contexto, encaja en escenarios de escritorio donde un usuario consulta documentos medianos o mantiene conversaciones largas.
- Analisis de documentos de hasta ~32k tokens: la decodificacion se mantiene en 28,3 tok/s a 32k de contexto segun la model card, aunque el prefill de documentos largos es lento (157,7 tok/s a 32k), por lo que es mas adecuado para preguntas sobre documentos ya cargados que para cargas repetidas.
- Razonamiento matematico y problemas logicos de un solo turno: el modelo base DeepSeek-R1-Distill-Qwen-7B esta entrenado con trazas de razonamiento, util para resolver problemas con la salida limitada a 4.096 tokens.
- Generacion de codigo en modo interactivo: valido para autocompletado y explicaciones de codigo en un IDE local, siempre que no se requiera tool calling ni ejecucion de funciones.
- Evaluacion y benchmarking de runtimes: el paquete incluye datos de rendimiento frente a llama.cpp ROCm en Strix Halo, por lo que sirve como caso de prueba para comparar motores de inferencia en AMD.
- Entornos sin conectividad: al ser un paquete local con runtime propio, es adecuado para despliegues on-premise donde no se quiere depender de servicios en la nube.

## Benchmarks y rendimiento

Rendimiento medido por el autor en AMD DevLab Dispatch Strix Halo (limite de 85 W), frente a llama.cpp ROCm `llamacpp-rocm/b1412`:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 47,9 | +4 % |
| Decode tok/s, contexto 2k | 45,7 | +4 % |
| Decode tok/s, contexto 32k | 28,3 | +30 % |
| Prefill tok/s, documento 1k | 1310,1 | -7 % |
| Prefill tok/s, documento 2k | 1104,0 | -21 % |
| Prefill tok/s, documento 8k | 515,8 | -59 % |
| Prefill tok/s, documento 16k | 293,7 | -74 % |
| Prefill tok/s, documento 32k | 157,7 | -83 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

Metodologia segun la model card: mismo GGUF, mismo runner, mismos prompts; Loom con espera activa; valores medianos de 3 sesiones; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Medicion del 2026-12-19 en AMD Strix Halo (runner X2-LA03-S04-D06), Linux, hrx-loom `loom-serve` de loom-port `85a695125d`.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El GGUF Q4_K_M de un modelo de 7B suele ocupar aproximadamente 4,5-5 GB en pesos, mas overhead de contexto KV; el paquete usa `--pool_backing=fixed` para preasignar memoria.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada); el runtime Loom usa `amdgpu://` y la model card cita la familia ROCm/hrx-system.
- GPU NVIDIA: no disponible; el paquete esta generado para ROCm y el runtime Loom no documenta soporte CUDA en esta informacion.
- Cabida en consumer GPU: no confirmado; el foco declarado es Strix Halo, no GPUs discretas de consumo.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit `85a695125d` de loom-port) y Lemonade (`lemonade pull loom-draft/bartowski-DeepSeek-R1-Distill-Qwen-7B-loom`). Se advierte que hrx-loom 0.3.0 publicado y Lemonade aun no pueden servir estos programas sin el build del commit indicado.
- Latencia y throughput: ver tabla de benchmarks (47,9 tok/s decode en prompt corto, 28,3 tok/s a 32k de contexto; prefill de 157,7 a 1310,1 tok/s segun longitud).
- Concurrencia: 1 peticion concurrente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/bartowski-DeepSeek-R1-Distill-Qwen-7B-loom` (este) | 7B | 40.960 tokens por peticion (preset Loom) | `.loom` + GGUF Q4_K_M | MIT | Hugging Face, runtime Loom (draft) |
| `bartowski/DeepSeek-R1-Distill-Qwen-7B-GGUF` | 7B | hasta 65.536 en llama.cpp (segun argumentos de referencia) | GGUF (multiples cuantizaciones) | MIT | Hugging Face, llama.cpp, Ollama, LM Studio |
| DeepSeek-R1-Distill-Qwen-7B (original, deepseek-ai) | 7B | no disponible en la informacion proporcionada | safetensors | MIT | Hugging Face, vLLM, TGI, transformers |
| Otros destilados R1 de 7B (p. ej. R1-Distill-Llama-8B) | 8B | no disponible en la informacion proporcionada | safetensors / GGUF | MIT | Hugging Face |

La diferencia clave frente al GGUF de bartowski no esta en el modelo sino en el runtime: Loom ofrece decodificacion mas rapida en contextos largos en Strix Halo a cambio de un prefill mas lento y de un ecosistema mucho menos maduro (runtime en borrador, sin tool calling, sin decodificacion especulativa).

## Limitaciones y advertencias

- Runtime en borrador: la model card indica explicitamente que hrx-loom 0.3.0 publicado y Lemonade no pueden servir estos programas sin compilar `loom-serve` desde el commit `85a695125d` de loom-port.
- Compuertas de correccion sin evidencia: `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card; no hay validacion publicada frente a la referencia de llama.cpp.
- Sin tool calling ni modo razonamiento expuesto en el preset, a pesar de que el modelo base esta entrenado con trazas de razonamiento.
- Concurrencia limitada a 1 peticion, lo que descarta cargas de servidor multiusuario.
- Prefill lento en documentos largos: hasta -83 % frente a llama.cpp a 32k tokens, penalizando cargas repetidas de contexto extenso.
- Salida maxima de 4.096 tokens, insuficiente para tareas de generacion muy larga.
- Sin datos de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion proporcionada.
- Idiomas soportados no documentados en este paquete.
- Licencia MIT del paquete; conviene verificar la licencia del modelo base y del GGUF de bartowski antes de uso comercial, aunque ambos figuran como MIT.
- Riesgo de alucinacion y sesgos propios de un modelo destilado de 7B: no se documentan evaluaciones de seguridad ni de sesgo en la informacion disponible.
- Dependencia de hardware AMD Strix Halo y del stack ROCm/hrx-system; no hay soporte documentado para NVIDIA ni para GPUs discretas AMD en esta informacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-DeepSeek-R1-Distill-Qwen-7B-loom
- Modelo base GGUF: https://huggingface.co/bartowski/DeepSeek-R1-Distill-Qwen-7B-GGUF
- Repositorio loom-port (commit de referencia): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50526165701
- Fichero info.json con datos brutos de rendimiento: https://huggingface.co/loom-draft/bartowski-DeepSeek-R1-Distill-Qwen-7B-loom/blob/main/info.json

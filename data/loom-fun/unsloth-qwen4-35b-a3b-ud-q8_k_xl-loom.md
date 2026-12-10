# loom-fun/unsloth-Qwen4-35B-A3B-UD-Q8_K_XL-loom

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje y vision de tipo Mixture-of-Experts (MoE) desarrollado por el equipo Qwen (Alibaba). Esta ficha concreta, publicada por el usuario loom-fun, no es un modelo nuevo entrenado desde cero, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) construido sobre el checkpoint GGUF sin modificar `unsloth/Qwen4-35B-A3B-GGUF`, en su cuantizacion `UD-Q8_K_XL`. El paquete esta pensado para ejecutarse en hardware AMD, especificamente en el SoC Ryzen AI Max+ 395 "Strix Halo", mediante el motor `loom-serve` del ecosistema Loom (ROCm/hrx-system).

El modelo base combina 35 mil millones de parametros totales con 3 mil millones activos por token, lo que lo situa en la categoria de MoE de activacion dispersa orientado a eficiencia de inferencia. Incluye capacidades multimodales (pipeline `image-text-to-text`), decodificacion especulativa mediante un modulo MTP (Multi-Token Prediction) y soporte de modo de razonamiento opcional. La relevancia de este paquete radica en que demuestra inferencia de un modelo de 35B en un SoC de consumo con memoria unificada, con rendimiento medido y comparado frente a llama.cpp ROCm.

La licencia del paquete es MIT, heredada del checkpoint base. El paquete incluye presets de servicio (`chat` y `chat-1m`) y datos de rendimiento medidos en runners AMD DevLab Dispatch, con velocidades de decodificacion cercanas al 97 % del roofline de memoria del hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; incluye modulo MTP para decodificacion especulativa |
| Parametros totales | 35 mil millones (35B) |
| Parametros activos | 3 mil millones (3B) por token |
| Longitud de contexto | 1.048.576 tokens (preset `chat-1m`); preset `chat` con contexto menor no especificado |
| Tipos de cuantizacion | Q8_K_XL (UD, unsloth dynamic); MTP en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint de 2 shards: `Qwen4-35B-A3B-UD-Q8_K_XL-00001-of-00002.gguf`), empaquetado como programa Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts de activacion dispersa: 35B parametros totales de los cuales solo 3B se activan por token, lo que reduce el coste computacional por token manteniendo la capacidad representacional de un modelo grande. El checkpoint incluye un cabezal MTP (Multi-Token Prediction) que actua como modelo borrador para decodificacion especulativa, empaquetado aparte en cuantizacion Q8_0 (`MTP/mtp-Qwen4-35B-A3B-Q8_0.gguf`). El pipeline declarado es `image-text-to-text`, lo que indica un encoder o proyector multimodal integrado, aunque la informacion disponible no detalla su arquitectura interna.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO) en la informacion proporcionada. La model card del paquete Loom no documenta el proceso de entrenamiento del modelo base, solo el proceso de empaquetado y despliegue. La innovacion tecnica destacable de este paquete es la integracion de decodificacion especulativa con MTP en el motor `loom-serve`, con una tasa de aceptacion de tokens borrador del 69 % en configuracion de un solo stream.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento opcional controlable mediante `chat_template_kwargs` (`enable_thinking`).
- Procesamiento de vision e imagenes: pipeline `image-text-to-text`, lo que permite entrada de imagen junto con texto.
- Decodificacion especulativa con modulo MTP: aceptacion medida del 69 % de tokens borrador.
- Servicio multi-stream: hasta 4 peticiones paralelas con agregacion de throughput (medido).
- Contexto largo: preset `chat-1m` con hasta 1.048.576 tokens por peticion.
- Compatibilidad con API estilo OpenAI (`/v1/chat/completions`) a traves de `loom-serve`.
- Soporte de muestreo recomendado (`temperature 1.0, top_p 0.95, top_k 20`) y modo greedy.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos largos en local: con el preset `chat-1m` el modelo puede procesar peticiones de hasta 1.048.576 tokens; una peticion de 1.048.488 tokens se completo en 940 s en Strix Halo, lo que lo hace viable para resumir o consultar corpus extensos sin salir del equipo.
- Asistente multimodal en estacion de trabajo AMD: al aceptar entrada de imagen y texto, puede usarse para describir capturas, diagramas o documentos escaneados en un flujo de trabajo local con `loom-serve`.
- Servicio de chat con razonamiento controlable: el flag `enable_thinking` permite alternar entre respuestas directas y cadenas de razonamiento, util para integrar en interfaces donde la latencia importa (modo directo) o donde la precision importa (modo pensamiento).
- Inferencia en hardware de consumo con memoria unificada: el paquete esta optimizado para Ryzen AI Max+ 395, lo que permite desplegar un MoE de 35B en un equipo personal sin GPU dedicada de datacenter.
- Servicio multi-usuario ligero: con 4 streams agregados a 122,9 tok/s (muestreo recomendado), puede atender a un pequeno equipo de desarrollo como backend de chat interno.
- Evaluacion y benchmarking de motores de inferencia: el paquete incluye metodologia y datos comparativos frente a llama.cpp ROCm, util para reproducir pruebas de rendimiento en hardware AMD.
- Procesamiento por lotes de prompts largos: con prefill de 2.336 tok/s a 32k tokens de documento, es adecuado para tareas de ingestion de documentacion y generacion de resumenes en lote.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo a 85 W, comparado con llama.cpp ROCm `llamacpp-rocm/b1397` usando el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto, muestreo recomendado | 59,8 | +108 % | 97 % |
| Decode tok/s, prompt corto, greedy | 59,1 | +104 % | 96 % |
| Decode tok/s, contexto 2k, muestreo recomendado | 50,0 | +83 % | 92 % |
| Decode tok/s, contexto 2k, greedy | 65,4 | +117 % | 90 % |
| Decode tok/s, contexto 32k, muestreo recomendado | 53,7 | no disponible | 93 % |
| Decode tok/s, contexto 32k, greedy | 55,9 | +108 % | 94 % |
| Prefill tok/s, documento 1k | 1945,3 | +142 % | 34 % |
| Prefill tok/s, documento 2k | 2387,8 | +176 % | 32 % |
| Prefill tok/s, documento 8k | 2574,5 | +175 % | 38 % |
| Prefill tok/s, documento 16k | 2422,8 | +176 % | 39 % |
| Prefill tok/s, documento 32k | 2336,0 | +195 % | 45 % |
| 4 streams, decode agregado, muestreo recomendado | 122,9 | +70 % | 48 % |
| 4 streams, decode agregado, greedy | 127,2 | +64 % | 49 % |
| Tokens borrador aceptados (especulativa) | 69 % | n/a | n/a |

Mediciones adicionales del preset `chat-1m` (run 47728693157): decode 58,3 tok/s, decode a 32k de contexto 57,4 tok/s, 4 streams 126,1 tok/s, y una peticion de 1.048.488 tokens completada en 940 s. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el preset `chat-1m` requiere `--memory_bytes=110000000000` (110 GB) con `--pool_backing=elastic`; el preset `chat` usa `--pool_backing=fixed` con un pool de memoria preasignado de tamano no especificado.
- Hardware objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (SoC con memoria unificada); mediciones realizadas en runners AMD DevLab Dispatch a 85 W.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el paquete esta orientado a `amdgpu://` via ROCm y no documenta soporte para otras GPU.
- Cabe en GPU de consumo: el modelo cuantizado en Q8_K_XL ocupa varios decenas de GB, por lo que requiere memoria unificada amplia (Strix Halo) o multiples GPU; no se documenta su ejecucion en una RTX 4090 de 24 GB.
- Despliegue: `loom-serve` (pipx `hrx-loom[hf]==0.3.0`), `loom-fetch` para descarga, y Lemonade (`lemonade pull`). No se documenta soporte de vLLM, llama.cpp, Ollama o TGI para este paquete concreto (llama.cpp se usa solo como referencia de comparacion).
- Latencia y throughput: decode 59,8 tok/s (1 stream, muestreo recomendado), 122,9 tok/s agregados con 4 streams, prefill 1.945–2.574 tok/s segun longitud del documento; peticion de ~1M tokens en 940 s.
- Ajuste de rendimiento: `completion_spin_ns=4294967295` activa espera activa de completaciones GPU (consume CPU mientras hay trabajo en vuelo); las mediciones usan este ajuste.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este paquete Loom) | 35B | 3B | 1.048.576 (preset chat-1m) | MIT | Hugging Face, formato Loom/GGUF |
| Qwen4-35B-A3B (GGUF unsloth, sin empaquetar) | 35B | 3B | no disponible | MIT | Hugging Face, GGUF |
| llama.cpp ROCm (motor, no modelo) | n/a | n/a | 65.536 en la prueba | MIT | Referencia de comparacion en la model card |

No se dispone de datos de otros modelos de la misma categoria (MoE ~35B con 3B activos) en la informacion proporcionada, por lo que la comparativa se limita al checkpoint base y al motor de referencia. No disponible para comparaciones de rendimiento de calidad frente a alternativas.

## Limitaciones y advertencias

- El paquete esta disenado y medido exclusivamente para AMD Strix Halo con `loom-serve`; su rendimiento en otro hardware no esta documentado y puede degradarse notablemente.
- El preset `chat-1m` exige 110 GB de memoria y `--pool_backing=elastic`; no es viable en equipos con menos memoria unificada.
- El prefill alcanza solo el 32–45 % del roofline, por lo que la latencia de prompts largos es el principal cuello de botella (940 s para una peticion de ~1M tokens).
- La tasa de aceptacion de decodificacion especulativa (69 %) es una medicion agregada; puede variar segun el dominio del texto.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma del modelo base en la informacion proporcionada.
- La licencia MIT del paquete se hereda del checkpoint base; conviene verificar las condiciones del modelo Qwen original antes de uso comercial, ya que la model card no detalla restricciones adicionales.
- Los datos de rendimiento provienen de runners que difieren entre sesiones; los margenes dentro de ±3 % se consideran empate segun la propia metodologia.
- El paquete tiene 703 descargas y 0 likes en el momento de la consulta, lo que indica validacion comunitaria limitada.
- No se documenta soporte de tool calling, agentes ni capacidades multilingues; no asumir su disponibilidad en produccion sin verificacion.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-fun/unsloth-Qwen4-35B-A3B-UD-Q8_K_XL-loom
- Checkpoint base GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio del motor Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark DevLab Dispatch: https://github.com/loom-fun/loom-skills/actions/runs/47728693157

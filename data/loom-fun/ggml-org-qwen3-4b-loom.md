# loom-fun/ggml-org-Qwen3-4B-loom

## Resumen

Qwen3-4B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `Qwen3-4B-Q4_K_M.gguf`, publicado por el usuario loom-fun. No es un modelo entrenado desde cero ni un fine-tune: es una distribucion optimizada del Qwen3-4B original de Alibaba para ejecutarse sobre el runtime `loom-serve` en GPUs AMD concretas, el Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB). El paquete se genero con el flujo de trabajo loom-skills y esta pensado para el ecosistema Loom, con integracion directa en Lemonade.

El modelo subyacente es Qwen3-4B, un transformer denso de 4.000 millones de parametros de la familia Qwen3, con soporte de modo de razonamiento opcional (etiquetas think) y una ventana de contexto nativa de 32.768 tokens ampliable hasta 131.072 mediante YaRN. La aportacion de este paquete no es la calidad del modelo, sino el rendimiento del motor: segun la model card, Loom supera a llama.cpp ROCm y Vulkan entre un 17 % y un 43 % en prefill y decodificacion en Strix Halo, con decodificacion especulativa DFlash que acepta el 58 % de los tokens redactados.

Es relevante porque demuestra una via de despliegue de LLM en hardware AMD de consumo y estaciones de trabajo con aceleracion ROCm, un nicho donde el soporte de motores esta menos maduro que en CUDA. La licencia MIT del paquete facilita su adopcion comercial, aunque las condiciones del modelo base Qwen3 deben verificarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), con decodificacion especulativa DFlash en el runtime Loom |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos; hasta 131.072 con YaRN (segun Qwen3) |
| Tipos de cuantizacion | Q4_K_M (GGUF empaquetado); el runtime admite el formato GGUF |
| Idiomas soportados | no disponible en la model card; el modelo base Qwen3 es multilingue |
| Licencia | MIT (paquete); licencia del modelo base Qwen3-4B segun su propia tarjeta |
| Formato de pesos | GGUF (`Qwen3-4B-Q4_K_M.gguf`) dentro de un paquete Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo: redistribuye el GGUF oficial de `ggml-org/Qwen3-4B-GGUF` en cuantizacion Q4_K_M. La arquitectura es la del Qwen3-4B original: un transformer denso decoder-only con atencion por cabezas agrupadas (GQA), RoPE y una ventana de contexto nativa de 32.768 tokens ampliable a 131.072 con escalado YaRN. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden a la tarjeta del modelo base Qwen3-4B.

La innovacion tecnica del paquete reside en el runtime Loom: `loom-serve` con `completion_spin_ns=4294967295` (espera activa de las finalizaciones de GPU) y `--pool_backing=fixed` (reserva del pool de memoria por adelantado). Ademas, incorpora decodificacion especulativa con un modelo borrador DFlash (`Qwen3-4B-DFlash.Q8_0.gguf`, de AtomicChat) con profundidad de borrador 3 en Loom, frente a `--spec-draft-n-max 15` en llama.cpp. La tarjeta reporta una tasa de aceptacion del 58 % de tokens redactados.

## Capacidades

- Generacion de texto y conversacion multi-turno en el modelo subyentente Qwen3-4B.
- Razonamiento con modo pensamiento opcional (etiquetas think), desactivable mediante `chat_template_kwargs.enable_thinking: false`.
- Generacion de codigo y matematicas, capacidades heredadas del modelo base Qwen3.
- Servicio de API compatible con OpenAI (`/v1/chat/completions`) a traves de `loom-serve`.
- Decodificacion especulativa DFlash integrada en el runtime para acelerar la generacion.
- Soporte de multiples flujos concurrentes (la tarjeta reporta 4 streams agregados).
- Soporte multilingue: no detallado en la model card; depende del modelo base.
- Tool calling y function calling: no documentado en la informacion disponible.

## Casos de uso

- Prototipado de asistentes conversacionales en hardware AMD: el paquete permite levantar un endpoint compatible con OpenAI en una Strix Halo o R9700 con un solo comando (`loom-fetch` + `loom-serve`), adecuado para equipos que desarrollan sobre ROCm sin GPU NVIDIA.
- Inferencia de baja latencia en escritorio: con 99,7 tok/s de decodificacion en contexto corto en Strix Halo, sirve para asistentes interactivos donde la respuesta percibida importa, como autocompletado o chat en vivo.
- Procesamiento de documentos largos: el prefill de 2.948 tok/s con documentos de 2k tokens y la ventana de 32k permiten resumir o extraer informacion de contratos, informes o articulos en una sola pasada.
- Servicio multiusuario ligero: con 4 streams agregando 257,4 tok/s, puede atender a un pequeno equipo interno en una unica GPU de estacion de trabajo.
- Evaluacion comparativa de motores de inferencia: util como referencia reproducible para medir Loom frente a llama.cpp ROCm o Vulkan con el mismo GGUF y los mismos prompts.
- Despliegue en entornos con requisitos de licencia permisiva: el paquete es MIT y el modelo base Qwen3 tiene licencia Apache 2.0, lo que simplifica la integracion en productos comerciales.
- Educacion e investigacion en hardware AMD: permite experimentar con decodificacion especulativa y ajuste de pools de memoria en GPUs Radeon sin infraestructura en la nube.

## Benchmarks y rendimiento

La model card publica mediciones de throughput en Strix Halo (gfx1151) frente a llama.cpp ROCm b1374 y Vulkan b12211, con el mismo GGUF y los mismos prompts. Medianas de 6 sesiones (4 para streams):

| Metrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decodificacion tok/s, prompt corto | 99,7 | +35 % | 56 % |
| Decodificacion tok/s, contexto 2k | 81,9 | +18 % | 48 % |
| Decodificacion tok/s, contexto 32k | 28,5 | -19 % | 90 % |
| Prefill tok/s, documento 1k | 2.869,9 | +33 % | 50 % |
| Prefill tok/s, documento 2k | 2.948,4 | +38 % | 53 % |
| Prefill tok/s, documento 8k | 2.364,7 | +39 % | 52 % |
| Prefill tok/s, documento 16k | 1.770,0 | +36 % | 48 % |
| Prefill tok/s, documento 32k | 1.242,3 | +43 % | 47 % |
| 4 streams, decodificacion agregada tok/s | 257,4 | +17 % | 74 % |
| Decodificacion especulativa, tokens aceptados | 58 % | n/a | n/a |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible; los datos anteriores son exclusivamente de rendimiento del motor.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_M de un modelo de 4.000 millones ocupa aproximadamente 2,5-3 GB; con el modelo borrador DFlash en Q8_0 y el pool de memoria fijo, el consumo total se situa en torno a 4-5 GB (estimacion, no confirmada en la tarjeta).
- GPUs objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- Compatibilidad con GPU de consumo: no documentada; el paquete esta orientado a las dos plataformas AMD anteriores, no a NVIDIA ni a Radeon consumer genericas.
- Despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull loom-fun/ggml-org-Qwen3-4B-loom`). No se mencionan vLLM, llama.cpp, Ollama ni TGI como opciones para este paquete.
- Latencia y throughput: ver tabla de benchmarks; 99,7 tok/s de decodificacion en contexto corto y 28,5 tok/s a 32k en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-4B-loom (este paquete) | 4.000 M | 32k (131k con YaRN) | MIT (paquete) | Optimizado para Loom en AMD Strix Halo y R9700 |
| Qwen3-4B-GGUF (ggml-org) | 4.000 M | 32k (131k con YaRN) | segun Qwen3 | Mismo checkpoint, sin optimizacion de runtime |
| llama.cpp ROCm b1374 / Vulkan b12211 | 4.000 M | 65k configurado en las pruebas | MIT | Motor generico; la tarjeta lo usa como referencia, con menor throughput en prefill |

No se dispone de datos de calidad comparada con otros modelos de 4.000 millones en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete esta atado a hardware AMD especifico (gfx1151 y gfx1201); no es portable a otras GPUs sin verificacion previa.
- Los benchmarks los publica el propio desarrollador del runtime y comparan contra mediciones de fechas distintas (llama.cpp el 2026-11-13, Loom el 2026-12-01) en runners distintos; el margen de ruido admitido es de +-3 %.
- En contexto de 32k, Loom rinde un 19 % por debajo del mejor llama.cpp en decodificacion, aunque alcanza el 90 % del roofline.
- Riesgo de alucinacion y sesgos: propios del modelo base Qwen3-4B, no evaluados en esta tarjeta.
- La licencia MIT cubre el paquete de despliegue; el uso comercial del modelo base Qwen3-4B debe regirse por su propia licencia.
- La model card no documenta idiomas soportados, tool calling ni calidad en tareas especificas; conviene validar antes de produccion.
- Dependencia de la version `hrx-loom 0.3.0` y de un modelo borrador externo (DFlash) para la decodificacion especulativa.

## Enlaces

- Hugging Face: https://huggingface.co/loom-fun/ggml-org-Qwen3-4B-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen3-4B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Modelo borrador DFlash: AtomicChat/Qwen3-4B-DFlash-GGUF
- Medicion llama.cpp (run 43376548212): https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300485
- Medicion Loom (run 46566520817): https://github.com/loom-fun/loom-skills/actions/runs/46566520817

# kingjones777/PhoneLLM-Alpha-1-ROCmFP4-STRIX-LEAN-GGUF

## Resumen

PhoneLLM Alpha 1 es un modelo de lenguaje de 30B de parametros totales con arquitectura Mixture-of-Experts (MoE) y 3B de parametros activos, desarrollado por el equipo de Pipecat/Daily como un fine-tune de parametros completos de NVIDIA Nemotron 3 Nano 30B-A3B. Esta disenado especificamente como la etapa LLM de pipelines de voz conversacional: entrada y salida exclusivamente de texto, pensado para integrarse entre un sistema STT/ASR y un motor TTS, con soporte nativo de tool calling y function calling orientado a agentes.

La ficha corresponde a la variante cuantizada **ROCmFP4 STRIX_LEAN** (ftype 106), publicada por kingjones777 para GPUs AMD Strix Halo (gfx1151) con soporte de ROCm y Vulkan desde un mismo binario. Ocupa 15,91 GiB partiendo de un origen BF16 de 58,8 GiB, con un promedio de 4,32 bits por peso. Es la variante mas pequena de la escalera de seis niveles del autor y, segun sus mediciones, la que no presenta perdida medible frente a variantes de 30 GiB en la sonda de tool calling (3/5 aciertos, identico a los niveles Q8 y superior al control BF16 con 1/5).

Su relevancia actual radica en que demuestra que es posible ejecutar un modelo MoE de 30B en hardware de consumo tipo Strix Halo con cuantizacion de 4 bits y mantener capacidad de invocacion de herramientas, algo critico para agentes de voz donde el presupuesto de latencia total es de ~1500 ms y el objetivo de time-to-first-token del LLM es de ~650 ms.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con capas recurrentes, derivada de NVIDIA Nemotron 3 Nano 30B-A3B |
| Parametros totales | 31.577.940.288 (segun metadatos del Hub) |
| Parametros activos | 3B (A3B, segun la denominacion del modelo base) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de lanzamiento con `-c 32768`) |
| Tipos de cuantizacion | ROCmFP4 (4,25 y 4,5 bits/peso), Q8_0 (cabeza de salida), Q5_1 (embeddings de entrada), FP32 (routers, capas recurrentes, normas y escalas); ftype 106 `Q4_0_ROCMFP4_STRIX_LEAN` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | BSD-2-Clause |
| Formato de pesos | GGUF (con tipos de tensor ggml 100-119 propios de ROCmFP4/ROCmFPX) |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Nemotron 3 Nano 30B-A3B, un transformer Mixture-of-Experts con 30B de parametros totales y 3B activos por token, que incluye capas recurrentes ademas de atencion. Sobre el, Pipecat/Daily realizo un fine-tune de parametros completos para convertirlo en PhoneLLM Alpha 1, orientado a voz conversacional y uso de herramientas. El detalle del dataset de entrenamiento, numero de tokens y si hubo RLHF o DPO no esta disponible en la informacion proporcionada.

La contribucion tecnica de esta publicacion es la cuantizacion ROCmFP4/ROCmFPX para AMD Strix Halo (gfx1151): formatos de 4 bits con una escala por cada 32 pesos (4,25 bits/peso) o dos escalas por cada 32 pesos (4,5 bits/peso). El reparto de precision es selectivo: expertos, capas recurrentes, expertos compartidos y atencion en ROCmFP4; la cabeza de salida (`output.weight`) protegida en Q8_0; los embeddings de entrada en Q5_1; y routers, normas y escalas en FP32. La eleccion de Q8_0 para la cabeza responde a una restriccion tecnica: con `hidden_size` de 2688, los K-quants de bloques de 256 elementos no dividen exactamente (2688 % 256 = 128), lo que provoca un `GGML_ASSERT` en `ggml.c`; Q8_0 usa bloques de 32 y si divide (2688 % 32 = 0). Requiere un build de llama.cpp con soporte de los tipos de tensor 100-119, que el upstream no incluye (su tabla llega hasta 43).

## Capacidades

- Generacion de texto en ingles con modo conversacional.
- Tool calling y function calling: con `--jinja`, llama.cpp resuelve el formato de chat como `peg-native` y devuelve `tool_calls` correctos en `/v1/chat/completions`.
- Razonamiento multi-paso orientado a agentes de voz, con la recomendacion del proveedor de usar `temperature=0` y thinking desactivado (`enable_thinking: false`).
- Capacidad de abstenerse de invocar herramientas cuando no corresponde (la sonda de evaluacion incluye un caso adversarial donde el modelo no debe llamar a ninguna funcion).
- Compatibilidad con el ecosistema Pipecat para pipelines de voz (etapa LLM entre STT y TTS).
- No es un modelo de voz: entrada y salida son exclusivamente texto; no incluye ASR ni TTS.

## Casos de uso

- Agentes de voz conversacional en tiempo real: el modelo actua como la etapa LLM de un pipeline Pipecat entre ASR y TTS, con un objetivo de time-to-first-token de ~650 ms dentro de un presupuesto total de ~1500 ms, gracias a sus 3B de parametros activos y a la cuantizacion de 4 bits que reduce el ancho de banda de memoria.
- Atencion al cliente automatizada con invocacion de funciones: el soporte de `tool_calls` en `/v1/chat/completions` permite conectar el modelo a APIs de reservas, consultas de pedidos o CRM, con la garantia de que el modelo emite llamadas reales en lugar de confirmar acciones ficticias.
- Asistentes telefonicos con multiples turnos: la ventana de 32.768 tokens permite mantener el historial de la conversacion y el contexto de herramientas sin truncar en llamadas largas.
- Despliegue en hardware de consumo: los 15,91 GiB del archivo caben en una maquina Strix Halo de 128 GB dejando ~110 GB libres para el resto del stack (ASR, TTS y otros servicios), lo que permite montar un pipeline de voz completo en un unico equipo.
- Enrutamiento de herramientas en agentes multi-paso: la sonda de evaluacion incluye casos multi-turno, util para agentes que deben encadenar llamadas y decidir cuando no llamar.
- Evaluacion y prototipado de agentes de voz: el modelo sirve como referencia para comparar cuantizaciones (la escalera de seis niveles del autor) antes de fijar una configuracion de produccion.
- Integracion en servidores compatibles con OpenAI: el endpoint `/v1/chat/completions` con `--jinja` permite sustituir modelos remotos en clientes existentes sin cambiar el codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica unicamente una sonda propia de tool calling (5 casos, con un caso adversarial y un caso multi-turno) y mediciones de carga:

| Tier | Tamano | Tool probe |
|---|---:|---:|
| STRIX_LEAN (este archivo) | 15,91 GiB | 3/5 |
| FAST | 15,83 GiB | 3/5 |
| COHERENT | 16,91 GiB | 2/5 |
| Q6_0_ROCMFPX_AGENT | 27,26 GiB | 3/5 |
| Q8_0_ROCMFPX | 30,37 GiB | 3/5 |
| Q8_0_ROCMFPX_AGENT | 30,84 GiB | 2/5 |
| BF16 source (control) | 58,8 GiB | 1/5 |

Tiempo de carga medido: ~10 s.

## Requisitos de hardware

- VRAM estimada para inferencia: ~16 GB para el archivo de 15,91 GiB mas overhead de contexto (32.768 tokens) y buffers de atencion; en una maquina Strix Halo de 128 GB quedan ~110 GB libres para el resto del stack.
- GPU recomendadas: AMD Strix Halo (gfx1151) con memoria unificada; el binario soporta tanto HIP (ROCm) como Vulkan, seleccionables en tiempo de ejecucion con el flag `-dev`.
- No cabe en GPUs de consumo con 8-12 GB; si cabe en equipos con 16-24 GB de memoria unificada o dedicada siempre que se use el build adecuado.
- Opciones de despliegue: `llama-server` de llama.cpp compilado con `-DGGML_HIP=ON -DGGML_VULKAN=ON -DAMDGPU_TARGETS=gfx1151`; requiere un build con soporte de los tipos de tensor ROCmFP4/ROCmFPX (el llama.cpp upstream no carga estos archivos). Configuracion recomendada: `-dev ROCm0 -fa on -ngl 999 -fit off -np 1 -c 32768 -b 4096 -t 8 --jinja`.
- Latencia y throughput: no disponible; el autor solo reporta ~10 s de carga y el objetivo de diseno de ~650 ms de time-to-first-token fijado por Pipecat para el pipeline de voz.
- Nota de compatibilidad: Hugging Face no reconoce los tipos de tensor ROCmFP4, por lo que su etiqueta de precision puede mostrar un numero distinto al real (4,32 bits/peso en promedio, 17,07 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhoneLLM Alpha 1 STRIX_LEAN (este) | 31,6B totales / 3B activos | 32.768 | Tool probe 3/5; ~10 s de carga | BSD-2-Clause | GGUF para ROCm/Vulkan (gfx1151) |
| PhoneLLM Alpha 1 Q8_0_ROCMFPX | 31,6B totales / 3B activos | 32.768 | Tool probe 3/5; 30,37 GiB | BSD-2-Clause | GGUF para ROCm/Vulkan |
| PhoneLLM Alpha 1 BF16 (control) | 31,6B totales / 3B activos | 32.768 | Tool probe 1/5; 58,8 GiB | BSD-2-Clause | BF16 original |
| PhoneLLM Alpha 1 NVFP4 (oficial Pipecat) | 31,6B totales / 3B activos | no disponible | no disponible | BSD-2-Clause | NVFP4 para NVIDIA Blackwell |

La comparativa dentro de la familia muestra que el tier STRIX_LEAN iguala el rendimiento en la sonda de herramientas de los tiers Q8 de 30 GiB con la mitad de tamano, y supera al control BF16. No se dispone de comparativa con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay datos de rendimiento en otros idiomas.
- Es un modelo texto-a-texto: no incluye ASR ni TTS, por lo que un pipeline de voz requiere componentes adicionales.
- La cuantizacion ROCmFP4/ROCmFPX no es compatible con llama.cpp upstream; sin un build especifico con tipos de tensor 100-119 el modelo no carga.
- El modelo base es un fine-tune de Nemotron 3 Nano 30B-A3B; los sesgos del modelo original pueden persistir, aunque no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion en tool calling: el autor disena la sonda precisamente para detectar agentes que confirman acciones sin emitir llamadas; en produccion conviene validar las llamadas a herramientas en el servidor.
- La sonda de evaluacion es pequena (5 casos) y propia del autor; no sustituye a benchmarks estandar.
- Se recomienda `temperature=0` y thinking desactivado; otros modos de decodificacion no estan evaluados.
- Licencia BSD-2-Clause: permisiva para uso comercial con atribucion y aviso de licencia; conviene revisar tambien la licencia del modelo base NVIDIA Nemotron 3 Nano 30B-A3B y del fine-tune de Pipecat.
- El repo ocupa 17,1 GB en total; el archivo GGUF individual es de 15,91 GiB.
- El modelo se publico en 2026-08-31 y se actualizo en 2026-12-30; con 274 descargas y 0 likes, la validacion comunitaria es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/PhoneLLM-Alpha-1-ROCmFP4-STRIX-LEAN-GGUF
- Escalera completa de cuantizaciones: https://huggingface.co/kingjones777/PhoneLLM-Alpha-1-ROCmFP4-GGUF
- Modelo base PhoneLLM Alpha 1 (Pipecat/Daily): https://huggingface.co/pipecat-ai/phonellm-alpha-1
- Build oficial NVFP4 para NVIDIA Blackwell: https://huggingface.co/pipecat-ai/phonellm-alpha-1-nvfp4
- Modelo base NVIDIA Nemotron 3 Nano 30B-A3B (BF16): https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Daily: https://www.daily.co/
- Pipecat: https://www.pipecat.ai/

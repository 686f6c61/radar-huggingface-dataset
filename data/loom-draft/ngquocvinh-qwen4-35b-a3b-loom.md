# loom-draft/ngquocvinh-Qwen4-35B-A3B-loom

## Resumen

`loom-draft/ngquocvinh-Qwen4-35B-A3B-loom` es un paquete de despliegue para el runtime **Loom** (ecosistema hrx-system de ROCm) que empaqueta el checkpoint GGUF `Qwen4-35B-A3B-Q4_K_XL.gguf` del modelo base `ngquocvinh/Qwen4-35B-A3B-GGUF`. No es un modelo entrenado desde cero, sino una conversión del GGUF original a programas `.loom` y una tarjeta `model.json`, generados con la herramienta `loom-port` (commit `85a695125d`) sin intervención de un LLM en el proceso.

El modelo subyacente es un Qwen4 de 35 000 millones de parámetros totales con arquitectura MoE (35B-A3B, es decir, aproximadamente 3 000 millones de parámetros activos por token), orientado a inferencia eficiente en hardware AMD Strix Halo (APU con memoria unificada). El paquete está pensado para ejecutarse en GPU AMD mediante `loom-serve` o Lemonade, y su relevancia actual radica en que ofrece una alternativa al backend llama.cpp ROCm con mejor rendimiento en decodificación (hasta +15 % en contexto de 32k) aunque con prefill mucho más lento (-76 % a -78 %).

La licencia es MIT. El paquete se publicó el 17 de diciembre de 2026 y se actualizó el 20 de diciembre de 2026, con 46 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun el nombre del modelo (35B-A3B); detalles de capas y atencion no disponibles |
| Parametros totales | 35 000 millones (segun el nombre del modelo) |
| Parametros activos | 3 000 millones (segun el nombre del modelo, A3B) |
| Longitud de contexto | 40 960 tokens por peticion (segun la model card del paquete Loom) |
| Tipos de cuantizacion | Q4_K_XL (GGUF); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |
| Modelo base | ngquocvinh/Qwen4-35B-A3B-GGUF |
| Runtime | Loom (hrx-loom 0.3.0 o build desde loom-port `85a695125d`) |
| Concurrencia | 1 peticion concurrente |
| Max output tokens | 4 096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

La arquitectura del modelo subyacente es de tipo Mixture of Experts con 35 000 millones de parámetros totales y aproximadamente 3 000 millones activos por token, segun la nomenclatura `Qwen4-35B-A3B`. No se dispone de informacion detallada sobre el numero de capas, dimensiones de atencion, cabezas, funcion de activacion ni mecanismo de enrutamiento en la informacion proporcionada.

En cuanto al entrenamiento, no hay datos disponibles sobre el numero de tokens, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineacion. Tampoco se documenta si el modelo incorpora innovaciones como decodificacion especulativa (la model card indica explicitamente que no hay cabecera MTP en el GGUF y que no se ha publicado un drafter para este modelo exacto), atencion lineal u otras.

El paquete Loom en si no modifica los pesos: la model card indica que se trata del checkpoint GGUF "unmodified" convertido a programas `.loom` mediante `loom-port`. Los kernels generados no cuentan con evidencia de tests de correccion (`kernel_tests`, `golden`, `compare`, `kl` aparecen como "no evidence" en la model card).

## Capacidades

- Generacion de texto conversacional mediante API OpenAI-style (`/v1/chat/completions`).
- Razonamiento y modo thinking: estado "not determined" (no determinado) en la model card; no se confirma soporte.
- Tool calling / function calling: estado "not determined" en la model card.
- Razonamiento multi-paso y agentes: no determinado.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Vision: no soportada por Loom, aunque el modelo upstream si la tiene (segun la model card).
- Audio: no aplicable.
- Decodificacion especulativa: no aplicable (sin cabecera MTP ni drafter).
- Contexto por peticion: 40 960 tokens.
- Concurrencia: 1 peticion simultanea.
- Limite de salida: 4 096 tokens (preset `max_tokens`).

## Casos de uso

- **Inferencia local en AMD Strix Halo**: el paquete esta optimizado para APUs Strix Halo con memoria unificada; se usa como backend de inferencia local via `loom-serve` o Lemonade, con decodificacion de 47,8 tok/s en prompt corto y 46,9 tok/s en contexto de 32k, lo que lo hace adecuado para asistentes personales en hardware de escritorio AMD.
- **Chat conversacional de contexto largo**: con 40 960 tokens por peticion, permite mantener conversaciones multi-turno extensas o analizar documentos de hasta 32k tokens en una sola llamada; el rendimiento de decodificacion se mantiene estable (46,9 tok/s a 32k frente a 47,8 tok/s en prompt corto).
- **Procesamiento de documentos con prefill por lotes**: aunque el prefill es lento (244-251 tok/s, entre un 76 % y un 78 % por debajo de llama.cpp ROCm), sigue siendo viable para procesar documentos de 1k a 32k tokens en entornos donde la decodificacion sea el cuello de botella (por ejemplo, generacion de resumenes o respuestas largas sobre un documento ya cargado).
- **Prototipado de agentes y tool calling**: la model card deja el soporte de tool calling como "not determined", por lo que no se recomienda para produccion hasta validarlo; en fase de prototipo puede usarse la API OpenAI-style para integrar el modelo en frameworks de agentes y medir el comportamiento real.
- **Evaluacion comparativa de runtimes AMD**: el paquete incluye benchmarks frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) en runners DevLab Dispatch, lo que lo convierte en una referencia util para equipos que evaluan Loom frente a llama.cpp en Strix Halo.
- **Despliegue con Lemonade**: se puede instalar con `lemonade pull loom-draft/ngquocvinh-Qwen4-35B-A3B-loom`, lo que facilita su integracion en flujos de trabajo ya basados en Lemonade para servir modelos locales.
- **Investigacion sobre cuantizacion Q4_K_XL en MoE**: el checkpoint Q4_K_XL permite estudiar el impacto de la cuantizacion de 4 bits en un MoE de 35B con 3B activos, aunque no hay tests de correccion publicados que validen la fidelidad numerica.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la model card son las mediciones del runtime Loom frente a llama.cpp ROCm sobre el mismo GGUF y el mismo runner AMD DevLab Dispatch Strix Halo (limite de 85 W):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 47,8 | +9 % |
| Decode tok/s, contexto 2k | 47,0 | +9 % |
| Decode tok/s, contexto 32k | 46,9 | +15 % |
| Prefill tok/s, documento 1k | 244,7 | -76 % |
| Prefill tok/s, documento 2k | 245,5 | -77 % |
| Prefill tok/s, documento 8k | 246,1 | -78 % |
| Prefill tok/s, documento 16k | 251,1 | -77 % |
| Prefill tok/s, documento 32k | 250,8 | -76 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia: comparacion frente a llama.cpp ROCm `llamacpp-rocm/b1412` con los mismos prompts, mismo runner y mismo GGUF; Loom servido con espera activa (`completion_spin_ns=4294967295`); mediana de 3 sesiones (4 muestras para decode_2k, 1 muestra para el resto); llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Medicion realizada el 20 de diciembre de 2026 en un runner AMD Strix Halo (DevLab Dispatch X2-LA03-S01-D05), Linux, hrx-loom `loom-serve` desde loom-port `85a695125d` (hrx-system `cffb8e5`). No se calcularon techos de roofline.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los tests de correccion (`kernel_tests`, `golden`, `compare`, `kl`) aparecen como "no evidence" en la model card.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explicita; el checkpoint es Q4_K_XL de un modelo de 35B, lo que en la practica implica del orden de 18-20 GB de pesos, aunque la informacion proporcionada no confirma esta cifra.
- **GPU medidas**: AMD Strix Halo (APU con memoria unificada), en runners AMD DevLab Dispatch con limite de 85 W.
- **GPU recomendadas**: el paquete esta dirigido especificamente a AMD Strix Halo; no hay datos para A100, H100, RTX 4090 u otras GPU.
- **Consumer GPU**: no hay informacion sobre compatibilidad con GPU de consumo NVIDIA; el runtime Loom usa el backend `amdgpu://`.
- **Opciones de despliegue**: `loom-serve` (hrx-loom 0.3.0 o build desde loom-port `85a695125d`) y Lemonade (`lemonade pull`). La model card advierte que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas porque son de un runtime en borrador ("draft runtime"); es necesario compilar `loom-serve` desde el commit indicado.
- **Latencia y throughput**: decode de 47,8 tok/s en prompt corto, 47,0 tok/s a 2k y 46,9 tok/s a 32k; prefill de 244,7-251,1 tok/s segun tamano de documento. Concurrencia de 1 peticion.
- **Flags relevantes**: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa, consume CPU mientras la GPU trabaja) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/ngquocvinh-Qwen4-35B-A3B-loom (Loom) | 35B totales / 3B activos (MoE) | 40 960 tokens | Decode 46,9-47,8 tok/s; prefill 244-251 tok/s en Strix Halo | MIT | Paquete Loom en HF; runtime en borrador |
| Qwen4-35B-A3B-GGUF (llama.cpp ROCm) | 35B totales / 3B activos (MoE) | 65 536 tokens configurados en el benchmark (`-c 65536`) | Decode hasta 15 % inferior a Loom en 32k; prefill hasta 78 % superior | no disponible en la informacion | GGUF en HF; ejecutable con llama.cpp ROCm `b1412` |
| Qwen4-35B-A3B (modelo upstream) | 35B totales / 3B activos (MoE) | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al mismo modelo base empaquetado en dos runtimes distintos (Loom frente a llama.cpp ROCm) y al modelo upstream del que deriva. No se dispone de datos para comparar con otros modelos de la misma categoria (por ejemplo, otros MoE de ~30-40B) porque no aparecen en la informacion proporcionada.

## Limitaciones y advertencias

- **Runtime en borrador**: la model card advierte explicitamente que los programas provienen de un runtime en borrador (`loom-port 85a695125d` con backports de runtime) y que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia; hay que compilar `loom-serve` desde el commit indicado.
- **Sin evidencia de correccion numerica**: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence"; no hay validacion publicada de que la salida coincida con la referencia de llama.cpp ni con la matematica exacta del modelo.
- **Prefill mucho mas lento**: entre un 76 % y un 78 % por debajo de llama.cpp ROCm en documentos de 1k a 32k tokens, lo que penaliza cargas con prompts largos.
- **Concurrencia limitada**: 1 peticion concurrente y limite de salida de 4 096 tokens por defecto.
- **Capacidades no determinadas**: tool calling, modo thinking, razonamiento multi-paso y sampling figuran como "not determined"; no deben asumirse en produccion.
- **Vision no soportada en Loom**: aunque el modelo upstream tiene vision, el runtime Loom no la soporta.
- **Idiomas no disponibles**: no se especifican los idiomas soportados, por lo que no se puede garantizar calidad multilingue.
- **Riesgo de alucinacion**: no hay datos publicados sobre tasas de alucinacion ni sobre sesgos conocidos del modelo.
- **Licencia MIT**: permite uso comercial, pero el paquete depende de componentes del ecosistema Loom/hrx-system cuyas condiciones adicionales no se detallan en la informacion proporcionada.
- **Hardware restringido**: orientado a AMD Strix Halo; no hay datos de compatibilidad con otras GPU.
- **Mediciones con espera activa**: los benchmarks usan `completion_spin_ns=4294967295`, que consume CPU mientras la GPU trabaja; los resultados pueden variar con otros ajustes.
- **Runners distintos entre sesiones**: la propia model card indica que los runners DevLab difieren entre sesiones, lo que introduce variabilidad en las mediciones.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/loom-draft/ngquocvinh-Qwen4-35B-A3B-loom
- Modelo base GGUF: https://huggingface.co/ngquocvinh/Qwen4-35B-A3B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark en GitHub Actions: https://github.com/loom-fun/loom-port/actions/runs/50614295403
- `info.json` con datos de throughput y roofline: referenciado en la model card como `info.json` dentro del repositorio del paquete.

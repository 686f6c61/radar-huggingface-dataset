# loom-draft/mradermacher-Qwen2.5-7B-Instruct-abliterated-i1-loom

## Resumen

`loom-draft/mradermacher-Qwen2.5-7B-Instruct-abliterated-i1-loom` es un paquete de despliegue para AMD Loom (formato `.loom` más una tarjeta `model.json`) generado a partir del checkpoint GGUF `Qwen2.5-7B-Instruct-abliterated.i1-Q4_K_M.gguf` de mradermacher, que a su vez deriva de una variante "abliterated" de Qwen2.5-7B-Instruct. No es un modelo nuevo: es una conversión de un GGUF ya existente a un formato ejecutable por el runtime Loom de ROCm/hrx-system, pensada para GPUs AMD Strix Halo.

El interés del paquete es de infraestructura más que de modelado: el autor publica mediciones frente a llama.cpp ROCm en el mismo hardware y con el mismo GGUF, con mejoras de entre el 2 % y el 31 % en decodificación y del 18 % al 24 % en prefill. El modelo subyacente es un transformer denso de 7B parámetros con ventana de 32.768 tokens, cuantizado en Q4_K_M y con licencia MIT.

Se trata de un borrador ("draft runtime"): los programas se generaron con loom-port `85a695125d` contra hrx-system `cffb8e5e85`, y ni hrx-loom 0.3.0 ni Lemonade pueden servirlos todavía sin compilar `loom-serve` desde ese commit concreto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-7B-Instruct), empaquetado en formato Loom |
| Parámetros totales | 7B (heredados del checkpoint base; no se detalla en la ficha) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens por petición |
| Tipos de cuantización | Q4_K_M (única incluida en el paquete) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |
| Tokens máximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | Estilo OpenAI `/v1/chat/completions` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B-Instruct, un transformer denso de la familia Qwen2.5. Sobre él, mradermacher aplicó una variante "abliterated", una técnica de edición de pesos que elimina la dirección de rechazo en las capas de atención para reducir las negativas del modelo a peticiones sensibles. El paquete publicado no documenta el proceso de entrenamiento, el volumen de tokens ni si hubo RLHF o DPO; esos datos corresponden a la model card original de Qwen2.5 y no se reproducen aquí.

La innovación técnica de esta ficha no está en el modelo sino en el runtime: loom-port genera kernels y programas `.loom` a partir del GGUF sin bucle de LLM, y `loom-serve` los ejecuta sobre amdgpu con dos opciones destacadas, `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija de memoria en lugar de crecimiento elástico). No hay cabeza MTP en el GGUF ni drafter publicado, por lo que la decodificación especulativa queda marcada como no aplicable.

## Capacidades

- Generación de texto y conversación multi-turno mediante API compatible con OpenAI.
- Ventana de contexto de 32.768 tokens por petición, adecuada para documentos largos.
- Capacidad de razonamiento y código heredada de Qwen2.5-7B-Instruct (no verificada en esta ficha).
- Tool calling: estado "no determinado" en la tabla de características del autor.
- Razonamiento / modo thinking: no aplicable.
- Entrada de imagen: no determinada.
- Entrada o salida de audio: no determinada.
- Muestreo: no determinado.
- Concurrencia limitada a una petición simultánea.
- Salida máxima de 4.096 tokens por petición según el preset.

## Casos de uso

- Servicio local de chat sobre GPU AMD Strix Halo: el paquete permite levantar un endpoint `/v1/chat/completions` con `loom-serve` o `lemonade pull`, sin necesidad de convertir el GGUF manualmente, lo que simplifica pruebas en equipos con memoria unificada.
- Procesamiento de documentos de hasta 32k tokens: el prefill medido (1.162 tok/s a 32k) permite ingerir documentos largos en un par de decenas de segundos, útil para resumen y extracción de entidades en local.
- Evaluación comparativa de runtimes: al incluir metodología, comandos de llama.cpp y resultados por fila, sirve como referencia reproducible para comparar Loom frente a llama.cpp ROCm en el mismo hardware.
- Asistente de código en estación de trabajo: con 7B en Q4_K_M y 32k de contexto, encaja en flujos de autocompletado y explicación de código donde no se quiere depender de la nube; conviene validar antes el soporte real de tool calling, que figura como no determinado.
- Prototipado de aplicaciones con API OpenAI: el endpoint es compatible, de modo que clientes existentes pueden apuntar a `127.0.0.1:8080` cambiando solo la URL base y el nombre de modelo.
- Investigación sobre modelos "abliterated": permite estudiar el comportamiento de una variante sin dirección de rechazo en un entorno controlado y con licencia MIT, siempre que el caso de uso respete las políticas del despliegue.
- Integración en pipelines de CI con hardware AMD: la build reproducible de `loom-serve` desde un commit concreto facilita fijar versiones en imágenes de contenedor.

## Benchmarks y rendimiento

Mediciones del autor en AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts. Mediana de 3 sesiones; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100`.

| Métrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 47,9 | +2 % |
| Decode, contexto 2k | 46,0 | +4 % |
| Decode, contexto 32k | 28,5 | +31 % |
| Prefill, documento 1k | 1.744,0 | +22 % |
| Prefill, documento 2k | 1.745,9 | +24 % |
| Prefill, documento 8k | 1.539,0 | +18 % |
| Prefill, documento 16k | 1.403,6 | +22 % |
| Prefill, documento 32k | 1.162,2 | +24 % |
| 4 streams, decode agregado | No medido | No medido |
| Decodificación especulativa | No aplica | No aplica |

No hay benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la información disponible. Las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la ficha del autor.

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo (memoria unificada), con ROCm/hrx-system.
- VRAM estimada: no disponible de forma explícita; un 7B en Q4_K_M ocupa del orden de 4-5 GB de pesos, más overhead de contexto y pool.
- GPU recomendadas: Strix Halo es el hardware de referencia medido. No hay datos para A100, H100 ni RTX 4090 en esta ficha.
- GPU de consumo: el paquete está orientado a APUs AMD Strix Halo; no se documenta soporte para GPUs NVIDIA de consumo.
- Despliegue: `lemonade pull` o `loom-serve` compilado desde loom-port `85a695125d`; hrx-loom 0.3.0 publicado y Lemonade no pueden servir estos programas todavía.
- Latencia y throughput: ver tabla de benchmarks (47,9 tok/s en decode corto, 28,5 tok/s a 32k de contexto, 1.162-1.746 tok/s en prefill según longitud).
- Memoria: `--pool_backing=fixed` reserva el pool por adelantado; `completion_spin_ns=4294967295` consume CPU durante la espera activa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este paquete (Loom) | 7B | 32.768 | `.loom` + `model.json` | MIT | Solo AMD Loom/Strix Halo; runtime en borrador |
| mradermacher/Qwen2.5-7B-Instruct-abliterated-i1-GGUF | 7B | 32.768 | GGUF | MIT | Mismo checkpoint; ejecutable con llama.cpp, Ollama, etc. |
| Qwen2.5-7B-Instruct (original) | 7B | 32.768 | safetensors, GGUF | Qwen license | Sin edición "abliterated"; ecosistema amplio |
| llama.cpp ROCm (runtime) | No aplica | Configurable (`-c 65536`) | GGUF | MIT | Referencia de rendimiento en la comparativa del autor |

## Limitaciones y advertencias

- Runtime en borrador: los programas requieren `loom-serve` compilado desde loom-port `85a695125d`; las versiones publicadas de hrx-loom y Lemonade no los sirven.
- Sin evidencia de corrección: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como no superadas o sin evidencia, por lo que la fidelidad de salida frente a llama.cpp no está verificada.
- La variante "abliterated" reduce los rechazos del modelo; esto puede aumentar la probabilidad de contenido sensible o inapropiado y exige filtros y políticas de uso en producción.
- Riesgo de alucinación propio de un modelo de 7B, no cuantificado en esta ficha.
- Concurrencia de una sola petición y salida máxima de 4.096 tokens: limita escenarios de alto tráfico o respuestas muy largas.
- Tool calling, muestreo y modalidades de imagen/audio figuran como no determinados.
- Idiomas soportados no documentados en esta ficha.
- Las mediciones se tomaron en runners DevLab que varían entre sesiones; los márgenes inferiores al ±3 % se consideran empate según la metodología del autor.
- La licencia MIT del paquete no sustituye a las condiciones del modelo base; conviene revisar la licencia de Qwen2.5-7B-Instruct para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen2.5-7B-Instruct-abliterated-i1-loom
- Modelo base GGUF: https://huggingface.co/mradermacher/Qwen2.5-7B-Instruct-abliterated-i1-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de referencia (DevLab): https://github.com/loom-fun/loom-port/actions/runs/50600472920

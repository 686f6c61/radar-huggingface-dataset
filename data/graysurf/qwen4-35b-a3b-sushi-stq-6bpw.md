# graysurf/Qwen4-35B-A3B-Sushi-STQ-6bpw

## Resumen

Qwen4-35B-A3B-Sushi-STQ-6bpw es un empaquetado cuantizado no oficial del modelo Qwen/Qwen4-35B-A3B, creado por el usuario graysurf y distribuido en el formato STQ del runtime Sushi para Apple silicon. El modelo base es un transformer MoE de Qwen con 35B parámetros totales y 3B activos por token (según la nomenclatura A3B), con capacidad image-text-to-text y pipeline conversacional. Esta variante aplica una cuantización mixta de aproximadamente 6 bits por peso (6 bpw) sobre los expertos enrutados y 8 bits sobre el trunk y el lm_head.

La relevancia de este empaquetado radica en su huella de memoria: los pesos residentes ocupan 26,78 GiB frente a los 33,99 GiB de la variante de 8 bpw, una reducción de 7,21 GiB (7,7 GB) que permite ejecutar el modelo en equipos Apple silicon con 64-96 GiB de memoria unificada. Según las mediciones del autor, la pérdida de calidad frente a 8 bpw es marginal (KLD de 0,03279 frente a 0,03248 en el fixture 8cat) y la velocidad de decodificación se mantiene entre el 98 % y el 116 % de la variante de 8 bpw en contextos de 4k, 8k y 16k.

El paquete está construido con la herramienta `bento` 1.10.0 sobre la revisión `c93e56b8` del modelo base (que incluye la actualización de pesos MTP de 1207 de Qwen), usando calibración de 65.536 tokens y códebook SPEC1 con tabla `spec1-w16`. Es un build comunitario sin afiliación con el equipo de Qwen ni con los autores de Sushi.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con MTP y visión |
| Parámetros totales | 35B (según nomenclatura del modelo base; no verificado) |
| Parámetros activos | 3B (según nomenclatura A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | STQ K6 (expertos enrutados), 8-bit affine GPTQ grupo 64 (trunk y lm_head); ~6 bpw efectivos |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato Sushi STQ, librería `sushi`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos por token, con soporte multimodal image-text-to-text y pesos MTP (multi-token prediction) incluidos en la revisión `c93e56b8`. Esta variante no reentrena el modelo: aplica una cuantización post-entrenamiento con la herramienta `bento` 1.10.0 del runtime Sushi.

La receta de cuantización usa STQ K6 con códebook SPEC1 y tabla `spec1-w16` para los expertos enrutados, con escalas de salida `svh`, y GPTQ afín de 8 bits con grupo de tamaño 64 para el trunk y el lm_head. La calibración emplea una mezcla integrada de 65.536 tokens. El autor advierte de que, al usar el encoder público, el paquete carece de escalas Fisher y de alineación KL extremo a extremo, que sí usan los paquetes oficiales de bajo bit; por ello el resultado puede diferir ligeramente de un hipotético pack oficial de 6 bpw. El empaquetado se realizó en un Mac Studio (M5 Ultra, 96 GiB) en unos 77 minutos.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno (pipeline `conversational`).
- Procesamiento multimodal image-text-to-text (visión integrada según el pipeline declarado).
- Soporte de tool calling / function calling: validado con 30 prompts fijos a temperatura 0 mediante endpoint de chat estilo OpenAI, con 30/30 llamadas válidas y sin argumentos malformados.
- Decodificación con MTP (multi-token prediction) activada en las pruebas de velocidad.
- Capacidades multilingües: no disponible (el campo de idiomas no está declarado).
- Modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Apple silicon: el modelo puede ejecutarse con `sushi serve` en un Mac Studio o Mac con 64-96 GiB de memoria unificada, gestionando conversaciones multi-turno con 26,78 GiB de pesos residentes y cuantización KV de 8 bits.
- Automatización de tool calling en agentes: los 30/30 llamados válidos a temperatura 0 permiten integrarlo como planificador de herramientas en flujos de automatización, con margen para prompts más complejos que el set de prueba (que el autor califica de fácil).
- Asistencia sobre documentos e imágenes: el pipeline image-text-to-text habilita tareas de descripción de imágenes, extracción de información de capturas o documentos escaneados y respuesta a preguntas visuales, aunque el autor no ha evaluado específicamente el rendimiento en visión.
- Generación y revisión de código en local: los fixtures `code8-prose8` muestran un KLD de 0,03320 y un top-1 de 95,89 %, lo que indica que la cuantización a 6 bpw preserva la distribución del modelo base en código y prosa.
- Prototipado de investigación con modelos MoE de gran tamaño: permite estudiar el comportamiento de un MoE de 35B/3B activos en hardware de consumo profesional sin necesidad de GPUs de datacenter, con una pérdida de calidad medible y pequeña frente a 8 bpw.
- Evaluación comparativa de cuantizaciones: el paquete sirve como referencia reproducible para comparar STQ de 6 bpw frente a 8 bpw en el mismo host y binario, gracias a las métricas KLD y top-1 publicadas por el autor.

## Benchmarks y rendimiento

El autor publica mediciones de una sola ejecución con Sushi 1.10.0, comparando frente a `beamster/Qwen4-35B-A3B-Sushi-STQ-8bpw` en los mismos fixtures y host. Las métricas de calidad usan `sushi kld compare` con profesor BF16, `--kv-quant 16 --qwen-gdn 32 --no-mtp --tokens 512 --ctx-size 8192`.

| Fixture | 8 bpw KLD / top-1 | 6 bpw KLD / top-1 | Diferencia |
|---|---:|---:|---:|
| 8cat | 0,03248 / 95,33 % | 0,03279 / 95,31 % | +0,0003 / ~−0,01 pt |
| code8-prose8 | 0,03241 / 95,94 % | 0,03320 / 95,89 % | +0,0008 / −0,05 pt |

| Métrica | 8 bpw | 6 bpw |
|---|---:|---:|
| Pesos residentes (kv8, MTP, visión, 1 slot) | 33,99 GiB | 26,78 GiB |
| Tamaño en disco | no disponible | 65,06 GiB (38,15 GiB son tabla n-gram) |

Velocidad de decodificación: la variante de 6 bpw alcanza entre el 98 % y el 116 % de los tok/s de 8 bpw en contextos de 4k, 8k y 16k sobre prompts de código y prosa (ejecuciones únicas; la aceptación de borradores MTP hace variar cada escalón). Tool calls: 30/30 válidos en ambos packs. No hay benchmarks estándar (MMLU, HumanEval, GSM8K) publicados en la información disponible.

## Requisitos de hardware

- Pesos residentes: 26,78 GiB en configuración kv8, MTP activado, visión activada y 1 slot.
- Tamaño en disco: 65,06 GiB, de los cuales 38,15 GiB corresponden a la tabla n-gram.
- Hardware objetivo: Apple silicon con memoria unificada; el autor empaquetó el modelo en un Mac Studio M5 Ultra con 96 GiB. No se especifica el mínimo recomendado, pero 26,78 GiB de pesos residentes más KV y overhead sugieren al menos 48-64 GiB de memoria unificada.
- GPU de datacenter (A100, H100) o consumer (RTX 4090): no disponible; el runtime Sushi está orientado a Apple silicon según la model card.
- Opciones de despliegue: Sushi 1.10.0 (`sushi serve`, `sushi memory-bill`, `sushi bench`, `sushi kld compare`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican tok/s absolutos; solo la ratio relativa de 6 bpw frente a 8 bpw (98 %-116 %).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Sushi-STQ-6bpw (este) | 35B totales / 3B activos | no disponible | Sushi STQ ~6 bpw | Apache-2.0 | 31 descargas, 0 likes |
| beamster/Qwen4-35B-A3B-Sushi-STQ-8bpw | 35B totales / 3B activos | no disponible | Sushi STQ 8 bpw | Apache-2.0 (derivada) | Referencia del autor |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | BF16 safetensors | Apache-2.0 | Modelo oficial de Qwen |

Frente a 8 bpw, este pack reduce 7,21 GiB de pesos residentes con un aumento de KLD de 0,0003 a 0,0008 y una caída de top-1 inferior a 0,05 puntos. Frente al modelo base BF16, la cuantización introduce la deriva propia de un esquema de bajo bit sin escalas Fisher ni alineación KL oficial.

## Limitaciones y advertencias

- Build no oficial y comunitario: no está afiliado ni respaldado por el equipo de Qwen ni por los autores de Sushi.
- Ausencia de escalas Fisher y de alineación KL extremo a extremo por usar el encoder público; el comportamiento puede diferir de un pack oficial de 6 bpw si llegara a publicarse.
- Mediciones de una sola ejecución y con fixtures propios (16×512), no comparables con las cifras de las tarjetas oficiales; no se midió el ruido entre ejecuciones.
- No hay evaluación de contexto largo, visión ni sesiones agénticas prolongadas.
- No probado con contextos muy grandes ni con múltiples slots concurrentes.
- El set de tool calls es fácil y ambos packs lo saturan; solo demuestra que las llamadas simples no regresaron.
- Idiomas soportados no declarados.
- Sin resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.
- Licencia Apache-2.0 heredada del modelo base; el formato Sushi y su runtime pertenecen a sus autores, con condiciones propias que deben revisarse para uso comercial.
- Requiere el runtime Sushi 1.10.0; no hay soporte documentado para otros motores de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/graysurf/Qwen4-35B-A3B-Sushi-STQ-6bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia 8 bpw: https://huggingface.co/beamster/Qwen4-35B-A3B-Sushi-STQ-8bpw

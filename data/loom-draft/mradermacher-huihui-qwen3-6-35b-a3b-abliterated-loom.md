# loom-draft/mradermacher-Huihui-Qwen3.6-35B-A3B-abliterated-loom

## Resumen

`loom-draft/mradermacher-Huihui-Qwen3.6-35B-A3B-abliterated-loom` es un paquete de despliegue en formato Loom (`.loom` más un `model.json`) generado a partir del checkpoint GGUF `mradermacher/Huihui-Qwen3.6-35B-A3B-abliterated-GGUF` (cuantización Q4_K_M). El modelo subyacente es un Qwen3.6-35B-A3B de arquitectura Mixture-of-Experts (35.000 millones de parámetros totales, ~3.000 millones activos por token), en una variante "abliterated" que elimina la dirección de rechazo del modelo original, publicada por mradermacher y derivada de un fine-tuning de huihui-ai.

El paquete está orientado específicamente a hardware AMD Strix Halo (APU con memoria unificada) y se sirve mediante el runtime Loom (`loom-serve`) del ecosistema ROCm/hrx-system, con una API compatible con OpenAI (`/v1/chat/completions`). Su relevancia radica en que demuestra una alternativa de inferencia nativa en ROCm con métricas de rendimiento medidas frente a llama.cpp ROCm en el mismo dispositivo: +5 % a +7 % en decodificación y +6 % a +20 % en prefill según longitud de contexto.

Se trata de un artefacto de borrador ("draft runtime"): los programas generados requieren una revisión concreta de `loom-port` y no pueden servirse todavía con las versiones publicadas de `hrx-loom 0.3.0` ni con Lemonade sin recompilar `loom-serve`. El repositorio ocupa 0,1 GB, tiene 106 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, derivada de Qwen3.6-35B-A3B |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom); el modelo base declara contexto mayor, no disponible en detalle |
| Tipos de cuantizacion | Q4_K_M (única incluida en este paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como `.loom` + `model.json` |
| Salida maxima | 4.096 tokens (`max_tokens` del preset) |
| Concurrencia | 1 petición concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Modelo base | `mradermacher/Huihui-Qwen3.6-35B-A3B-abliterated-GGUF` |
| Generador | `loom-port` commit `85a695125d` sobre `ROCm/hrx-system` `cffb8e5e85` |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo subyacente es un Qwen3.6-35B-A3B en configuración MoE: 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, lo que reduce el coste de decodificación frente a un modelo denso del mismo tamaño. Sobre esa base, huihui-ai publica una variante "abliterated" que aplica la técnica de abliteration (eliminación de la dirección de rechazo en el espacio de activaciones) para reducir los comportamientos de negativa del modelo alineado original; mradermacher la convierte a GGUF y la cuantiza. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base; todo ello debe considerarse no disponible en esta ficha.

El paquete Loom en sí no modifica los pesos: es una compilación de kernels y programas (`.loom`) generada automáticamente por `loom-port` a partir del GGUF Q4_K_M, junto con un `model.json` que describe el preset de ejecución. El runtime `loom-serve` expone una API compatible con OpenAI y soporta opciones como `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elástico) y `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo). No hay decodificación especulativa: el GGUF no incluye cabeza MTP y no existe un drafter publicado para este modelo exacto.

## Capacidades

- Generación de texto conversacional multi-turno mediante API OpenAI-style.
- Razonamiento y código: heredados del modelo base Qwen3.6-35B-A3B; el paquete no documenta evaluaciones específicas.
- Tool calling / function calling: estado "no determinado" en la tabla de características del autor.
- Modo razonamiento / thinking: estado "no determinado"; el autor no confirma si las etiquetas think del modelo base se emiten correctamente bajo Loom.
- Muestreo (sampling): estado "no determinado".
- Capacidad multimodal: el modelo base upstream admite entrada de imagen, pero Loom no la soporta en esta versión.
- Audio: no aplicable.
- Concurrencia: 1 petición simultánea.
- Contexto por petición: 40.960 tokens.
- Salida máxima: 4.096 tokens.
- Decodificación especulativa: no aplicable (sin drafter ni cabeza MTP en el GGUF).

## Casos de uso

- Asistente conversacional local en equipos con APU AMD Strix Halo: el paquete está calibrado para ese hardware y ofrece 76,7 tok/s de decodificación en prompt corto y 73,5 tok/s tras 2k tokens de contexto, suficiente para uso interactivo en escritorio sin GPU discreta.
- Procesamiento de documentos largos en local: el prefill medido alcanza 1.728,8 tok/s con documentos de 8k tokens y 1.224,5 tok/s con 32k, lo que permite resumir o extraer información de contratos, informes o expedientes de hasta ~40k tokens en una sola petición.
- Generación de código asistida en entornos sin conexión: el modelo base Qwen3.6-35B-A3B tiene buen desempeño en código, y el MoE con 3B activos mantiene latencias bajas en hardware de consumo; útil para autocompletado y refactorización en estaciones de trabajo aisladas.
- Evaluación de runtimes ROCm frente a llama.cpp: este paquete incluye metodología reproducible (mismo GGUF, mismo runner DevLab, mismos prompts) y sirve como banco de pruebas para comparar Loom con llama.cpp ROCm en Strix Halo.
- Prototipado de agentes y pipelines con API OpenAI-compatible: aunque el tool calling no está confirmado, la API `/v1/chat/completions` permite integrar el modelo en frameworks existentes (LangChain, LlamaIndex, clientes OpenAI) apuntando a `http://127.0.0.1:8080`.
- Investigación sobre modelos "abliterated": útil para estudiar el efecto de la eliminación de la dirección de rechazo en tareas de seguridad, evaluación de sesgos y comportamiento en dominios sensibles, siempre con las cautelas de licencia y uso responsable.
- Despliegue en Lemonade: el flujo `lemonade pull loom-draft/mradermacher-Huihui-Qwen3.6-35B-A3B-abliterated-loom` facilita la instalación en entornos de escritorio, aunque con la advertencia de que las versiones actuales de Lemonade y hrx-loom 0.3.0 aún no sirven estos programas.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento del runtime Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) sobre AMD DevLab Dispatch Strix Halo a 85 W, con el mismo GGUF y los mismos prompts. Valores en tokens por segundo (mediana de 3 sesiones):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 76,7 | +7 % |
| Decode, contexto 2k | 73,5 | +5 % |
| Decode, contexto 32k | no medido | no medido |
| Prefill, documento 1k | 1.475,5 | +10 % |
| Prefill, documento 2k | 1.685,3 | +20 % |
| Prefill, documento 8k | 1.728,8 | +19 % |
| Prefill, documento 16k | 1.499,5 | +13 % |
| Prefill, documento 32k | 1.224,5 | +6 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa | no aplicable | no aplicable |

Notas metodológicas: el margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; un margen dentro de ±3 % se considera empate. llama.cpp se ejecutó con `-ngl 99 -cram 0 -c 65536 -np 1`. Loom se sirvió con espera activa (`completion_spin_ns=4294967295`). Medición del 2026-12-20 en runner X2-LA03-S02-D04. No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

Las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence" en la model card, lo que significa que no hay validación publicada de que las salidas de Loom coincidan token a token con la referencia de llama.cpp.

## Requisitos de hardware

- Hardware objetivo: AMD Strix Halo (APU con memoria unificada); el paquete está calibrado para este dispositivo y las métricas se midieron a 85 W de límite de potencia.
- VRAM / memoria unificada: no disponible de forma explícita; un GGUF Q4_K_M de 35B ocupa aproximadamente 20-22 GB, aunque el autor no publica el requisito exacto del preset Loom.
- GPU recomendadas: AMD Strix Halo (único dispositivo validado). No hay datos para A100, H100 ni RTX 4090 en esta información.
- Cabe en GPU de consumo: sí, en GPUs con ≥24 GB de VRAM o en APUs con memoria unificada suficiente; no confirmado para tarjetas de 16 GB.
- Opciones de despliegue: `loom-serve` de `hrx-loom` (requiere compilar desde el commit `85a695125d` de `loom-port` para este paquete), Lemonade (con la limitación de versión indicada) y, alternativamente, llama.cpp ROCm usando el GGUF original.
- Latencia y throughput: 76,7 tok/s de decode en prompt corto, 73,5 tok/s tras 2k de contexto, 1.728,8 tok/s de prefill en documentos de 8k. La concurrencia está limitada a 1 petición.
- Nota de compilación: `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve` desde el commit `85a695125d` de `loom-port`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este paquete (Huihui-Qwen3.6-35B-A3B-abliterated-loom) | 35B MoE (3B activos) | 40.960 tokens (preset Loom) | MIT | Hugging Face, formato Loom | Solo AMD Strix Halo validado; runtime en borrador |
| `mradermacher/Huihui-Qwen3.6-35B-A3B-abliterated-GGUF` | 35B MoE (3B activos) | según GGUF del modelo base | MIT | Hugging Face, GGUF | Mismo modelo sin empaquetar para Loom; sirve con llama.cpp |
| Qwen3.6-35B-A3B (modelo base original) | 35B MoE (3B activos) | no disponible en esta información | no disponible | Hugging Face | Versión alineada sin abliteration; incluye visión |
| Alternativas MoE de tamaño similar (p. ej. otros 30-35B MoE) | no disponible | no disponible | no disponible | no disponible | No hay datos comparativos en la información proporcionada |

La comparativa de rendimiento frente a llama.cpp se ha detallado en la sección de benchmarks: Loom supera a llama.cpp ROCm entre un 5 % y un 20 % en las métricas medidas sobre el mismo hardware.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas `.loom` requieren el commit `85a695125d` de `loom-port`; `hrx-loom 0.3.0` y Lemonade publicados no pueden servirlos todavía.
- Sin validación de corrección: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence"; no hay garantía publicada de equivalencia numérica con la referencia de llama.cpp.
- Modelo "abliterated": la eliminación de la dirección de rechazo reduce las negativas del modelo alineado, lo que aumenta el riesgo de generar contenido inapropiado o dañino y de responder a solicitudes que el modelo original rechazaría. Debe usarse con supervisión y filtros externos en producción.
- Tool calling y modo razonamiento no determinados: el autor no confirma que funcionen bajo Loom, por lo que no deben asumirse en pipelines de agentes sin verificación previa.
- Sin soporte multimodal: aunque el modelo upstream admite imagen, Loom no la soporta en esta versión.
- Concurrencia limitada a 1 petición y salida máxima de 4.096 tokens: insuficiente para cargas de alto rendimiento o respuestas muy largas.
- Contexto efectivo limitado a 40.960 tokens por petición en el preset Loom, independientemente del contexto declarado por el modelo base.
- Idiomas soportados no documentados: no hay garantía explícita de calidad multilingüe en esta ficha.
- Licencia MIT: permite uso comercial, pero la responsabilidad sobre el comportamiento del modelo abliterated recae en el desplegador.
- Hardware validado único: AMD Strix Halo; no hay datos de rendimiento en NVIDIA, otras AMD discretas ni Apple Silicon.
- Datos incompletos: no se publican parámetros activos exactos, composición del dataset de entrenamiento, ni resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K).

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/mradermacher-Huihui-Qwen3.6-35B-A3B-abliterated-loom
- Modelo base GGUF: https://huggingface.co/mradermacher/Huihui-Qwen3.6-35B-A3B-abliterated-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor): https://lemonade-server.ai/docs/guide/install/
- Ejecución de referencia de DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50600468024

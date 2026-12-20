# loom-draft/AtomicChat-Qwen4-35B-A3B-Uncensored-loom

## Resumen

`loom-draft/AtomicChat-Qwen4-35B-A3B-Uncensored-loom` es un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF `AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF` (variante `Q4_K_M`, dos shards). No es un modelo entrenado desde cero: es una conversión de un GGUF existente a un formato de ejecución específico para GPUs AMD, orientado a Strix Halo, generada con la herramienta `loom-port` sin intervención de un LLM en el proceso.

El interés del paquete es de infraestructura más que de modelado: propone un runtime alternativo a llama.cpp (Loom, sobre ROCm/hrx-system) con mediciones de rendimiento publicadas en AMD DevLab Dispatch Strix Halo a 85 W. Según el autor, Loom obtiene entre un 8 % y un 16 % más de velocidad de decodificación que el mejor llama.cpp, pero entre un 74 % y un 77 % menos de velocidad de prefill, una asimetría relevante para cargas con prompts largos.

El modelo subyacente es un Qwen4 de 35B con 3B de parámetros activos (MoE, por la nomenclatura A3B) en una variante "Uncensored" afinada por AtomicChat. El paquete se publica bajo licencia MIT, con 140 descargas y 0 likes en el momento de la consulta, y el propio autor lo marca como runtime en estado de borrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (inferida de la nomenclatura A3B; detalles no disponibles) |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (segun nombre del modelo) |
| Longitud de contexto | 40.960 tokens por peticion (limite configurado en el preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen, dos shards) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) empaquetado como programa Loom (`.loom` + `model.json`) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-compatible `/v1/chat/completions` |
| Modelo base | AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF |
| Fecha de creacion | 2026-12-17 |
| Ultima actualizacion | 2026-12-19 |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre el entrenamiento del modelo base. Por la nomenclatura (`Qwen4-35B-A3B`) se trata de un modelo de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que explica que un checkpoint de 35B pueda servirse en cuantizacion Q4_K_M en hardware de gama alta de consumo/estacion de trabajo (Strix Halo). No hay datos disponibles sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas del modelo original.

Lo especifico de este repositorio es el pipeline de conversion: `loom-port` (commit `85a695125d`) traduce el GGUF a programas `.loom` ejecutables por `loom-serve`, compilados contra ROCm/hrx-system (`cffb8e5e85`) con backports de runtime. El autor advierte que la version publicada de `hrx-loom 0.3.0` y Lemonade todavia no pueden servir estos programas, y que es necesario compilar `loom-serve` desde el mismo commit de `loom-port` con Bazel (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`). No hay cabecera MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa figura como no aplicable.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, suficiente para documentos tecnicos extensos y conversaciones multi-turno largas.
- Salida limitada a 4.096 tokens por respuesta en el preset incluido.
- Tool calling: estado "no determinado" en la model card; no hay evidencia de que funcione en este runtime.
- Razonamiento / modo thinking: estado "no determinado"; no se confirma soporte de etiquetas think ni de control de esfuerzo de razonamiento.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta segun el autor.
- Entrada/salida de audio: no aplicable.
- Multilingue: no disponible; no se documentan idiomas.
- Concurrencia: un unico stream concurrente; no hay soporte de multiples peticiones en paralelo en el preset.
- Decodificacion especulativa: no aplicable (sin cabecera MTP ni drafter).

## Casos de uso

- Asistente conversacional local en estacion de trabajo AMD: el paquete esta pensado para ejecutarse en GPUs Strix Halo con ROCm; un unico usuario puede mantener conversaciones multi-turno de hasta 40.960 tokens con decodificacion de ~47 tok/s, suficiente para uso interactivo.
- Procesamiento de documentos largos en local: la ventana de 40.960 tokens permite resumir o extraer informacion de informes tecnicos, contratos o articulos, aunque el prefill a ~255 tok/s implica unos 2 minutos para un documento de 32k tokens.
- Evaluacion de runtimes alternativos a llama.cpp: investigadores de inferencia pueden comparar Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas prompts, usando las metricas publicadas como referencia reproducible (run 50515335119 de DevLab Dispatch).
- Prototipado de aplicaciones con API OpenAI-compatible: el endpoint `/v1/chat/completions` permite conectar clientes existentes (SDKs de OpenAI, frameworks de agentes) sin reescribir codigo, siempre que se acepte la limitacion de un solo stream.
- Experimentacion con modelos "uncensored": la variante afinada por AtomicChat elimina parte de los rechazos del modelo base, util para investigacion sobre alineacion, red-teaming o generacion creativa sin filtros, con las precauciones legales correspondientes.
- Desarrollo de kernels y compiladores para AMD: el paquete incluye pruebas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) pensadas para validar la generacion de kernels de Loom contra implementaciones de referencia de llama.cpp.
- Benchmarking de hardware AMD: las mediciones a 85 W en Strix Halo permiten caracterizar el rendimiento de la iGPU/APU en cargas de decodificacion y prefill con un modelo MoE de 35B en Q4_K_M.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S03-D05), limite de potencia de 85 W, Linux, `loom-serve` de `loom-port 85a695125d`, frente a llama.cpp ROCm `llamacpp-rocm/b1412` con los mismos prompts y el mismo GGUF. Medianas de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 47,6 | +8 % |
| Decode tok/s, contexto 2k | 46,7 | +9 % |
| Decode tok/s, contexto 32k | 46,9 | +16 % |
| Prefill tok/s, documento 1k | 252,8 | -74 % |
| Prefill tok/s, documento 2k | 254,0 | -76 % |
| Prefill tok/s, documento 8k | 255,8 | -77 % |
| Prefill tok/s, documento 16k | 261,5 | -76 % |
| Prefill tok/s, documento 32k | 261,4 | -76 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Notas de metodologia: margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; un margen dentro de ±3 % se considera empate; llama.cpp ejecutado con `-ngl 99 -cram 0 -c 65536 -np 1`; sin sweep de tuning en ninguno de los dos motores; roofline no calculado. Medicion realizada el 2026-12-19.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un MoE de 35B en Q4_K_M ocupa aproximadamente 20-22 GB de pesos, mas overhead de contexto (40.960 tokens) y buffers de runtime.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), unica plataforma validada en la model card.
- GPU recomendadas: no se documentan otras; el runtime Loom depende de ROCm/hrx-system y `--device=amdgpu://`, por lo que no hay soporte CUDA documentado.
- Cabe en GPU de consumo: si, en Strix Halo con memoria unificada suficiente; no hay datos de ejecucion en RTX 4090, A100 o H100 con este paquete.
- Opciones de despliegue: `loom-serve` (compilado desde `loom-port 85a695125d`), Lemonade (`lemonade pull loom-draft/AtomicChat-Qwen4-35B-A3B-Uncensored-loom`, aunque el autor advierte que la version publicada aun no sirve estos programas), y `loom-fetch` para descargar el paquete desde Hugging Face.
- Latencia y throughput: ~47 tok/s de decodificacion y ~255 tok/s de prefill en Strix Halo a 85 W; con `completion_spin_ns=4294967295` (espera activa, consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed`.
- Concurrencia: 1 peticion simultanea en el preset; no se midio el rendimiento con 4 streams.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| AtomicChat-Qwen4-35B-A3B-Uncensored-loom (este) | 35B totales / 3B activos | 40.960 | MIT | Loom (.loom) sobre ROCm | Runtime en borrador; solo AMD Strix Halo validado |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B / 3B | no disponible | MIT (segun este repo) | GGUF Q4_K_M | Checkpoint de origen; ejecutable con llama.cpp |
| llama.cpp ROCm b1412 sirviendo el mismo GGUF | 35B / 3B | 65.536 configurado en el benchmark | MIT | GGUF + llama.cpp | Referencia del benchmark; ~74-77 % mas rapido en prefill, 8-16 % mas lento en decode |
| Qwen4-35B-A3B (modelo base upstream) | 35B / 3B | no disponible | no disponible | safetensors / GGUF | Modelo original de Qwen; variante sin censura afinada por AtomicChat |

No se dispone de datos de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) para este modelo ni para las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con un commit concreto de `loom-port` y no funcionan con `hrx-loom 0.3.0` publicado ni con Lemonade; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card; no hay validacion publicada de que las salidas coincidan con llama.cpp o con la matematica exacta del modelo.
- Solo AMD: el paquete depende de ROCm/hrx-system y `--device=amdgpu://`; no hay soporte CUDA ni de otras GPUs documentado.
- Prefill lento: entre un 74 % y un 77 % por debajo de llama.cpp, lo que penaliza cargas con prompts largos o documentos extensos.
- Concurrencia limitada a 1 peticion y salida maxima de 4.096 tokens en el preset.
- Vision no soportada por Loom aunque el modelo upstream la tenga.
- Tool calling y modo de razonamiento sin determinar; no asumir su funcionamiento en produccion.
- Modelo "uncensored": la eliminacion de filtros incrementa el riesgo de generar contenido inapropiado, sesgado o danino; requiere moderacion adicional en produccion.
- Riesgo de alucinacion no cuantificado; no hay benchmarks de calidad publicados.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue.
- Licencia MIT declarada en el repositorio, pero la licencia del modelo base upstream no se detalla en la informacion disponible; conviene verificarla antes de uso comercial.
- Mediciones realizadas en runners DevLab concretos que varian entre sesiones; los margenes dentro de ±3 % se consideran empate.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/AtomicChat-Qwen4-35B-A3B-Uncensored-loom
- Modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Loom ecosystem: https://loom-fun.github.io/loom-dev/
- loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50515335119
- info.json (throughput y fuentes de medicion): disponible en el propio repositorio de Hugging Face

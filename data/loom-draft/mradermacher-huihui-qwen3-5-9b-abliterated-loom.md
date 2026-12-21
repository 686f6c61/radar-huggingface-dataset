# loom-draft/mradermacher-Huihui-Qwen3.5-9B-abliterated-loom

## Resumen

Este repositorio no contiene un modelo nuevo, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF `Huihui-Qwen3.5-9B-abliterated.Q4_K_M.gguf`, publicado por `mradermacher`. El modelo subyacente es una variante "abliterated" de Qwen3.5-9B, es decir, una versión con las direcciones de rechazo suprimidas mediante la técnica de abliteration, orientada a eliminar negativas del modelo base sin reentrenamiento completo.

El interés de esta publicación es de infraestructura más que de modelado: demuestra la ejecución de un GGUF cuantizado Q4_K_M sobre GPUs AMD Strix Halo mediante el runtime `hrx-loom`, con comparativas frente a `llama.cpp` ROCm. Los datos publicados indican un rendimiento de decodificación prácticamente idéntico al de `llama.cpp` (40,1 tok/s en prompt corto) y mejoras de prefill de entre el 4 % y el 45 % según la longitud del documento.

Se trata de un borrador ("draft runtime") que requiere compilar `loom-serve` desde un commit concreto de `loom-port`, ya que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo. El repositorio ocupa 0,0 GB y registra 191 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-9B, variante abliterated; detalles de arquitectura no publicados en la informacion disponible) |
| Parametros totales | 9B (segun el nombre del checkpoint base) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite configurado en el preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`; no se distribuyen pesos safetensors) |

## Arquitectura y entrenamiento

La informacion disponible no documenta la arquitectura interna del modelo base ni su proceso de entrenamiento. Por el nombre del checkpoint se infiere que deriva de Qwen3.5-9B, un transformer de 9.000 millones de parametros, y que ha sido sometido a un proceso de abliteration: una tecnica de edicion de pesos que identifica y proyecta fuera las direcciones del espacio de activaciones asociadas al rechazo, de modo que el modelo deja de negarse a responder ciertas peticiones sin necesidad de un fine-tuning completo con datos de preferencia.

El paquete Loom en si no modifica los pesos: segun la model card, se trata del checkpoint GGUF "unmodified" convertido a programas `.loom` mediante `loom-port` (commit `85a695125d`), construido contra `ROCm/hrx-system` (commit `cffb8e5e85`) con backports de runtime. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en formato chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con un maximo de 4.096 tokens de salida definido en el preset (`max_tokens`).
- Concurrencia limitada a 1 peticion simultanea en la configuracion publicada.
- Tool calling: estado "not determined" en la model card; no confirmado.
- Razonamiento / modo thinking: estado "not determined"; no confirmado.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta segun la model card.
- Entrada y salida de audio: no aplica.
- Decodificacion especulativa: no aplica (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- La variante abliterated esta disenada para reducir los rechazos del modelo base, lo que amplia el rango de respuestas generadas.

## Casos de uso

- Inferencia local en hardware AMD Strix Halo: el paquete esta optimizado para ejecutarse con `loom-serve` sobre `amdgpu://`, con un rendimiento de prefill de 1.584,6 tok/s en documentos de 1k tokens, lo que lo hace adecuado para prototipado en equipos con GPU integrada AMD de gran ancho de banda.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill de 1.037,3 tok/s a 32k, permite resumir o extraer informacion de documentos extensos sin salir del equipo.
- Evaluacion comparativa de runtimes: sirve como banco de pruebas reproducible para medir `hrx-loom` frente a `llama.cpp` ROCm con el mismo GGUF y las mismas prompts, tal como documenta la model card.
- Asistentes conversacionales de un solo usuario: la API compatible con OpenAI y la concurrencia de 1 peticion encajan en escenarios de escritorio donde un unico usuario mantiene una conversacion multi-turno.
- Investigacion sobre alineacion y seguridad: la variante abliterated permite estudiar el comportamiento de un modelo sin mecanismos de rechazo, util para analisis de sesgos y de robustez en entornos controlados.
- Generacion de texto sin restricciones en entornos de investigacion: para tareas creativas o de analisis donde los rechazos del modelo base resultan limitantes, siempre que se cumplan los requisitos legales y eticos del caso de uso.
- Integracion en pipelines de CI para validacion de kernels: el paquete incluye puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) pensadas para verificar la fidelidad de los kernels generados frente a `llama.cpp`.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom frente a `llama.cpp` ROCm `llamacpp-rocm/b1412` con el mismo GGUF y las mismas prompts (mediana de 3 sesiones):

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 40,1 | +0 % |
| Decode, contexto 2k | 39,3 | +1 % |
| Decode, contexto 32k | 32,5 | -1 % |
| Prefill, documento 1k | 1.584,6 | +45 % |
| Prefill, documento 2k | 1.607,5 | +42 % |
| Prefill, documento 8k | 1.528,3 | +33 % |
| Prefill, documento 16k | 1.342,2 | +22 % |
| Prefill, documento 32k | 1.037,3 | +4 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplica | no aplica |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence" en la model card.

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo (medido en runners DevLab Dispatch, dispositivo X2-LA03-S03-D03, Linux).
- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de 9B ocupa del orden de 5-6 GB de pesos, pero la model card no publica la cifra exacta ni el consumo del pool de memoria.
- GPU recomendadas: AMD Strix Halo con runtime `hrx-loom`; no se documenta soporte para NVIDIA ni para GPUs consumer AMD discretas.
- Cabe en GPU consumer: si, en equipos con Strix Halo (APU con memoria unificada); no hay datos para RTX 4090 u otras.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), Lemonade (`lemonade pull loom-draft/mradermacher-Huihui-Qwen3.5-9B-abliterated-loom`, aunque la model card advierte que las versiones publicadas aun no pueden servirlo) y `loom-fetch` para descargar el paquete.
- Parametros de ejecucion recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa para completaciones GPU) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: 40,1 tok/s de decode en prompt corto, 32,5 tok/s a 32k de contexto y hasta 1.607,5 tok/s de prefill en documentos de 2k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Huihui-Qwen3.5-9B-abliterated, Q4_K_M, Loom) | 9B | 40.960 tokens | 40,1 tok/s decode; 1.584,6 tok/s prefill (Strix Halo) | MIT | Hugging Face, runtime draft |
| `mradermacher/Huihui-Qwen3.5-9B-abliterated-GGUF` | 9B | no disponible | mismo GGUF, sin empaquetado Loom | MIT (segun este repo) | Hugging Face |
| `llama.cpp` ROCm con el mismo GGUF | 9B | 65.536 tokens configurados (`-c 65536`) | referencia: decode igual, prefill entre 4 % y 45 % inferior | MIT | ampliamente disponible |
| Qwen3.5-9B original (no abliterated) | 9B | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al mismo checkpoint y al motor de inferencia; no hay datos de modelos alternativos de 9B en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron con `loom-port` commit `85a695125d` y no funcionan con `hrx-loom` 0.3.0 ni con Lemonade en sus versiones publicadas; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que no hay garantia publicada de que la salida coincida con la de `llama.cpp`.
- La variante abliterated suprime los mecanismos de rechazo del modelo base, lo que aumenta el riesgo de generar contenido inapropiado o danoso; debe usarse con filtros y politicas de uso adecuadas.
- Riesgo de alucinacion: no se han publicado evaluaciones de calidad ni de fidelidad factual en la informacion disponible.
- Tool calling y modo de razonamiento sin confirmar ("not determined"); no deben asumirse en produccion.
- Concurrencia de 1 peticion simultanea y maximo de 4.096 tokens de salida en el preset publicado.
- La entrada de imagen del modelo upstream no esta soportada por Loom.
- Idiomas soportados no documentados.
- El benchmark se midio en un unico tipo de hardware (Strix Halo a 85 W) y los runners varian entre sesiones; los margenes dentro de +-3 % se consideran empate.
- La licencia MIT del paquete no implica necesariamente que los pesos del modelo base compartan esa licencia; no hay informacion sobre los terminos del checkpoint original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Huihui-Qwen3.5-9B-abliterated-loom
- Checkpoint GGUF base: https://huggingface.co/mradermacher/Huihui-Qwen3.5-9B-abliterated-GGUF
- Repositorio `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50600464670
- Fichero `info.json` del paquete: https://huggingface.co/loom-draft/mradermacher-Huihui-Qwen3.5-9B-abliterated-loom/blob/main/info.json

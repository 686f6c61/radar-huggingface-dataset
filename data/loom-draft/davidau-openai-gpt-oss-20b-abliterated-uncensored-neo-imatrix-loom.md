# loom-draft/DavidAU-OpenAi-GPT-oss-20b-abliterated-uncensored-NEO-Imatrix-loom

## Resumen

DavidAU-OpenAi-GPT-oss-20b-abliterated-uncensored-NEO-Imatrix-loom es un paquete de inferencia en formato Loom (`.loom` y `model.json`) que empaqueta el checkpoint GGUF cuantizado en Q8_0 `OpenAI-20B-NEOPlus-Uncensored-Q8_0.gguf`, derivado a su vez de `DavidAU/OpenAi-GPT-oss-20b-abliterated-uncensored-NEO-Imatrix-gguf`, un fine-tune "abliterated" y sin censura del modelo GPT-OSS-20B de OpenAI. Lo publica el usuario `loom-draft` el 17 de diciembre de 2026 y esta pensado para ejecutarse sobre GPUs AMD con arquitectura gfx1151 (Ryzen AI Max+ 395 "Strix Halo") mediante el runtime `hrx-loom`.

El paquete no contiene pesos nuevos ni un modelo distinto: es una portabilidad del GGUF a un formato y runtime propietarios de la familia Loom, generada con la herramienta `loom-port` (commit `85a695125d`) contra `ROCm/hrx-system` (commit `cffb8e5e85`). Su interes radica en que permite servir el modelo con una API compatible con OpenAI (`/v1/chat/completions`) sobre hardware AMD, con una ventana de contexto de 40.960 tokens por peticion y hasta 4.096 tokens de salida, aunque con concurrencia limitada a una sola peticion.

El repo ocupa 0,0 GB (los pesos se descargan por referencia desde el repositorio base) y cuenta con 443 descargas y 0 likes en el momento de la consulta. Es, por tanto, un artefacto de nicho orientado a pruebas tempranas del runtime Loom mas que a despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del base GPT-OSS-20B) |
| Parametros totales | 20B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q8_0 (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Loom (`.loom`) empaquetando GGUF Q8_0 |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion simultanea |
| Runtime | hrx-loom (build desde loom-port `85a695125d`) |
| API | OpenAI-style `/v1/chat/completions` |
| Hardware objetivo | AMD Strix Halo (gfx1151) |
| Tool calling | no determinado |
| Razonamiento / thinking | no aplicable segun la model card |
| Decodificacion especulativa | no aplicable |
| Entrada de imagen / audio | no aplicable |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base: se limita a indicar que el paquete envuelve el GGUF `OpenAI-20B-NEOPlus-Uncensored-Q8_0.gguf` de `DavidAU/OpenAi-GPT-oss-20b-abliterated-uncensored-NEO-Imatrix-gguf`. Por el nombre se infiere que el checkpoint original es una variante "abliterated" (eliminacion de direcciones de rechazo mediante edicion de pesos) y "uncensored" del GPT-OSS-20B de OpenAI, cuantizada posteriormente con matrices de importancia (Imatrix) a Q8_0. No hay datos disponibles sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones como decodificacion especulativa.

Lo que si documenta la model card es la capa de runtime: `loom-port` genera programas `.loom` y un `model.json` con los ficheros fuente fijados por SHA-256. El runtime expone una API compatible con OpenAI, soporta un unico request concurrente y fija el contexto en 40.960 tokens. La version publicada de `hrx-loom` (0.3.0) y Lemonade no pueden servir estos programas todavia: es necesario compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`. Las mediciones de rendimiento y las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured" para Strix Halo, es decir, no hay evidencia registrada.

## Capacidades

- Generacion de texto conversacional mediante API OpenAI-style (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno extensas.
- Salida acotada a 4.096 tokens por respuesta (preset `max_tokens`).
- Tool calling: estado "not determined" en la model card; no hay evidencia de que funcione.
- Razonamiento / thinking: marcado como "not applicable"; no se activa modo de razonamiento explicito.
- Razonamiento effort: "not determined".
- Decodificacion especulativa: "not applicable".
- Entrada de imagen y audio: "not applicable".
- Multilingue: no disponible (no se declaran idiomas soportados).
- Muestreo (`temperature`, `top_k`, `seed`, penalizaciones): "not determined"; no hay garantia documentada de que se comporten como en llama.cpp.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Pruebas de inferencia local sobre AMD Strix Halo: el paquete esta disenado para ejecutarse en Ryzen AI Max+ 395 (gfx1151) con `loom-serve`, lo que permite validar el runtime Loom en hardware AMD sin depender de CUDA.
- Evaluacion comparativa frente a llama.cpp: la model card define puertas de correccion (`golden`, `compare`, `kl`) pensadas para contrastar la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF; util para equipos que quieran auditar la fidelidad del runtime.
- Asistente conversacional sin filtros para investigacion: al ser una variante "abliterated" y "uncensored", encaja en estudios sobre comportamiento de modelos sin alineacion de seguridad, siempre que se respete la licencia MIT y se asuma la responsabilidad del contenido generado.
- Generacion de texto con contexto largo: los 40.960 tokens permiten resumir o analizar documentos extensos en una sola peticion, aunque con un unico request concurrente y sin tool calling verificado.
- Prototipado de servicios compatibles con OpenAI: al exponer `/v1/chat/completions`, se puede integrar en clientes que ya hablan el protocolo de OpenAI para pruebas de integracion, aunque no para produccion con carga concurrente.
- Banco de pruebas de cuantizacion Q8_0: permite medir el impacto de la cuantizacion Q8_0 con Imatrix en calidad de salida frente al modelo en BF16, usando las puertas `kl` y `compare`.
- Demostraciones tecnicas en entornos de desarrollo: util para articulos o talleres que muestren el ecosistema Loom (`loom-fetch`, `loom-serve`, Lemonade) sobre GPUs AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones para Strix Halo "not yet re-measured" y que las puertas de correccion no tienen ejecuciones registradas. Tampoco hay datos de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; por el tamano del modelo (20B en Q8_0) se situa en el orden de decenas de GB, aunque no se confirma.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).
- GPU recomendadas: no disponible; el paquete solo menciona Strix Halo.
- Compatibilidad con GPU consumer: no confirmada; el runtime `hrx-loom` apunta a `amdgpu://` y no se documenta soporte para NVIDIA ni para GPUs AMD de escritorio.
- Opciones de despliegue: `loom-serve` compilado desde `loom-port` commit `85a695125d`; Lemonade mediante `lemonade pull` (aunque la version publicada de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia).
- Parametros de ejecucion recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de completions en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DavidAU-OpenAi-GPT-oss-20b-abliterated-uncensored-NEO-Imatrix-loom | 20B | 40.960 | MIT | Loom (GGUF Q8_0) | Runtime Loom sobre AMD gfx1151; sin benchmarks |
| DavidAU/OpenAi-GPT-oss-20b-abliterated-uncensored-NEO-Imatrix-gguf | 20B | no disponible | MIT | GGUF | Checkpoint base del paquete; ejecutable con llama.cpp |
| GPT-OSS-20B (OpenAI) | 20B | no disponible | no disponible | no disponible | Modelo original del que deriva el fine-tune |

La comparativa se limita a los modelos citados en la informacion disponible; no hay datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- El paquete es un "draft runtime": la version publicada de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde un commit concreto, lo que complica el despliegue.
- Concurrencia limitada a 1 peticion simultanea; no es apto para servicios con carga concurrente.
- Tool calling, muestreo y reasoning effort aparecen como "not determined": no hay garantia de que funcionen correctamente.
- Sin benchmarks ni puertas de correccion registradas para Strix Halo; no hay evidencia de calidad ni de rendimiento.
- Es una variante "abliterated" y "uncensored": el modelo puede generar contenido sensible o inapropiado; la responsabilidad de uso recae en el desplegador.
- Licencia MIT: permite uso comercial, pero al derivar de GPT-OSS-20B conviene revisar las condiciones del modelo original, que no se detallan en la informacion disponible.
- Idiomas soportados no declarados; no hay garantia de calidad multilingue.
- Riesgo de alucinacion no evaluado en esta informacion.
- El repo ocupa 0,0 GB porque los pesos se descargan por referencia; requiere acceso al repositorio base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/DavidAU-OpenAi-GPT-oss-20b-abliterated-uncensored-NEO-Imatrix-loom
- Modelo base: https://huggingface.co/DavidAU/OpenAi-GPT-oss-20b-abliterated-uncensored-NEO-Imatrix-gguf
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/

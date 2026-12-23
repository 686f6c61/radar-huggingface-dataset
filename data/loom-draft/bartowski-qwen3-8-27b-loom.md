# loom-draft/bartowski-Qwen3.8-27B-loom

## Resumen

`loom-draft/bartowski-Qwen3.8-27B-loom` es un paquete de ejecucion (programas `.loom` y una tarjeta `model.json`) para el runtime AMD Loom, generado a partir del checkpoint GGUF sin modificar `bartowski/Qwen3.8-27B-GGUF` en cuantizacion `Q4_K_M`. No es un modelo entrenado por el autor: es una conversion de formato que traduce el GGUF original a un formato servible por `loom-serve` sobre GPUs AMD (en concreto, Strix Halo). El pipeline declarado en Hugging Face es `image-text-to-text`, heredado del modelo base, aunque el propio paquete indica que la entrada de imagen no esta soportada por Loom.

La relevancia de este repositorio es de infraestructura mas que de modelado: permite servir un modelo de 27B en cuantizacion Q4_K_M sobre hardware AMD integrado con un backend alternativo a llama.cpp ROCm, con un contexto de 40.960 tokens por peticion. Los benchmarks publicados por el autor muestran un prefill entre un 6 % y un 18 % superior a llama.cpp ROCm en documentos de 1k a 16k tokens, y un decode practicamente identico en contexto corto (12,8 tok/s) con una caida del 5 % a 32k.

El paquete se publica como borrador ("draft runtime"): requiere compilar `loom-serve` desde un commit concreto de `loom-port`, y las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base Qwen3.8-27B; el paquete solo distribuye artefactos de ejecucion) |
| Parametros totales | 27B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` + `model.json` |
| Tamano del repo | 0,0 GB declarados en Hugging Face |
| Salida maxima | 4.096 tokens (`max_tokens` del preset) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-compatible `/v1/chat/completions` |
| Dispositivo objetivo | AMD Strix Halo (via `amdgpu://`) |

## Arquitectura y entrenamiento

El repositorio no entrena ni modifica el modelo: genera, con la herramienta `loom-port` (commit `85a695125d`, sin LLM en el bucle), un conjunto de kernels y programas `.loom` que ejecutan el GGUF `Qwen3.8-27B-Q4_K_M.gguf` de bartowski sobre el runtime ROCm/hrx-system (commit `cffb8e5e85`). La arquitectura subyacente es, por tanto, la del checkpoint Qwen3.8-27B original, cuyos detalles de capas, atencion y datos de entrenamiento no se documentan en la informacion disponible.

La innovacion tecnica del paquete es de runtime: kernels generados especificamente para el GGUF y un preset de ejecucion con dos ajustes relevantes, `completion_spin_ns=4294967295` (espera activa de las finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva por adelantado el pool de memoria en lugar de crecer de forma elastica). No usa decodificacion especulativa: la fila de "speculative decoding" figura como no aplicable y el drafter `mtp` clasificado no se emplea todavia en este paquete.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con salida maxima de 4.096 tokens.
- Tool calling: estado no determinado en la informacion disponible.
- Razonamiento / modo thinking: estado no determinado (las etiquetas think del modelo base no estan verificadas en este runtime).
- Reasoning effort: estado no determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo base la tenga.
- Entrada y salida de audio: no aplica.
- Decodificacion especulativa: no aplica en este paquete.
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Servicio de chat local sobre Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone un endpoint OpenAI-compatible, util para prototipos y asistentes personales en una maquina AMD sin GPU dedicada de datacenter.
- Procesado de documentos largos (hasta 40k tokens): el prefill medido es entre un 6 % y un 18 % superior a llama.cpp ROCm en documentos de 1k a 16k tokens, lo que lo hace adecuado para resumen y extraccion sobre contratos, informes o articulos extensos en un solo paso.
- Evaluacion comparativa de runtimes: al compartir exactamente el mismo GGUF que el checkpoint de bartowski, sirve para medir diferencias de rendimiento entre Loom y llama.cpp ROCm sin variar los pesos.
- Integracion en pipelines con cliente OpenAI: cualquier libreria que hable con `/v1/chat/completions` puede apuntar a `http://127.0.0.1:8080` sin adaptadores, lo que facilita pruebas de integracion y entornos de desarrollo.
- Experimentacion con kernels generados: investigadores interesados en codegen de kernels para AMD pueden usar el paquete como caso de estudio reproducible (el generador `loom-port` y los commits exactos estan publicados).
- Despliegue en entornos con restricciones de licencia permisiva: al ser MIT y derivar de un GGUF tambien MIT, es apto para uso comercial interno sin obligaciones de atribucion mas alla de la licencia.
- Banco de pruebas de latencia en hardware integrado: las mediciones a 85 W de limite de potencia permiten estimar el rendimiento esperado en equipos de escritorio con Strix Halo.

## Benchmarks y rendimiento

Mediciones del autor frente a llama.cpp ROCm `llamacpp-rocm/b1412`, mismo GGUF, mismo runner AMD DevLab Dispatch Strix Halo a 85 W, mediana de 3 sesiones:

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 12,8 | +0 % | no calculado |
| Decode tok/s, contexto 2k | 12,6 | +0 % | no calculado |
| Decode tok/s, contexto 32k | 10,6 | -5 % | no calculado |
| Prefill tok/s, documento 1k | 393,4 | +18 % | no calculado |
| Prefill tok/s, documento 2k | 406,0 | +18 % | no calculado |
| Prefill tok/s, documento 8k | 402,7 | +16 % | no calculado |
| Prefill tok/s, documento 16k | 352,8 | +6 % | no calculado |
| Prefill tok/s, documento 32k | 261,0 | -16 % | no calculado |
| 4 streams, decode agregado | no medido | no medido | no calculado |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica | no calculado |

Notas de metodologia: margen de ruido considerado +-3 % (empate); llama.cpp ejecutado con `-ngl 99 -cram 0 -c 65536 -np 1`; Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; medicion del 2026-12-19 en runner X2-LA03-S03-D07. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un checkpoint de 27B en Q4_K_M ronda los 16-17 GB de pesos, a lo que hay que sumar el pool de memoria fijo del preset y la cache KV para 40.960 tokens.
- GPU objetivo: AMD Strix Halo (GPU integrada con memoria unificada), validado en runners AMD DevLab Dispatch a 85 W.
- GPU recomendadas: no disponible para otras plataformas; el runtime `hrx-loom` se distribuye para AMD (`amdgpu://`). No hay datos de ejecucion en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en equipos con Strix Halo y memoria unificada suficiente; no hay datos para GPUs consumer NVIDIA.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `85a695125d` de `loom-port`), Lemonade (con la salvedad de que la version publicada aun no sirve estos programas) y `loom-fetch` para descargar el paquete.
- Latencia y throughput estimados: decode de 12,8 tok/s en prompt corto y 10,6 tok/s a 32k; prefill de 393 a 406 tok/s en documentos de 1k a 8k y 261 tok/s a 32k.
- Concurrencia: 1 peticion simultanea; la fila de 4 streams no se midio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/bartowski-Qwen3.8-27B-loom (este) | 27B (Q4_K_M) | 40.960 tokens | 12,8 tok/s decode, 393-406 tok/s prefill (Strix Halo, 85 W) | MIT | Paquete `.loom` para Loom, borrador |
| bartowski/Qwen3.8-27B-GGUF | 27B | no disponible | Referencia de comparacion en el mismo hardware; Loom empata en decode corto y gana en prefill 1k-16k | MIT | GGUF estandar, servible con llama.cpp |
| llama.cpp ROCm (b1412) sobre el mismo GGUF | 27B | 65.536 configurado en el benchmark (`-c 65536`) | Base de comparacion: +0 % decode corto, -18 % prefill 1k | MIT (herramienta) | Ampliamente disponible |

No hay datos de comparacion con otros modelos de 27B (por ejemplo, variantes de la familia Qwen) en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con Bazel.
- Correccion sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card; no hay verificacion publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens, lo que restringe cargas de trabajo concurrentes.
- Entrada de imagen no soportada por Loom aunque el modelo base la tenga; el pipeline declarado en Hugging Face (`image-text-to-text`) puede inducir a error.
- Tool calling, razonamiento y sampling sin determinar: no se debe asumir su funcionamiento en produccion sin validacion previa.
- Rendimiento degradado en contextos muy largos: -5 % en decode a 32k y -16 % en prefill a 32k frente a llama.cpp.
- Dependencia de hardware AMD: no hay soporte documentado para NVIDIA ni para CPU.
- El margen de ruido del benchmark es de +-3 % y los runners varian entre sesiones, por lo que las diferencias pequenas no son concluyentes.
- Licencia MIT en el paquete, pero el uso comercial debe verificar tambien la licencia del checkpoint base y de las dependencias del runtime.
- Sesgos y riesgo de alucinacion: no documentados en la informacion disponible; son los inherentes al modelo base Qwen3.8-27B.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue concreta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen3.8-27B-loom
- Checkpoint GGUF base: https://huggingface.co/bartowski/Qwen3.8-27B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion del benchmark: https://github.com/loom-fun/loom-port/actions/runs/50536856442

# loom-draft/SolsticeAI-Qwen4-35B-A3B-loom

## Resumen

SolsticeAI-Qwen4-35B-A3B-loom es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el autor `loom-draft` a partir del checkpoint GGUF sin modificar `SolsticeAI/Qwen4-35B-A3B-GGUF`, en concreto la cuantizacion `UD-Q4_K_XL` (dos ficheros GGUF divididos). El paquete esta pensado para ejecutar el modelo Qwen4-35B-A3B, un modelo Mixture-of-Experts (MoE) de 35.000 millones de parametros totales con 3.000 millones activos, sobre GPUs AMD Strix Halo mediante el runtime Loom (`hrx-loom` / `loom-serve`) y el servidor Lemonade. El autor indica que los programas se generaron con la herramienta `loom-port` (commit `85a695125d`) sin intervencion de un LLM en el bucle, y que constituyen un runtime en estado de borrador.

Su relevancia es fundamentalmente de infraestructura, no de modelado: demuestra un camino de despliegue alternativo a llama.cpp para hardware AMD integrado (APU Strix Halo) con una API compatible con OpenAI (`/v1/chat/completions`). En las mediciones publicadas por el autor a 85 W, Loom alcanza 48,6 tok/s en decodificacion de prompt corto y 47,4 tok/s con 32k de contexto (entre un 10 % y un 17 % por encima del mejor backend de llama.cpp ROCm/Vulkan), aunque el prefill es entre un 75 % y un 78 % mas lento que llama.cpp (250-255 tok/s frente a la referencia).

La licencia declarada es MIT, heredada del modelo base, y el contexto maximo por peticion es de 40.960 tokens con 1 peticion concurrente y un limite de salida de 4.096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, segun la nomenclatura Qwen4-35B-A3B del modelo base; detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 35.000 millones (35B), segun el identificador del modelo base |
| Parametros activos | 3.000 millones (3B), segun el identificador del modelo base |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF, 2 shards); otras cuantizaciones del modelo base no disponibles |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. La informacion proporcionada no incluye detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento; todos esos datos deben considerarse no disponibles en esta ficha.

La innovacion tecnica del paquete publicado no reside en el modelo sino en el runtime: `loom-port` compila el checkpoint GGUF a programas `.loom` especificos para AMD Loom, un runtime de inferencia sobre ROCm/hrx-system orientado a GPUs integradas Strix Halo. El autor advierte que los programas se generaron con una revision concreta de `loom-port` (`85a695125d`) y backports de runtime, y que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlos sin recompilar `loom-serve` desde ese mismo commit. No hay cabecera MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento y modo thinking: el autor marca el soporte como "not determined"; no hay evidencia en la informacion disponible.
- Tool calling / function calling: marcado como "not determined".
- Control de esfuerzo de razonamiento (reasoning effort): marcado como "not determined".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene segun la model card.
- Entrada y salida de audio: no aplicable.
- Contexto largo: hasta 40.960 tokens por peticion, con decodificacion medida a 2k y 32k de contexto.
- Multilingue: no disponible (idiomas no declarados en la informacion proporcionada).
- Decodificacion especulativa: no aplicable (sin drafter ni cabecera MTP).
- Concurrencia: limitada a 1 peticion simultanea en el preset publicado.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo con APU AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone un endpoint compatible con OpenAI, por lo que puede conectarse a clientes existentes sin adaptar el codigo de aplicacion.
- Procesamiento de documentos largos de hasta 32k tokens en local: el modelo mantiene 47,4 tok/s de decodificacion tras un contexto de 32k, lo que permite resumir o responder preguntas sobre documentos extensos sin salir del equipo.
- Prototipado de agentes y pipelines de razonamiento en hardware AMD integrado: aunque el soporte de tool calling esta sin determinar, la API OpenAI permite integrar el modelo en frameworks de orquestacion para experimentar con flujos multi-paso.
- Evaluacion comparativa de runtimes de inferencia: el paquete incluye metodologia y datos de rendimiento frente a llama.cpp ROCm, util para equipos que quieran medir Loom en su propio hardware Strix Halo.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del modelo base facilita su uso comercial y su redistribucion dentro de productos propietarios.
- Investigacion sobre compilacion de GGUF a runtimes especificos de GPU: el flujo `loom-port` + `loom-serve` sirve como caso de estudio reproducible (commit y run de CI publicados) para estudiar generacion automatica de kernels.
- Servicio de chat de baja concurrencia en el borde: con 1 peticion concurrente y 4.096 tokens de salida maxima, encaja en escenarios de usuario unico o demo, no en servidores multiusuario.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento del runtime Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1413`) sobre runners AMD DevLab Dispatch Strix Halo a 85 W, con el mismo GGUF y los mismos prompts. No se publican benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decodificacion tok/s, prompt corto | 48,6 | +10 % |
| Decodificacion tok/s, contexto 2k | 47,8 | +10 % |
| Decodificacion tok/s, contexto 32k | 47,4 | +17 % |
| Prefill tok/s, documento 1k | 250,6 | -75 % |
| Prefill tok/s, documento 2k | 251,8 | -76 % |
| Prefill tok/s, documento 8k | 248,9 | -78 % |
| Prefill tok/s, documento 16k | 254,5 | -77 % |
| Prefill tok/s, documento 32k | 254,7 | -76 % |
| 4 streams, decodificacion agregada | No medido | No medido |
| Decodificacion especulativa, tokens aceptados | No aplicable | No aplicable |

Metodologia declarada: mediana de 3 sesiones (mediana de muestras por sesion), Loom cronometrado por el cliente y llama.cpp por su servidor, sin barrido de ajuste en ninguno de los dos motores, y margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. El autor indica que no se calculo el techo roofline. Las mediciones se realizaron el 2026-12-20 en un runner X2-LA03-S01-D06 con Linux.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es un GGUF `UD-Q4_K_XL` de 35B totales (3B activos), lo que en la practica ronda los 20-22 GB de pesos, aunque el autor no publica la cifra exacta de memoria del preset.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), unica plataforma medida y soportada por el runtime Loom publicado.
- GPU recomendadas: no hay datos para A100, H100 ni RTX 4090; Loom se distribuye para `amdgpu://` y el paquete esta etiquetado como `strix-halo`.
- Cabe en GPU de consumo: si, en APUs AMD Strix Halo con memoria unificada suficiente; no hay datos para GPUs de consumo NVIDIA.
- Opciones de despliegue: `loom-serve` (con `hrx-loom[hf]==0.3.0` o compilado desde el commit `85a695125d` de `loom-port`), Lemonade (`lemonade pull loom-draft/SolsticeAI-Qwen4-35B-A3B-loom`) y, para el GGUF base, llama.cpp ROCm/Vulkan como referencia.
- Latencia y throughput estimados: 48,6 tok/s de decodificacion en prompt corto, 47,4 tok/s a 32k de contexto y 250-255 tok/s de prefill a 85 W en Strix Halo.
- Flags relevantes: `completion_spin_ns=4294967295` (espera activa de finalizaciones GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SolsticeAI-Qwen4-35B-A3B-loom (Loom, Strix Halo) | 35B totales / 3B activos | 40.960 tokens | 48,6 tok/s decodificacion, 250-255 tok/s prefill (85 W) | MIT | Paquete `.loom` en Hugging Face; runtime en borrador |
| SolsticeAI-Qwen4-35B-A3B-GGUF con llama.cpp ROCm | 35B totales / 3B activos | Configurable (medido a 65.536) | Aproximadamente 44 tok/s decodificacion y 1.000+ tok/s prefill segun los margenes publicados | MIT | GGUF publico, runtime estable |
| Otros modelos MoE de ~30-40B con ~3B activos | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al mismo modelo servido por dos runtimes distintos, porque la informacion proporcionada no incluye datos de modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con `loom-port` `85a695125d` y requieren compilar `loom-serve` desde ese commit; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia.
- Correctitud sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card, por lo que no hay validacion publicada de que la salida coincida con la referencia de llama.cpp.
- Prefill mucho mas lento que llama.cpp: entre un 75 % y un 78 % por debajo, lo que penaliza cargas con prompts largos o documentos extensos.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens, insuficiente para servidores multiusuario o generaciones muy largas.
- Sin soporte de imagen en Loom aunque el modelo upstream si la tenga; tool calling, modo thinking, reasoning effort y muestreo quedan como "not determined".
- Sin decodificacion especulativa: no hay cabecera MTP en el GGUF ni drafter publicado para este modelo.
- Idiomas soportados no declarados, por lo que no se puede garantizar cobertura multilingue.
- Dependencia de hardware AMD Strix Halo: no hay evidencia de funcionamiento en GPUs NVIDIA ni en otras AMD.
- Riesgo de alucinacion y sesgos: no hay informacion publicada sobre evaluaciones de seguridad, sesgos o tasas de alucinacion del modelo base.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar las condiciones del modelo base `SolsticeAI/Qwen4-35B-A3B-GGUF` y de las dependencias del runtime.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/SolsticeAI-Qwen4-35B-A3B-loom
- Modelo base GGUF: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF
- Repositorio ROCm/hrx-system (runtime Loom): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de CI con las mediciones (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50643428191

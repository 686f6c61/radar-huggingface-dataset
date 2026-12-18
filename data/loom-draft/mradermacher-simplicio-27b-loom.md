# loom-draft/mradermacher-Simplicio-27B-loom

## Resumen

Simplicio-27B en formato Loom es un paquete de despliegue (`.loom` y `model.json`) generado por `loom-port` para servir el checkpoint GGUF `Simplicio-27B.Q4_K_M.gguf` de `mradermacher/Simplicio-27B-GGUF` sobre el runtime Loom de ROCm/hrx-system. No se trata de un modelo entrenado por el autor del repositorio, sino de un artefacto de portabilidad que empaqueta un GGUF ajeno (27.000 millones de parametros, cuantizacion Q4_K_M) para ejecutarse en GPU AMD mediante `loom-serve` o Lemonade.

El interes practico esta en el runtime: el paquete incluye mediciones frente a llama.cpp ROCm en GPU AMD Strix Halo a 85 W, con mejoras de prefill de entre +20 % y +46 % segun longitud de documento, y un decode practicamente identico (+2 % en prompt corto, -4 % a 32k de contexto). El modelo subyacente es un 27B de la familia Simplicio, con ventana de contexto configurada en 40.960 tokens por peticion en este preset.

Es relevante ahora porque documenta el estado embrionario del ecosistema Loom: los programas provienen de un commit concreto de `loom-port` (`c78994a957`) y las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlos, por lo que requiere compilar `loom-serve` desde ese mismo commit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint GGUF de 27B; arquitectura interna no documentada en la informacion proporcionada) |
| Parametros totales | 27.000 millones (segun el nombre del modelo, Simplicio-27B) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | 40.960 tokens por peticion (preset Loom) |
| Tipos de cuantizacion | Q4_K_M (unico fichero referenciado: `Simplicio-27B.Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programa `.loom` mas `model.json` |
| Modelo base | mradermacher/Simplicio-27B-GGUF |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Entrada de imagen | no soportada por Loom (el modelo upstream si la tiene) |
| Entrada/salida de audio | no aplica |
| Decodificacion especulativa | no aplica (sin cabeza MTP en el GGUF ni drafter publicado para este modelo) |

## Arquitectura y entrenamiento

La informacion disponible no documenta la arquitectura interna del modelo Simplicio-27B ni su proceso de entrenamiento: no hay datos sobre tipo de transformer, composicion del dataset, numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. Lo unico conocido es que se distribuye como checkpoint GGUF de 27.000 millones de parametros en cuantizacion Q4_K_M y que el modelo upstream acepta entrada de imagen, capacidad que el runtime Loom no expone.

La innovacion tecnica del paquete no esta en el modelo sino en el runtime: `loom-port` genera kernels y programas `.loom` a partir del GGUF sin intervencion de un LLM en el bucle. El preset usa `--pool_backing=fixed` (memoria reservada de antemano en lugar de crecimiento elastico) y `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo). Las mediciones del autor comparan este preset, sin barrido de ajuste, contra llama.cpp ROCm `llamacpp-rocm/b1411` con los argumentos `-ngl 99 -cram 0 -c 65536 -np 1`, sobre el mismo GGUF, mismo runner y mismos prompts, sin drafting en ninguno de los dos motores.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, con salida limitada a 4.096 tokens por defecto.
- Procesamiento de documentos largos: el prefill se mantiene entre 385,7 y 519,3 tok/s desde 1k hasta 32k tokens.
- Tool calling / function calling: no determinado en la informacion disponible.
- Razonamiento o modo thinking: no determinado; el autor no confirma si el modelo expone etiquetas think.
- Razonamiento multi-paso y agentes: no determinado.
- Capacidades multilingues: no disponibles (no se declaran idiomas en el repo).
- Entrada de imagen: el modelo upstream la soporta, pero Loom no la implementa en este paquete.
- Audio: no aplica.
- Concurrencia: limitada a una peticion simultanea en el preset.

## Casos de uso

- Servicio de chat local en GPU AMD Strix Halo: el paquete se despliega con `loom-serve` o Lemonade y expone un endpoint compatible con OpenAI, adecuado para asistentes personales o entornos de desarrollo sin GPU NVIDIA y con un limite de 85 W.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill de 385,7 tok/s a 32k, el modelo puede resumir o responder preguntas sobre informes extensos en una sola peticion, algo poco habitual en equipos de consumo.
- Evaluacion comparativa de runtimes: el paquete incluye metodologia reproducible (mediana de 3 sesiones, mismo runner, mismos prompts) que sirve para medir si Loom supera a llama.cpp ROCm en un flujo de trabajo concreto antes de adoptarlo.
- Prototipado de pipelines RAG: la ventana de 40k permite inyectar varios fragmentos recuperados y mantener el contexto de la conversacion sin trocear en exceso, con una sola peticion concurrente.
- Inferencia en entornos con restricciones de memoria: la cuantizacion Q4_K_M reduce la huella de un 27B a un rango manejable en memoria unificada de Strix Halo, con un pool de memoria fijo que evita picos de asignacion.
- Banco de pruebas para desarrollo de kernels: los tests `kernel_tests`, `golden`, `compare` y `kl` del paquete permiten validar la correccion numerica de los kernels generados frente a la referencia de llama.cpp y a una ejecucion f32 del mismo GGUF.
- Despliegue experimental en Lemonade: aunque la version publicada 0.3.0 aun no sirve estos programas, el flujo `lemonade pull loom-draft/mradermacher-Simplicio-27B-loom` esta documentado para cuando se publique una version compatible.

## Benchmarks y rendimiento

El autor publica mediciones de throughput en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S03-D03, Linux, limite de 85 W), comparando Loom (compilado desde `loom-port c78994a957`, hrx-system `4804a02`) con llama.cpp ROCm `llamacpp-rocm/b1411`. Valores en tokens por segundo:

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode, prompt corto | 13,4 | +2 % | no calculado |
| Decode, contexto 2k | 13,2 | +1 % | no calculado |
| Decode, contexto 32k | 11,0 | -4 % | no calculado |
| Prefill, documento 1k | 499,6 | +44 % | no calculado |
| Prefill, documento 2k | 519,3 | +46 % | no calculado |
| Prefill, documento 8k | 517,3 | +44 % | no calculado |
| Prefill, documento 16k | 457,1 | +32 % | no calculado |
| Prefill, documento 32k | 385,7 | +20 % | no calculado |
| 4 streams, decode agregado | no medido | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica | no aplica |

Metodologia: mediana de 3 sesiones (cada sesion, mediana de sus muestras; 4 muestras para decode_2k y una para el resto). Loom cronometrado por el cliente y llama.cpp por su servidor. El margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) x 100 %` usando el mejor backend medido en esa GPU. Un margen dentro de +-3 % se considera empate. El roofline no se calculo. Los runners varian entre sesiones.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: no disponible de forma explicita. Un 27B en Q4_K_M ocupa del orden de 15-17 GB de pesos, pero el dato no esta confirmado en la informacion proporcionada; el preset usa `--pool_backing=fixed`, que reserva el pool completo por adelantado.
- GPU objetivo documentada: AMD Strix Halo (memoria unificada), con mediciones a 85 W en runners AMD DevLab Dispatch.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete; el despliegue es via `--device=amdgpu://` sobre ROCm/hrx-system.
- Cabe en GPU de consumo: si, en equipos con memoria unificada tipo Strix Halo; no hay datos para GPUs de consumo discretas.
- Opciones de despliegue: `loom-serve` (requiere compilar desde `loom-port c78994a957` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve` mientras no se publique una version compatible), Lemonade (documentado pero no funcional con hrx-loom 0.3.0 publicado), `loom-fetch` para descargar el paquete. llama.cpp ROCm se usa como referencia de comparacion, no como runtime del paquete.
- Latencia y throughput: decode de 11,0 a 13,4 tok/s segun contexto; prefill de 385,7 a 519,3 tok/s. Con 1 peticion concurrente y 4.096 tokens maximos de salida, una generacion completa a 13 tok/s ronda los 5 minutos en el peor caso.
- CPU: la opcion `completion_spin_ns=4294967295` mantiene la CPU ocupada durante la espera activa de finalizaciones de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Simplicio-27B (paquete Loom) | 27B | 40.960 tokens | Loom sobre ROCm/hrx-system (AMD) | MIT | Publicado en HF; requiere compilar `loom-serve` desde un commit concreto |
| Simplicio-27B-GGUF (mradermacher) | 27B | no disponible | llama.cpp y derivados | MIT (segun el paquete derivado) | Publicado en HF; es el checkpoint base de este paquete |
| llama.cpp ROCm b1411 sirviendo el mismo GGUF | 27B | 65.536 tokens configurados (`-c 65536`) | llama.cpp ROCm | MIT | Disponible; referencia de rendimiento en las mediciones del autor |

No se dispone de datos de calidad (benchmarks) que permitan comparar el rendimiento del modelo frente a alternativas de la misma categoria; la comparativa disponible es exclusivamente de runtime sobre el mismo GGUF.

## Limitaciones y advertencias

- Runtime en estado draft: los programas provienen de `loom-port c78994a957` con backports propios; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos todavia. Hay que compilar `loom-serve` desde ese commit.
- Correccion no verificada: los cuatro controles del paquete (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence". No hay garantia publicada de que las salidas coincidan token a token con la referencia de llama.cpp ni de que las probabilidades se aproximen al calculo exacto en f32.
- Concurrencia limitada a 1 peticion; no apto para servir varios usuarios simultaneos sin replicar instancias.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo, por lo que el decode se queda en 11-13 tok/s.
- Entrada de imagen no soportada por Loom aunque el modelo upstream la tenga.
- Tool calling, modo thinking y parametros de sampling sin determinar; no conviene asumir su funcionamiento en produccion.
- Idiomas soportados no declarados; no hay garantia de calidad multilingue.
- Dependencia de hardware AMD: el paquete esta orientado a `amdgpu://` y ROCm; no hay ruta documentada para NVIDIA.
- Sesgos y riesgo de alucinacion: no hay informacion publicada sobre sesgos, datos de entrenamiento ni evaluaciones de fiabilidad del modelo Simplicio-27B.
- Licencia MIT declarada en el paquete; conviene verificar la licencia del checkpoint base `mradermacher/Simplicio-27B-GGUF` y del modelo original antes de uso comercial.
- Repositorio con 51 descargas y 0 likes; el tamano del repo figura como 0.0 GB, lo que sugiere que los pesos se resuelven por descarga externa y no estan alojados en el propio repo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/mradermacher-Simplicio-27B-loom
- Checkpoint base GGUF: https://huggingface.co/mradermacher/Simplicio-27B-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit concreto de loom-port: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia de las mediciones: https://github.com/loom-fun/loom-port/actions/runs/50210814433

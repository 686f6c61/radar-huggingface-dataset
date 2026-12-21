# loom-draft/tencent-Hy-MT2-7B-loom

## Resumen

`loom-draft/tencent-Hy-MT2-7B-loom` es un paquete de despliegue en formato Loom (`.loom` y un `model.json`) generado a partir del checkpoint GGUF sin modificar `tencent/Hy-MT2-7B-GGUF` (concretamente `Hy-MT2-7B-Q4_K_M.gguf`). Lo publica el usuario `loom-draft` y no es un modelo entrenado desde cero, sino un artefacto de portabilidad para servir el modelo de Tencent en hardware AMD mediante el runtime Loom/HRX, orientado a GPUs Strix Halo (APU AMD con memoria unificada).

El modelo subyacente es Hy-MT2-7B, un transformer de 7.000 millones de parametros de Tencent, del que este repositorio solo aporta los programas compilados y la configuracion de servicio. La relevancia practica esta en que permite ejecutar el checkpoint GGUF en el stack Loom con una API compatible con OpenAI (`/v1/chat/completions`) y con metricas de rendimiento publicadas frente a llama.cpp ROCm en Strix Halo a 85 W.

El repositorio es un borrador ("draft runtime"): los programas proceden de `loom-port` commit `85a695125d`, compilados contra `ROCm/hrx-system` `cffb8e5e85`, y no son servibles con la version publicada de `hrx-loom` 0.3.0 ni con Lemonade sin recompilar `loom-serve`. El tamano del repo figura como 0.0 GB y el pipeline no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de `tencent/Hy-MT2-7B-GGUF`; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 7B (segun el nombre del modelo base; cifra exacta no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (configuracion del preset Loom; el GGUF de referencia se ejecuta con `-c 65536` en llama.cpp) |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint referenciado: `Hy-MT2-7B-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programa Loom `.loom` + `model.json`) |

## Arquitectura y entrenamiento

La informacion proporcionada no describe la arquitectura interna ni el proceso de entrenamiento de Hy-MT2-7B: solo se referencia el checkpoint GGUF de Tencent y el empaquetado Loom. No hay datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas del modelo base.

Lo que si se documenta es la capa de ejecucion: el paquete incluye kernels generados por `loom-port` (generador automatico, sin LLM en el bucle) y un preset de servicio con `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). El preset limita a 1 peticion concurrente y `max_tokens` de 4.096. No hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto conversacional mediante API OpenAI-style `/v1/chat/completions`.
- Contexto de 40.960 tokens por peticion en el preset publicado.
- Salida maxima de 4.096 tokens (`max_tokens` del preset).
- Concurrencia de 1 peticion simultanea.
- Tool calling / function calling: no aplicable segun la tabla de features del autor.
- Razonamiento / modo thinking: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable.
- Muestreo (sampling): estado no determinado en la model card.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Servicio local de chat en APU AMD Strix Halo: el paquete esta pensado para ejecutarse en runners DevLab Dispatch con 85 W de limite de potencia, ofreciendo 44,6 tok/s en decodificacion de prompt corto y 42,0 tok/s con contexto de 2k, suficiente para asistentes interactivos en un equipo de sobremesa o mini-PC.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion y 1.149,4 tok/s de prefill en documentos de 1k, es viable resumir o extraer informacion de contratos, informes o articulos sin salir del equipo, aunque el prefill cae a 123,4 tok/s en documentos de 32k.
- Integracion en aplicaciones existentes mediante API compatible con OpenAI: el endpoint `/v1/chat/completions` permite sustituir un cliente OpenAI por `http://127.0.0.1:8080` sin reescribir la capa de integracion.
- Evaluacion de rendimiento comparada de runtimes: el repositorio publica metodologia reproducible (mismo GGUF, mismo runner, mismos prompts, mediana de 3 sesiones) frente a llama.cpp ROCm `llamacpp-rocm/b1413`, util para decidir entre motores en hardware AMD.
- Prototipado de pipelines de inferencia en ROCm: al ser un paquete Loom con kernels generados, sirve para probar el flujo `loom-fetch` + `loom-serve` y validar la compatibilidad con el ecosistema HRX antes de pasar a produccion.
- Despliegue con Lemonade: el flujo documentado `lemonade pull loom-draft/tencent-Hy-MT2-7B-loom` facilita la instalacion en entornos que ya usan Lemonade como gestor de modelos locales, aunque con la caveat del runtime en borrador.

## Benchmarks y rendimiento

El autor publica comparativas de rendimiento del runtime Loom frente a llama.cpp ROCm en Strix Halo a 85 W (medido el 2026-12-20, runner X2-LA03-S01-D04, Linux, `hrx-loom` desde `loom-port 85a695125d`). No se publican benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 44,6 | +3 % | no calculado |
| Decode tok/s, contexto 2k | 42,0 | +2 % | no calculado |
| Decode tok/s, contexto 32k | 22,8 | -5 % | no calculado |
| Prefill tok/s, documento 1k | 1149,4 | -6 % | no calculado |
| Prefill tok/s, documento 2k | 960,5 | -21 % | no calculado |
| Prefill tok/s, documento 8k | 438,3 | -60 % | no calculado |
| Prefill tok/s, documento 16k | 245,0 | -75 % | no calculado |
| Prefill tok/s, documento 32k | 123,4 | -84 % | no calculado |
| 4 streams, decode agregado | no medido | no medido | no calculado |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | no calculado |

Metodologia: comparacion contra `llamacpp-rocm/b1413` con el mismo GGUF, runner y prompts; Loom servido con espera activa; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; medianas de 3 sesiones; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; un margen dentro de ±3 % se considera empate. No se realizo barrido de ajuste en ninguno de los dos motores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de 7B, ejecutado en Strix Halo (memoria unificada) con pool de memoria fijo.
- GPU recomendadas: AMD Strix Halo (runners DevLab Dispatch), unico hardware con mediciones publicadas.
- Compatibilidad con GPU consumer: no se documenta soporte para RTX 4090 u otras GPU NVIDIA; el stack es ROCm/AMD.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`), Lemonade (`lemonade pull`), o compilacion manual de `loom-serve` desde el commit de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: 44,6 tok/s de decode en prompt corto, 42,0 tok/s a 2k de contexto, 22,8 tok/s a 32k; prefill de 1149,4 tok/s (1k) a 123,4 tok/s (32k), medidos a 85 W en Strix Halo.
- Concurrencia: 1 peticion simultanea en el preset publicado.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica comparacion publicada es de motor de inferencia (Loom frente a llama.cpp ROCm) sobre el mismo checkpoint, no frente a otros modelos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tencent/Hy-MT2-7B-loom (este paquete) | 7B | 40.960 tokens (preset Loom) | MIT | Hugging Face, 50 descargas |
| tencent/Hy-MT2-7B-GGUF (modelo base) | 7B | no disponible | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Runtime en borrador: los programas no funcionan con `hrx-loom` 0.3.0 publicado ni con Lemonade sin recompilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card, por lo que no hay validacion publicada frente a la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion simultanea en el preset.
- Salida maxima de 4.096 tokens, lo que restringe tareas de generacion larga.
- Sin soporte de tool calling, razonamiento, vision, audio ni decodificacion especulativa.
- Rendimiento de prefill muy inferior a llama.cpp en documentos largos (hasta -84 % en 32k), lo que penaliza cargas de trabajo con prompts extensos.
- Hardware restringido: solo hay mediciones y soporte documentado para AMD Strix Halo con ROCm; no hay datos para otras GPU.
- Licencia MIT declarada en el paquete, pero la licencia del modelo base `tencent/Hy-MT2-7B-GGUF` no se detalla en la informacion proporcionada; conviene verificarla antes de uso comercial.
- Riesgo de alucinacion y sesgos: no hay informacion disponible sobre evaluaciones de calidad, sesgos o comportamiento del modelo base.
- Idiomas soportados: no disponible.
- El repositorio figura con 0.0 GB y 50 descargas, sin likes, lo que sugiere un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/tencent-Hy-MT2-7B-loom
- Modelo base GGUF: https://huggingface.co/tencent/Hy-MT2-7B-GGUF
- Repositorio Loom/HRX: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch run 50646661777): https://github.com/loom-fun/loom-port/actions/runs/50646661777

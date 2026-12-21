# loom-draft/bartowski-google_gemma-4-26B-A4B-it-loom

## Resumen

`loom-draft/bartowski-google_gemma-4-26B-A4B-it-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `bartowski/google_gemma-4-26B-A4B-it-GGUF`, en su variante Q4_K_M, para ejecutarse sobre GPUs AMD mediante el runtime `hrx-loom`/`loom-serve`. No es un modelo entrenado por el autor: es una conversión de formato generada automáticamente con la herramienta `loom-port`, sin intervención de un LLM en el proceso.

El modelo subyacente es Gemma 4 26B-A4B-it, un modelo de arquitectura Mixture-of-Experts con 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token (de ahí la denominación A4B), en versión instruction-tuned. El paquete está orientado específicamente a hardware AMD Strix Halo (APU con memoria unificada) y a la pila de software ROCm.

Su relevancia radica en que ofrece una alternativa de runtime nativo para AMD frente a llama.cpp ROCm, con mejoras declaradas de hasta un 15 % en prefill y un 14 % en decodificación con contexto de 2k tokens, además de exponer una API compatible con OpenAI. Es un paquete en estado de borrador (draft runtime), por lo que requiere compilar `loom-serve` desde un commit concreto de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), modelo base Gemma 4 |
| Parametros totales | 26B (según nomenclatura del modelo base) |
| Parametros activos | ~4B (A4B) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT (según metadatos del repo; el modelo base Gemma tiene su propia licencia) |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no incluye entrenamiento propio: es una conversión del checkpoint GGUF Q4_K_M de `bartowski/google_gemma-4-26B-A4B-it-GGUF` a formato Loom mediante `loom-port` (commit `85a695125d`), compilado contra `ROCm/hrx-system` (commit `cffb8e5e85`) con backports de runtime. El modelo subyacente, Gemma 4 26B-A4B-it, emplea una arquitectura Mixture-of-Experts con 26B parámetros totales y ~4B activos, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que la model card del paquete Loom no la incluye y el modelo base no se detalla en la información proporcionada. Tampoco se documentan innovaciones técnicas del modelo base (decodificación especulativa, atención lineal, etc.); de hecho, la tabla de features indica que la decodificación especulativa no es aplicable (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto).

La innovación relevante está en el runtime: `loom-serve` con espera activa (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`), que según las mediciones del autor mejora el rendimiento frente a llama.cpp ROCm en Strix Halo a 85 W.

## Capacidades

- Generación de texto y conversación multi-turno en formato chat (API `/v1/chat/completions` estilo OpenAI).
- Contexto de hasta 40.960 tokens por petición.
- Salida máxima de 4.096 tokens (límite del preset `max_tokens`).
- Concurrencia: 1 petición simultánea.
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado.
- Razonamiento con esfuerzo configurable: no aplicable.
- Decodificación especulativa: no aplicable (sin cabeza MTP ni drafter).
- Entrada de imagen: no soportada por Loom (el modelo upstream sí la tiene).
- Entrada/salida de audio: no soportada por Loom (el modelo upstream sí la tiene).
- Muestreo: no determinado.
- Capacidades multilingües: no disponibles en la información del paquete.

## Casos de uso

- Asistente conversacional local en APU AMD Strix Halo: el paquete está optimizado para este hardware concreto y expone una API compatible con OpenAI, por lo que se puede integrar en aplicaciones existentes sin cambiar el cliente.
- Procesamiento de documentos largos: con 40.960 tokens de contexto y un prefill de ~862 tok/s a 32k, es adecuado para resumir o analizar documentos extensos en local.
- Generación de código asistida en estación de trabajo: el modelo base instruction-tuned de 26B con 4B activos ofrece un equilibrio razonable entre calidad y velocidad (59,6 tok/s en decodificación corta) para autocompletado y refactorización.
- Prototipado de agentes con API OpenAI: al servir `/v1/chat/completions`, se puede conectar a frameworks de agentes; conviene validar antes el soporte de tool calling, que está sin determinar.
- Inferencia privada en local sin nube: al ejecutarse íntegramente en GPU local con licencia MIT en el paquete, es apto para entornos con requisitos de privacidad de datos.
- Benchmarking y evaluación de runtimes AMD: el paquete incluye mediciones comparativas frente a llama.cpp ROCm, útil para equipos que evalúan la pila Loom frente a alternativas.
- Despliegue en entornos con memoria unificada: el uso de `--pool_backing=fixed` reserva el pool de memoria por adelantado, lo que evita crecimiento elástico y facilita la planificación de recursos en APUs.

## Benchmarks y rendimiento

Mediciones del autor en AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 59,6 | +6 % |
| Decode tok/s, contexto 2k | 55,8 | +14 % |
| Decode tok/s, contexto 32k | 42,2 | +1 % |
| Prefill tok/s, documento 1k | 1504,9 | +15 % |
| Prefill tok/s, documento 2k | 1546,6 | +11 % |
| Prefill tok/s, documento 8k | 1400,0 | -1 % |
| Prefill tok/s, documento 16k | 1149,3 | -6 % |
| Prefill tok/s, documento 32k | 862,0 | -11 % |
| 4 streams, decode agregado tok/s | no medido | no medido |
| Decodificación especulativa, tokens aceptados | n/a | n/a |

Metodología: mediana de 3 sesiones; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin ajuste fino en ninguno de los dos motores; margen dentro de ±3 % considerado empate. El roofline no se calculó. Medido el 2026-12-19 en runner X2-LA05-S01-D02.

No hay benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible explícitamente; el checkpoint es Q4_K_M de un modelo de 26B parámetros totales, lo que típicamente ronda los 15-17 GB en disco, pero el paquete no publica el dato de memoria en inferencia.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada), único hardware con mediciones publicadas.
- Cabe en GPU consumer: no hay datos para GPUs consumer NVIDIA o AMD discretas; el paquete está orientado a AMD con ROCm.
- Opciones de despliegue: `loom-serve` (requiere compilar desde el commit `85a695125d` de `loom-port` con Bazel, ya que hrx-loom 0.3.0 y Lemonade no sirven estos programas todavía) y Lemonade para la descarga (`lemonade pull`).
- Latencia y throughput: 59,6 tok/s decode en prompt corto, 42,2 tok/s a 32k de contexto, prefill de 1504,9 tok/s a 1k y 862,0 tok/s a 32k, medidos en Strix Halo a 85 W.
- Concurrencia: 1 petición simultánea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este paquete (Gemma 4 26B-A4B-it Loom, Q4_K_M) | 26B totales / ~4B activos | 40.960 tokens | MIT (paquete) | Hugging Face, 99 descargas | Runtime Loom en borrador, solo AMD Strix Halo |
| bartowski/google_gemma-4-26B-A4B-it-GGUF | 26B totales / ~4B activos | no disponible | según modelo base | Hugging Face | Mismo checkpoint GGUF, formato estándar para llama.cpp |
| llama.cpp ROCm (mismo GGUF) | 26B totales / ~4B activos | 65.536 configurado en el benchmark | según modelo base | Amplia | Referencia de rendimiento; Loom gana en prefill corto y decode 2k, pierde en prefill 16k-32k |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con `loom-port` `85a695125d` y requieren compilar `loom-serve` desde ese commit; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos todavía.
- Correctness sin evidencias: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence" en la model card, por lo que no hay verificación publicada de que la salida coincida con la referencia de llama.cpp.
- Sin soporte de imagen ni audio en Loom, aunque el modelo upstream sí los tiene.
- Tool calling, razonamiento y muestreo sin determinar: no se debe asumir su funcionamiento en producción sin validación previa.
- Concurrencia limitada a 1 petición simultánea.
- Contexto limitado a 40.960 tokens por petición (frente a los 65.536 configurados en llama.cpp en el benchmark).
- Licencia: el paquete declara MIT, pero el modelo base Gemma tiene su propia licencia que debe revisarse para uso comercial.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación: no hay evaluación de calidad publicada en la información disponible.
- Hardware restringido: solo hay mediciones y soporte documentado para AMD Strix Halo con ROCm.
- El margen frente a llama.cpp es negativo en prefill de 16k (-6 %) y 32k (-11 %), por lo que para documentos muy largos llama.cpp puede ser mejor opción.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/bartowski-google_gemma-4-26B-A4B-it-loom
- Modelo base GGUF: https://huggingface.co/bartowski/google_gemma-4-26B-A4B-it-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50521884413

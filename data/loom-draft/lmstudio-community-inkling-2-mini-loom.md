# loom-draft/lmstudio-community-Inkling-2-Mini-loom

## Resumen

Inkling-2-Mini (Q4_K_M) para AMD Loom es un paquete de despliegue en formato `.loom` que empaqueta el checkpoint GGUF unmodificado `lmstudio-community/Inkling-2-Mini-GGUF` (concretamente `Inkling-2-Mini-Q4_K_M.gguf`) para su ejecución sobre el runtime Loom de AMD, orientado a GPUs Strix Halo. El paquete ha sido generado con la herramienta `loom-port` (sin intervención de un LLM en el bucle) y se publica bajo licencia MIT en el repositorio `loom-draft/lmstudio-community-Inkling-2-Mini-loom`.

El modelo subyacente pertenece a la familia Inkling-2-Mini de Thinking Machines, del que este repositorio no incluye ficha técnica propia: la model card se limita a describir el empaquetado Loom, los comandos de arranque con `loom-serve`/Lemonade y las mediciones de rendimiento frente a llama.cpp ROCm sobre runners Strix Halo a 85 W. La relevancia inmediata es acotada: se trata de un runtime en estado de borrador ("draft runtime") cuyos programas requieren compilar `loom-serve` desde un commit concreto de `loom-port`, ya que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlos.

La información disponible no permite documentar la arquitectura interna, el número de parámetros, la composición del dataset ni los benchmarks de calidad del modelo base; los datos de rendimiento publicados corresponden exclusivamente al motor de inferencia Loom frente a llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (configuración del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programa `.loom` con `model.json` |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo Inkling-2-Mini en la documentación disponible. El repositorio describe únicamente el paquete de ejecución: programas `.loom` generados automáticamente por `loom-port` (commit `85a695125d`) a partir del GGUF `Inkling-2-Mini-Q4_K_M.gguf`, compilados contra ROCm/hrx-system (`cffb8e5e85`) con backports de runtime propios de `loom-port`.

Tampoco hay datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, si se aplicó RLHF o DPO) ni sobre innovaciones técnicas del propio modelo. La única innovación documentada es del lado del runtime: el uso de espera activa en las finalizaciones de GPU (`completion_spin_ns=4294967295`) y de un pool de memoria con backing fijo (`--pool_backing=fixed`), que son las opciones empleadas en las mediciones de rendimiento publicadas.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición según el preset Loom.
- Límite de 4.096 tokens de salida (`max_tokens` del preset).
- Concurrencia de 1 petición simultánea.
- Tool calling: no determinado.
- Razonamiento o modo thinking: no aplicable según la model card (no se indica uso de etiquetas think).
- Decodificación especulativa: no aplicable (el GGUF no incluye cabecera MTP ni hay drafter publicado para este modelo exacto).
- Entrada de imagen: no soportada por Loom, aunque el modelo original sí la admite.
- Entrada o salida de audio: no aplicable.
- Muestreo: no determinado.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue local en GPUs AMD Strix Halo: el paquete está pensado para ejecutar el GGUF Q4_K_M sobre el runtime Loom en APUs Strix Halo, con un rendimiento de decodificación medido de 31,1 tok/s en prompt corto y 19,2 tok/s a 32k de contexto, lo que permite asistentes locales de baja latencia sin GPU discreta.
- Evaluación comparativa de motores de inferencia: los datos publicados (Loom frente a llama.cpp ROCm b1412 sobre el mismo GGUF y los mismos prompts) sirven para medir el coste de adoptar un runtime nuevo, con márgenes de -25 % en decodificación corta y hasta -89 % en prefill de 32k.
- Procesamiento de documentos largos con prefill medido: aunque el prefill es más lento que llama.cpp, el preset admite hasta 40.960 tokens, lo que permite resumir o consultar documentos extensos en una sola petición en entornos donde el throughput de prefill no es crítico (60,6 tok/s a 32k).
- Integración con Lemonade: el paquete se puede traer con `lemonade pull loom-draft/lmstudio-community-Inkling-2-Mini-loom`, lo que facilita incluirlo en flujos de trabajo que ya usan Lemonade como servidor local, una vez que la versión publicada del runtime sea compatible.
- Prototipado de aplicaciones de chat con API OpenAI: el endpoint `/v1/chat/completions` permite sustituir un cliente OpenAI por el servidor local sin cambiar el código de la aplicación, con un límite de una petición concurrente.
- Banco de pruebas para validación de kernels y precisión: el repositorio define compuertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) que, aunque figuran sin evidencia en la model card, sirven como marco para verificar la fidelidad numérica del runtime frente a la referencia de llama.cpp antes de pasar a producción.

## Benchmarks y rendimiento

La model card publica mediciones de rendimiento del motor Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) sobre el mismo GGUF, en runners AMD DevLab Dispatch Strix Halo con límite de potencia de 85 W. No hay benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 31,1 | -25 % |
| Decode tok/s, contexto 2k | 28,2 | -21 % |
| Decode tok/s, contexto 32k | 19,2 | -12 % |
| Prefill tok/s, documento 1k | 315,5 | -53 % |
| Prefill tok/s, documento 2k | 267,3 | -63 % |
| Prefill tok/s, documento 8k | 188,9 | -74 % |
| Prefill tok/s, documento 16k | 117,0 | -82 % |
| Prefill tok/s, documento 32k | 60,6 | -89 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable |

Metodología resumida: valores medianos de 3 sesiones (mediana de las muestras de cada sesión); llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin ajuste fino de parámetros en ninguno de los dos motores; sin drafting en ninguna de las filas de un solo stream; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. Medición realizada el 2026-12-20 en el runner X2-LA05-S01-D04 con `loom-serve` de `loom-port 85a695125d`. El techo roofline no se calculó.

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo (APU con memoria unificada), según los runners DevLab Dispatch empleados en las mediciones.
- VRAM estimada para inferencia: no disponible en la información proporcionada (el repositorio ocupa 0,0 GB y no se detalla el tamaño del GGUF Q4_K_M).
- GPU recomendadas: Strix Halo; no se documentan otras GPU (NVIDIA, AMD discreta) compatibles con este paquete.
- Cabe en GPU de consumo: no disponible; el paquete está orientado a APUs Strix Halo, no a GPU de consumo discretas.
- Opciones de despliegue: `loom-serve` (instalación vía `pipx install "hrx-loom[hf]==0.3.0"` y descarga con `loom-fetch`), Lemonade (`lemonade pull`), o compilación manual de `loom-serve` desde el commit `85a695125d` de `loom-port` con Bazel. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 31,1 tok/s de decode en prompt corto, 28,2 tok/s a 2k y 19,2 tok/s a 32k; prefill de 315,5 tok/s a 1k hasta 60,6 tok/s a 32k, con espera activa de GPU y pool de memoria fijo.
- Concurrencia: 1 petición simultánea en el preset publicado.

## Comparativa con modelos similares

No se dispone de datos de arquitectura, parámetros ni benchmarks de calidad del modelo Inkling-2-Mini, por lo que no es posible compararlo con alternativas de la misma categoría. La única comparación documentada es de motor de inferencia, no de modelo:

| Motor | Decode corto (tok/s) | Decode 32k (tok/s) | Prefill 1k (tok/s) | Prefill 32k (tok/s) |
|---|---|---|---|---|
| Loom (preset del paquete) | 31,1 | 19,2 | 315,5 | 60,6 |
| llama.cpp ROCm b1412 | hasta +25 % sobre Loom | hasta +12 % sobre Loom | hasta +53 % sobre Loom | hasta +89 % sobre Loom |

Comparativa con otros modelos de la misma categoría: no disponible.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas `.loom` requieren `loom-serve` compilado desde el commit `85a695125d` de `loom-port`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavía.
- Compuertas de corrección sin evidencia: `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card, por lo que no hay garantía publicada de que la salida coincida con la referencia de llama.cpp.
- Rendimiento inferior a llama.cpp en todas las métricas medidas: entre un 12 % y un 25 % menos en decodificación y entre un 53 % y un 89 % menos en prefill, con el mayor déficit en contextos largos.
- Concurrencia limitada a 1 petición simultánea y salida máxima de 4.096 tokens en el preset.
- Sin soporte de entrada de imagen en Loom, aunque el modelo original sí la admite.
- Tool calling y muestreo sin determinar; no se puede asumir compatibilidad con flujos de agentes o function calling.
- Idiomas soportados no documentados; no se puede asumir buen rendimiento en castellano.
- Sesgos y riesgo de alucinación: no documentados en la información disponible; al ser un modelo de propósito general sin ficha técnica publicada, debe validarse antes de uso en producción.
- Licencia MIT en el paquete de empaquetado; no se detalla la licencia del modelo base más allá de la referencia al repositorio `lmstudio-community/Inkling-2-Mini-GGUF`.
- Repositorio con 40 descargas y 0 likes: ecosistema muy reducido, sin comunidad ni soporte contrastado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-Inkling-2-Mini-loom
- Modelo base GGUF: https://huggingface.co/lmstudio-community/Inkling-2-Mini-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de referencia DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50582930194

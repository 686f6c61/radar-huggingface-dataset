# loom-draft/mradermacher-Huihui-Qwen3-8B-abliterated-v2-loom

## Resumen

Este repositorio no contiene un modelo nuevo, sino un paquete de despliegue en formato Loom para el checkpoint GGUF `Huihui-Qwen3-8B-abliterated-v2.Q4_K_M.gguf`, publicado por el usuario `loom-draft`. El modelo subyacente es una variante "abliterated" (con las direcciones de rechazo suprimidas) del Qwen3-8B de Alibaba, cuantizado en Q4_K_M y reconvertido a programas `.loom` y una tarjeta `model.json` mediante la herramienta `loom-port`. El objetivo es ejecutar ese GGUF sobre GPUs AMD Strix Halo a través del runtime `loom-serve` (proyecto ROCm/hrx-system), como alternativa a llama.cpp ROCm.

La relevancia es acotada y experimental: el propio autor lo etiqueta como "draft runtime", señala que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo y que hace falta compilar `loom-serve` desde un commit concreto de loom-port. El paquete incluye mediciones de rendimiento frente a llama.cpp ROCm en runners AMD DevLab Dispatch Strix Halo a 85 W, con resultados prácticamente empatados en decodificación y claramente peores en prefill a contextos largos.

Al tratarse de un artefacto de portabilidad y no de un modelo entrenado, no hay datos propios de arquitectura, dataset o benchmarks de calidad; toda la información técnica del modelo base debe consultarse en los repositorios de `huihui-ai` y `mradermacher`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en este repo (modelo base derivado de Qwen3-8B, transformer denso) |
| Parametros totales | 8B (según el nombre del checkpoint base; no verificado en este repo) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por petición (preset Loom); ventana nativa del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (única incluida en este paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |
| Tamano del repo | 0,0 GB (según metadatos de Hugging Face) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

El repositorio no documenta arquitectura ni entrenamiento propios: es un port generado automáticamente con `loom-port` (commit `85a695125d`) a partir del GGUF `Huihui-Qwen3-8B-abliterated-v2.Q4_K_M.gguf` de `mradermacher`, que a su vez deriva de la variante abliterated de `huihui-ai` sobre Qwen3-8B. La "abliteración" es una técnica de edición de pesos que elimina la dirección de rechazo en el espacio de activaciones, de modo que el modelo deja de negarse a responder ante ciertas peticiones; no implica reentrenamiento con nuevos datos.

El paquete Loom compila el grafo de inferencia del GGUF a kernels propios para el backend ROCm/hrx-system, con un pool de memoria de tamaño fijo (`--pool_backing=fixed`) y espera activa en las finalizaciones de GPU (`completion_spin_ns=4294967295`). No hay decodificación especulativa: el GGUF no incluye cabeza MTP y no existe drafter publicado para este modelo exacto. El autor tampoco aporta evidencias de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence".

## Capacidades

- Generación de texto conversacional vía API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición en el preset incluido.
- Salida limitada a 4.096 tokens por respuesta en la configuración por defecto.
- Tool calling: no determinado ("not determined" en la tabla de features).
- Razonamiento / modo thinking: no determinado.
- Esfuerzo de razonamiento configurable: no determinado.
- Decodificación especulativa: no aplicable (sin drafter).
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Concurrencia: 1 petición simultánea.
- Capacidades multilingües: no disponibles en la información del repo.

## Casos de uso

- Evaluación de runtimes AMD: probar `loom-serve` frente a llama.cpp ROCm con el mismo GGUF y los mismos prompts en GPUs Strix Halo, usando los datos de `info.json` y el run de DevLab Dispatch como referencia reproducible.
- Prototipado de asistentes conversacionales en local sobre hardware AMD: servir el modelo con la API OpenAI-like y consumirlo desde clientes existentes sin cambiar el código de integración.
- Experimentación con modelos "abliterated": estudiar el comportamiento de un Qwen3-8B sin dirección de rechazo en tareas de red teaming o análisis de sesgos, siempre dentro del marco legal aplicable.
- Procesamiento de documentos de hasta ~40k tokens en una sola petición: resúmenes o extracción de información sobre textos largos, aceptando el coste de prefill elevado en Loom (107,6 tok/s a 32k frente a llama.cpp).
- Banco de pruebas de kernels generados: comparar la salida greedy de Loom con la referencia de llama.cpp para validar los kernels compilados por `loom-port` (las puertas de correctitud están pendientes de evidencia).
- Integración en pipelines de CI para validar paquetes `.loom`: ejecutar `loom-fetch` y `loom-serve` en runners con GPU AMD y comprobar latencias y estabilidad del preset.
- Despliegue en Lemonade una vez disponible: el paquete está pensado para `lemonade pull`, aunque la versión actual de Lemonade todavía no puede servirlo.

## Benchmarks y rendimiento

Mediciones del autor en AMD DevLab Dispatch Strix Halo a 85 W, Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, runner y prompts (mediana de 3 sesiones):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 43,5 | +1 % |
| Decode tok/s, contexto 2k | 40,4 | +0 % |
| Decode tok/s, contexto 32k | 21,5 | -5 % |
| Prefill tok/s, documento 1k | 1146,5 | -5 % |
| Prefill tok/s, documento 2k | 935,3 | -24 % |
| Prefill tok/s, documento 8k | 408,6 | -62 % |
| Prefill tok/s, documento 16k | 222,8 | -76 % |
| Prefill tok/s, documento 32k | 107,6 | -86 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplica | no aplica |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en el repo; un Q4_K_M de 8B suele rondar 5-6 GB de pesos, pero el paquete no publica cifra oficial.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), backend ROCm/hrx-system.
- GPU NVIDIA: no soportada por este runtime (orientado a `amdgpu://`).
- Cabe en GPU de consumo: sí, en teoría, por tamaño de pesos, pero el soporte de Loom está limitado a AMD Strix Halo en la documentación disponible.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde loom-port `85a695125d`), Lemonade (`lemonade pull`), `loom-fetch` para descarga. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Throughput medido: 43,5 tok/s en decode corto, 21,5 tok/s en decode a 32k, 1146,5 tok/s en prefill de 1k y 107,6 tok/s en prefill de 32k, en Strix Halo a 85 W.
- Latencia: no publicada de forma explícita; se deduce de los tok/s anteriores.
- Concurrencia máxima: 1 petición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Loom, Q4_K_M) | 8B | 40.960 (preset) | 43,5 tok/s decode, 1146,5 tok/s prefill 1k en Strix Halo | MIT | Hugging Face (67 descargas) |
| mradermacher/Huihui-Qwen3-8B-abliterated-v2-GGUF | 8B | no disponible | no disponible | MIT | Hugging Face (modelo base) |
| llama.cpp ROCm con el mismo GGUF | 8B | 65.536 (`-c 65536`) | Igual o superior en prefill (+0 % a +86 % según contexto) | MIT | Ampliamente disponible |
| Qwen3-8B original (Alibaba) | 8B | no disponible en esta búsqueda | no disponible | no disponible en esta búsqueda | Hugging Face |

## Limitaciones y advertencias

- Runtime en estado draft: hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que no está verificado que la salida coincida con llama.cpp.
- Prefill mucho más lento que llama.cpp en contextos largos (hasta -86 % a 32k), lo que penaliza casos de uso con documentos extensos.
- Concurrencia limitada a 1 petición y salida máxima de 4.096 tokens en el preset.
- Modelo "abliterated": la supresión de la dirección de rechazo reduce las salvaguardas del modelo base y aumenta el riesgo de generar contenido inapropiado; requiere filtros y políticas de uso adicionales en producción.
- Riesgo de alucinación no cuantificado: no hay benchmarks de calidad ni evaluaciones de sesgo publicadas en este repo.
- Idiomas soportados no documentados.
- Licencia MIT declarada en el repo, pero el modelo base Qwen3 tiene su propia licencia que conviene verificar antes de uso comercial.
- Repositorio con tamaño declarado de 0,0 GB y solo 67 descargas: disponibilidad y mantenimiento inciertos.
- Las mediciones se realizaron en runners DevLab Dispatch que varían entre sesiones; los márgenes dentro de ±3 % se consideran empate según el propio autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/mradermacher-Huihui-Qwen3-8B-abliterated-v2-loom
- Modelo base GGUF: https://huggingface.co/mradermacher/Huihui-Qwen3-8B-abliterated-v2-GGUF
- Loom / ROCm hrx-system: https://github.com/ROCm/hrx-system
- loom-port (generador): https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade Server: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50597438018

Nota: los resultados de la búsqueda web devuelta corresponden a Loom (la plataforma de grabación de vídeo) y a la marca de ropa Loom, sin relación con este runtime de IA; se han descartado por no ser relevantes.

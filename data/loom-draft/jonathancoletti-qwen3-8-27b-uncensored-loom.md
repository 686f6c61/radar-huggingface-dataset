# loom-draft/JonathanColetti-Qwen3.8-27B-Uncensored-loom

## Resumen

`loom-draft/JonathanColetti-Qwen3.8-27B-Uncensored-loom` es un paquete de despliegue en formato Loom (ficheros `.loom` y un `model.json`) generado por la herramienta `loom-port` a partir del checkpoint GGUF `JonathanColetti/Qwen3.8-27B-Uncensored-Q4_K_M.gguf`, un fine-tune sin censura de la familia Qwen3.8 de 27B. No es un modelo nuevo: los pesos son los del GGUF original, reempaquetados para el runtime Loom sobre GPUs AMD (ROCm/hrx-system), con soporte especifico para Strix Halo.

El valor del repositorio es la portabilidad y el rendimiento del runtime: la model card reporta cifras medidas en runners AMD DevLab Dispatch Strix Halo a 85 W, con un prefill entre un 21 % y un 45 % mas rapido que llama.cpp ROCm y un decode comparable (+2 % en prompt corto, -5 % a 32k de contexto). El repo pesa 0,0 GB y tiene 73 descargas, lo que indica un paquete en estado de borrador (el propio autor lo etiqueta como "draft runtime").

La relevancia ahora es doble: por un lado, permite ejecutar un modelo de 27B cuantizado en Q4_K_M sobre hardware AMD de consumo (Strix Halo) con una API compatible con OpenAI; por otro, ilustra la aparicion de formatos de empaquetado alternativos a GGUF/llama.cpp para el ecosistema ROCm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen3.8; no se detalla en la informacion proporcionada) |
| Parametros totales | 27B (segun el nombre del checkpoint) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (preset Loom) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | Loom (`.loom` + `model.json`), generado desde GGUF |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Modelo base | `JonathanColetti/Qwen3.8-27B-Uncensored-GGUF` |
| Herramienta de conversion | loom-port commit `c78994a957` |
| Runtime requerido | hrx-loom desde loom-port `c78994a957` (hrx-system `4804a02`); hrx-loom 0.3.0 publicado y Lemonade aun no lo sirven |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, el dataset de entrenamiento, el numero de tokens vistos ni el proceso de alineacion del modelo base: la model card solo documenta el empaquetado. Por el nombre del checkpoint se trata de un modelo de 27B de la familia Qwen3.8 con un fine-tune orientado a eliminar el filtrado de contenido ("Uncensored"), distribuido en GGUF con cuantizacion Q4_K_M.

La innovacion tecnica del repositorio no esta en los pesos sino en el runtime: Loom compila kernels especificos para AMD (ROCm/hrx-system) y sirve el modelo mediante `loom-serve` con una API OpenAI-compatible (`/v1/chat/completions`). El preset usa `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, a costa de CPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). No hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa queda marcada como no aplicable.

## Capacidades

- Generacion de texto conversacional mediante API OpenAI-style `/v1/chat/completions`.
- Contexto de hasta 40.960 tokens por peticion en el preset incluido.
- Salida maxima de 4.096 tokens por peticion (configurable en el preset).
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado" en la model card (el modelo base podria soportar etiquetas think, pero no esta verificado en este paquete).
- Esfuerzo de razonamiento (reasoning effort): estado "no determinado".
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la soporta.
- Entrada/salida de audio: no aplicable.
- Muestreo (sampling): estado "no determinado".
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Inferencia local en hardware AMD Strix Halo: el paquete esta optimizado y medido para runners AMD DevLab Dispatch a 85 W, con 13,4 tok/s de decode en prompt corto y 483-504 tok/s de prefill en documentos de 1k-8k tokens; adecuado para asistentes locales en equipos con GPU integrada AMD de gran memoria unificada.
- Procesamiento de documentos largos: con 40.960 tokens de contexto y un prefill de 377 tok/s a 32k, permite resumir, extraer datos o responder preguntas sobre contratos, informes o codigo extenso en una sola pasada.
- Generacion de codigo en local sin conexion: un modelo de 27B cuantizado a Q4_K_M ofrece calidad de codigo muy superior a modelos de 7-8B y cabe en memoria unificada de Strix Halo, util para entornos con requisitos de privacidad.
- Despliegue de API compatible con OpenAI en infraestructura propia: el endpoint `/v1/chat/completions` permite sustituir llamadas a APIs en la nube sin cambiar el codigo cliente, con un solo flujo concurrente.
- Experimentacion con modelos sin censura: el fine-tune "Uncensored" esta pensado para investigacion sobre comportamiento de modelos sin filtros de seguridad, analisis de sesgos y estudios de robustez.
- Evaluacion comparativa de runtimes: el paquete incluye metodologia reproducible (mediana de 3 sesiones, mismos prompts, mismos runners) para comparar Loom frente a llama.cpp ROCm en el mismo GGUF.
- Prototipado de agentes de un solo hilo: con 40k de contexto y salida de 4k tokens, sirve para tareas de razonamiento multi-paso secuenciales, aunque sin concurrencia ni tool calling verificado.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S03-D08), limite de potencia 85 W, Loom frente a llama.cpp ROCm `llamacpp-rocm/b1410` con el mismo GGUF y los mismos prompts. Valores: mediana de 3 sesiones.

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 13,4 | +2 % |
| Decode, contexto 2k | 13,1 | +1 % |
| Decode, contexto 32k | 10,9 | -5 % |
| Prefill, documento 1k | 483,5 | +44 % |
| Prefill, documento 2k | 503,2 | +45 % |
| Prefill, documento 8k | 504,3 | +45 % |
| Prefill, documento 16k | 445,7 | +32 % |
| Prefill, documento 32k | 377,4 | +21 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

Argumentos de llama.cpp ROCm usados: `-ngl 99 -cram 0 -c 65536 -np 1`. Medicion del 2026-12-17, hrx-loom desde loom-port `c78994a957` (hrx-system `4804a02`), fuente: DevLab Dispatch run 49977224509. No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma explicita; un checkpoint de 27B en Q4_K_M ocupa aproximadamente 16-17 GB de pesos, mas overhead de contexto (el preset reserva hasta 40.960 tokens).
- GPU objetivo: AMD Strix Halo (memoria unificada), unica plataforma medida y soportada por el paquete.
- GPU consumer: si, en equipos con Strix Halo y al menos ~20 GB de memoria unificada asignada a la GPU; no hay datos de compatibilidad con NVIDIA ni con GPUs AMD discretas.
- Despliegue: `loom-serve` (hrx-loom) o Lemonade (`lemonade pull loom-draft/JonathanColetti-Qwen3.8-27B-Uncensored-loom`); requiere hrx-loom desde el commit de loom-port `c78994a957`, ya que hrx-loom 0.3.0 publicado y Lemonade no pueden servir estos programas todavia.
- Latencia y throughput: 13,4 tok/s de decode en prompt corto y 10,9 tok/s a 32k de contexto; prefill de 377-504 tok/s segun longitud, medido a 85 W.
- Concurrencia: 1 peticion simultanea; no hay datos de throughput agregado en 4 streams.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| JonathanColetti-Qwen3.8-27B-Uncensored-loom (este) | 27B | 40.960 tokens (preset) | Loom (desde GGUF Q4_K_M) | MIT | 13,4 tok/s decode; 504 tok/s prefill (Strix Halo, 85 W) | 73 descargas, runtime en borrador |
| JonathanColetti/Qwen3.8-27B-Uncensored-GGUF | 27B | no disponible | GGUF | MIT (segun este repo) | Referencia llama.cpp ROCm: ~13,1 tok/s decode, ~347 tok/s prefill a 8k (inferido del margen +45 %) | Publico en Hugging Face |
| Qwen3.8-27B (modelo base) | 27B | no disponible | no disponible | no disponible | no disponible | no disponible |
| llama.cpp ROCm `b1410` (runtime, no modelo) | n/a | 65.536 (`-c 65536`) | GGUF | MIT | Base de comparacion del benchmark | Publico |

No hay datos suficientes en la informacion proporcionada para comparar con otros modelos de la misma categoria (por ejemplo, otros fine-tunes de 27B sin censura) en parametros, contexto o calidad.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con loom-port `c78994a957` y no funcionan con hrx-loom 0.3.0 publicado ni con Lemonade; hay que compilar `loom-serve` desde ese commit con Bazel.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card; no hay verificacion de que la salida coincida con llama.cpp ni con la matematica exacta del modelo.
- Fine-tune "Uncensored": al eliminar filtros de seguridad, aumenta el riesgo de generar contenido danino, sesgado o inapropiado; requiere moderacion adicional en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de calidad (MMLU, HumanEval, GSM8K), por lo que no hay datos objetivos sobre fiabilidad factual.
- Capacidades no verificadas: tool calling, razonamiento/thinking, reasoning effort y sampling aparecen como "no determinado"; no asumir su funcionamiento.
- Sin soporte de imagen: Loom no soporta entrada de imagen aunque el modelo original si.
- Concurrencia limitada a 1 peticion y salida maxima de 4.096 tokens en el preset.
- Idiomas soportados no documentados; no hay garantia de calidad multilingue.
- Hardware restringido: solo medido en AMD Strix Halo; sin datos para NVIDIA, AMD discreta u otras plataformas.
- Licencia MIT: permite uso comercial, pero el modelo base y el fine-tune original pueden tener condiciones adicionales no reflejadas en esta ficha.
- Repositorio de 0,0 GB y 0 likes: paquete muy reciente (creado el 2026-12-15) y con poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/JonathanColetti-Qwen3.8-27B-Uncensored-loom
- Modelo base GGUF: https://huggingface.co/JonathanColetti/Qwen3.8-27B-Uncensored-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/
- Ejecucion del benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/49977224509
- `info.json` con datos brutos de throughput: incluido en el repositorio de Hugging Face

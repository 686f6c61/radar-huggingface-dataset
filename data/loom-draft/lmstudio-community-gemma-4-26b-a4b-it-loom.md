# loom-draft/lmstudio-community-gemma-4-26B-A4B-it-loom

## Resumen

El repositorio `loom-draft/lmstudio-community-gemma-4-26B-A4B-it-loom` es un paquete de despliegue para la plataforma Loom (runtime de ROCm/hrx-system) que empaqueta el checkpoint GGUF `gemma-4-26B-A4B-it-Q4_K_M.gguf`, procedente de `lmstudio-community/gemma-4-26B-A4B-it-GGUF`. No se trata de un modelo nuevo ni de un ajuste fino: es una conversión del GGUF original a programas `.loom` y una tarjeta `model.json` generadas con la herramienta `loom-port`, pensadas para ejecutarse en GPUs AMD (en concreto, Strix Halo) mediante `loom-serve` o Lemonade.

El interés del paquete es de infraestructura más que de modelado: ofrece un servidor compatible con la API OpenAI (`/v1/chat/completions`) sobre el GGUF sin modificar, con mediciones de rendimiento frente a llama.cpp ROCm en hardware Strix Halo a 85 W. El modelo subyacente es un Gemma 4 de 26B de parámetros totales con arquitectura MoE (A4B indica aproximadamente 4B de parámetros activos), en variante instruction-tuned (`-it`).

La ficha se centra en lo que el repositorio documenta; los datos del modelo base (idiomas, licencia original, cuantizaciones disponibles, benchmarks) no aparecen en la información proporcionada y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según nomenclatura A4B del modelo base; detalles no disponibles) |
| Parametros totales | 26B (según nombre del modelo base) |
| Parametros activos | ~4B (según nomenclatura A4B; cifra exacta no disponible) |
| Longitud de contexto | 40.960 tokens por petición (límite configurado en el preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras cuantizaciones del modelo base no disponibles en este repo |
| Idiomas soportados | no disponible |
| Licencia | MIT (según metadatos del repo) |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` (runtime Loom) |
| Tokens máximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| Modelo base | `lmstudio-community/gemma-4-26B-A4B-it-GGUF` |
| Tamaño del repo | 0.0 GB (según metadatos de Hugging Face) |
| Descargas / likes | 94 / 0 |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura ni el entrenamiento del modelo subyente: solo indica que se empaqueta el GGUF `gemma-4-26B-A4B-it-Q4_K_M.gguf` sin modificar. La nomenclatura del nombre (`26B-A4B`) sugiere un transformer con mezcla de expertos (MoE) de 26B parámetros totales y aproximadamente 4B activos por token, en versión instruction-tuned, pero no hay información en la fuente sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF/DPO) ni innovaciones concretas de atención.

Lo específico de este paquete es la capa de ejecución: `loom-port` (commit `c78994a957`) genera programas `.loom` a partir del GGUF, compilados contra ROCm/hrx-system (`4804a0259e`). El runtime soporta espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y un pool de memoria de tamaño fijo (`--pool_backing=fixed`). Según la model card, la decodificación especulativa no está habilitada en este paquete (el "classified dflash drafter" no se usa todavía).

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, con hasta 4.096 tokens de salida.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado" en la model card.
- Entrada de imagen: no soportada por Loom (aunque el modelo upstream sí la soporta).
- Entrada/salida de audio: no soportada por Loom (aunque el modelo upstream sí la soporta).
- Capacidades multilingües: no disponibles en la información del repositorio.
- Concurrencia: una única petición simultánea en el preset publicado.
- Muestreo: estado "no determinado".
- Decodificación especulativa: no aplicable en este paquete.

## Casos de uso

- Inferencia local en GPUs AMD Strix Halo: el paquete está optimizado y medido para runners Strix Halo a 85 W, con decodificación de 62,1 tok/s en prompt corto y 43,7 tok/s con 32k de contexto. Es adecuado para prototipos y despliegues en equipos con memoria unificada AMD.
- Servidor compatible con OpenAI para aplicaciones existentes: al exponer `/v1/chat/completions`, se puede conectar cualquier cliente que use la API de OpenAI sin cambios de código, sustituyendo el endpoint por `http://127.0.0.1:8080`.
- Procesamiento de documentos largos: con 40.960 tokens de contexto y un prefill medido de 1.018,5 tok/s para 16k y 770,8 tok/s para 32k, permite resumir o extraer información de documentos extensos en una sola pasada.
- Comparación y evaluación de runtimes: el paquete incluye metodología y resultados frente a llama.cpp ROCm (`llamacpp-rocm/b1411`), por lo que sirve como banco de pruebas reproducible para medir el rendimiento de Loom en el mismo GGUF y hardware.
- Integración con Lemonade: `lemonade pull loom-draft/lmstudio-community-gemma-4-26B-A4B-it-loom` permite desplegar el modelo desde el gestor de modelos de Lemonade en entornos de desarrollo local.
- Experimentación con cuantización Q4_K_M: al fijar una cuantización concreta de 4 bits, es un punto de partida para medir el equilibrio entre calidad y velocidad en hardware de consumo con memoria unificada.
- Desarrollo de kernels y portabilidad: los programas `.loom` generados por `loom-port` permiten estudiar cómo se traduce un GGUF a un runtime alternativo y validar kernels frente a implementaciones de referencia (aunque las puertas de corrección aún no tienen evidencia publicada).

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo a 85 W, comparado con llama.cpp ROCm `b1411` sobre el mismo GGUF y los mismos prompts (mediana de 3 sesiones; margen frente al mejor llama.cpp entre ROCm y Vulkan):

| Métrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 62,1 | +5 % |
| Decode tok/s, contexto 2k | 57,5 | +11 % |
| Decode tok/s, contexto 32k | 43,7 | +0 % |
| Prefill tok/s, documento 1k | 1322,2 | +3 % |
| Prefill tok/s, documento 2k | 1354,7 | -2 % |
| Prefill tok/s, documento 8k | 1217,8 | -14 % |
| Prefill tok/s, documento 16k | 1018,5 | -17 % |
| Prefill tok/s, documento 32k | 770,8 | -20 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint es un GGUF Q4_K_M de 26B parámetros totales (los pesos en 4 bits rondarían el orden de 14-16 GB, estimación no confirmada por la fuente).
- GPU objetivo: AMD Strix Halo (memoria unificada), medido en runners DevLab Dispatch con límite de potencia de 85 W.
- Otras GPU: no se documentan requisitos para NVIDIA ni para GPUs AMD discretas.
- Cabe en GPU de consumo: el paquete está orientado a Strix Halo; no hay datos para RTX 4090, A100, H100 ni otras tarjetas.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit `c78994a957` de loom-port) y Lemonade. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: decodificación de 62,1 tok/s (prompt corto) a 43,7 tok/s (32k de contexto); prefill de 1.354,7 tok/s (2k) a 770,8 tok/s (32k) en Strix Halo a 85 W.
- Concurrencia: 1 petición simultánea en el preset; el benchmark de 4 streams está sin medir.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/lmstudio-community-gemma-4-26B-A4B-it-loom` | 26B totales, ~4B activos (MoE) | 40.960 tokens | 62,1 tok/s decode (Strix Halo, 85 W) | MIT | Paquete `.loom` para Loom |
| `lmstudio-community/gemma-4-26B-A4B-it-GGUF` | 26B totales, ~4B activos (MoE) | no disponible | no disponible | no disponible | GGUF en Hugging Face |
| llama.cpp ROCm `b1411` sobre el mismo GGUF | 26B totales, ~4B activos (MoE) | 65.536 configurado en el benchmark (`-c 65536`) | 59,1 tok/s decode (inferido de -5 % vs Loom) | MIT (del paquete) | Runtime llama.cpp |

No se dispone de datos de otros modelos comparables (por ejemplo, otros MoE de tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de loom-port `c78994a957`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade aún no pueden servirlos. Es necesario compilar `loom-serve` desde ese commit.
- Corrección sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que no hay validación publicada de que la salida coincida con la referencia de llama.cpp.
- Capacidades no determinadas: tool calling, razonamiento/thinking y muestreo están marcados como "not determined" en la model card.
- Modalidades no disponibles en Loom: imagen y audio no están soportadas por el runtime, aunque el modelo upstream sí las soporta.
- Concurrencia limitada a una petición simultánea en el preset publicado.
- Rendimiento inferior en prefill con contextos largos: entre -14 % y -20 % frente a llama.cpp en documentos de 8k a 32k.
- Sin datos de idiomas, sesgos ni alucinación del modelo base en la información disponible.
- La licencia MIT se declara en los metadatos del paquete; no se detallan en la fuente las condiciones de la licencia del modelo base Gemma.
- Repo vacío en tamaño (0.0 GB): no se indica si los pesos se descargan aparte mediante `loom-fetch`.
- Advertencia de identidad: las búsquedas web devuelven resultados de la plataforma de grabación de vídeo Loom y de la marca textil Loom, sin relación con el runtime de IA; no deben confundirse.

## Enlaces

- Repositorio del paquete: https://huggingface.co/loom-draft/lmstudio-community-gemma-4-26B-A4B-it-loom
- Modelo base GGUF: https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50148925456

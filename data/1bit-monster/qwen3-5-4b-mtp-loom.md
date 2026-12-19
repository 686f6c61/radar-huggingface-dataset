# 1bit-MONSTER/qwen3.5-4b-mtp-loom

## Resumen

`1bit-MONSTER/qwen3.5-4b-mtp-loom` es un paquete de despliegue en formato Loom (`.loom` + `model.json`) construido sobre el checkpoint GGUF `Qwen3.5-4B-Q5_K_M.gguf` del modelo base `unsloth/Qwen3.5-4B-MTP-GGUF`. No es un modelo entrenado desde cero: es un empaquetado optimizado para el runtime `loom-serve` sobre GPUs AMD (en concreto, Ryzen AI Max+ 395 "Strix Halo" con Radeon 8060S), con soporte de decodificación especulativa MTP (multi-token prediction).

El interés del paquete está en la selección de cuantización y en las medidas de rendimiento publicadas: el autor elige Q5_K_M (3,21 GB) como el cuantizado más pequeño que supera su criterio de fidelidad (>= 95 % de coincidencia en el token top-1 frente a BF16, medido con KL-divergence sobre wikitext-2-raw), y reporta mejoras de hasta +89 % en prefill y +24 % en decode frente a llama.cpp ROCm en la misma máquina.

Es relevante para desarrolladores que despliegan modelos multimodales pequeños (4B, visión + texto) en hardware AMD integrado con memoria unificada, donde el runtime y la cuantización marcan la diferencia práctica más que el propio modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-4B con MTP; arquitectura interna no detallada en la información proporcionada) |
| Parametros totales | 4B (según el nombre del checkpoint base) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible (se han medido rendimientos con contextos de hasta 32k tokens) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M (paquete de esta ficha), UD-Q4_K_XL, Q3_K_M; referencia BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF dentro de paquete Loom (`.loom` + `model.json`); checkpoint base en GGUF |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base Qwen3.5-4B ni su proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO). Lo que sí se documenta es el componente MTP (multi-token prediction), utilizado en Loom como mecanismo de decodificación especulativa con profundidad 3 en las mediciones de un solo stream.

El trabajo propio de este paquete es la evaluación de cuantizaciones: se comparan cinco GGUF frente a la referencia BF16 (8,67 GB, PPL 10,9758 ± 0,48056) con `llama-perplexity --kl-divergence` sobre 16 ventanas de 512 tokens de wikitext-2-raw, en CPU (`-ngl 0 -t 4`). El criterio de selección es el cuantizado más pequeño que supera el 95 % de coincidencia top-1 con margen de al menos 1 error estándar; Q5_K_M lo cumple con 95,39 ± 0,33 % (KLD medio 0,0117).

## Capacidades

- Generación de texto e imagen-a-texto (`image-text-to-text` en el pipeline declarado).
- Modo de razonamiento opcional: la plantilla de chat admite `enable_thinking` (etiquetas think), desactivado por defecto en el ejemplo de petición.
- Decodificación especulativa mediante MTP, con profundidad 3 configurada en el preset de Loom.
- Servicio compatible con API OpenAI (`/v1/chat/completions`) a través de `loom-serve`.
- Soporte de múltiples streams concurrentes (se han medido 4 streams en agregado).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal local en equipos con GPU AMD integrada: el paquete está pensado para Strix Halo (Ryzen AI Max+ 395), donde el modelo Q5_K_M de 3,21 GB cabe en memoria unificada y se sirve con `loom-serve` como endpoint compatible con OpenAI.
- Procesamiento de documentos largos: con prefill medido de 2.598 tok/s a 16k y 2.083,8 tok/s a 32k en Loom, es adecuado para resumir o extraer información de documentos de decenas de miles de tokens en local.
- Atención al cliente o chat multi-turno: la API OpenAI y el contexto de hasta 32k medido permiten conversaciones con historial extenso; el modo thinking puede desactivarse para reducir latencia en respuestas simples.
- Descripción y análisis de imágenes: el pipeline `image-text-to-text` permite tareas de captioning o preguntas sobre imágenes en flujos locales sin depender de la nube.
- Servicio concurrente de bajo volumen: los 214 tok/s agregados con 4 streams lo hacen viable para un pequeño grupo de usuarios simultáneos en un único equipo.
- Evaluación de cuantizaciones en pipelines propios: la metodología publicada (KLD y coincidencia top-1 frente a BF16 sobre wikitext-2-raw) sirve como plantilla reproducible para elegir cuantización en otros modelos GGUF.
- Integración en entornos de desarrollo con llama.cpp como alternativa: el paquete documenta comparativas directas que permiten decidir entre llama.cpp ROCm y Loom para el mismo GGUF.

## Benchmarks y rendimiento

Fidelidad de cuantizaciones frente a BF16 (KLD medio y coincidencia top-1, wikitext-2-raw, 16 ventanas × 512 tokens):

| Fichero | Tamano | KLD medio vs BF16 | Coincidencia top-1 |
|---|---|---|---|
| `Qwen3.5-4B-BF16.gguf` (referencia) | 8,67 GB | 0,0000 | 100,00 % |
| `Qwen3.5-4B-Q8_0.gguf` | 4,61 GB | 0,0011 | 98,43 ± 0,20 % |
| `Qwen3.5-4B-Q6_K.gguf` | 3,64 GB | 0,0040 | 96,81 ± 0,28 % |
| `Qwen3.5-4B-Q5_K_M.gguf` (este paquete) | 3,21 GB | 0,0117 | 95,39 ± 0,33 % |
| `Qwen3.5-4B-UD-Q4_K_XL.gguf` | 2,99 GB | 0,0173 | 92,79 ± 0,41 % |
| `Qwen3.5-4B-Q3_K_M.gguf` | 2,37 GB | 0,0748 | 85,73 ± 0,55 % |

Rendimiento Loom frente a llama.cpp ROCm (medido en el paquete anterior UD-Q4_K_XL, no re-medido en Q5_K_M; AMD Ryzen AI Max+ 395 con Radeon 8060S):

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 73,5 | 82,7 | +13 % | 76,5 | 108 % |
| Decode tok/s, contexto 2k | 63,2 | 78,3 | +24 % | 74,9 | 105 % |
| Decode tok/s, contexto 32k | 62,3 | 74,1 | +19 % | 56,6 | 131 % |
| Prefill tok/s, documento 1k | 1657,0 | 2783,4 | +68 % | 5882,0 | 47 % |
| Prefill tok/s, documento 2k | 1566,6 | 2810,2 | +79 % | 5830,7 | 48 % |
| Prefill tok/s, documento 8k | 1554,3 | 2876,6 | +85 % | 5540,6 | 52 % |
| Prefill tok/s, documento 16k | 1377,2 | 2598,0 | +89 % | 5196,0 | 50 % |
| Prefill tok/s, documento 32k | 1176,2 | 2083,8 | +77 % | 4621,2 | 45 % |
| 4 streams, decode agregado tok/s | 169,2 | 214,0 | +26 % | 303,0 | 71 % |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el GGUF Q5_K_M ocupa 3,21 GB en disco; la referencia BF16 ocupa 8,67 GB. En memoria unificada de Strix Halo el modelo cabe holgadamente, con pool de memoria fijado (`--pool_backing=fixed`).
- GPU recomendadas: el paquete está validado en AMD Ryzen AI Max+ 395 con Radeon 8060S (Strix Halo). No hay datos para A100, H100 o RTX 4090 en la información proporcionada.
- GPU de consumo: no hay confirmación de funcionamiento en GPUs consumer NVIDIA/AMD discretas; el runtime Loom apunta a AMD (`--device=amdgpu://`).
- Opciones de despliegue: `loom-serve` (runtime Loom, instalado con `pipx install "hrx-loom[hf]==0.3.0"`), con `loom-fetch` para materializar el paquete desde Hugging Face. El GGUF subyacente es utilizable con llama.cpp, como demuestra la comparativa del autor.
- Notas de arranque: en hosts con memlock de 8 MiB hay que lanzar con `systemd-run --user` y `SystemCallFilter=~io_uring_setup` (sin root, IREE cae al proactor POSIX) o subir `ulimit -l`.
- Latencia y throughput: 82,7 tok/s en decode corto y 2.783,4 tok/s en prefill de 1k en Loom, según las mediciones del paquete anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `1bit-MONSTER/qwen3.5-4b-mtp-loom` (Q5_K_M) | 4B | no disponible (medido hasta 32k) | 82,7 tok/s decode corto, 2.783 tok/s prefill 1k (Loom, Strix Halo) | Apache-2.0 | Hugging Face, paquete Loom |
| `unsloth/Qwen3.5-4B-MTP-GGUF` (base) | 4B | no disponible | Mismo GGUF; sirve con llama.cpp u otros runtimes | Apache-2.0 (heredada) | Hugging Face |
| `Qwen3.5-4B-UD-Q4_K_XL.gguf` (paquete anterior del autor) | 4B | no disponible | 73,5 tok/s decode corto en llama.cpp; 92,79 % top-1 vs BF16 | Apache-2.0 | Hugging Face |
| `Qwen3.5-4B-Q6_K.gguf` (variante del mismo autor) | 4B | no disponible | 96,81 % top-1 vs BF16; 3,64 GB | Apache-2.0 | Hugging Face |

No hay datos de benchmarks de calidad para comparar con otros modelos de la misma categoría (por ejemplo, otros 4B multimodales), por lo que la comparativa se limita a variantes del mismo checkpoint.

## Limitaciones y advertencias

- El paquete está optimizado y medido exclusivamente en AMD Strix Halo con Loom; el rendimiento en otras GPUs o runtimes no está documentado.
- Las cifras de rendimiento Loom vs llama.cpp se midieron sobre el paquete UD-Q4_K_XL, no sobre el Q5_K_M de esta ficha, y con configuraciones de drafting distintas entre motores (Loom con MTP profundidad 3, llama.cpp sin drafting), por lo que la comparación no es homogénea.
- Las mediciones se hicieron con carga de la máquina variable (load average 3,7 al inicio y 6,67 al final sobre 32 núcleos) y mediana de una sola sesión, lo que introduce incertidumbre.
- La cuantización Q5_K_M pierde un 4,61 % de coincidencia top-1 frente a BF16; para tareas sensibles a precisión puede ser preferible Q6_K (96,81 %) o Q8_0 (98,43 %).
- No hay datos sobre sesgos, riesgo de alucinación, cobertura de idiomas ni rendimiento en tool calling del modelo base en la información proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia y las condiciones del modelo base Qwen3.5-4B en su repositorio original antes de producción.
- El arranque en hosts con memlock bajo requiere configuración adicional (systemd-run o `ulimit -l`), lo que puede complicar el despliegue en entornos gestionados.
- El modelo tiene 159 descargas y 0 likes en el momento de la consulta: es un paquete reciente y poco validado por la comunidad.

## Enlaces

- [Hugging Face: 1bit-MONSTER/qwen3.5-4b-mtp-loom](https://huggingface.co/1bit-MONSTER/qwen3.5-4b-mtp-loom)
- [Modelo base: unsloth/Qwen3.5-4B-MTP-GGUF](https://huggingface.co/unsloth/Qwen3.5-4B-MTP-GGUF)
- [Repositorio Loom (ROCm/hrx-system)](https://github.com/ROCm/hrx-system)
- [Workflow loom-skills](https://github.com/loom-fun/loom-skills)
- [Sitio del ecosistema Loom](https://loom-fun.github.io/loom-dev/)

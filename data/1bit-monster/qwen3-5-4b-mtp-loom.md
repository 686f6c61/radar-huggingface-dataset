# 1bit-MONSTER/qwen3.5-4b-mtp-loom

## Resumen

`1bit-MONSTER/qwen3.5-4b-mtp-loom` es un paquete de despliegue en formato Loom (`.loom` más un `model.json`) construido sobre el checkpoint GGUF `Qwen3.5-4B-Q5_K_M.gguf` del repositorio `unsloth/Qwen3.5-4B-MTP-GGUF`. No es un modelo entrenado desde cero: el autor, 1bit-MONSTER, empaqueta el GGUF sin modificar para el runtime Loom y lo optimiza para AMD Ryzen AI Max+ 395 ("Strix Halo"), con decodificación especulativa basada en MTP (multi-token prediction) activada.

El interés del paquete es doble. Por un lado, documenta una metodología reproducible de selección de cuantización frente a la referencia BF16 mediante divergencia KL y coincidencia top-1 en wikitext-2-raw, con la que elige Q5_K_M (3,21 GB, 95,39 ± 0,33 % de coincidencia top-1) como compromiso entre tamaño y fidelidad. Por otro, publica mediciones de rendimiento frente a llama.cpp ROCm en la misma máquina, con mejoras de entre el 13 % y el 89 % según la métrica (decode y prefill).

El modelo subyacente es multimodal (pipeline `image-text-to-text`), de aproximadamente 4B parámetros, con licencia Apache 2.0 y soporte de modo de razonamiento opcional mediante etiquetas think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen3.5; el paquete no detalla la arquitectura interna) |
| Parametros totales | ~4B (según el nombre del checkpoint base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (se miden rendimientos con contextos de hasta 32k tokens) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M (paquete de esta ficha), UD-Q4_K_XL, Q3_K_M, además de BF16 de referencia |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (empaquetado en formato Loom `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no incluye información sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base Qwen3.5-4B. Lo que sí documenta es el proceso de cuantización y selección: se parte del GGUF BF16 de referencia (`Qwen3.5-4B-BF16.gguf`, 8,67 GB, perplejidad 10,9758 ± 0,48056 en wikitext-2-raw) y se evalúan distintas cuantizaciones con `llama-perplexity --kl-divergence` de un fork de llama.cpp (commit `345dbad3c`), en CPU (`-ngl 0 -t 4`), con 16 ventanas de 512 tokens. La regla de selección es escoger la cuantización más pequeña que supere el 95 % de coincidencia top-1 con un margen de al menos 1 error estándar; Q5_K_M cumple con 95,39 ± 0,33 %.

La innovación técnica destacable es la integración con Loom: decodificación especulativa con profundidad MTP 3 en las mediciones de un solo stream, espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`). El paquete está generado con el flujo `loom-skills` sobre un Ryzen AI Max+ 395.

## Capacidades

- Generación de texto y conversación multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Procesamiento de imagen y texto (`image-text-to-text`), según el pipeline declarado y el tag `vision`.
- Modo de razonamiento opcional controlable con `chat_template_kwargs.enable_thinking` (etiquetas think).
- Decodificación especulativa MTP para acelerar la generación en el runtime Loom.
- Servicio concurrente: se documentan mediciones con 4 streams en paralelo.
- Capacidades de tool calling, agentes y multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en equipos Strix Halo: el paquete está optimizado para AMD Ryzen AI Max+ 395 con Radeon 8060S, donde alcanza 82,7 tok/s en decode de prompt corto, lo que permite servir un chatbot interactivo en local sin GPU dedicada.
- Procesamiento de documentos largos: con 2783 tok/s de prefill en documentos de 1k tokens y 2083 tok/s en 32k, es adecuado para resumir o extraer información de documentos extensos en una sola pasada.
- Atención al cliente automatizada multi-turno: la API compatible con OpenAI y el modo de razonamiento desactivable permiten respuestas rápidas en producción con latencia controlada.
- Análisis de imágenes en local: el pipeline `image-text-to-text` habilita descripción de imágenes, extracción de texto o preguntas sobre capturas sin enviar datos a la nube.
- Servicio multi-usuario en un solo equipo: con 4 streams en paralelo y 214 tok/s agregados, puede atender varias peticiones concurrentes en un nodo único.
- Integración en pipelines de CI/CD o herramientas de desarrollo: al exponer un endpoint compatible con OpenAI, se puede conectar a clientes existentes sin adaptadores propios.
- Evaluación de cuantizaciones: el paquete incluye la tabla completa de KLD y coincidencia top-1, útil como referencia para decidir entre Q5_K_M, Q6_K o Q8_0 según el presupuesto de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Sí se publican métricas de fidelidad de cuantización y de rendimiento de inferencia.

Fidelidad de cuantización frente a BF16 (wikitext-2-raw, 16 ventanas × 512 tokens):

| Fichero | Tamano | KLD medio vs BF16 | Coincidencia top-1 |
|---|---|---|---|
| Qwen3.5-4B-BF16 (referencia) | 8,67 GB | 0,0000 | 100,00 % |
| Qwen3.5-4B-Q8_0 | 4,61 GB | 0,0011 | 98,43 ± 0,20 % |
| Qwen3.5-4B-Q6_K | 3,64 GB | 0,0040 | 96,81 ± 0,28 % |
| Qwen3.5-4B-Q5_K_M (este paquete) | 3,21 GB | 0,0117 | 95,39 ± 0,33 % |
| Qwen3.5-4B-UD-Q4_K_XL | 2,99 GB | 0,0173 | 92,79 ± 0,41 % |
| Qwen3.5-4B-Q3_K_M | 2,37 GB | 0,0748 | 85,73 ± 0,55 % |

Rendimiento Loom frente a llama.cpp ROCm (medido sobre el paquete anterior UD-Q4_K_XL, no re-medido en Q5_K_M; AMD Ryzen AI Max+ 395, Radeon 8060S):

| Metrica | llama.cpp | Loom | Margen |
|---|---|---|---|
| Decode tok/s, prompt corto | 73,5 | 82,7 | +13 % |
| Decode tok/s, contexto 2k | 63,2 | 78,3 | +24 % |
| Decode tok/s, contexto 32k | 62,3 | 74,1 | +19 % |
| Prefill tok/s, documento 1k | 1657,0 | 2783,4 | +68 % |
| Prefill tok/s, documento 8k | 1554,3 | 2876,6 | +85 % |
| Prefill tok/s, documento 32k | 1176,2 | 2083,8 | +77 % |
| 4 streams, decode agregado | 169,2 | 214,0 | +26 % |

## Requisitos de hardware

- VRAM/memoria para inferencia: 3,21 GB de pesos en Q5_K_M; el paquete anterior de 2,99 GB y el Q6_K de 3,64 GB dan referencia del rango. El pool de memoria se reserva de forma fija (`--pool_backing=fixed`), por lo que el consumo real será superior al tamaño del fichero.
- GPU objetivo: AMD Ryzen AI Max+ 395 con Radeon 8060S (APU Strix Halo, memoria unificada). No se documentan requisitos ni rendimientos para NVIDIA.
- Compatibilidad con GPU de consumo: el runtime Loom está orientado a AMD (backend `amdgpu://`); no hay datos de funcionamiento en RTX 4090 u otras GPUs de consumo.
- Despliegue: `hrx-loom[hf]==0.3.0` con `loom-fetch` y `loom-serve`. En hosts con memlock de 8 MiB hay que lanzar `loom-serve` con `systemd-run` y `SystemCallFilter=~io_uring_setup` o subir `ulimit -l`.
- Latencia y throughput: 82,7 tok/s de decode en prompt corto, 74,1 tok/s con contexto de 32k, 2783 tok/s de prefill en 1k y 214 tok/s agregados con 4 streams (medidos en UD-Q4_K_XL, no en este paquete).
- Nota de medición: la carga del equipo durante las pruebas fue de 3,7 a 6,67 de load average en 32 núcleos, con otras cargas activas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-MTP (unsloth, GGUF) | ~4B | No disponible | Apache 2.0 | GGUF | Checkpoint base sin empaquetar para Loom |
| qwen3.5-4b-mtp-loom (este) | ~4B | No disponible | Apache 2.0 | Loom (.loom + GGUF) | Paquete optimizado para Strix Halo con MTP y mediciones propias |
| Otras cuantizaciones del mismo base (Q6_K, Q8_0, UD-Q4_K_XL, Q3_K_M) | ~4B | No disponible | Apache 2.0 | GGUF | Mismo modelo con distinto compromiso tamaño/fidelidad |

No se dispone de datos de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado; no hay benchmarks de calidad publicados.
- Idioma: los idiomas soportados no están declarados; el modelo base es Qwen3.5, pero no hay confirmación en esta ficha.
- Licencia: Apache 2.0, permisiva para uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5 en su repositorio original.
- Las métricas de rendimiento de Loom frente a llama.cpp se midieron sobre el paquete UD-Q4_K_XL, no sobre el Q5_K_M que distribuye esta ficha; el autor lo advierte explícitamente.
- La comparación con llama.cpp no usa la misma configuración de decodificación especulativa (Loom con MTP profundidad 3, llama.cpp sin drafting), por lo que el margen no es íntegramente atribuible al runtime.
- Las mediciones se hicieron con carga de fondo en la máquina (load average 3,7-6,67), lo que introduce ruido.
- El paquete depende del runtime Loom y de un backend AMD; no es portable a otros motores sin usar el GGUF subyacente.
- En hosts con memlock bajo (8 MiB) es necesario un lanzamiento especial de `loom-serve` o ajustar `ulimit -l`.
- El paquete tiene 188 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/qwen3.5-4b-mtp-loom
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B-MTP-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/

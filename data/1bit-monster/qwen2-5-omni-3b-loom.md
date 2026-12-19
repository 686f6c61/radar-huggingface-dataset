# 1bit-MONSTER/qwen2.5-omni-3b-loom

## Resumen

`1bit-MONSTER/qwen2.5-omni-3b-loom` es un paquete de despliegue para el runtime Loom (`.loom` y `model.json`) construido sobre el checkpoint GGUF `Qwen2.5-Omni-3B-Q8_0.gguf` del repositorio `ggml-org/Qwen2.5-Omni-3B-GGUF`. No es un modelo entrenado desde cero ni un fine-tune: es un empaquetado optimizado para ejecutar el modelo base Qwen2.5-Omni-3B (multimodal omni, 3B parámetros) sobre GPU AMD Radeon 8060S integrada en el SoC Ryzen AI Max+ 395 "Strix Halo", generado con el flujo de trabajo `loom-skills`.

El interés principal del paquete es la selección de cuantización y las mediciones de rendimiento publicadas: el autor fija un criterio de aceptación de 95 % de coincidencia en el top-1 frente a la referencia F16 y descarta Q4_K_M (82,89 % ± 0,59) por quedarse por debajo, eligiendo Q8_0 (97,21 % ± 0,26) como el punto de equilibrio más pequeño que supera el umbral. Se publican además cifras comparativas frente a llama.cpp ROCm en decodificación, prefill y concurrencia de 4 streams.

Es relevante para desarrolladores que despliegan modelos multimodales pequeños en hardware AMD de gama integrada y quieren un empaquetado reproducible con métricas de calidad de cuantización explícitas, en lugar de elegir una cuantización a ciegas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base Qwen2.5-Omni-3B; el paquete es un contenedor de despliegue Loom sobre GGUF) |
| Parámetros totales | 3B (según el nombre del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (las mediciones cubren hasta 32k tokens de contexto) |
| Tipos de cuantización | Q8_0 (paquete principal); el autor mide además Q4_K_M y Q3_K_M como referencia |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (etiqueta `license: other`, `license_name: qwen-research`) |
| Formato de pesos | GGUF (Q8_0), empaquetado como `.loom` + `model.json` |

Datos adicionales del paquete: tamaño del fichero Q8_0 3,62 GB (frente a 6,80 GB del F16 de referencia, 2,10 GB de Q4_K_M y 1,72 GB de Q3_K_M); sha256 del Q8_0 `c7d8b07c…`; modelo base `ggml-org/Qwen2.5-Omni-3B-GGUF` en el commit `75f1b73b`; descargas 123, likes 0; creado el 2026-12-02 y actualizado el 2026-12-17.

## Arquitectura y entrenamiento

El paquete no documenta arquitectura ni entrenamiento propios: hereda íntegramente el checkpoint `Qwen2.5-Omni-3B-Q8_0.gguf` de `ggml-org/Qwen2.5-Omni-3B-GGUF` sin modificar. La única información técnica propia es la metodología de evaluación de la cuantización: se emplea `llama-perplexity --kl-divergence` de un fork de llama.cpp en el commit `345dbad3c`, en CPU (`-ngl 0 -t 4`), sobre 16 ventanas de 512 tokens de `wikitext-2-raw` (sha256 `173c87a53759e0201f33e0ccf978e510c2042d7f2cb78229d9a50d79b9e7dd08`), comparando las logits de cada cuantización contra la referencia F16.

Resultados de la escalera de cuantización publicada (referencia F16: PPL 11,6837 ± 0,50608):

| Fichero | Tamaño | KLD medio vs F16 | Same top-1 token |
|---|---|---|---|
| `Qwen2.5-Omni-3B-f16.gguf` (referencia) | 6,80 GB | 0,0000 | 100,00 % |
| `Qwen2.5-Omni-3B-Q8_0.gguf` (paquete de esta ficha) | 3,62 GB | 0,0020 | 97,21 ± 0,26 % |
| `Qwen2.5-Omni-3B-Q4_K_M.gguf` (ficha anterior) | 2,10 GB | 0,2074 | 82,89 ± 0,59 % |
| `Qwen2.5-Omni-3B-local-Q3_K_M.gguf` (generado con `llama-quantize`, sin imatrix) | 1,72 GB | 0,4290 | 71,15 ± 0,71 % |

El paquete se genera con el flujo `loom-skills` en una máquina AMD Ryzen AI Max+ 395 "Strix Halo" y se sirve mediante `loom-serve` con `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de completions) y `--pool_backing=fixed` (pool de memoria fijado por adelantado).

## Capacidades

- Ejecución de inferencia de chat mediante API compatible con OpenAI (`/v1/chat/completions` en `http://127.0.0.1:8080`), con el identificador de modelo `Qwen/Qwen2.5-Omni-3B`.
- Capacidades del modelo base Qwen2.5-Omni-3B: no detalladas en la información disponible; el nombre del modelo base indica una familia "omni" (multimodal), pero la ficha del paquete no enumera modalidades soportadas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Decodificación especulativa: no disponible; el autor indica explícitamente que no hay bloque de drafting en `llm_config.json`, no hay cabecera MTP en el GGUF y no existe drafter para este modelo exacto.
- Servicio concurrente: soporta al menos 4 streams en paralelo (medidos en la tabla de rendimiento).

## Casos de uso

- Despliegue local en equipos AMD Strix Halo: el paquete está pensado para ejecutarse con `loom-fetch` y `loom-serve` sobre Ryzen AI Max+ 395 con GPU Radeon 8060S, con un flujo de dos comandos reproducibles y un pool de memoria fijado que evita crecimiento elástico.
- Servicio de chat compatible con OpenAI en red local: al exponer `/v1/chat/completions`, se puede conectar a clientes y librerías que ya hablan el protocolo OpenAI sin adaptador propio, útil para prototipos internos.
- Inferencia de documentos largos: las mediciones de prefill cubren prompts de 1k a 32k tokens, con 1860,6 tok/s a 32k en Loom, lo que lo hace adecuado para tareas de resumen o preguntas sobre documentos extensos en hardware integrado.
- Atención concurrente de varios usuarios: el rendimiento agregado de 4 streams (355,7 tok/s en Loom frente a 258,7 tok/s en llama.cpp) permite servir a un pequeño grupo de usuarios simultáneos en una sola máquina.
- Evaluación y auditoría de cuantizaciones: la metodología publicada (KLD y same top-1 sobre wikitext-2 con `llama-perplexity --kl-divergence`) sirve como plantilla para decidir qué cuantización usar en otros modelos GGUF antes de desplegarlos.
- Integración en pipelines de CI de modelos: el par `loom-fetch` + `loom-serve` con parámetros fijos (`--materialize=copy`, `--pool_backing=fixed`) permite reproducir el mismo entorno de inferencia en máquinas de pruebas con GPU AMD.
- Benchmarking de runtimes: las filas de decodificación, prefill y streams de la ficha permiten comparar Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas peticiones, como referencia para elegir motor de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican métricas de calidad de cuantización (sección anterior) y métricas de rendimiento del runtime Loom frente a llama.cpp ROCm, medidas sobre el paquete anterior Q4_K_M (el autor indica que no se han vuelto a medir sobre el paquete Q8_0):

| Métrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 91,4 | 97,3 | +6 % | 118,5 | 82 % |
| Decode tok/s, contexto 2k | 76,6 | 87,5 | +14 % | 114,1 | 77 % |
| Decode tok/s, contexto 32k | 58,4 | 54,5 | -7 % | 73,5 | 74 % |
| Prefill tok/s, documento 1k | 2636,4 | 3514,4 | +33 % | 7688,9 | 46 % |
| Prefill tok/s, documento 2k | 2266,2 | 3726,9 | +64 % | 7494,9 | 50 % |
| Prefill tok/s, documento 8k | 2126,6 | 3421,9 | +61 % | 6509,4 | 53 % |
| Prefill tok/s, documento 16k | 1662,2 | 2886,1 | +74 % | 5538,4 | 52 % |
| Prefill tok/s, documento 32k | 1249,3 | 1860,6 | +49 % | 4265,8 | 44 % |
| 4 streams, decode agregado tok/s | 258,7 | 355,7 | +37 % | 465,8 | 76 % |
| Decodificación especulativa, tokens aceptados | n/a | n/a | n/a | n/a | n/a |

Metodología declarada: mismo GGUF, misma máquina y sesión, mismos prompts; Loom con espera activa; mediana de 1 sesión (4 streams: mediana de 1); Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; drafting desactivado en ambos; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; medición del 2026-12-03 en AMD Ryzen AI Max+ 395 con Radeon 8060S, Puppy 26.04; carga de la máquina con load average 2,96 al inicio y 4,23 al final sobre 32 núcleos, por lo que las cifras son un suelo y no una medición en máquina ociosa. Los argumentos del servidor llama.cpp ROCm no se registraron.

## Requisitos de hardware

- VRAM estimada: el fichero Q8_0 ocupa 3,62 GB en disco; el paquete requiere un pool de memoria fijado con `--pool_backing=fixed`, pero la ficha no publica el consumo exacto de VRAM en ejecución.
- GPU recomendadas: el paquete está generado y medido en AMD Ryzen AI Max+ 395 con Radeon 8060S Graphics (GPU integrada Strix Halo). No se documentan otras GPU compatibles.
- Cabe en GPU de consumo: sí, en el hardware objetivo de GPU integrada AMD Radeon 8060S; no hay datos para RTX 4090, A100, H100 ni otras GPU.
- Opciones de despliegue: `loom-serve` mediante `hrx-loom[hf]==0.3.0` (instalable con `pipx`), con `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`. El GGUF subyacente es ejecutable con llama.cpp (comparado en la ficha con llama.cpp ROCm). No se documentan vLLM, Ollama ni TGI para este paquete.
- Latencia y throughput: ver tabla de benchmarks. En Loom, 97,3 tok/s de decode con prompt corto, 54,5 tok/s con contexto de 32k, 3514,4 tok/s de prefill con documento de 1k y 355,7 tok/s agregados con 4 streams. En el contexto de 32k, llama.cpp supera a Loom en un 7 %.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| `1bit-MONSTER/qwen2.5-omni-3b-loom` (esta ficha) | 3B | no disponible (medido hasta 32k) | 97,21 % same top-1 vs F16; 97,3 tok/s decode corto en Loom | qwen-research | `.loom` + `model.json` sobre GGUF Q8_0 |
| `ggml-org/Qwen2.5-Omni-3B-GGUF` (modelo base) | 3B | no disponible | Referencia F16: PPL 11,6837 ± 0,50608 | no disponible en esta ficha | GGUF (F16, Q8_0, Q4_K_M, etc.) |
| `Qwen2.5-Omni-3B-Q4_K_M.gguf` (ficha anterior del mismo autor) | 3B | no disponible | 82,89 % same top-1 vs F16; 91,4 tok/s decode corto en llama.cpp | qwen-research | GGUF Q4_K_M (2,10 GB) |
| `Qwen2.5-Omni-3B-local-Q3_K_M.gguf` (generado con `llama-quantize`, sin imatrix) | 3B | no disponible | 71,15 % same top-1 vs F16 | qwen-research | GGUF Q3_K_M (1,72 GB) |

No se dispone de datos de otros modelos comparables de la misma categoría fuera de la familia Qwen2.5-Omni-3B.

## Limitaciones y advertencias

- Licencia `qwen-research` (etiqueta `license: other`): es una licencia de investigación; el uso comercial requiere revisar los términos del modelo base Qwen2.5-Omni-3B, no incluidos en esta ficha.
- El paquete es específico de Loom y de AMD Strix Halo: no hay evidencia de funcionamiento en otras GPU ni en otros runtimes más allá del GGUF subyacente.
- Las métricas de rendimiento de Loom se midieron sobre el paquete Q4_K_M anterior, no sobre el Q8_0 que distribuye esta ficha; el autor lo indica explícitamente.
- Las mediciones se tomaron con carga en la máquina (load average 2,96 a 4,23 sobre 32 núcleos) y con una sola sesión (mediana de 1), por lo que son un suelo y tienen ruido no caracterizado.
- En contexto de 32k, Loom rinde un 7 % por debajo de llama.cpp ROCm en decodificación.
- Los argumentos del servidor llama.cpp ROCm no se registraron, lo que impide reproducir exactamente la comparación.
- Sin decodificación especulativa: no hay cabecera MTP en el GGUF ni drafter para este modelo.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación; al ser un paquete de despliegue, estos riesgos son los del modelo base Qwen2.5-Omni-3B y deben consultarse en su ficha.
- El paquete tiene 123 descargas y 0 likes, con una única actualización registrada; no hay evidencia de uso comunitario extenso.
- La model card no detalla las modalidades del modelo "omni" (visión, audio); no asumir capacidades multimodales sin verificar la ficha del modelo base.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/1bit-MONSTER/qwen2.5-omni-3b-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen2.5-Omni-3B-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/

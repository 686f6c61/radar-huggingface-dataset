# 1bit-MONSTER/Zamba2-2.7B-instruct-GGUF

## Resumen

Zamba2-2.7B-instruct-GGUF es una conversión a formato GGUF del modelo Zyphra/Zamba2-2.7B-instruct, publicada por el usuario 1bit-MONSTER. Se trata de una cuantización Q8_0 de un modelo híbrido de arquitectura Mamba-2 con bloques transformer compartidos, orientado a generación conversacional. El repositorio contiene un único archivo de 2.728 MiB (4,1 GB de tamaño total del repo) con 3.828.481.440 parámetros de pesos completos según los metadatos del Hub.

La relevancia de esta ficha es doble: por un lado, ofrece una vía práctica para ejecutar un modelo de estado (SSM) híbrido en hardware local mediante llama.cpp y el motor 1bit; por otro, documenta explícitamente un fallo conocido en la ruta GPU HRX del motor 1bit OS v2026.49-rc1 para esta arquitectura, con el issue y el PR asociados. La conversión incluye correcciones técnicas relevantes, como el arreglo de un bug del conversor que asignaba una puntuación de -1000 a todos los tokens y la preservación del tensor adaptador `ffn_gate_up_adapter` en F16.

El modelo hereda la licencia Apache 2.0 del modelo base Zyphra y está etiquetado como compatible con endpoints y de uso conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 con bloques transformer compartidos (SSM + transformer) |
| Parametros totales | 3.828.481.440 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (único archivo publicado) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Zamba2-2.7B-instruct de Zyphra combina capas Mamba-2 (state space models) con bloques transformer cuyos pesos se comparten entre capas, una variante de la arquitectura Zamba2. Esta conversión GGUF se genera con `convert_hf_to_gguf.py` (outtype f16) y posteriormente una llamada a `llama-quantize` con tipo Q8_0. El conversor empleado, procedente del fork de llama.cpp de 1bit-MONSTER, incorpora el soporte del modelo Zamba2 (referencia ggml-org/llama.cpp#21412), añade un scan Vulkan de Mamba-2 para el tamaño de estado de este modelo y corrige un bug que puntuaba todos los tokens con -1000.

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, técnicas de alineación como RLHF o DPO) no están disponibles en la información proporcionada. La model card de esta conversión sí documenta un detalle técnico relevante: el conversor de Zamba2 escribe el tensor adaptador `ffn_gate_up_adapter`, y un cuantizador anterior al F16 por defecto debe forzarse a mantenerlo en F16 mediante `--tensor-type ffn_gate_up_adapter=f16`.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Ejecución en local mediante llama.cpp y el motor 1bit con sintaxis `1bit serve -m Zamba2-2.7B-instruct-Q8_0.gguf --device hrx`.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Razonamiento de múltiples pasos: no disponible como dato explícito en la información proporcionada.
- Tool calling / function calling: no disponible.
- Capacidad multilingüe: no disponible (idiomas no listados).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Ejecución local en equipos con GPU AMD Strix Halo: la conversión se ha validado en Radeon 8060S con 45,2 tok/s en decode (tg64) y 1541 tok/s en prefill (pp256) con Q8_0, lo que permite desplegar conversaciones interactivas sin nube.
- Despliegue embebido en aplicaciones de escritorio mediante el motor 1bit o llama.cpp fork: el archivo único de 2.728 MiB simplifica la distribución y el control de versiones por SHA256 del repositorio.
- Prototipado de asistentes conversacionales con arquitectura SSM híbrida: útil para evaluar latencia y consumo de memoria de Mamba-2 frente a transformers densos en hardware de consumo.
- Investigación sobre cuantización de modelos Mamba-2: el repo documenta KLD medio de 0,001242 frente a BF16 y 98,24 % de coincidencia top-1 en 16 ventanas de 512 tokens de wikitext-2, referencia reproducible para estudios de cuantización.
- Benchmarking de motor de inferencia: la ficha expone mediciones con `llama-bench` y `llama-perplexity --kl-divergence`, útiles como línea base para validar forks o nuevas rutas de ejecución.
- Integración en pipelines que requieren licencia permisiva: Apache 2.0 permite uso comercial y modificación sin restricciones copyleft, adecuado para productos internos o servicio gestionado.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto de medicion |
|---|---|---|
| KLD medio vs BF16 | 0,001242 | 16 ventanas × 512 tokens de wikitext-2, CPU |
| Coincidencia top-1 vs BF16 | 98,24 % | Mismo conjunto anterior |
| Prefill pp256 | 1541 tok/s | Vulkan, Radeon 8060S, Q8_0 |
| Decode tg64 | 45,2 tok/s | Vulkan, Radeon 8060S, Q8_0 |
| Prefill pp512 | 363,24 tok/s | llama-bench HRX, Ryzen AI Max+ 395, Strix Halo, 3 repeticiones |
| Prefill pp4096 | 25,79 tok/s | Mismo entorno |
| Decode tg128 | 32,87 tok/s | Mismo entorno, Tctl 66 °C |
| Tamano Q8_0 | 2728 MiB | Archivo publicado |
| Referencia BF16 GGUF | 5732 MiB | GGUF BF16 de `Zyphra/Zamba2-2.7B-instruct@699f349b3636` |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card menciona que el punto óptimo de la familia es Q6_K (2119 MiB, KLD 0,00724, top-1 95,71 % en 32 ventanas), pero este repo no lo publica.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2,7 GB para el archivo Q8_0 (2728 MiB) más overhead de contexto y estado Mamba-2.
- GPU validadas: Radeon 8060S (AMD Ryzen AI Max+ 395, Strix Halo) mediante Vulkan y ruta HRX; el entorno de medición es Linux.
- Cabe en GPU de consumo: sí, con Q8_0 (≈2,7 GB) encaja en GPUs con 4 GB o más; para contextos largos conviene más margen.
- Opciones de despliegue: motor 1bit (`1bit serve --device hrx`), fork de llama.cpp de 1bit-MONSTER con soporte Zamba2; otras rutas no verificadas en la documentación.
- Latencia y throughput estimados: prefill 1541 tok/s (pp256) y decode 45,2 tok/s (tg64) en Radeon 8060S con Vulkan; en ruta HRX, pp512 363,24 tok/s, pp4096 25,79 tok/s y tg128 32,87 tok/s a 66 °C.
- Advertencia de hardware: en 1bit OS v2026.49-rc1 la GPU HRX no puede servir esta arquitectura; el motor devuelve "Compute error" por un nodo de copia de estado no soportado (engine#3491; medición del 2026-11-27 en Zamba2-2.7B y 7B-Instruct). `llama-bench` sí se ejecuta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Nota |
|---|---|---|---|---|
| Zamba2-2.7B-instruct-GGUF (esta ficha) | 3.828 M (completos) | No disponible | Apache 2.0 | Cuantización Q8_0, 2728 MiB |
| Zyphra/Zamba2-2.7B-instruct | 2,7 B nominales | No disponible | Apache 2.0 | Modelo base en pesos originales |
| Zamba2-7B-instruct | No disponible | No disponible | No disponible | Mencionado en la model card como probado en engine#3491 |

No se dispone de datos suficientes en la información proporcionada para comparar con otras arquitecturas híbridas (por ejemplo, Jamba o Mamba) en rendimiento y licencia.

## Limitaciones y advertencias

- Fallo conocido en producción: en 1bit OS v2026.49-rc1 la GPU HRX devuelve "Compute error" al servir este modelo por un nodo de copia de estado no soportado (issue engine#3491). Existe un PR (llama.cpp#510) que corrige la clase de nodo, pero no se ha re-probado con Zamba2.
- La model card no documenta la longitud de contexto, los idiomas soportados ni capacidades de tool calling; conviene validar el comportamiento real antes de producción.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni pruebas de seguridad en la información disponible.
- Sesgos: no disponibles.
- Único archivo publicado: solo Q8_0; no hay ladder de cuantizaciones para ajustar calidad/rendimiento. El tamaño del repo (4,1 GB) incluye más elementos que el único GGUF listado.
- Licencia Apache 2.0: permisiva para uso comercial y modificaciones; hay que mantener avisos de copyright y atribución.
- Trazabilidad: el F16 intermedio no se publica; `SHA256SUMS-SOURCE` registra el sha256 de las fuentes upstream empleadas, pero si Zyphra republica bytes bajo el mismo nombre, la ficha deja de ser reproducible sin verificar hashes.
- Requisito del tensor adaptador `ffn_gate_up_adapter` en F16 si se vuelve a cuantizar; ignorarlo degrada la calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Zamba2-2.7B-instruct-GGUF
- Modelo base: https://huggingface.co/Zyphra/Zamba2-2.7B-instruct
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Fork de llama.cpp: https://github.com/1bit-MONSTER/llama.cpp
- PR de corrección de nodo: https://github.com/1bit-MONSTER/llama.cpp/pull/510
- Issue de fallo HRX: https://github.com/1bit-MONSTER/engine/issues/3491
- Notas técnicas Zyphra en el motor: https://github.com/1bit-MONSTER/engine/blob/main/docs/zyphra.md
- Guía Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodología de medición: https://1bit.gg/bench.html
- Notas semanales: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
- Referencia upstream del PR Zamba2 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/21412

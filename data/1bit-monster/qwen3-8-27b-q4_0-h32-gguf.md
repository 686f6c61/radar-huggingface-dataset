# 1bit-MONSTER/Qwen3.8-27B-Q4_0-H32-GGUF

## Resumen

Qwen3.8-27B-Q4_0-H32-GGUF es una cuantización experimental de 4 bits del modelo Qwen3.8-27B, publicada por el usuario 1bit-MONSTER. No se trata de una cuantización convencional: los pesos de las multiplicaciones de matrices han sido rotados mediante una transformada de Walsh-Hadamard de 32 puntos, de modo que las activaciones también puedan cuantizarse a 4 bits (esquema W4A4) sin degradar en exceso la fidelidad respecto al modelo en BF16. El objetivo es acelerar el preprocesado de prompts (prefill) en GPUs AMD Strix Halo mediante el motor propietario 1bit engine.

El modelo base Qwen3.8-27B cuenta con 27.320.697.856 parámetros y la cuantización ocupa 15,9 GB en el repositorio (15.182 MiB, 4,66 bits por peso). La ficha del autor advierte explícitamente de que el resultado queda por debajo de su umbral de calidad: solo el 89,3 % de los tokens top-1 coinciden con BF16 y la divergencia KL media es de 0,055, frente al umbral interno del 95 %. Por tanto, debe entenderse como un experimento de velocidad, no como una opción recomendada para calidad.

Su relevancia es doble: por un lado, documenta una técnica poco habitual (rotación Hadamard aplicada a pesos e imatrix antes de cuantizar) y, por otro, ilustra las limitaciones prácticas de las cuantizaciones W4A4 en modelos grandes. El archivo solo funciona correctamente con la compilación ROCm lean del motor 1bit; llama.cpp estándar lo carga pero produce resultados incorrectos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con componentes SSM/delta-net (arquitectura del base Qwen3.8-27B); cuantizacion W4A4 con rotacion Walsh-Hadamard de 32 puntos |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 en 456 tensores de matmul (attention, FFN, proyecciones alpha/beta de delta-net); Q5_K en `ssm_out`; Q6_K en la cabeza de salida; Q8_0 en la proyeccion MTP; F32 en normas y convoluciones. Media de 4,66 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (15.182 MiB; repositorio de 15,9 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer de 27.320 millones de parámetros que, según los nombres de tensores citados en la model card (`ssm_out`, proyecciones alpha/beta de delta-net), incorpora componentes de tipo state space model o delta-net junto con atención y FFN convencionales. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

La innovación de esta ficha está en el proceso de cuantización, no en el entrenamiento. El script `tools/hadamard_q4_0.py` aplica una rotación Walsh-Hadamard de 32 puntos a los 456 tensores de matmul y a la imatrix de Unsloth, y después ejecuta `llama-quantize` con `--allow-requantize --override-kv onebit.hadamard_q4_0=int:32` para escribir Q4_0 exactamente en los tensores rotados y metadatos que permitan al motor aplicar la misma rotación a las activaciones. El origen es el Q8_0 de `unsloth/Qwen3.8-27B-GGUF` (sha256 `a680f44a06920e5d689774823782006aa3acc8db95750323373b24139b67e348`). El archivo final tiene sha256 `fd61323dd0f78deeb65f7af5a5b2dcd8468af1edb531a9cd37d156bf49e37df4`.

La rotación busca que las activaciones de 4 bits se mantengan cerca de las del modelo completo, lo que permite ejecutar W4A4 en las unidades matriciales de la GPU. El autor reconoce que el resultado no alcanza su umbral de calidad y que la referencia BF16 usada para medir KLD no tiene hash registrado.

## Capacidades

- Generación de texto conversacional en formato GGUF, heredada del modelo base Qwen3.8-27B.
- Razonamiento y matemáticas: capacidades propias del modelo base, aunque degradadas por la cuantización W4A4 (89,3 % de coincidencia top-1 con BF16).
- Generación de código: el autor menciona 45,7 tok/s en código con el drafter DFlash2, pero esa cifra corresponde a la ruta Vulkan con el GGUF de Unsloth, no a este archivo.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales: no se documenta modo thinking, visión ni audio para esta cuantización.

## Casos de uso

- Procesado rápido de prompts largos en hardware Strix Halo: con 1.838 tokens de entrada a 440-470 tok/s en la ruta HRX, el archivo es adecuado para tareas donde el prefill domina el coste, como resumir documentos extensos o clasificar lotes de texto en una Ryzen AI Max+ 395.
- Experimentación con cuantización W4A4: sirve como referencia reproducible para investigadores que quieran evaluar el impacto de la rotación Hadamard en la fidelidad de un modelo de 27B, comparando las filas de KLD y PPL publicadas.
- Validación de pipelines del motor 1bit: permite comprobar que `1bit serve` detecta el metadato `onebit.hadamard_q4_0 = 32` y selecciona la ruta ROCm lean correcta, útil en pruebas de integración del motor.
- Prototipado de asistentes conversacionales en local: con 15,9 GB de pesos y licencia Apache-2.0, puede desplegarse en un equipo Strix Halo para demos de chat donde la latencia de decodificación (unos 11 tok/s sin drafter) sea aceptable.
- Evaluación comparativa de instrumentos de medición: las filas de KLD y PPL permiten contrastar metodologías de evaluación de cuantizaciones (40 x 512 posiciones frente a 16 x 512) y detectar discrepancias entre referencias.
- Docencia y divulgación técnica: como ejemplo documentado de cuantización con rotación ortogonal, es útil para explicar por qué W4A4 sin rotación pierde más calidad (87,4 % top-1) que con rotación (89,3 %).

## Benchmarks y rendimiento

Datos medidos por el autor en Strix Halo (gfx1151) el 2026-09-28, con `llama-perplexity --kl-divergence` sobre wikitext-2 (40 x 512 posiciones) y `llama-bench -p 512`:

| Variante Qwen3.8-27B | pp512 (tok/s) | PPL | KLD media | Top-1 igual |
|---|---|---|---|---|
| Q4_0, int8 exacto | ~400 | 6,021 | 0,029 | 91,9 % |
| Q4_0, W4A4 sin rotación | 461-488 | 6,241 | 0,084 | 87,4 % |
| Este archivo, W4A4 con rotación | 509 | 6,096 | 0,055 | 89,3 % |

Rendimiento en `1bit serve --device hrx` (misma máquina, misma fecha):

| Ruta | Prueba | Resultado | MTP / drafter |
|---|---|---|---|
| HRX, este archivo | Prefill, prompt de 1.838 tokens | 440-470 tok/s | Off (sin drafter) |
| HRX, este archivo | Decodificación | ~11 tok/s | Off (sin drafter) |

El autor advierte de que las filas de 40 x 512 no son directamente comparables con la referencia actual de la familia (`base-bf16.kld`, 16 x 512 = 4.080 posiciones). No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 15.182 MiB (unos 15,9 GB); se necesita al menos esa cantidad de memoria unificada o VRAM, más overhead de contexto y del motor.
- GPU objetivo: AMD Strix Halo (Ryzen AI Max+ 395, Radeon 8060S, gfx1151) con ROCm. El autor no documenta soporte para A100, H100 ni RTX 4090.
- GPU de consumo: cabe en equipos con memoria unificada de 32 GB o más (Strix Halo); no se indica compatibilidad con GPUs consumer NVIDIA.
- Despliegue: exclusivamente mediante la compilación lean del 1bit engine (`-DONEBIT_LEAN=ON -DONEBIT_LEAN_ROCM=ON`) y el comando `1bit serve -m Qwen3.8-27B-Q4_0-H32.gguf`. llama.cpp estándar carga el archivo pero calcula resultados incorrectos; no se documenta compatibilidad con vLLM, Ollama ni TGI.
- Latencia y throughput: prefill de 440-470 tok/s en un prompt de 1.838 tokens; decodificación de ~11 tok/s sin drafter. El autor recomienda, para cargas con mucha decodificación, usar el GGUF de Unsloth en la ruta Vulkan con el drafter DFlash2 (45,7 tok/s en código).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Calidad (top-1 vs BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este archivo (Qwen3.8-27B Q4_0-H32) | 27,3 B | no disponible | W4A4 con rotación Hadamard | 89,3 % | Apache-2.0 | GGUF para 1bit engine |
| Qwen3.8-27B Q4_0 int8 exacto | 27,3 B | no disponible | Q4_0 con activaciones int8 | 91,9 % | Apache-2.0 | GGUF (referencia del autor) |
| Qwen3.8-27B Q4_0 W4A4 sin rotación | 27,3 B | no disponible | W4A4 sin rotación | 87,4 % | Apache-2.0 | GGUF (referencia del autor) |
| unsloth/Qwen3.8-27B-GGUF | 27,3 B | no disponible | Q8_0 y otras | no disponible | Apache-2.0 | GGUF para llama.cpp y ruta Vulkan |

## Limitaciones y advertencias

- Calidad por debajo del umbral del autor: 89,3 % de coincidencia top-1 frente a BF16 y KLD media de 0,055, cuando el umbral interno es del 95 %. El propio autor recomienda usar un GGUF de 5 bits o superior para priorizar calidad.
- Compatibilidad restringida: solo funciona correctamente con la compilación ROCm lean del 1bit engine. llama.cpp estándar lo carga pero produce resultados incorrectos, lo que supone un riesgo alto de despliegue accidental.
- Sin decodificación especulativa: la ruta de este archivo no usa MTP ni drafter, con lo que la decodificación cae a ~11 tok/s.
- Referencia de medición no registrada: el hash sha256 del archivo BF16 usado como referencia no se anotó, y las filas de 40 x 512 no son directamente comparables con la referencia actual de la familia (16 x 512).
- Sesgos conocidos: no disponibles en la información proporcionada; se heredan los del modelo base Qwen3.8-27B.
- Riesgo de alucinación: no cuantificado, pero previsiblemente mayor que en el modelo base por la pérdida de fidelidad de la cuantización W4A4.
- Idiomas: no se documenta la cobertura lingüística de esta cuantización.
- Licencia: Apache-2.0 permite uso comercial, pero la licencia del modelo base y de la fuente de cuantización (Unsloth) debe verificarse por separado.
- Advertencia de producción: el autor marca el archivo como experimento de velocidad, no como opción de calidad; no se recomienda para sistemas en producción que requieran fidelidad alta.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3.8-27B-Q4_0-H32-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Fuente de cuantización (Unsloth): https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Repositorio del motor: https://github.com/1bit-MONSTER/engine
- Colección de variantes Qwen3.8: https://huggingface.co/collections/1bit-MONSTER/qwen38-variants-1bit-monster-6b0efbb746440fc0c454e3f1
- Página de familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here

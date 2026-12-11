# 1bit-MONSTER/Qwen3.5-4B-GGUF-loom

## Resumen

Qwen3.5-4B-GGUF-loom es una tarjeta de despliegue (Loom card) publicada por 1bit-MONSTER para ejecutar el modelo Qwen3.5-4B de Qwen en GPUs AMD mediante el stack HRX/Loom. No contiene pesos propios: el repositorio aloja programas `.loom` y un `model.json` que apuntan al GGUF upstream `unsloth/Qwen3.5-4B-GGUF` en la variante UD-Q4_K_XL, fijado a una revisión y verificado por sha256. El modelo subyacente tiene 4.000 millones de parámetros y arquitectura transformer densa, según la denominación de la familia Qwen3.5.

La relevancia de esta ficha es acotada y muy específica: demuestra la ruta de inferencia Loom sobre el acelerador integrado AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151), con un drafter de decodificación especulativa opcional (DFlash Q8_0 de magnitudedev). No es un modelo nuevo ni un fine-tune, sino un artefacto de empaquetado y validación de rendimiento sobre hardware AMD.

El propio autor advierte que la cuantización enlazada queda por debajo de su umbral de calidad: 93,1 % de coincidencia top-1 y KLD medio de 0,0167 frente al BF16, cuando su criterio para una cuantización publicitada es del 95 %. Para uso en producción de calidad recomienda un GGUF Q8_0 o superior del mismo modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5; detalles internos no disponibles en la información proporcionada) |
| Parámetros totales | 4 000 millones (según denominación del modelo base) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF UD-Q4_K_XL (pesos enlazados); drafter DFlash en Q8_0; se recomienda Q8_0 o superior para calidad |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (no incluidos en el repositorio; se descargan del repo upstream) |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento del modelo base; la información disponible solo describe el empaquetado. Se sabe que el modelo subyacente es Qwen3.5-4B, un transformer denso de 4 000 millones de parámetros distribuido por Qwen y redistribuido en formato GGUF por unsloth. Los detalles sobre número de tokens de entrenamiento, composición del dataset y etapas de alineación (RLHF/DPO) no están disponibles en la información proporcionada.

La innovación técnica relevante está en la capa de despliegue. La tarjeta Loom define programas `.loom` y un manifiesto `model.json` que fijan la revisión `e87f176479d0855a907a41277aca2f8ee7a09523` del GGUF y su sha256, de modo que `loom-fetch` descarga y verifica la integridad de los pesos. Además, la tarjeta puede cargar un modelo borrador DFlash Q8_0 (`magnitudedev/Qwen3.5-4B-DFlash-GGUF`, revisión `0094e74a88676605d53b79c7c3d26096335c9746`) para decodificación especulativa, y un `mmproj-F16.gguf` del repo upstream que habilita proyección multimodal (no incluido en la propia tarjeta). Los programas derivan de `loom-fun/unsloth-Qwen3.5-4B-loom` y se regeneraron con `loom-skills port.sh`.

## Capacidades

- Generación de texto y razonamiento en modo "thinking" (etiquetas think), con paridad de tokens de prompt verificada entre las rutas Loom y llama.cpp en modo thinking on y off.
- Decodificación especulativa mediante el drafter DFlash Q8_0, que eleva el throughput de decodificación.
- Soporte potencial de entrada multimodal a través del `mmproj-F16.gguf` del repo upstream (no incluido en esta tarjeta).
- Ejecución en GPU AMD vía HRX/Loom, con ruta de respaldo GGUF sobre llama.cpp.
- Capacidades de código, matemáticas y tool calling del modelo base: no documentadas en la información proporcionada.
- Idiomas soportados: no disponibles.

## Casos de uso

- Despliegue local en estaciones AMD Strix Halo: ejecutar un LLM de 4B en el acelerador integrado gfx1151 mediante `loom-serve`, con la ventaja de no requerir GPU discreta y de obtener prefill de hasta 3 295 tok/s en prompts de 2K.
- Evaluación comparativa de rutas de inferencia: usar la tarjeta como banco de pruebas para medir Loom frente a llama.cpp con el mismo archivo GGUF y el mismo sha256, aislando el efecto del runtime.
- Prototipado de asistentes conversacionales con razonamiento: el modo thinking y la paridad de tokens de prompt permiten reproducir respuestas entre motores, útil para depurar prompts.
- Aceleración de generación con decodificación especulativa: integrar el drafter DFlash para duplicar aproximadamente el throughput de decodificación (de ~60 a ~108 tok/s) en tareas de generación larga.
- Investigación sobre cuantizaciones: el informe de KLD y coincidencia top-1 sirve como referencia metodológica para auditar cuantizaciones de 4 bits frente a BF16.
- Pipelines de CI que validen integridad de pesos: el pin de revisión y el sha256 permiten construir comprobaciones reproducibles de artefactos GGUF.

## Benchmarks y rendimiento

Calidad de la cuantización UD-Q4_K_XL frente a BF16 (16 ventanas de 512 tokens de wikitext-2, CPU, `llama-perplexity --kl-divergence`):

| Métrica | Valor |
|---|---|
| KLD medio vs BF16 | 0,0167 |
| Coincidencia top-1 | 93,1 % |

Rendimiento en AMD Ryzen AI Max+ 395 (gfx1151), 4 rondas intercaladas, decodificación en streaming:

| Prompt | Métrica | Ruta llama.cpp | Loom raw | Loom vía `1bit serve` |
|---|---|---|---|---|
| Corto | prefill tok/s | 261,8 | 1 328,5 | 1 249,4 |
| Corto | decode tok/s | 61,5 | 105,2 | 103,0 |
| 2K | prefill tok/s | 2 156,0 | 3 299,6 | 3 294,8 |
| 2K | decode tok/s | 59,0 | 107,9 | 107,9 |

Puerta de precisión engine#3158 (greedy, thinking on, 512 tokens x 8 prompts, con razonamiento comparado): 0,0 % registrado para esta tarjeta frente a 25,0 % de la ruta de referencia; ignorando un salto de línea final en `reasoning_content`, la cifra asciende a 37,5 % frente a 25,0 %, con los otros cinco desgloses en diferencias de 0,065 a 0,397 nats.

## Requisitos de hardware

- Hardware objetivo: exclusivamente AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151); la tarjeta está restringida a esa plataforma.
- VRAM estimada: no disponible de forma explícita; un GGUF de 4B en Q4_K_XL ocupa del orden de 2,5-3 GB, pero la cifra no se confirma en la información proporcionada.
- GPU recomendadas: la propia APU Strix Halo; no se documenta compatibilidad con A100, H100 ni RTX 4090.
- GPU de consumo: no se indica compatibilidad con GPUs de consumo; la ruta es específica de AMD gfx1151.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch` para materializar pesos y `loom-serve --preset=chat --device=amdgpu:// --pool_backing=fixed`; ruta de respaldo GGUF sobre llama.cpp.
- Throughput medido: prefill de 1 249 a 3 295 tok/s y decodificación de 103 a 108 tok/s con drafter DFlash; sin drafter, la ruta llama.cpp ronda los 59-61 tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-GGUF-loom (esta ficha) | 4B | No disponible | Apache 2.0 | Solo Strix Halo (gfx1151) | Tarjeta Loom; pesos upstream |
| unsloth/Qwen3.5-4B-GGUF | 4B | No disponible | Apache 2.0 | Multiplataforma (llama.cpp) | Mismo GGUF, sin capa Loom |
| magnitudedev/Qwen3.5-4B-DFlash-GGUF | 4B (drafter) | No disponible | Apache 2.0 | Multiplataforma | Borrador para decodificación especulativa |
| Qwen/Qwen3.5-4B | 4B | No disponible | No disponible | Hugging Face | Referencia BF16 para KLD |

## Limitaciones y advertencias

- Calidad por debajo del umbral del autor: la cuantización UD-Q4_K_XL obtiene 93,1 % de coincidencia top-1 frente al 95 % exigido; para producción se recomienda Q8_0 o superior.
- Restricción de hardware: solo funciona en AMD Ryzen AI Max+ 395 (gfx1151); no es portable a otras GPUs sin reempaquetado.
- Los pesos no están en el repositorio; dependen de un repo upstream y de una revisión fijada, lo que añade un punto de fallo externo.
- Loom no devuelve logprobs, por lo que la KLD no se mide en esa ruta; la comparación de precisión se limita a coincidencia textual.
- Sesgos conocidos y riesgo de alucinación del modelo base: no documentados en la información proporcionada.
- Idiomas soportados y longitud de contexto: no disponibles, lo que impide garantizar cobertura multilingüe o conversaciones largas.
- Licencia Apache 2.0 permite uso comercial, pero las licencias de los artefactos auxiliares (programas Loom, drafter) deben verificarse por separado (`LICENSE-programs.md`).
- El `mmproj-F16.gguf` y el drafter no forman parte de la tarjeta; su uso requiere descarga y verificación adicionales.

## Enlaces

- Tarjeta en Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3.5-4B-GGUF-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Modelo BF16 de referencia: https://huggingface.co/Qwen/Qwen3.5-4B
- Drafter DFlash: https://huggingface.co/magnitudedev/Qwen3.5-4B-DFlash-GGUF
- Repositorio HRX: https://github.com/ROCm/hrx-system
- Tarjetas de origen: https://huggingface.co/loom-fun
- Familia 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada: https://huggingface.co/1bit-MONSTER#start-here
- Registro de la puerta engine#3158: https://github.com/1bit-MONSTER/engine/issues/3158#issuecomment-7115828650

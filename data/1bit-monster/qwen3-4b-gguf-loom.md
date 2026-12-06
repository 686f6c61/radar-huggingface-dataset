# 1bit-MONSTER/Qwen3-4B-GGUF-loom

## Resumen

Qwen3-4B-GGUF-loom es una tarjeta de despliegue (Loom card) publicada por 1bit-MONSTER que empaqueta los pesos del modelo Qwen3-4B en formato GGUF (cuantización Q4_K_M) del repositorio unsloth/Qwen3-4B-GGUF, junto con programas `.loom` y un `model.json` que permiten ejecutarlo sobre la ruta Loom del stack HRX de AMD. No se trata de un modelo nuevo ni de un fine-tune: los pesos son los originales de Qwen3-4B, sin modificar, y el valor del repositorio está en la capa de orquestación y despliegue para hardware AMD Strix Halo (gfx1151).

El modelo subyacente, Qwen3-4B, es un transformer denso de 4 mil millones de parámetros desarrollado por Alibaba Qwen, con soporte de modo de razonamiento (etiquetas think) y una ventana de contexto nativa de 32 768 tokens extensible hasta 131 072. Esta tarjeta concreta está pensada para servir ese modelo en un AMD Ryzen AI Max+ 395 mediante `loom-serve`, con métricas de rendimiento medidas y publicadas por el autor.

La relevancia de esta ficha es doble: por un lado documenta una ruta de inferencia alternativa (HRX/Loom) para hardware AMD integrado; por otro, el propio autor advierte explícitamente que la cuantización Q4_K_M incluida queda por debajo de su umbral de calidad (90,5 % de coincidencia top-1 frente a BF16, con KLD medio de 0,0461, frente a un umbral declarado del 95 %). Es, por tanto, una tarjeta útil para pruebas de despliegue, no para producción con requisitos de fidelidad alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), empaquetado como Loom card sobre GGUF |
| Parametros totales | 4 mil millones (modelo base Qwen3-4B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32 768 tokens nativos en Qwen3-4B (extensible a 131 072 con YaRN); no especificado en la tarjeta Loom |
| Tipos de cuantizacion | Q4_K_M (pesos principales); Q8_0 para el drafter DFlash |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 (pesos); drafter DFlash bajo licencia MIT |
| Formato de pesos | GGUF (Qwen3-4B-Q4_K_M.gguf); programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El modelo base es Qwen3-4B, un transformer denso de 4 mil millones de parámetros de la familia Qwen3. Esta tarjeta no aporta información sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, etapas de RLHF o DPO); esos datos corresponden a la model card oficial de Qwen/Qwen3-4B y no se reproducen aquí.

La innovación de esta tarjeta es de infraestructura, no de modelado. Los programas `.loom` derivan de loom-fun/ggml-org-Qwen3-4B-loom (commit b0944ed9) con el checkpoint re-apuntado a unsloth/Qwen3-4B-GGUF. La tarjeta también carga un drafter `Qwen3-4B-DFlash.Q8_0.gguf` de AtomicChat/Qwen3-4B-DFlash-GGUF (revisión 700be51d), lo que sugiere decodificación especulativa con un modelo borrador. El despliegue se realiza mediante `loom-serve` (hrx-loom 0.3.0) sobre la ruta Loom del stack HRX de AMD, con verificación de sha256 de los pesos descargados por `loom-fetch`.

## Capacidades

- Generación de texto y razonamiento multi-paso mediante modo thinking (etiquetas think), tal como expone el modelo base Qwen3-4B.
- Generación de código y matemáticas, capacidades heredadas del modelo base; no se documentan métricas específicas en esta tarjeta.
- Decodificación especulativa mediante el drafter DFlash Q8_0, que acelera la generación.
- Servicio compatible con API `/v1/chat/completions` a través de `loom-serve`, con streaming de tokens.
- Soporte de tool calling y function calling: no documentado explícitamente en esta tarjeta (depende del modelo base).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Vision o audio: no soportado (Qwen3-4B es un modelo de texto).

## Casos de uso

- Evaluación de la ruta de inferencia HRX/Loom en AMD Strix Halo: sirve para medir TTFT, prefill y decode en gfx1151 antes de comprometerse con un despliegue en producción sobre esta plataforma.
- Prototipado de asistentes conversacionales locales: el modelo se sirve vía `/v1/chat/completions` con streaming, lo que permite integrarlo en aplicaciones de chat sin depender de la nube.
- Pruebas de decodificación especulativa: la combinación del GGUF Q4_K_M con el drafter DFlash Q8_0 permite validar el pipeline de speculative decoding en hardware AMD integrado.
- Benchmarking comparativo de motores: las tablas de la tarjeta (loom-serve frente a la ruta llama.cpp-HRX) permiten comparar rendimiento de motores sobre el mismo hardware y los mismos pesos.
- Desarrollo de agentes con razonamiento: el modo thinking del modelo base permite cadenas de razonamiento multi-paso, útil para prototipos de agentes que requieran trazas de razonamiento.
- Validación de fidelidad de cuantizaciones: la tarjeta publica KLD medio y coincidencia top-1 frente a BF16, lo que la convierte en un caso de estudio para evaluar el impacto de Q4_K_M en un modelo de 4B.
- Entornos con recursos limitados: al ser un modelo de 4B en Q4_K_M, cabe en memoria unificada de un equipo integrado, lo que permite inferencia local sin GPU dedicada.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 (gfx1151), hrx-loom 0.2.0, según la tarjeta:

| Arm | TTFT ms | pp512 tok/s | tg128 tok/s | tg @4k tok/s |
|---|---|---|---|---|
| Esta tarjeta (loom-serve) | 31,86 (29,4-59,6) | 2272,3 (1659,2-2362,3) | 98,58 (87,8-110,0) | 56,82 (56,5-59,8) |
| Ruta llama.cpp-HRX (referencia) | 62,72 (49,8-424,1) | 2432,03 (916,8-2901,1) | 72,69 (65,0-73,3) | 56,29 (54,1-57,2) |

Fila de velocidad del gate (engine#3158, 4 rondas intercaladas, un servidor a la vez):

| Prompt | Métrica | Ruta llama.cpp | Loom raw | Loom vía `1bit serve` |
|---|---|---|---|---|
| short | prefill tok/s | 540,8 [525,9-541,7] | 1402,3 [1392,4-1422,2] | 1294,5 [1264,7-1334,8] |
| short | decode tok/s (streamed) | 76,2 [74,5-77,0] | 99,8 [96,1-100,9] | 100,6 [98,0-101,0] |
| long2k | prefill tok/s | 2502,6 [2453,9-2514,9] | 3074,1 [3067,7-3102,5] | 3039,4 [3019,7-3120,7] |
| long2k | decode tok/s (streamed) | 65,5 [63,8-65,9] | 107,1 [100,8-107,3] | 105,6 [105,4-107,6] |

Calidad de la cuantización (frente a BF16 de Qwen/Qwen3-4B, 16 ventanas de 512 tokens de wikitext-2, CPU, 2026-11-29):

| Métrica | Valor |
|---|---|
| KLD medio vs BF16 | 0,0461 |
| Coincidencia top-1 | 90,5 % |

Precisión del gate (engine#3158): 0,0 % de divergencia en esta tarjeta y 0,0 % en la ruta de referencia; las divergencias observadas son empates cercanos (márgenes top-2 de 0,022-0,351 nats) dentro del razonamiento.

## Requisitos de hardware

- Hardware objetivo: exclusivamente AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), según la tarjeta ("Gated on AMD Ryzen AI Max+ 395 only").
- VRAM/memoria: no se especifica cifra exacta; un GGUF Q4_K_M de 4B ocupa aproximadamente 2,5-3 GB, más el drafter Q8_0 adicional.
- GPU recomendadas: la tarjeta está limitada a la iGPU de Strix Halo; no se documenta soporte para A100, H100 ni RTX 4090.
- GPU de consumo: no aplica en el sentido habitual; el hardware objetivo es un SoC integrado con memoria unificada, no una GPU dedicada.
- Despliegue: `hrx-loom` 0.3.0 (`loom-fetch`, `loom-serve`) con `--device=amdgpu://` y `--pool_backing=fixed`; requiere `IREE_HAL_AMDGPU_LIBHSA_PATH` apuntando a la librería HSA de ROCm.
- Latencia y throughput: TTFT de 31,86 ms, prefill de hasta 3074 tok/s en prompts de 2K, decode de 99,8-107,1 tok/s en la ruta Loom raw (ver tablas).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-GGUF-loom (esta tarjeta) | 4B | 32K nativo (base) | Apache 2.0 | Hugging Face, hardware Strix Halo | Tarjeta de despliegue, no modelo nuevo; Q4_K_M con 90,5 % top-1 |
| unsloth/Qwen3-4B-GGUF | 4B | 32K nativo (base) | Apache 2.0 | Hugging Face | GGUF upstream sin la capa Loom; portable a llama.cpp |
| Qwen/Qwen3-4B (BF16) | 4B | 32K nativo (base) | Apache 2.0 | Hugging Face | Referencia de calidad frente a la que se mide la cuantización |

No se dispone de datos de benchmarks de otros modelos de la misma categoría en la información proporcionada para establecer comparaciones de rendimiento más amplias.

## Limitaciones y advertencias

- Calidad por debajo del umbral del propio autor: la cuantización Q4_K_M alcanza un 90,5 % de coincidencia top-1 y KLD medio de 0,0461 frente a BF16, por debajo del 95 % que el autor exige para una cuantización "anunciada". Para calidad, el autor recomienda un GGUF Q8_0 o superior.
- Hardware restringido: la tarjeta está limitada a AMD Ryzen AI Max+ 395 (gfx1151); no funciona en otras GPU sin adaptación.
- Dependencia de versiones concretas: el benchmark principal se ejecutó con hrx-loom 0.2.0 y el quick start usa 0.3.0, con diferencias de comandos (`--parameter_mode=preload` ya no existe en 0.3.0).
- Los pesos no están en el repositorio: `loom-fetch` los descarga del repositorio upstream en una revisión fijada; si ese repositorio cambia o desaparece, la tarjeta deja de ser reproducible.
- Sesgos y alucinaciones: no documentados en esta tarjeta; son los del modelo base Qwen3-4B y deben evaluarse por separado.
- Idiomas soportados: no disponibles en la información proporcionada.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el autor no ofrece garantías de calidad para esta cuantización concreta.
- El drafter DFlash es un componente externo bajo licencia MIT, no incluido en el repositorio.

## Enlaces

- Tarjeta en Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3-4B-GGUF-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3-4B-GGUF
- Modelo base BF16: https://huggingface.co/Qwen/Qwen3-4B
- Drafter DFlash: https://huggingface.co/AtomicChat/Qwen3-4B-DFlash-GGUF
- Repositorio HRX: https://github.com/ROCm/hrx-system
- Issue del gate engine#3158: https://github.com/1bit-MONSTER/engine/issues/3158#issuecomment-7109544282
- Familia 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#start-here
- Autor de las tarjetas originales: https://huggingface.co/loom-fun

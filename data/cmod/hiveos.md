# cmod/HiveOS

## Resumen

HiveOS es una colección de modelos GGUF publicada por el usuario cmod bajo el identificador `cmod/HiveOS`, pensada como el conjunto de "mentes" que ejecuta el runtime HiveOS del propio autor. No es un modelo único, sino un repositorio con varias carpetas, cada una correspondiente a un modelo cuantizado y, en la mayoría de los casos, "decensurado" (se ha eliminado el comportamiento de rechazo de los modelos base). Todas las fuentes son modelos Qwen de Alibaba Cloud, con especial protagonismo de la familia Qwen4, Qwen3.8 y Qwen3.5.

El modelo de mayor tamaño de la colección es `bat-A3B`, derivado de `nokeepai/Qwen4-35B-A3B-Unbound`, un Mixture-of-Experts de 35B parámetros totales con aproximadamente 3,8B activos y una ventana de contexto de 1M tokens. Le siguen `molerat-27B` (a partir de Qwen3.8-27B), `zebrafish-9B` (Qwen3.5-9B) y `minnow-4B` (Qwen3.5-4B), además de una variante de investigación sin decensurar y un modelo pequeño propio (`honeybee-1B`).

La relevancia de esta ficha radica en que el repositorio empaqueta cuantizaciones optimizadas para caber en GPUs de consumo (16 GB y 24 GB), con mezclas por tensor, importance matrix y "error feedback quantization" para MoE, e incluye proyectores de visión y drafters de decodificación especulativa (MTP). El dato de parámetros totales reportado en safetensors (26.090.566.656) no coincide con los 35B anunciados para `bat-A3B`, por lo que debe tratarse con cautela y verificar la carpeta concreta antes de desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture-of-Experts (MoE) en `bat-A3B`; transformer denso en el resto de la colección (según modelos base Qwen) |
| Parametros totales | 26.090.566.656 (dato de safetensors del repo); `bat-A3B` se anuncia como 35B; `molerat-27B` 27B; `zebrafish-9B` 9B; `minnow-4B` 4B; `honeybee-1B` 1B |
| Parametros activos | ~3,8B en `bat-A3B` (MoE); no aplica en los densos |
| Longitud de contexto | 1M tokens en `bat-A3B` (según model card); no disponible para el resto |
| Tipos de cuantizacion | HQ4_K_XL, HQ3_K_XL, HQ5_K_XL, Q8_0, Q5_1 (PLE), Q4_K_XL, Q3_K_XL, mezclas por tensor, imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería `gguf`, compatible con llama.cpp) |

## Arquitectura y entrenamiento

La colección no entrena modelos desde cero: parte de pesos publicados por Alibaba Cloud (Qwen4-35B-A3B, Qwen3.8-27B, Qwen3.5-9B y Qwen3.5-4B) y, en el caso de `bat-A3B`, de la variante `nokeepai/Qwen4-35B-A3B-Unbound` derivada del anterior. Sobre esos pesos se aplican procesos de cuantización con mezclas por tensor e importance matrix (en `molerat-27B` y `baby-molerat-27B` se atribuye a Unsloth), además de una cuantización con "error feedback" propia del autor para el corte de investigación de 13.404 MiB.

La innovación técnica más destacable es el tratamiento específico para MoE: `bat-A3B` emplea "starvation-free MoE EFQ" para evitar que expertos queden infrarepresentados en la cuantización, e incluye drafters MTP (multi-token prediction) para decodificación especulativa, además de proyectores de visión redistribuidos sin modificar. No se documentan en la información disponible detalles sobre el dataset de entrenamiento original, número de tokens, ni si hubo RLHF o DPO en los modelos base; tampoco se especifica el método exacto de "decensurado" (abliteration) más allá de la etiqueta `abliterated`.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de contexto largo en `bat-A3B` (hasta 1M tokens).
- Razonamiento y matemáticas heredados de los modelos base Qwen4, Qwen3.8 y Qwen3.5.
- Generación de código, con pipeline declarado `image-text-to-text` y compatibilidad con endpoints.
- Capacidades de visión en varias carpetas (`bat-A3B`, `molerat-27B`, `zebrafish-9B`, `minnow-4B`, `honeybee-1B`), mediante proyectores de visión incluidos.
- Modo "decensurado": se ha eliminado el comportamiento de rechazo, por lo que el modelo genera contenido adulto y violento si se le solicita.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible (los modelos base Qwen suelen soportarlo, pero no se documenta aquí).
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente.
- Capacidades multilingües: no disponibles (los idiomas no se listan).
- Decodificación especulativa mediante drafters MTP en `bat-A3B`.

## Casos de uso

- Despliegue local en GPU de consumo: `bat-A3B` en su corte HQ4_K_XL cabe en una tarjeta de 24 GB, lo que permite ejecutar un MoE de 35B con ~3,8B activos en un equipo de escritorio con RTX 4090 o similar, con latencia baja gracias a la decodificación especulativa.
- Contexto muy largo en una sola GPU: la variante HQ3_K_XL de `bat-A3B` permite alcanzar 1M de tokens de contexto en 24 GB, útil para análisis de documentos extensos, auditoría de repositorios o resumen de conversaciones muy largas.
- Asistente conversacional sin restricciones de contenido: para investigación sobre seguridad, red teaming o generación creativa adulta, las variantes decensuradas evitan los rechazos del modelo base (siempre que el uso cumpla la legalidad aplicable).
- Inferencia multimodal en portátil: `zebrafish-9B` en Q4_K_XL está pensado para un MacBook Air M4 de 16 GB o una GPU de 8 GB, lo que permite tareas de imagen-texto en equipos sin GPU dedicada de gama alta.
- Prototipado rápido y "starter mind": `minnow-4B` en Q8_0 con visión, para entornos de 8 a 16 GB, útil en demos, pruebas de pipeline y aplicaciones educativas.
- Investigación de cuantización: `molerat-27B-research` es un corte sin decensurar de Qwen3.8-27B en 13.404 MiB, útil para comparar el efecto de la cuantización con error feedback frente al modelo stock.
- Servicio compatible con endpoints: al ser GGUF estándar y llevar la etiqueta `endpoints_compatible`, puede servirse con llama.cpp o vLLM (si soporta el formato) en infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- `bat-A3B` (35B MoE, ~3,8B activos):
  - HQ4_K_XL: una tarjeta de 24 GB (RTX 4090, A5000, L4 24 GB, etc.).
  - HQ3_K_XL: una tarjeta de 16 GB, o 1M de contexto en 24 GB.
  - HQ5_K_XL: 32 GB o más, o Mac con 64 GB o más de memoria unificada.
- `molerat-27B`: Q4_K_XL en una tarjeta de 24 GB; Q3_K_XL en una de 16 GB (ajuste no medido).
- `molerat-27B-research`: corte de 13.404 MiB, pensado para una tarjeta de 16 GB (ajuste no medido).
- `baby-molerat-27B`: Q3_K_XL con vocabulario ASCII, para una RTX 5080 de 16 GB (contexto no medido).
- `zebrafish-9B`: Q4_K_XL para portátil de 16 GB (MacBook Air M4) o GPU de 8 GB.
- `minnow-4B`: Q8_0 para portátiles de 8 a 16 GB.
- `honeybee-1B`: Q8_0 para equipos muy limitados.
- Opciones de despliegue: llama.cpp y cualquier programa basado en él (Ollama, LM Studio, llama-cpp-python). No se confirma soporte de vLLM o TGI para estos GGUF en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `bat-A3B` (HiveOS) | 35B MoE, ~3,8B activos | 1M | Apache 2.0 | GGUF en HF, 13.663 descargas del repo | Decensurado, cuantización MoE con EFQ y drafters MTP |
| `molerat-27B` (HiveOS) | 27B denso | no disponible | Apache 2.0 | GGUF en HF | Decensurado, mezclas por tensor de Unsloth |
| `zebrafish-9B` (HiveOS) | 9B denso | no disponible | Apache 2.0 | GGUF en HF | Decensurado, visión, para 8-16 GB |
| `minnow-4B` (HiveOS) | 4B denso | no disponible | Apache 2.0 | GGUF en HF | Decensurado, visión, Q8_0 |
| Qwen4-35B-A3B (Alibaba) | 35B MoE, ~3,8B activos | 1M | Apache 2.0 | Pesos originales | Modelo base con rechazos; referencia de calidad |
| Qwen3.8-27B (Alibaba) | 27B denso | no disponible | Apache 2.0 | Pesos originales | Modelo base de `molerat-27B` |

La comparativa con alternativas de otros fabricantes (Llama, Mistral, Gemma) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Contenido no apto para menores: todas las variantes salvo `molerat-27B-research` están decensuradas y generan contenido adulto y violento si se les pide; no deben desplegarse en entornos con menores ni en servicios públicos sin moderación externa.
- Riesgo de alucinación: inherente a los modelos base; no se documentan evaluaciones de fidelidad ni de tasas de alucinación.
- Inconsistencia en el recuento de parámetros: el dato de safetensors (26.090.566.656) no cuadra con los 35B anunciados para `bat-A3B`; conviene verificar la carpeta concreta y el archivo descargado.
- Idiomas no especificados: no hay lista oficial de idiomas soportados, lo que dificulta garantizar calidad multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el autor advierte de que no está hecho ni respaldado por Alibaba Cloud, nokeep ni Google; los nombres se usan solo para atribuir el origen. Cada carpeta incluye el `LICENSE` de su fuente.
- Varias variantes están marcadas como "first cut, checks pending" o con ajuste y contexto "no medidos" (`molerat-27B`, `baby-molerat-27B`, `molerat-27B-research`), por lo que su comportamiento en producción no está validado.
- Soporte de tool calling, agentes y decodificación especulativa solo se menciona parcialmente; no hay documentación de evaluación para `bat-A3B` más allá de la presencia de drafters MTP.
- El proyecto retiró `bullfrog-26B` (Gemma 4 26B-A4B-it) en favor de `bat-A3B`, lo que indica que la colección puede cambiar de modelos base y romper enlaces o expectativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cmod/HiveOS
- Runtime HiveOS (GitHub): https://github.com/CharlesMod/hive
- Modelo base `nokeepai/Qwen4-35B-A3B-Unbound`: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Página de nokeep labs sobre Qwen4-Unbound: https://nokeep.ai/labs/models/qwen4-unbound/
- Modelo base `Qwen/Qwen4-35B-A3B`: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base `Qwen/Qwen3.8-27B`: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo base `Qwen/Qwen3.5-9B`: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base `Qwen/Qwen3.5-4B`: https://huggingface.co/Qwen/Qwen3.5-4B

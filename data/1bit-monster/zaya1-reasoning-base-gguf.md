# 1bit-MONSTER/ZAYA1-reasoning-base-GGUF

## Resumen

ZAYA1-reasoning-base-GGUF es una conversión a formato GGUF del modelo ZAYA1-reasoning-base desarrollado por Zyphra, publicada por el usuario 1bit-MONSTER. Se trata de un modelo de arquitectura MoE (mixture of experts) de aproximadamente 8.840 millones de parámetros totales, orientado a razonamiento y disponible como modelo base (no post-entrenado para chat). La conversión mantiene el layout original estilo Megatron de Zyphra y requiere un conversor específico, ya que transformers no puede cargar el checkpoint original.

La relevancia de esta ficha radica en que ofrece variantes cuantizadas (Q8_0, Q6_K y Q4_K_M) con métricas de fidelidad medidas frente a la referencia BF16, lo que facilita la evaluación del compromiso entre tamaño y calidad. El repositorio ocupa 45,7 GB e incluye el archivo BF16 de referencia (17,74 GB) junto a las cuantizaciones. La licencia es Apache 2.0, heredada del modelo base.

Esta es una conversión de terceros, no una publicación oficial de Zyphra, y el propio autor advierte que las cuantizaciones Q6_K y Q4_K_M quedan por debajo de su umbral de calidad declarado (95 % de coincidencia top-1), recomendando Q8_0 como la opción equilibrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), 40 capas, 16 expertos, rope theta 1e6 |
| Parametros totales | 8.840.233.464 (aproximadamente 8,84 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base ZAYA1-reasoning-base emplea una arquitectura MoE con 40 capas y 16 expertos, según los metadatos de la model card. El checkpoint original de Zyphra usa un layout estilo Megatron que transformers no puede cargar; el conversor de 1bit-MONSTER lo mapea al layout estándar de ZAYA mediante un pull request en su fork de llama.cpp (llama.cpp #14). La conversión de Zyphra/ZAYA1-8B-legacy por esta misma vía produce tensores byte-idénticos a los de Zyphra/ZAYA1-8B.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El modelo se etiqueta como "base-model" y "reasoning", y según la model card responde a prompts de chat con su propia plantilla, razonando primero (etiquetas think). La cuantización Q8_0 se generó con llama-quantize y la Q6_K con `llama-quantize ... Q6_K 4` sin matriz de importancia.

## Capacidades

- Generación de texto y razonamiento: el modelo está orientado a tareas de razonamiento y responde con un modo de pensamiento previo (etiquetas think).
- Conversación: soporta prompts de chat mediante su propia plantilla, aunque es un modelo base y no está post-entrenado específicamente para diálogo.
- Código y matemáticas: no se documentan capacidades específicas en la información disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; los idiomas soportados no están documentados.
- Capacidades especiales: modelo MoE con 16 expertos y ventana de contexto de 32.768 tokens.

## Casos de uso

- Razonamiento offline en hardware de consumo: con la cuantización Q8_0 (9,49 GB) o Q4_K_M (5,57 GB), el modelo puede ejecutarse en GPUs de consumo o en equipos con memoria unificada, como el AMD Ryzen AI Max+ 395 con Radeon 8060S, donde se midieron 113 tok/s de decodificación con Q4_K_M.
- Investigación sobre cuantización: el repositorio incluye métricas de KLD y coincidencia top-1 para cada cuantización frente a BF16, lo que lo convierte en un caso de estudio para evaluar el impacto de la cuantización en modelos MoE.
- Evaluación de modelos base para razonamiento: al ser un modelo base con modo de pensamiento, es adecuado para experimentos de fine-tuning o para medir perplejidad en texto crudo (10,15 ± 0,22 en wikitext-2 con Q4_K_M).
- Despliegue en entornos con llama.cpp: mediante el fork de 1bit-MONSTER (rama 1bit/hrx-vulkan-patched) o el motor 1bit, se puede servir el modelo con `1bit serve -m ZAYA1-reasoning-base-Q4_K_M.gguf --device hrx`.
- Pruebas de rendimiento en Vulkan: el modelo se validó en Vulkan (Radeon 8060S) con 89-91 tok/s en decodificación de chat, útil para benchmarks de inferencia en GPUs integradas.
- Requantización: el archivo BF16 de referencia (17,74 GB) permite generar nuevas cuantizaciones con el conversor propio, manteniendo la fidelidad frente a la referencia.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad wikitext-2 (Q4_K_M, Vulkan, 60 chunks de 512 tokens) | 10,15 ± 0,22 |
| Perplejidad wikitext-2 (BF16, referencia, 8 ventanas) | 9,8658 ± 0,6083 |
| Perplejidad wikitext-2 (ZAYA1-8B post-entrenado, misma prueba) | 32,13 |
| Decodificación chat (Q4_K_M, Vulkan, Radeon 8060S) | 89-91 tok/s |
| Prefill pp512 (Q4_K_M, Strix Halo HRX) | 2.425 ± 273 tok/s |
| Decode tg128 (Q4_K_M, Strix Halo HRX) | 113 ± 11,3 tok/s |

Calidad de cuantización (medida el 2026-12-14/15, CPU, 8 ventanas de 512 tokens, referencia BF16):

| Archivo | Tamano | KLD medio vs BF16 | Coincidencia top-1 |
|---|---|---|---|
| BF16 (referencia) | 17,74 GB | 0,0000 | 100,00 % |
| Q8_0 (recomendado) | 9,49 GB | 0,0073 | 95,64 % |
| Q6_K | 7,35 GB | 0,0348 | 90,10 % (bajo el umbral) |
| Q4_K_M | 5,57 GB | 0,1450 | 80,69 % (bajo el umbral) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 requiere unos 17,74 GB; Q8_0 unos 9,49 GB; Q6_K unos 7,35 GB; Q4_K_M unos 5,57 GB.
- GPU recomendadas: no se especifican modelos concretos; se validó en AMD Radeon 8060S (Ryzen AI Max+ 395, memoria unificada) y en CPU.
- Cabe en GPU de consumo: sí, especialmente Q4_K_M (5,57 GB) y Q6_K (7,35 GB); Q8_0 (9,49 GB) requiere al menos 10 GB de VRAM o memoria unificada.
- Opciones de despliegue: motor 1bit (`1bit serve -m ... --device hrx`) y fork de llama.cpp de 1bit-MONSTER (rama 1bit/hrx-vulkan-patched). El llama.cpp upstream no soporta el modelo ZAYA.
- Latencia y throughput estimados: prefill 2.425 tok/s y decode 113 tok/s con Q4_K_M en Strix Halo HRX; 89-91 tok/s en decodificación de chat con Vulkan en Radeon 8060S.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ZAYA1-reasoning-base-GGUF (este) | 8,84 B (MoE) | 32.768 | Apache 2.0 | GGUF, requiere fork de llama.cpp | Modelo base con modo de pensamiento |
| Zyphra/ZAYA1-reasoning-base | 8,84 B (MoE) | 32.768 | Apache 2.0 | Checkpoint original (Megatron) | Modelo base de referencia |
| Zyphra/ZAYA1-8B | no disponible | no disponible | Apache 2.0 | Checkpoint oficial | Post-entrenado; perplejidad 32,13 en wikitext-2 |

No se dispone de datos suficientes para comparar con otros modelos de la misma categoría (mismo tamaño o tarea) en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión de terceros (1bit-MONSTER), no una publicación oficial de Zyphra; la validez de la conversión depende del fork de llama.cpp del autor.
- El llama.cpp upstream no soporta ZAYA; es necesario usar el fork de 1bit-MONSTER o el motor 1bit.
- Las cuantizaciones Q6_K y Q4_K_M quedan por debajo del umbral de calidad declarado por el autor (95 % de coincidencia top-1): Q6_K obtiene 90,10 % y Q4_K_M 80,69 %.
- Al ser un modelo base, no está post-entrenado para diálogo; responde a prompts de chat con su propia plantilla y modo de pensamiento, lo que puede requerir ajustes en producción.
- Riesgo de alucinación: no documentado en la información disponible, pero es esperable en modelos base sin post-entrenamiento.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto o idioma: contexto de 32.768 tokens; idiomas soportados no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar los términos de Zyphra.
- El repositorio ocupa 45,7 GB, lo que puede ser un inconveniente para descargas en entornos con espacio limitado.
- La model card advierte que la prueba de perplejidad en texto crudo favorece a los modelos base, por lo que las comparaciones con modelos post-entrenados deben interpretarse con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/ZAYA1-reasoning-base-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1-reasoning-base
- Fork de llama.cpp: https://github.com/1bit-MONSTER/llama.cpp
- Pull request del conversor: https://github.com/1bit-MONSTER/llama.cpp/pull/14
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Familias de modelos de 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#families
- Punto de inicio de 1bit-MONSTER: https://huggingface.co/1bit-MONSTER#start-here
- Issue de seguimiento del port (engine#3741): no disponible como URL directa en la información proporcionada

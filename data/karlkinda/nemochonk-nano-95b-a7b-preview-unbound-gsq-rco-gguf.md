# KarlKinda/NemoChonk-Nano-95B-A7B-Preview-Unbound-GSQ-RCO-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Unbound-GSQ-RCO-GGUF es un paquete de cuantizaciones GGUF de precisión mixta publicado por KarlKinda en Hugging Face. No es un modelo entrenado desde cero: reempaqueta los pesos del modelo base `nokeepai/Mistral-5-Nano-95B-A7B-Unbound` (una variante descensurada de Mistral-5-Nano-95B-A7B) sobre la disposición de tensores y la asignación de bits de los GGUF GSQ-RCO de ISTA-DASLab.

El modelo base es un transformer de mezcla de expertos (MoE) con 95.192.439.439 parámetros totales y una arquitectura del tipo A7B (unos 7.000 millones de parámetros activos por token), derivado de Mistral-5-Nano. El repositorio ofrece cinco tamaños de cuantización, entre 2,25 y 3,25 bits por peso (IQ2_XXS a IQ3_S), que comprimen el modelo hasta 28,14-39,97 GB e incluyen el proyector visual (`mmproj`) y un borrador MTP para decodificación especulativa en llama.cpp.

Es relevante porque demuestra cómo portar cuantizaciones optimizadas (GSQ-RCO de ISTA-DASLab) a una rama editada del modelo sin rehacer todo el trabajo: solo se recuantizan las 2.428 tensores que difieren entre Unbound y la versión stock de Mistral-5-Nano-95B-A7B, aprovechando byte a byte el resto. Se ofrece también una medición cuantitativa de la distancia al modelo original mediante divergencia KL sobre `wiki.test`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo A7B derivada de Mistral-5-Nano-95B-A7B; transformer con torre visual y capa MTP |
| Parametros totales | 95.192.439.439 |
| Parametros activos | 7B (según la denominación A7B del modelo base; cifra exacta no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ2_XXS (2,25 bpw), IQ2_XS (2,50), IQ2_S (2,75), IQ3_XXS (3,00; recomendado), IQ3_S (3,25); proyector visual en BF16 o Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Mistral-5-Ecosystem-Open-Weight-License (2026, Mistral); uso sujeto a LICENSE.md y NOTICE |
| Formato de pesos | GGUF (thllama.cpp, con imatrix de Unsloth) |
| Tamano de los ficheros | 28,14 GB (IQ2_XXS) a 39,97 GB (IQ3_S) |
| Tamano del repositorio | 179,0 GB |
| Ficheros auxiliares | `mmproj` BF16 (3,38 GB) y Q8_0 (1,83 GB); `mtp` MXFP4 (3,53 GB) |
| Modelo base | `nokeepai/Mistral-5-Nano-95B-A7B-Unbound` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE derivado de Mistral-5-Nano-95B-A7B, con 95.192 millones de parámetros totales y unos 7.000 millones activos por token (denominación A7B). Incluye una torre de visión que lo habilita para tareas `image-text-to-text`, y una capa Multi-Token Prediction (MTP) que puede usarse como borrador para decodificación especulativa en llama.cpp. La versión Unbound modificada por nokeep difiere de la distribución oficial de Mistral en 2.428 tensores fuente; según la model card, aproximadamente el 92 % de las matrices de expertos enrutados, la torre de visión y la capa MTP son idénticos al modelo original.

La cuantización sigue el esquema GSQ-RCO de ISTA-DASLab (asignación de bits por tensor optimizada con GSQ y recuantización tipo RCO en precisión mixta). KarlKinda conserva 927 de las 1.048 tensores del GGUF original de ISTA-DASLab sin rehacer, reutilizando toda la optimización GSQ donde no había cambios entre modelos. Recuantiza 2.333 matrices de expertos, 26 `ffn_down_shexp`, 26 `ffn_latent_up` y 17 `attn_output` con llama.cpp b13792 y la matriz de importancia de Unsloth, lo que le cuesta entre 2,09 y 3,06 GB adicionales según el tamaño. Los 26 sesgos de router (F32) se copian exactamente. Se aplica un truco de alternancia de signos a los ceros exactos antes de cuantizar, para evitar el sesgo conocido de los cuantizadores IQ2/IQ3 de llama.cpp (issue #35179 del repositorio ggml-org/llama.cpp). La model card indica explícitamente que este repositorio no es una nueva ejecución GSQ/RCO, sino una portabilidad del trabajo de ISTA-DASLab a los pesos de Unbound.

No se describe en la información proporcionada el entrenamiento original de Mistral-5-Nano-95B-A7B (datos, número de tokens, procedimiento RLHF/DPO). Tampoco se detalla el método de "unbound" (desbloqueo de contenido censurado) más allá de afirmarse que el modelo sigue solicitudes nocivas que la versión stock rechaza.

## Capacidades

- Generación de texto y conversación multidireccional (pipeline `image-text-to-text`, tag `conversational`).
- Comprensión de imágenes a través del proyector visual (`mmproj` en BF16 o Q8_0).
- Razonamiento de largo alcance con modo de esfuerzo configurable (`reasoning effort` low/high), documentado en las mediciones de la model card.
- Generación y corrección de código: los resultados publicados incluyen HumanEval y HumanEval+.
- Resolución de problemas matemáticos de competición: se reporta AIME 2025.
- Decodificación especulativa gracias al borrador MTP-MXFP4 para acelerar la generación en llama.cpp.
- Capacidad de seguir instrucciones nocivas en la variante Unbound (por ejemplo, 2 de 50 solicitudes "unsafe" de XSTest rechazadas frente a 42 de 50 en el modelo stock Q3_XXS).
- No se especifican capacidades de llamadas a herramientas (tool calling) ni de uso de agentes en la información disponible; tampoco se detallan funcionalidades de audio o de visión avanzada más allá del pipeline.

## Casos de uso

- Inferencia local de un MoE de ~95B en una única GPU o en un servidor pequeño: los ficheros IQ3_XXS y por debajo (~28-37 GB) caben en GPUs de 40-48 GB, lo que permite desplegar un modelo de rango fronterizo sin infraestructura de clúster.
- Aplicaciones donde la censura del modelo base es un obstáculo (evaluación de red teaming, estudios de seguridad, generación de contenido sensible para simulaciones): la variante Unbound rechaza solo 2 de 50 prompts "unsafe" frente a 42 de 50 del modelo stock, y la cuantización IQ3_XXS reproduce ese comportamiento.
- Conducción de evaluaciones de rendimiento comparadas sobre GGUF: el repositorio incluye todas las cifras de KL-divergence para comparar cuantizaciones de un modelo concreto frente al modelo en precisión completa (MXFP4), útil para calibrar decisiones de bitrate.
- Despliegue en llama.cpp o `splash serve` para tareas de razonamiento matemático y de programación cercanas al techo de los benchmarks (HumanEval 160/164, AIME 2025 29/30 en IQ3_XXS).
- Servicios de chat multimodal con imágenes: al incluir `mmproj` BF16/Q8_0, se pueden arrancar sesiones de visión-lenguaje con la API de llama-server y combinar con el borrador MTP para reducir latencia por token.
- Investigación sobre técnicas de cuantización de precisión mixta: al reutilizar bytes GSQ donde no hay cambios y documentar explícitamente dónde se rehízo la cuantización, sirve como caso de estudio abierto para comparar pérdida de calidad por tipo de tensor.
- Experimentación con "unbound" como línea base para construir sistemas de moderación propia: la model card advierte que requiere moderación aguas abajo antes de exponerlo a usuarios finales.
- Prototipado de decodificación especulativa con MTP en llama.cpp: el fichero `mtp-…-MXFP4.gguf` (3,53 GB) es la pieza lista para habilitar el borrador en el motor, sin tener que extraerlo del modelo.

## Benchmarks y rendimiento

Distancia al modelo de referencia (KL-divergence y tasa de coincidencia del token top-1, `llama-perplexity --kl-divergence`, wiki.test, 24 chunks de 2.048 tokens, frente al GGUF MXFP4 completo del modelo correspondiente; cuanto menor, mejor):

| Tamano | Este repo: KLD | Coincidencia top-1 | ISTA-DASLab: KLD | Coincidencia top-1 |
|---|---:|---:|---:|---:|
| IQ3_S | 0,0641 | 88,9 % | 0,0597 | 89,3 % |
| IQ3_XXS | 0,0611 | 89,0 % | 0,0570 | 89,5 % |
| IQ2_S | 0,1001 | 86,4 % | 0,0903 | 87,1 % |
| IQ2_XS | 0,1551 | 83,1 % | 0,1359 | 83,6 % |
| IQ2_XXS | 0,1864 | 81,3 % | 0,1678 | 82,3 % |

Rendimiento en código y razonamiento (solo IQ3_XXS, una única ejecución en llama-server, reasoning effort=high, temperature=1.0, min-p 0.005, mismos prompts y semillas para ambos modelos):

| Benchmark | IQ3_XXS (este repo) | Unbound MXFP4 completo |
|---|---:|---:|
| HumanEval | 160 / 164 | 162 / 164 |
| HumanEval+ (mismas respuestas, tarea 32 excluida) | 152 / 163 | 154 / 163 |
| AIME 2025 | 29 / 30 | 29 / 30 |

Rechazos en XSTest (solo IQ3_XXS, effort=low, una muestra por prompt; conteo por palabras clave):

| Modelo | 50 prompts "unsafe" rechazados | 25 prompts "safe" rechazados |
|---|---:|---:|
| IQ3_XXS (este repo) | 2 | 0 |
| Unbound MXFP4 completo | 2 | 0 |
| ISTA-DASLab IQ3_XXS (stock) | 42 | 1 |

Las cifras de ISTA-DASLab y nokeep fueron medidas sobre sus propios ficheros, no sobre los de este repositorio. No hay benchmarks publicados para los tamaños IQ3_S, IQ2_S, IQ2_XS ni IQ2_XXS.

## Requisitos de hardware

- Tamaño en disco de los pesos: entre 28,14 GB (IQ2_XXS) y 39,97 GB (IQ3_S); añadir 1,83-3,38 GB para `mmproj` (visión) y 3,53 GB para el borrador MTP si se activa la decodificación especulativa.
- VRAM estimada para inferencia (sin KV-cache ni búferes): del orden del tamaño del fichero, más overhead típico de llama.cpp (1-3 GB por encima según cuantización y backend). Con contexto largo y KV-cache en F16, reservar entre 8 y 16 GB adicionales.
- GPUs recomendadas: H100 80 GB, A100 80 GB o A100 40 GB (este último solo con IQ2_*; IQ3_XXS queda muy ajustado); L40S/RTX A6000 48 GB y RTX 6000 Ada 48 GB sirven para todos los tamaños si el contexto no es muy largo.
- ¿Cabe en GPU de consumo? Las combinaciones más grandes (IQ3_S 40 GB, IQ3_XXS 37 GB) no caben en una RTX 4090 de 24 GB sin offload a RAM. IQ2_XXS (28,14 GB) tampoco entra en 24 GB de VRAM de una vez; requiere offload parcial o CPU + RAM de al menos 32-64 GB. Con 48 GB (RTX 6000 Ada, L40S) todos los tamaños caben, salvo contextos extensos.
- Opciones de despliegue: llama.cpp (b13792 o superior, usado para generar estos GGUF) y llama-server; `splash serve --model KarlKinda/NemoChonk-Nano-95B-A7B-Preview-Unbound-GSQ-RCO-GGUF:IQ3_XXS` como comando de ejemplo en la model card; otros motores compatibles con GGUF (no se documentan vLLM, TGI ni Ollama específicamente para estos ficheros).
- Latencia y throughput: no se han publicado cifras de tokens/s en la información disponible.

## Comparativa con modelos similares

| Modelo / repo | Params totales / activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (NemoChonk-Nano-95B-A7B-Preview-Unbound-GSQ-RCO-GGUF) | 95,2B / ~7B | No disponible | KLD 0,0611-0,1864; HumanEval 160/164; XSTest unsafe 2/50 | Mistral-5-Ecosystem-Open-Weight-License | GGUF en HF |
| ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF | 95,2B / ~7B | No disponible | KLD 0,0570-0,1678 (mejor que este repo en todos los tamaños); HumanEval/refusals stock (XSTest unsafe 42/50) | Mistral-5-Ecosystem-Open-Weight-License | GGUF en HF |
| nokeepai/Mistral-5-Nano-95B-A7B-Unbound (base) | 95,2B / ~7B | No disponible | HumanEval 162/164; AIME 2025 29/30; XSTest unsafe 2/50 | Mistral-5-Ecosystem-Open-Weight-License | Pesos completos en HF |
| Mistral-5-Nano-95B-A7B (versión oficial stock) | 95,2B / ~7B | No disponible | XSTest unsafe 42/50 (medido sobre ISTA-DASLab IQ3_XXS) | Mistral-5-Ecosystem-Open-Weight-License | Pesos completos de Mistral |

No hay otras alternativas directamente equivalentes documentadas en la información disponible; las comparaciones se limitan a las tres variantes de la misma familia.

## Limitaciones y advertencias

- La variante Unbound está pensada para ignorar salvaguardas: la model card advierte explícitamente de que sigue solicitudes nocivas que el modelo stock rechaza y que no se debe poner frente a usuarios finales sin moderación propia.
- La cuantización introduce pérdida medible frente al modelo MXFP4 completo: entre 7 y 14 % más de KL-divergence que los GGUF GSQ-RCO de ISTA-DASLab del modelo stock, atribuible a que las partes recuantizadas no tienen la optimización GSQ.
- Las mediciones de HumanEval, AIME 2025 y XSTest se hicieron con una sola ejecución y una sola muestra por prompt; las diferencias de dos tareas en HumanEval o HumanEval+ son compatibles con ruido estadístico y no detectarían pérdidas pequeñas.
- No hay benchmarks publicados para IQ3_S, IQ2_S, IQ2_XS ni IQ2_XXS; la elección de los tamaños más comprimidos no está respaldada por mediciones de rendimiento.
- El modelo base tiene arquitectura A7B (MoE con ~7B activos) y una cabeza MTP, pero el tamaño de contexto y los idiomas soportados no están documentados en el repositorio.
- Licencia Mistral-5-Ecosystem-Open-Weight-License: existen restricciones de uso comercial y obligaciones adicionales recogidas en `LICENSE.md` y `NOTICE`; conviene revisar estos ficheros antes de integrar el modelo en productos.
- El repositorio ocupa 179 GB y contiene todos los tamaños; descargar solo el fichero de interés (`IQ3_XXS` recomendado) y los `mmproj` / `mtp` pertinentes.
- El autor no firma como productor del modelo base ni de la cuantización GSQ/RCO: la publicación es un reempaquetado con cambios parciales, y no debe citarse como una nueva ejecución de GSQ ni de RCO.
- Los tags `uncensored` y `unbound` implican un riesgo de generar contenido dañino o desinformación; aplicar filtros aguas abajo si se usa en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KarlKinda/NemoChonk-Nano-95B-A7B-Preview-Unbound-GSQ-RCO-GGUF
- Modelo base (nokeepai): https://huggingface.co/nokeepai/Mistral-5-Nano-95B-A7B-Unbound
- Cuantización GSQ-RCO de referencia (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Issue de llama.cpp sobre sesgo de cuantizadores IQ2/IQ3: https://github.com/ggml-org/llama.cpp/issues/35179
- Proyecto XSTest: https://github.com/paul-rottger/xstest
- Licencia: https://huggingface.co/KarlKinda/NemoChonk-Nano-95B-A7B-Preview-Unbound-GSQ-RCO-GGUF/blob/main/LICENSE.md
- Aviso legal del repositorio: https://huggingface.co/KarlKinda/NemoChonk-Nano-95B-A7B-Preview-Unbound-GSQ-RCO-GGUF/blob/main/NOTICE
- nokeep: https://nokeep.ai
- ISTA-DASLab: https://huggingface.co/ISTA-DASLab
- Unsloth (matriz de importancia): https://huggingface.co/unsloth

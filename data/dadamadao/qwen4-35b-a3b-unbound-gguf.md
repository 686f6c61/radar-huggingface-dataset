# dadamadao/Qwen4-35B-A3B-Unbound-GGUF

## Resumen

Qwen4-35B-A3B-Unbound-GGUF es una colección de cuantizaciones GGUF del modelo Qwen4-35B-A3B-Unbound v2.0, un modelo MoE multimodal (texto e imagen) publicado por nokeep labs (nokeepai) y convertido a GGUF por el usuario dadamadao. El modelo base es una variante "unbound" (sin capas de rechazo de seguridad adicionales) derivada de la familia Qwen4, con 35.000 millones de parámetros nominales de los que 3.000 millones están activos por token según la nomenclatura A3B.

El repositorio ofrece 20 cuantizaciones verificadas (13 "Base" y 7 "-Paired" con gate/up fusionados) que cubren desde Q8_0 (55,87 GiB) hasta IQ2_M (23,77 GiB), calibradas con una matriz de importancia específica de la versión v2.0 (2.528 tensores). Incluye además soporte de decodificación especulativa (MTP), un proyector de visión (`mmproj`) y 6 "engramas PLE" intercambiables, lo que permite desplegar el modelo en hardware de 16–24 GB de VRAM descargando parte de los pesos a CPU.

Su relevancia reside en que permite ejecutar un modelo MoE multimodal de la familia Qwen4 en equipos de consumo (por ejemplo, una GPU de 24 GB combinada con RAM del sistema) mediante llama.cpp o llama-server, y en que el autor publica verificación en vivo de todas las cuantizaciones y sumas SHA-256 de los pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto e imagen) con MTP y PLE; detalles finos no disponibles en la información proporcionada |
| Parámetros totales | 56.376.690.560 según metadatos del Hub; nomenclatura del modelo: 35B totales |
| Parámetros activos | 3B (según la denominación A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 20 GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ3_M, Q3_K_M, Q3_K_S, RCO-IQ3_S, IQ3_XXS, RCO-IQ3_XXS, IQ2_M, más sus variantes -Paired (Q6_K-Paired, Q5_K_M-Paired, Q4_K_M-Paired, IQ3_M-Paired, Q3_K_M-Paired, IQ3_XXS-Paired, IQ2_M-Paired) |
| Idiomas soportados | Inglés (en), chino (zh) y multilingüe |
| Licencia | Apache 2.0 (con fichero NOTICE; atribución apreciada en APIs alojadas) |
| Formato de pesos | GGUF (2 shards por cuantización), más MTP, `mmproj` de visión y 6 engramas PLE intercambiables |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts (MoE) multimodal, con capacidad de procesar imagen y texto (pipeline `image-text-to-text`). La nomenclatura "35B-A3B" indica 35.000 millones de parámetros totales y 3.000 millones activos por token. El repositorio GGUF añade mecanismos propios del ecosistema nokeep: cabeceras MTP (multi-token prediction) para decodificación especulativa, un proyector de visión separado (`mmproj`) y 6 "engramas PLE" intercambiables, un mecanismo de memoria/adaptación a nivel de prompt que permite cambiar el comportamiento del modelo sin recargar los pesos.

Según la model card, la conversión se realizó directamente desde los pesos BF16 verificados de `nokeepai/Qwen4-35B-A3B-Unbound` v2.0. La matriz de importancia para la cuantización se recalibró para v2.0 sobre 2.528 tensores. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. La variante "Unbound" se caracteriza por eliminarlas capas de rechazo por seguridad, de modo que el modelo responde directamente a solicitudes sensibles o dañinas.

## Capacidades

- Generación de texto conversacional multilingüe (inglés, chino y otros idiomas).
- Comprensión de imágenes (pipeline image-text-to-text) mediante el proyector `mmproj`.
- Razonamiento multi-paso y modo de pensamiento (etiquetas think) según el ecosistema Qwen4, aunque la model card no lo detalla explícitamente.
- Generación de código y matemáticas (capacidad heredada de la familia Qwen4; sin benchmarks en la información disponible).
- Decodificación especulativa mediante MTP.
- Adaptación de comportamiento mediante engramas PLE intercambiables (6 variantes).
- Uso en modo conversacional con `llama-server`.
- Ausencia deliberada de rechazos de seguridad ("uncensored"): sigue instrucciones dañinas o sensibles.

## Casos de uso

- Inferencia local de un MoE multimodal en una GPU de consumo: con Q4_K_M (34,75 GiB) o IQ3_M (29,30 GiB) y descarga del PLE a CPU, el modelo cabe en una GPU de 24 GB más 36–48 GB de RAM, permitiendo prototipado con visión y texto sin infraestructura en la nube.
- Servidores de desarrollo con llama.cpp / llama-server: la verificación en vivo de las 13 cuantizaciones Base y las 7 Paired, junto con la lista SHA256SUMS.txt, facilita pipelines reproducibles de descarga y despliegue.
- Investigación en seguridad y alineamiento: al carecer de capas de rechazo, el modelo es útil para estudiar comportamiento de modelos sin salvaguardas (red-teaming, evaluación de sesgos, generación de datos adversarios) en entornos controlados.
- Procesamiento de imágenes con texto asociado: el proyector `mmproj` permite tareas de descripción de imágenes, OCR asistido o VQA mediante el pipeline image-text-to-text.
- Evaluación comparativa de cuantizaciones: el repositorio incluye 20 variantes con la misma calibración, lo que permite estudiar el impacto de la cuantización (de Q8_0 a IQ2_M) sobre calidad y rendimiento en un mismo modelo.
- Servicio gestionado en lugar de autoalojamiento: la model card enlaza a la API de nokeep.ai (facturación por token) como alternativa para quien no quiera desplegar los pesos.
- Aplicaciones multi-idioma inglés-chino: el soporte declarado de en y zh permite construir asistentes o traductores conversacionales en esos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los resultados de benchmarks BF16 (16 benchmarks emparejados, tablas de chat en 10 idiomas y desglose de `unboundBench v3`) se encuentran en la model card principal del modelo BF16, no en este repositorio GGUF.

## Requisitos de hardware

- VRAM/RAM por cuantización (según la tabla del autor):
  - Q8_0: 55,87 GiB, 64 GB+ de VRAM o RAM.
  - Q6_K / Q6_K-Paired: 49,68–50,28 GiB, 56 GB+ de VRAM o RAM.
  - Q5_K_M / Q5_K_M-Paired: 40,19–41,12 GiB, 48 GB+ de VRAM o RAM.
  - Q4_K_M / Q4_K_M-Paired: 34,75–35,45 GiB, GPU de 24 GB + PLE en CPU / 48 GB de RAM.
  - Q4_K_S e IQ4_XS: 30,01–33,34 GiB, GPU de 24 GB + PLE en CPU / 36–40 GB de RAM.
  - IQ3_M, Q3_K_M, Q3_K_S, IQ3_M-Paired, Q3_K_M-Paired: 26,65–30,24 GiB, GPU de 24 GB + PLE en CPU / 32–36 GB de RAM.
  - RCO-IQ3_S, IQ3_XXS, RCO-IQ3_XXS, IQ3_XXS-Paired, IQ2_M, IQ2_M-Paired: 23,77–26,38 GiB, GPU de 16–24 GB + PLE en CPU.
- GPU recomendadas: el autor sugiere explícitamente GPU de 24 GB (RTX 3090/4090, L4, A10) con descarga de PLE a CPU; para las cuantizaciones mayores, GPU de 48–64 GB (A100 80 GB, H100, A6000 Ada).
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) para todas las cuantizaciones de 4 bits o menores, siempre que la máquina tenga 32–48 GB adicionales de RAM para el PLE; con GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) solo las variantes IQ3_XXS, RCO-IQ3_XXS e IQ2_M.
- Opciones de despliegue: llama.cpp y llama-server (verificado por el autor); el repositorio está marcado como `endpoints_compatible`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-GGUF (este) | 56,4B totales / 3B activos | No disponible | Apache 2.0 + NOTICE | GGUF (20 variantes) | Disponible en HF |
| Qwen4-35B-A3B-Unbound (BF16) | 35B / 3B activos | No disponible | Apache 2.0 + NOTICE | Safetensors BF16 | Disponible en HF (modelo base) |
| Otras cuantizaciones GGUF de Qwen4 | No disponible | No disponible | No disponible | GGUF | No disponibles en la información provided |

No se dispone de información sobre modelos de categoría equivalente (mismo tamaño MoE o misma tarea multimodal) ajenos al ecosistema nokeep/Qwen4, por lo que no se ofrece una comparativa de rendimiento.

## Limitaciones y advertencias

- El modelo sigue instrucciones dañinas o sensibles sin rechazos estructurados ("uncensored"). El propio autor avisa de que se añada moderación independiente antes de exponerlo a usuarios finales o conectar herramientas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos de benchmarks en este repositorio que permitan cuantificarlo.
- La licencia Apache 2.0 exige conservar el fichero NOTICE (sección 4.d); para APIs alojadas el autor pide (no exige) atribución a "Qwen4-35B-A3B-Unbound v2.0 by nokeep".
- El tamaño real de los pesos según metadatos del Hub (56,38 mil millones) difiere de la nomenclatura comercial (35B), lo que puede causar confusión al estimar requisitos de memoria.
- Requiere RAM del sistema adicional significativa (32–48 GB) para el PLE cuando se ejecuta en GPU de 24 GB o menos; sin ella, las cuantizaciones de 4 bits no caben en una sola GPU.
- Longitud de contexto no disponible en la información proporcionada; no se puede garantizar el soporte de contextos largos.
- Idiomas: soporte explícito de inglés y chino; el castellano no está declarado como idioma soportado.
- Repositorio de 618,6 GB en el Hub: conviene descargar solo la cuantización deseada mediante ficheros individuales, no clonar el repositorio completo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/dadamadao/Qwen4-35B-A3B-Unbound-GGUF
- Modelo base BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Constructor (nokeep labs): https://nokeep.ai/?utm_source=huggingface&utm_medium=referral&utm_campaign=q4_unbound_v2
- API gestionada: https://nokeep.ai/qwen4-35b-private-uncensored-api?ref=hf-qwen4
- X de nokeepai: https://x.com/nokeepai
- X de nikshepsvn: https://x.com/nikshepsvn
- X de mad3man0: https://x.com/mad3man0
- Discord de la comunidad: https://discord.gg/DPyCnbFE6b
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

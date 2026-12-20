# empiriolabsai/toxicity-guard

## Resumen

Toxicity Guard es un clasificador multilingüe de seguridad de contenido desarrollado por EmpirioLabs AI. Se presenta como un fine-tuning de `jhu-clsp/mmBERT-base` para clasificación de texto multi-etiqueta, orientado a moderación de comentarios y conversaciones de hasta 8.192 tokens (incluidos tokens especiales). Devuelve siete puntuaciones independientes mediante activación sigmoide, de modo que un mismo comentario puede activar varias etiquetas simultáneamente.

El modelo está pensado para priorizar colas de moderación mediante la puntuación `toxicity` y para enrutar riesgos específicos (amenazas, obscenidad, insultos, ataques a la identidad, contenido sexual explícito) hacia revisores especializados. Su relevancia actual radica en la combinación de contexto largo, cobertura en 14 idiomas y disponibilidad en formatos ONNX (FP32 e INT8) y transformers.js, lo que facilita su despliegue tanto en servidores como en entornos de navegador o inferencia en el borde.

Con 307.535.623 parámetros de pesos completos y un repositorio de 2,8 GB, es un modelo de tamaño medio-alto para una tarea de clasificación, lo que le permite mantener ventanas de contexto muy superiores a las de los clasificadores de toxicidad clásicos basados en BERT o RoBERTa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (modernbert, según tags), base `jhu-clsp/mmBERT-base` |
| Parámetros totales | 307.535.623 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens, incluidos tokens especiales |
| Tipos de cuantización | FP32 (ONNX, 1.230,7 MB) e INT8 (ONNX cuantizado, 369,4 MB); también safetensors y q8 en transformers.js |
| Idiomas soportados | am, ar, de, en, es, fr, he, hi, it, ja, ru, tt, uk, zh (14) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (FP32 e INT8); compatible con transformers.js |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `jhu-clsp/mmBERT-base`, un encoder multilingüe de la familia ModernBERT, especializado en clasificación de texto multi-etiqueta con siete salidas independientes: `toxicity`, `severe_toxicity`, `obscene`, `threat`, `insult`, `identity_attack` y `sexual_explicit`. Cada etiqueta se evalúa de forma independiente y se aplica sigmoide a cada logit en el orden indicado; la etiqueta se considera positiva cuando al menos la mitad de los anotadores la seleccionaron.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La model card sí documenta la metodología de evaluación: 97.320 comentarios en inglés en el conjunto de retención, 15 grupos lingüísticos con 500 positivos y 500 negativos cada uno (incluyendo hindi y hinglish por separado) y 400 conversaciones largas emparejadas para medir el rendimiento en hilos extensos. La innovación técnica destacable es la ventana de 8.192 tokens, muy superior a los clasificadores de toxicidad convencionales limitados a 512 tokens, lo que permite detectar toxicidad al final de hilos largos.

## Capacidades

- Clasificación multi-etiqueta de toxicidad con siete puntuaciones independientes (`toxicity`, `severe_toxicity`, `obscene`, `threat`, `insult`, `identity_attack`, `sexual_explicit`).
- Procesamiento de contexto largo: hasta 8.192 tokens, lo que permite analizar conversaciones completas o hilos extensos.
- Cobertura multilingüe en 14 idiomas: am, ar, de, en, es, fr, he, hi, it, ja, ru, tt, uk, zh.
- Detección de toxicidad al final de hilos largos (87,50% de detección en el conjunto de prueba de hilos largos).
- Compatibilidad con ONNX Runtime (FP32 e INT8) y transformers.js para inferencia en navegador o borde.
- Integración con Text Embeddings Inference (TEI) y endpoints compatibles, según los tags del repositorio.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio: es exclusivamente un clasificador.

## Casos de uso

- Moderación de comentarios en plataformas sociales: el modelo puntúa cada comentario con siete etiquetas y permite priorizar la cola de revisión humana usando `toxicity` como orden de urgencia, con umbrales ajustables por idioma y comunidad.
- Enrutamiento de riesgos específicos: las puntuaciones `threat`, `identity_attack` y `sexual_explicit` permiten derivar casos concretos a revisores especializados o a flujos de escalado distintos según el tipo de riesgo.
- Moderación de hilos de conversación largos: gracias a su ventana de 8.192 tokens, puede analizar conversaciones completas y detectar toxicidad que aparece después del token 2.048, donde los clasificadores de 512 tokens fallan.
- Moderación multilingüe en foros y comunidades globales: cubre 14 idiomas, incluidos hindi, hinglish, árabe, hebreo, ruso, ucraniano, tatar, amárico y chino, lo que permite un único modelo para plataformas con audiencia internacional.
- Filtrado en tiempo real en el navegador: la versión INT8 en ONNX (369,4 MB) y el soporte de transformers.js permiten ejecutar la clasificación en el cliente sin enviar el texto a un servidor, reduciendo costes y mejorando la privacidad.
- Protección de sistemas de comentarios y chats en productos SaaS: integración vía pipeline de transformers o TEI para puntuar entradas de usuario antes de publicarlas, con umbrales configurables según el contexto de la aplicación.
- Auditoría y análisis retrospectivo de contenido: procesamiento por lotes de grandes volúmenes de comentarios para identificar tendencias de toxicidad por idioma, comunidad o periodo temporal.

## Benchmarks y rendimiento

Resultados publicados por EmpirioLabs AI el 2026-12-20, evaluando los cinco modelos sobre las mismas entradas. F1 con umbral 0,5 para la puntuación de toxicidad. AUROC mide la probabilidad de que un positivo se rankee por encima de un negativo, contando empates como medio.

| Modelo | AUROC medio inglés (etiquetas) | AUROC toxicidad inglés | F1 inglés | AUROC multilingüe | F1 multilingüe | AUROC hilos largos | F1 hilos largos |
|---|---:|---:|---:|---:|---:|---:|---:|
| Toxicity Guard | 98,86% (6) | 97,41% | 71,79% | 86,06% | 66,83% | 98,02% | 91,15% |
| Horizon Multilingual Base | 98,75% (6) | 97,15% | 61,31% | 86,14% | 44,22% | 81,75% | 0,00% |
| Unitary Unbiased RoBERTa | 98,43% (6) | 96,88% | 69,19% | 58,24% | 9,07% | 50,00% | 0,99% |
| Unitary Toxic BERT | 94,42% (5) | 92,32% | 51,86% | 62,86% | 14,69% | 50,00% | 0,00% |
| Unitary Multilingual XLM-R | 96,16% (1) | 96,16% | 65,52% | 68,84% | 35,83% | 50,00% | 0,00% |

AUROC por etiqueta en inglés:

| Etiqueta | Toxicity Guard | Horizon | Unitary RoBERTa | Unitary BERT | Unitary XLM-R |
|---|---:|---:|---:|---:|---:|
| `toxicity` | 97,41% | 97,15% | 96,88% | 92,32% | 96,16% |
| `severe_toxicity` | N/A | N/A | N/A | N/A | N/A |
| `obscene` | 99,49% | 99,49% | 99,41% | 96,94% | N/A |
| `threat` | 99,51% | 99,42% | 98,51% | 95,27% | N/A |
| `insult` | 98,13% | 97,98% | 97,87% | 93,19% | N/A |
| `identity_attack` | 98,93% | 98,83% | 98,56% | 94,38% | N/A |
| `sexual_explicit` | 99,67% | 99,63% | 99,36% | N/A | N/A |

Notas de la evaluación: en inglés se usaron 97.320 comentarios retenidos; Toxicity Guard marcó como tóxicos 536 de 68.271 comentarios sin votos de toxicidad (0,79%). En multilingüe se ponderan por igual 15 grupos lingüísticos, con 500 positivos y 500 negativos cada uno. En hilos largos se usaron 400 conversaciones emparejadas, la mitad con toxicidad tras el token 2.048; Toxicity Guard detectó el 87,50% de los finales tóxicos. Los modelos Unitary leen solo los primeros 512 tokens.

Consistencia de cuantización: sobre 512 entradas equilibradas, las siete decisiones coincidieron con PyTorch en el 100,00% de las entradas para ONNX FP32 y en el 98,24% para ONNX INT8.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en FP32 ONNX (1.230,7 MB de pesos) y unos 0,4 GB en INT8 ONNX (369,4 MB); en safetensors FP32 habría que sumar el overhead de transformers, del orden de 1,5-2 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para FP32; para INT8 basta con GPUs de gama baja o incluso CPU. Modelos como A100, H100, RTX 4090 o RTX 3090 son sobredimensionados para esta tarea, pero permiten alto throughput en procesamiento por lotes.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.), especialmente en INT8.
- Opciones de despliegue: transformers (pipeline de text-classification), ONNX Runtime, transformers.js, Text Embeddings Inference (TEI) y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 multilingüe | AUROC hilos largos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Toxicity Guard | 307,5 M | 8.192 tokens | 66,83% | 98,02% | Apache 2.0 | Hugging Face, ONNX, transformers.js |
| Horizon Multilingual Base | No disponible | No disponible (lee hilo completo) | 44,22% | 81,75% | No disponible | Hugging Face |
| Unitary Unbiased RoBERTa | No disponible | 512 tokens | 9,07% | 50,00% | No disponible | Hugging Face |
| Unitary Toxic BERT | No disponible | 512 tokens | 14,69% | 50,00% | No disponible | Hugging Face |
| Unitary Multilingual XLM-R | No disponible | 512 tokens | 35,83% | 50,00% | No disponible | Hugging Face |

Toxicity Guard destaca en F1 multilingüe (66,83% frente a 44,22% del siguiente mejor) y en detección de toxicidad en hilos largos (91,15% de F1 frente a 0,99% del mejor modelo Unitary). En inglés los modelos están muy igualados en AUROC, pero Toxicity Guard mantiene ventaja en F1 y en cobertura de etiquetas (seis etiquetas evaluadas frente a una o cinco en los Unitary).

## Limitaciones y advertencias

- Las puntuaciones pueden variar según el idioma y la comunidad; es necesario calibrar umbrales sobre ejemplos representativos antes de producción.
- Riesgo de falsos positivos en citas de abuso, sarcasmo y términos de identidad.
- Las amenazas indirectas pueden pasar desapercibidas.
- La etiqueta `severe_toxicity` no tiene ejemplos positivos en el conjunto de evaluación (ningún comentario alcanzó el umbral de anotadores), por lo que su rendimiento real no está validado.
- Para conversaciones más largas que 8.192 tokens, la model card recomienda dividirlas en secciones solapadas antes de puntuarlas.
- Las decisiones consecuentes deben revisarse por una persona; el modelo está pensado como apoyo a la moderación, no como sustituto de la revisión humana.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de los términos de la licencia y del NOTICE.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/empiriolabsai/toxicity-guard
- Web de EmpirioLabs AI: https://empiriolabs.ai
- Plataforma: https://platform.empiriolabs.ai
- Documentación: https://docs.empiriolabs.ai
- Discord: https://discord.gg/bM52azW4ZD
- Repositorio de modelos: https://huggingface.co/empiriolabsai
- Licencia: https://huggingface.co/empiriolabsai/toxicity-guard/blob/main/LICENSE
- NOTICE: https://huggingface.co/empiriolabsai/toxicity-guard/blob/main/NOTICE
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Horizon Multilingual Base: https://huggingface.co/Horizon-Labs/multilingual-toxicity-base
- Unitary Unbiased RoBERTa: https://huggingface.co/unitary/unbiased-toxic-roberta
- Unitary Toxic BERT: https://huggingface.co/unitary/toxic-bert
- Unitary Multilingual XLM-R: https://huggingface.co/unitary/multilingual-toxic-xlm-roberta

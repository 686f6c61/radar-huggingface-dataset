# mradermacher/Hemmingway-1-Unlocked-bf16-GGUF

## Resumen

Hemmingway-1-Unlocked-bf16-GGUF es la colección de cuantizaciones estáticas en formato GGUF del modelo Hemmingway-1-Unlocked-bf16, publicada por mradermacher el 25 de diciembre de 2026. El modelo original, obra de prithivMLmods, es un merge de tipo "abliterated" y "uncensored" orientado a chat, escritura creativa y roleplay, con etiquetas que apuntan a una base de la familia Qwen 3.8 y a soporte de predicción multi-token (MTP). El repositorio ocupa 191,1 GB e incluye once cuantizaciones distintas, desde Q2_K (11,4 GB) hasta Q8_0 (29,2 GB).

Con 27.320.697.856 parámetros en los pesos completos (unos 27,3 mil millones), el modelo se sitúa en la categoría de 27B, un tamaño que en cuantización Q4_K_M (17,1 GB) puede ejecutarse en GPUs de consumo de gama alta con 24 GB de VRAM. Su relevancia práctica radica en que permite desplegar localmente un modelo de escritura creativa y roleplay sin filtros de contenido mediante llama.cpp, Ollama o cualquier runtime compatible con GGUF.

La licencia CC-BY-NC-4.0 restringe el uso comercial, por lo que el modelo está pensado para investigación, experimentación personal y prototipado no comercial. La model card no proporciona detalles sobre contexto, datos de entrenamiento ni benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.8 según etiquetas; merge con MTP) |
| Parámetros totales | 27.320.697.856 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-NC-4.0 |
| Formato de pesos | GGUF (cuantizado desde safetensors bf16 del modelo base) |

## Arquitectura y entrenamiento

La model card del repositorio de cuantizaciones no detalla la arquitectura ni el proceso de entrenamiento. Las etiquetas del Hub indican que el modelo base es un merge derivado de la familia Qwen 3.8, con soporte de "multi-token-prediction" (MTP) y "mtp-repacking", y que ha sido sometido a un proceso de "abliteration" (eliminación de direcciones de rechazo en los pesos) para producir una variante "uncensored/decensored/unlocked". No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La cuantización la realiza mradermacher con su pipeline habitual (quantize_version 2, output_tensor_quantised 1, convert_type hf). El repositorio ofrece únicamente cuantizaciones estáticas; las cuantizaciones ponderadas con imatrix están en un repositorio separado (i1-GGUF).

## Capacidades

- Generación de texto conversacional en inglés, orientada a chat, escritura creativa y roleplay.
- Modo "uncensored/abliterated": los pesos han sido modificados para reducir los rechazos, lo que permite generar contenido que modelos alineados rechazarían.
- Predicción multi-token (MTP): la etiqueta sugiere soporte de decodificación especulativa a nivel de modelo, aunque la model card no documenta cómo activarla.
- Compatible con endpoints y text-generation-inference según las etiquetas del Hub.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés según el campo `language` de la model card.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Escritura creativa asistida: el modelo está entrenado y orientado a narrativa y prosa; con 27B parámetros en Q6_K (22,6 GB) ofrece calidad cercana a bf16 para generar relatos, diálogos y borradores de ficción.
- Roleplay y personajes interactivos: la combinación de etiquetas "roleplay" y "abliterated" lo hace adecuado para simulaciones de personajes sin restricciones temáticas, ejecutándose localmente con Ollama o llama.cpp.
- Generación de contenido de ficción adulta o sensible: al estar abliterated, puede abordar temas que los modelos alineados rechazan; útil para investigación sobre alineación y estudios de seguridad.
- Evaluación de técnicas de abliteration: como caso de estudio para investigadores que comparan el comportamiento de un modelo mergeado y abliterated frente a su base alineada.
- Prototipado de asistentes conversacionales en inglés: con 27B parámetros y cuantización Q4_K_M (17,1 GB) cabe en una RTX 4090 para desarrollo local de chatbots.
- Experimentos de decodificación especulativa: las etiquetas MTP permiten explorar técnicas de aceleración de inferencia si el runtime lo soporta.
- Generación de texto por lotes en un servidor con A100/H100: la cuantización Q8_0 (29,2 GB) permite servir el modelo con calidad casi completa en GPUs de 40 GB o más.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 11,4 GB (Q2_K) y 29,2 GB (Q8_0); para calidad razonable, Q4_K_M requiere unos 17,1 GB y Q6_K unos 22,6 GB, más el margen para el contexto KV cache.
- GPU recomendadas: A100 40 GB o H100 para Q8_0; RTX 4090 (24 GB) para Q4_K_M o Q5_K_M; GPUs de 16 GB pueden ejecutar Q3_K_M o IQ4_XS con contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) hasta Q6_K con contexto moderado; en GPUs de 16 GB, hasta IQ4_XS o Q3_K_L.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference y cualquier runtime compatible con GGUF; el modelo también es utilizable en formato Transformers desde el repositorio base.
- Latencia y throughput estimados: no disponibles; dependen del runtime, la cuantización y la GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hemmingway-1-Unlocked-bf16-GGUF | 27,3B | no disponible | CC-BY-NC-4.0 | GGUF en HF |
| prithivMLmods/Hemmingway-1-Unlocked-bf16 (base) | 27,3B | no disponible | CC-BY-NC-4.0 | safetensors bf16 en HF |
| Familia Qwen 3.8 (modelo base referenciado) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo ni de modelos alternativos de características equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohibido el uso comercial sin autorización; revisar los términos antes de integrarlo en productos.
- Modelo abliterated: la eliminación de las direcciones de rechazo puede degradar la coherencia en tareas de razonamiento y aumentar la probabilidad de generar contenido dañino o inapropiado sin aviso.
- Riesgo de alucinación: sin benchmarks ni datos de entrenamiento publicados, no hay evidencia de fiabilidad factual; no apto para tareas de precisión sin verificación humana.
- Soporte solo en inglés; el rendimiento en castellano no está garantizado.
- Longitud de contexto no documentada: en cuantizaciones pequeñas (Q2_K, Q3_K_S) la calidad se degrada notablemente; la model card recomienda Q4_K_S, Q4_K_M o Q8_0.
- El repositorio pesa 191,1 GB; descargar solo el archivo de cuantización deseado.
- Modelo creado en diciembre de 2026 con 820 descargas y 0 likes; sin validación comunitaria extensa.
- Las etiquetas MTP no están documentadas en la model card; verificar el soporte real en el runtime antes de depender de ellas.

## Enlaces

- Hugging Face (cuantizaciones GGUF): https://huggingface.co/mradermacher/Hemmingway-1-Unlocked-bf16-GGUF
- Modelo base: https://huggingface.co/prithivMLmods/Hemmingway-1-Unlocked-bf16
- Cuantizaciones ponderadas i1-GGUF: https://huggingface.co/mradermacher/Hemmingway-1-Unlocked-bf16-i1-GGUF
- Página de resumen del autor: https://hf.tst.eu/model#Hemmingway-1-Unlocked-bf16-GGUF
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

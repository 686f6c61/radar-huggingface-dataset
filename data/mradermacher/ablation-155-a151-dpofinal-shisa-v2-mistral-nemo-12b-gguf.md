# mradermacher/ablation-155-a151.dpofinal-shisa-v2-mistral-nemo-12b-GGUF

## Resumen

Este repositorio contiene cuantizaciones GGUF estáticas del modelo `ablation-155-a151.dpofinal-shisa-v2-mistral-nemo-12b`, publicado originalmente por shisa-ai. Se trata de un ajuste fino (fine-tuning) sobre Mistral Nemo 12B, un transformer decoder-only de 12.247.782.400 parámetros (aproximadamente 12,2 mil millones), orientado a conversación y generado mediante `transformers` con `generated_from_trainer`. El trabajo de cuantización lo realiza mradermacher, un conocido publicador de quants en Hugging Face.

El nombre del modelo revela que forma parte de una ablación (ablation-155-a151) dentro de una campaña de experimentos de shisa-ai sobre Shisa v2, con una etapa de DPO final (dpofinal). Esto sugiere un modelo entrenado con ajuste supervisado seguido de optimización por preferencias directas (DPO), aunque la model card no aporta detalles sobre el dataset ni el proceso exacto. El idioma declarado es únicamente inglés (en).

La relevancia práctica de este repositorio es que ofrece el modelo en múltiples niveles de cuantización GGUF (desde Q2_K hasta Q8_0), lo que permite ejecutarlo en hardware de consumo con llama.cpp u Ollama, algo imposible con los pesos completos en precisión nativa. El repo tiene 54 descargas y 1 like en el momento de la consulta, lo que indica un uso muy limitado y un modelo de nicho orientado a experimentación más que a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Mistral Nemo 12B) |
| Parametros totales | 12.247.782.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Mistral Nemo soporta hasta 128.000 tokens, dato no confirmado para este fine-tuning) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo base original se distribuye presumiblemente en safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral Nemo 12B: un transformer decoder-only con atención por ventanas deslizantes y atención global combinadas, diseñado por Mistral AI y NVIDIA. El modelo de este repositorio es un fine-tuning de shisa-ai sobre dicha base, identificado como una ablación dentro de la serie Shisa v2, con una etapa final de DPO (optimización por preferencias directas). El nombre `dpofinal` indica que el checkpoint publicado corresponde al estado tras el entrenamiento con DPO, lo que típicamente alinea el modelo hacia respuestas preferidas por anotadores humanos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la mezcla de datos o los hiperparámetros utilizados. Tampoco se documentan innovaciones técnicas específicas más allá de las inherentes a la arquitectura Mistral Nemo. El autor de las cuantizaciones (mradermacher) indica que no se han generado quants ponderados/imatrix para este modelo en el momento de la publicación, solo quants estáticos.

## Capacidades

- Generación de texto conversacional en inglés, con formato de chat multi-turno (tag `conversational`).
- Razonamiento general y respuesta a instrucciones, derivado del ajuste supervisado y la etapa DPO.
- Generación de código y matemáticas: capacidad heredada de Mistral Nemo 12B, aunque no se documenta específicamente para este fine-tuning.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado para este modelo.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Experimentación con cuantizaciones GGUF: el repositorio permite comparar la degradación de calidad entre Q2_K, Q4_K_M, Q6_K y Q8_0 sobre un mismo fine-tuning, útil para investigar el impacto de la cuantización en modelos de 12B.
- Despliegue local en hardware de consumo: con Q4_K_M (7,6 GB) el modelo cabe en GPUs de 8-12 GB de VRAM y permite ejecutar un asistente conversacional en inglés sin conexión.
- Evaluación de técnicas de alineación (DPO): al ser un checkpoint `dpofinal` de una ablación, sirve para estudiar el efecto de DPO frente a otros checkpoints de la misma serie Shisa v2.
- Prototipado de chatbots en inglés: la ventana de contexto del modelo base (hasta 128.000 tokens, no confirmada aquí) permitiría conversaciones con historial largo, aunque la cuantización Q2_K podría degradar la coherencia en contextos extensos.
- Fine-tuning posterior sobre GGUF: mediante técnicas como LoRA sobre quants (por ejemplo con llama.cpp), se puede adaptar el modelo a dominios específicos partiendo de una base ya cuantizada.
- Investigación de reproducibilidad: al estar el modelo base y las cuantizaciones públicamente enlazados, permite reproducir experimentos de cuantización estática con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~4,9 GB; Q3_K_M ~6,2 GB; Q4_K_S ~7,2 GB; Q4_K_M ~7,6 GB; Q5_K_M ~8,8 GB; Q6_K ~10,2 GB; Q8_0 ~13,1 GB (tamaños de archivo del repositorio; la VRAM real requiere margen adicional para el contexto KV cache).
- GPU recomendadas: RTX 3060 12 GB o RTX 4070 para Q4_K_M/Q5_K_M; RTX 4090 24 GB para Q8_0 con contexto amplio; A100/H100 para despliegues concurrentes o contexto máximo.
- Cabe en GPU de consumo: sí, desde Q2_K en GPUs de 6-8 GB, y Q4_K_M en 8-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa para este formato, por lo que requerirían los pesos safetensors originales.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ablation-155-a151.dpofinal-shisa-v2-mistral-nemo-12b (este) | 12,2 B | no disponible | no disponible | GGUF | Fine-tuning DPO de nicho, solo inglés |
| Mistral Nemo 12B (base) | 12,2 B | 128.000 tokens | Apache 2.0 (según Mistral) | safetensors, GGUF | Modelo base original, multilingüe |
| Mistral 7B Instruct | 7,2 B | 32.000 tokens | Apache 2.0 | safetensors, GGUF | Menor tamaño, menor capacidad |
| Qwen2.5 14B Instruct | 14,7 B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Alternativa de tamaño similar con mejor soporte multilingüe |

La comparación con Mistral Nemo base es la más directa, ya que este modelo deriva de él; las diferencias principales son el ajuste DPO de shisa-ai y la disponibilidad exclusiva en GGUF en este repositorio.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; hay que consultar la model card del modelo base de shisa-ai antes de usarlo en producción.
- Idioma limitado al inglés: no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- Riesgo de alucinación inherente a los modelos de 12B, especialmente en cuantizaciones agresivas como Q2_K o Q3_K_S.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) degradan notablemente la calidad; el autor recomienda Q4_K_S o Q4_K_M para uso general.
- No hay quants ponderados/imatrix disponibles, que suelen ofrecer mejor relación calidad/tamaño que los estáticos.
- Es un checkpoint de ablación experimental, no un modelo pulido para producción; su nombre indica que forma parte de una campaña de investigación interna de shisa-ai.
- No se documentan sesgos específicos, pero al entrenarse presumiblemente con datos en inglés, heredará los sesgos de dichos datos.
- El contexto máximo efectivo no está confirmado para este fine-tuning; asumir 128.000 tokens sin verificación puede provocar fallos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ablation-155-a151.dpofinal-shisa-v2-mistral-nemo-12b-GGUF
- Modelo base: https://huggingface.co/shisa-ai/ablation-155-a151.dpofinal-shisa-v2-mistral-nemo-12b
- Página de descargas del autor: https://hf.tst.eu/model#ablation-155-a151.dpofinal-shisa-v2-mistral-nemo-12b-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/

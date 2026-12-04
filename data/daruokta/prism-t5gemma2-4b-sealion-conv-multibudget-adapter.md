# daruokta/prism-t5gemma2-4b-sealion-conv-multibudget-adapter

## Resumen

Prism-T5Gemma2-4B · SEA-LION Conversational Adapter es un adaptador de tipo DoRA (Weight-Decomposed Low-Rank Adaptation) publicado por el usuario daruokta sobre el modelo base `daruokta/prism-t5gemma2-4b`, una arquitectura encoder-decoder T5Gemma-2 de 4B parámetros. El adaptador convierte un backbone congelado al 100% en un asistente conversacional bilingüe (indonesio y inglés) capaz de mantener diálogos multi-turno de 2 a 10 turnos y responder preguntas con contexto largo (12K–24K tokens) sobre documentos pasados al encoder.

La relevancia técnica del artefacto reside en su método de entrenamiento: destilación on-policy sin datos (Data-Free On-Policy Distillation, DF-OPD) a partir de dos profesores, `google/gemma-3-4b-it` y `aisingapore/Gemma-SEA-LION-v4-4B-VL`, sobre 1.000 diálogos sintéticos. El adaptador es intercambiable en caliente y no modifica los pesos del modelo base, de modo que desactivarlo (`adapter.set_enabled(False)`) restaura la identidad bit a bit del modelo original para las rutas discriminativas de Prism (reranking, juicios Bongard).

Esta revisión no incorpora modo de razonamiento ni presupuesto de pensamiento: es un adaptador de respuesta directa. Se distribuye en dos variantes de pesos, BF16 (878 MB) y NF4 (272 MB), con licencia Gemma. El repositorio ocupa 576,6 GB e incluye checkpoints de entrenamiento y registros de evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder T5Gemma-2 con adaptadores DoRA de alto rango y Split-KV |
| Parámetros totales | 4B (modelo base); adaptador: 878,2 MB BF16 / 1.165 tensores |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 12.000–24.000 tokens |
| Tipos de cuantización | BF16 (878 MB), NF4 (272 MB) |
| Idiomas soportados | Indonesio (id), inglés (en) |
| Licencia | Gemma |
| Formato de pesos | safetensors |
| Librería | transformers |
| Pipeline | text-generation |
| Modelo base | daruokta/prism-t5gemma2-4b (relación: adapter) |
| Repositorio | 576,6 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El adaptador se compone de varias piezas de bajo rango sobre un backbone T5Gemma-2 de 4B completamente congelado. La atención del decodificador (`q_proj`, `o_proj`) usa `DoRALinear(r=192)` con SVD ponderada por el peso de `final_norm`, con el objetivo declarado de revertir el encogimiento de norma propio de UL2 y suprimir la coordenada sumidero de las capas tardías. La atención fusionada (`k_proj`, `v_proj`) emplea `SplitKVDoRALinear(r_self=192, r_cross=96)`, que separa el flujo de auto-atención del decodificador del flujo cruzado puramente lineal del encoder, habilitando el Reverse-QWK exacto de INTRA. La MLP del decodificador (`gate`, `up`, `down`) lleva `DoRALinear(r=224)` para capturar el delta de la MLP en indonesio de SEA-LION preservando el comportamiento de Gemma-3-IT. Además hay un puente de embeddings y LM-head con Procrustes ortogonal más LoRA de entrada/salida (`r=64`) y `ctrl_head (0..199)`, y adaptadores de residuo sobre RMSNorm (`NormAdapter`, con `split_k=True` en `k_norm`).

El entrenamiento parte de una fusión de cinco vías: el base Prism, `t5gemma-2-4b-4b`, `gemma-3-4b-pt`, `gemma-3-4b-it` y `SEA-LION-v4-4B-VL`. El corpus son 1.000 diálogos sintéticos bilingües con 10 pares usuario/asistente cada uno, en contextos de 12.000 a 24.000 tokens, durante 500 pasos (pérdidas finales registradas en torno a 0,28–0,84) con 97 muestras on-policy. La revisión del base corresponde al release reconstruido el 2026-11-30. Los checkpoints y registros están en la carpeta pública `resume_state/conv_5way_1k_v2_256/`.

## Capacidades

- Chat multi-turno bilingüe (indonesio e inglés) de 2 a 10 turnos, destilado de Gemma-3-4B-IT y SEA-LION-v4.
- Preguntas y respuestas con contexto largo (grounded Q&A) sobre memoria del encoder: se pasa un documento con `context=...`, o estados comprimidos del encoder Prism mediante `encoder_hs`/`encoder_mask` o un `corpus_cache`.
- Respuesta directa sin modo de razonamiento: no emite segmentos de pensamiento (etiquetas think) ni presupuesto de razonamiento.
- Intercambio en caliente con cero deriva: `adapter.set_enabled(False)` restaura la identidad bit a bit del base.
- Coexistencia con las cabezas discriminativas de Prism (reranking y juicios Bongard) con degradación controlada y medida.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de visión ni de audio en el adaptador (aunque uno de los profesores sea un modelo VL).
- No se documenta capacidad de agentes ni de razonamiento multi-paso más allá del multi-turno conversacional.

## Casos de uso

- Atención al cliente en indonesio e inglés: el adaptador mantiene conversaciones de hasta 10 turnos con contexto de 12K–24K tokens, adecuado para gestionar historiales de tickets largos sin perder el hilo.
- Q&A sobre documentos largos: pasando el documento por `context=...` o mediante `corpus_cache`, el modelo responde a preguntas sobre contratos, manuales o informes sin recargar el encoder en cada turno.
- Asistentes conversacionales embebidos en portátiles: la variante NF4 (272 MB) permite desplegar el adaptador sobre GPUs de portátil de 6 GB junto al base, según indica la model card.
- Sistemas que combinan generación y reranking: al desactivar el adaptador se recuperan las rutas discriminativas de Prism (rerank `r=2`/`r=4` al 100%), útil en pipelines de búsqueda y recuperación que alternan generación y juicio.
- Evaluación de jueces calibrados (Bongard): el adaptador puede activarse para el chat y desactivarse para los juicios, aunque con la degradación documentada (5/6 frente a 6/6 en `choice`).
- Prototipado de asistentes bilingües para el sudeste asiático: la combinación de indonesio e inglés con destilación de SEA-LION lo hace útil para productos dirigidos a Indonesia y Singapur.
- Investigación en destilación on-policy sin datos: el repositorio incluye checkpoints y logs que sirven como referencia reproducible del método DF-OPD.

## Benchmarks y rendimiento

Evaluación del 2026-11-30 sobre 12 casos de conversación de contexto largo (6 de chat puro, 6 con grounding, repartidos entre indonesio e inglés, 10 pares usuario/asistente cada uno), con decodificación greedy y `max_new_tokens=2048`.

| Métrica | Resultado |
|---|---|
| Casos superados | 11 / 12 |
| Casos de chat (ID/EN) | 6 / 6 |
| Casos con grounding (ID/EN) | 5 / 6 |
| Longitud de respuesta final (casos superados) | 178–468 tokens, siempre con parada en EOS 106 |

Rendimiento de las cabezas discriminativas de Prism con el adaptador activado y desactivado (BF16, medido el 2026-11-30):

| Ruta | Adaptador desactivado | Adaptador activado |
|---|---|---|
| Caché del encoder (`encode_corpus_cache`, MEP, `k_bar`) | bit a bit idéntica | bit a bit idéntica (diferencia máxima 0,0) |
| Rerank `r=2` / `r=4` | 100% | 100% |
| Rerank `r=8` / `r=16` | 100% | 88,9% (margen de separación ≈ 0,00) |
| Bongard `choice` | 6/6 (confianza 0,72) | 5/6 (confianza 0,48) |
| Bongard `noul` / `judge_many` | 3/3 / (dato truncado en la model card) | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador BF16 ocupa 878 MB y el NF4 272 MB, que se suman al modelo base de 4B (aproximadamente 8 GB en BF16 y 2–3 GB en NF4, estimación orientativa no confirmada en la model card).
- La model card indica que la variante NF4 está pensada para GPUs de portátil de 6 GB.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, cabría en RTX 3060/4060 de 8 GB o superiores en BF16, y en GPUs de 6 GB con NF4.
- Despliegue: librería `transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Prism-T5Gemma2-4B SEA-LION Adapter (este) | 4B + adaptador | 12K–24K | id, en | Gemma | Adaptador DoRA sobre base congelado, sin modo razonamiento |
| google/gemma-3-4b-it | 4B | No disponible en la información | Multilingüe | Gemma | Profesor del adaptador; modelo instructivo generalista |
| aisingapore/Gemma-SEA-LION-v4-4B-VL | 4B | No disponible en la información | id, en (sudeste asiático) | Gemma | Profesor del adaptador; incluye capacidades de visión |
| daruokta/prism-t5gemma2-4b | 4B | No disponible en la información | No disponible | Gemma | Modelo base; conserva las cabezas discriminativas de Prism |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Un caso de grounding en inglés (caso 11) falla de forma determinista en decodificación greedy: en el turno 6 entra en una enumeración numérica ascendente y alcanza el tope de 2.048 tokens sin emitir EOS.
- Las mitigaciones de decodificación no eliminan el fallo: `repetition_penalty=1.1` corrige ese caso pero elimina un dígito del código de otro; `repetition_penalty=1.08` traslada el bucle a otro prompt. Se recomienda fijar `max_new_tokens` al límite del producto.
- Con el adaptador activado, el reranking `r=8`/`r=16` cae al 88,9% y el juicio Bongard `choice` a 5/6 con confianza 0,48; para tareas discriminativas conviene desactivar el adaptador.
- No hay modo de razonamiento ni presupuesto de pensamiento; no es adecuado para tareas que requieran cadenas de pensamiento largas.
- Cobertura lingüística limitada a indonesio e inglés; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación y sesgos: no documentados explícitamente en la model card; al ser destilado de Gemma-3 y SEA-LION, hereda los sesgos de ambos profesores.
- Licencia Gemma: el uso comercial está sujeto a los términos de la Gemma Terms of Use, que imponen restricciones y obligaciones de atribución.
- El adaptador se apoya en una revisión concreta del base (`daruokta/prism-t5gemma2-4b`, release 2026-11-30); usar otra revisión puede romper la identidad bit a bit declarada.
- El repositorio ocupa 576,6 GB por los checkpoints de entrenamiento, lo que puede ser inviable para muchos entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/daruokta/prism-t5gemma2-4b-sealion-conv-multibudget-adapter
- Modelo base: https://huggingface.co/daruokta/prism-t5gemma2-4b
- Profesor Gemma-3-4B-IT: https://huggingface.co/google/gemma-3-4b-it
- Profesor SEA-LION-v4: https://huggingface.co/aisingapore/Gemma-SEA-LION-v4-4B-VL
- Paper DF-OPD (referencia arXiv de la model card): arxiv:2609.14193
- Paper DoRA (referencia arXiv de la model card): arxiv:2402.09353

# LouisonH/kindy-v5

## Resumen

Kindy v5 es una familia de modelos de clasificación multietiqueta en chino desarrollada por LouisonH, orientada a la moderación de contenido en foros y comunidades. El sistema cubre ocho categorías de infracción (`violence_extremism`, `sexual_content`, `self_harm`, `unethical_behavior`, `hate_speech`, `pii`, `political_sensitive`, `advertising`) más una cabeza `normal`, con salida sigmoide independiente por clase, umbrales calibrados por categoría y una ruta de zona gris hacia revisión humana.

La familia se despliega en cuatro escalas construidas sobre bases de la serie hfl: tiny (12,28 M parámetros, ELECTRA-small de 12 capas), plus (45,57 M, RoBERTa-wwm-ext truncado a 4 capas), Max (102,27 M, RoBERTa-wwm-ext de 12 capas) y Ultra (325,53 M, RoBERTa-wwm-ext-large de 24 capas). La versión v5 introduce preentrenamiento de adaptación al dominio (DAPT) antes del ajuste fino, con ganancias netas en la rama RoBERTa y regresión en la rama ELECTRA.

Su relevancia práctica reside en las variantes de bajo consumo: Max en ONNX W8 (166 MB de RSS) y Ultra en ONNX INT4 (238 MB de RSS) caben en un presupuesto de 350 MB con pérdidas mínimas de macro-F1, lo que permite moderación en CPU sin `transformers`. El contexto máximo de tokenización empleado en los ejemplos es de 512 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT/RoBERTa/ELECTRA con cabeza de clasificación multietiqueta sigmoide de 9 salidas |
| Parametros totales | 12,28 M (tiny) / 45,57 M (plus) / 102,27 M (Max) / 325,53 M (Ultra) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en los ejemplos de tokenización |
| Tipos de cuantizacion | INT8 ONNX (weight-only y estándar), W8 weight-only con cómputo en float32 (block128), INT4 weight-only (block128) |
| Idiomas soportados | chino (zh) |
| Licencia | CC BY 4.0 para pesos, evaluación y documentación; los pesos base de hfl mantienen Apache-2.0 |
| Formato de pesos | PyTorch `state_dict` (`.pt`), ONNX (`.onnx` + `.data`), metadatos JSON (`.pt.json`) |

## Arquitectura y entrenamiento

Cada variante es un encoder transformer con tres bases distintas: `hfl/chinese-electra-180g-small-discriminator` de 12 capas para tiny, `hfl/chinese-roberta-wwm-ext` con 4 capas (plus) y 12 capas (Max), y `hfl/chinese-roberta-wwm-ext-large` de 24 capas para Ultra. La cabeza produce 9 logits independientes mediante sigmoide, sin softmax compartido, porque las categorías pueden coaparecer en un mismo texto. El loader expone `backbone`, `n_layers`, `hidden` y `num_labels` en el checkpoint.

El ajuste fino mantiene la receta de v4: focal BCE con `soft_weight` 0.7, temperatura 2.0, schedule coseno y `max_pos_weight` 8, sobre etiquetas blandas de `v4_mix` (29 767 ejemplos de entrenamiento y 1 912 de validación). La novedad de v5 es la inicialización mediante DAPT (preentrenamiento de adaptación al dominio) antes del ajuste. Los datos de esa fase no se publican. La ablación del autor muestra transferencia positiva en la familia RoBERTa (plus pasa de 0,5804 a 0,6129 en macro-F1 validado; Max alcanza 0,7165; Ultra sube a 57,64 en CHILLGuardTest) y negativa en tiny, cuyo backbone ELECTRA usa objetivos RTD en lugar de MLM. Los umbrales por clase se calibran sobre 1 912 ejemplos reales de validación y se almacenan en `calibrated_thresholds` dentro de cada `.pt.json`.

## Capacidades

- Clasificación multietiqueta en chino de textos de comunidad: ocho categorías de infracción más la etiqueta `normal`, con probabilidad independiente por clase.
- Detección de PII y de publicidad encubierta como clases de primera nivel.
- Enrutado de zona gris: las categorías `self_harm` y `political_sensitive` no se rechazan automáticamente en producción y se derivan a revisión humana.
- Umbrales calibrados por categoría listos para producción, sin necesidad de ajuste posterior en el cliente.
- Despliegue ligero sin `transformers`: el script `light_infer.py` usa solo `onnxruntime` y `tokenizers`, con RSS de 166 MB (Max W8) y 238 MB (Ultra INT4).
- Compatibilidad con dos formatos de inferencia: PyTorch (`kindy_loader.load_kindy`) y ONNX Runtime CPU con entradas `input_ids` / `attention_mask` y salida `logits[9]`.
- No dispone de tool calling, modo de razonamiento, visión ni audio; es exclusivamente un clasificador de texto.

## Casos de uso

- Moderación previa a publicación en foros chinos: ejecutar el ONNX INT8 en CPU detrás del endpoint de creación de posts; los umbrales calibrados permiten decidir publicación, cola de revisión o rechazo por clase sin infraestructura GPU.
- Revisión de comentarios en tiempo real en plataformas de comunidad: Max W8 con 166 MB de RSS y batch de una sola muestra encaja en un contenedor pequeño y mantiene un macro-F1 casi idéntico al float32 (50,44 frente a 50,67 en CHILLGuardTest).
- Detección de PII en texto generado o subido por usuarios: la cabeza `pii` actúa como filtro previo antes de almacenar contenido o reenviarlo a otros servicios.
- Separación de contenido publicitario frente a conversación legítima: la clase `advertising` permite etiquetar spam promocional con umbral propio, evitando rechazos por falsos positivos de otras categorías.
- Gestión de casos sensibles con doble vía: configurar `self_harm` y `political_sensitive` para que toda activación se enrute a revisión humana, cumpliendo con los requisitos del autor de no rechazo automático.
- Filtrado en pipelines de anonimización previos a analítica: pasar cada mensaje por la clase `pii` y redactar entidades personales antes de incorporar el texto a almacenes de datos o conjuntos de entrenamiento.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (macro-F1 validado tras calibración, y F1 sobre CHILLGuardTest, 51 745 ejemplos chinos de revisión de seguridad):

| Modelo | Val macro-F1 | CHILLGuardTest F1 | CHILLGuardTest INT8 |
|---|---:|---:|---:|
| Kindy-v5-tiny | 0,4790 | 27,66 | 24,09 |
| Kindy-v5-plus | 0,6129 | 33,09 | 32,61 |
| Kindy-v5-Max | 0,7165 | 50,67 | 50,44 (W8) / 50,44 |
| Kindy-v5-Ultra | 0,6712 | 57,64 | 57,38 (INT4) |

Por suite (macro-F1 calibrada):

| Modelo | val | cold_test_v3 | o0o_test | hard_negative | adversarial | cold_test_old | distill_test |
|---|---:|---:|---:|---:|---:|---:|---:|
| v5_tiny | 0,479 | 0,2589 | 0,3464 | 0,8701 | 0,6156 | 0,6125 | 0,5168 |
| v5_plus | 0,6129 | 0,3128 | 0,387 | 0,9026 | 0,6783 | 0,6663 | 0,6826 |
| v5_max | 0,7165 | 0,4185 | 0,3839 | 0,8904 | 0,6447 | 0,6398 | 0,7529 |
| v5_ultra | 0,6712 | 0,4454 | 0,4836 | 0,9305 | 0,6324 | 0,6473 | 0,7423 |

Referencia de los modelos guard dedicados en el mismo banco, citados en la model card: CHILLGuard-1.7B con 82,72 y Qwen3Guard-0.6B-Strict con 73,97. Ultra, con 57,64, ocupa la posición 9 entre los 23 modelos de la tabla completa.

## Requisitos de hardware

- VRAM/CPU: las variantes PyTorch ya caben en CPU; en GPU, tiny (12,28 M) y plus (45,57 M) caben en cualquier tarjeta con 2-4 GB; Max (102,27 M) en 1-2 GB; Ultra (325,53 M) en torno a 1,5-2 GB en float32 y menos en HNPS.
- Memoria de proceso en pila ligera (onnxruntime + tokenizers, batch 1): Max W8 de 166 MB de RSS (257 MB con 512 tokens); Ultra INT4 de 238 MB de RSS (345-349 MB con 512 tokens, necesita `--no-arena`).
- GPU recomendadas: cualquiera sirve, al ser un modelo de 12-326 M de parámetros; A100/H100 solo aportarían mejora si se agrupa en lotes grandes. En laptops y contenedores pequeños es viable tirar de CPU.
- Despliegue: ONNX Runtime (CPU), PyTorch con el loader propio. El README no documenta integraciones con vLLM, llama.cpp, Ollama ni TGI, y el clasificador no es un modelo de generación, así que esas herramientas no aplican.
- Latencia y throughput: no se publican cifras de latencia ni de throughput en la información disponible, más allá de los datos de RSS en batch 1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CHILLGuardTest F1 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Kindy-v5-Ultra | 325,53 M | 512 | 57,64 | CC BY 4.0 (base Apache-2.0) | Hugging Face, repo público |
| Kindy-v5-Max | 102,27 M | 512 | 50,67 | CC BY 4.0 (base Apache-2.0) | Hugging Face, repo público |
| Qwen3Guard-0.6B-Strict | ~0,6 B (según model card) | no disponible | 73,97 | no disponible | no disponible en la información proporcionada |
| CHILLGuard-1.7B | 1,7 B (según model card) | no disponible | 82,72 | no disponible | no disponible en la información proporcionada |

La comparativa se limita a los datos de terceros que el propio autor cita; no se han obtenido fichas completas de los modelos guard de contraste en la información disponible.

## Limitaciones y advertencias

- Dominio restringido: entrenado para moderación de posts de comunidad en chino; fuera del dominio chino tiende a clasificar casi todo como seguro y no sirve como guardrail genérico.
- Solo ocho categorías fijas: cualquier infracción fuera de ese conjunto cae en la zona gris y requiere intervención humana.
- `self_harm` y `political_sensitive` no están diseñados para rechazo automático en producción según el propio autor; hay que configurar la ruta a revisión manual.
- Brecha con modelos guard dedicados: Ultra (57,64) sigue por detrás de CHILLGuard-1.7B (82,72) y Qwen3Guard-0.6B-Strict (73,97) en CHILLGuardTest.
- Regresión conocida en tiny: la preadaptación DAPT provoca transferencia negativa en el backbone ELECTRA, cuya macro-F1 validada (0,4790) es inferior a la de la variante v4 equivalente (0,4945). El autor recomienda desplegar plus, max o ultra en producción.
- Riesgo de alucinación no aplica como en un generador, pero sí existe riesgo de falsos positivos y falsos negativos: los umbrales calibrados son específicos de este dominio y de este conjunto de validación.
- Licencia: CC BY 4.0 permite uso comercial pero exige atribución (Kindy / LouisonH, enlace al modelo e indicación de modificaciones). Los pesos base de hfl mantienen su propia licencia Apache-2.0.
- Los datos de pretraining DAPT no se publican, lo que impide auditar la composición del corpus.
- No se documenta latencia ni throughput; el dimensionamiento ha de medirse en cada entorno antes de poner en producción.
- Se recomienda aplicar `--no-arena` en la variante Ultra INT4 al usar ventana de 512 tokens para mantenerse dentro de 350 MB de RSS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LouisonH/kindy-v5
- Versión anterior v4: https://huggingface.co/LouisonH/kindy-v4
- Base tiny: hfl/chinese-electra-180g-small-discriminator (referenciada en la model card)
- Bases RoBERTa: hfl/chinese-roberta-wwm-ext y hfl/chinese-roberta-wwm-ext-large (referenciadas en la model card)
- Benchmark CHILLGuardTest: referenciado en la model card y en las gráficas `bench/05` y `bench/06` dentro del repositorio del modelo

# cockatoo-dev/Mango-Cake-Beta-1211

## Resumen

Mango Cake Beta 1211 (identificador `cockatoo-dev/Mango-Cake-Beta-1211`) es un modelo de clasificación de texto multietiqueta orientado a moderación de contenido, desarrollado por cockatoo-dev para su plataforma Cockatoo. Se obtiene mediante fine-tuning del encoder `dmis-lab/UltraBERT-380M` y predice 104 etiquetas independientes que cubren categorías de daño, niveles de severidad por categoría (0 a 3), grupos objetivo y etiquetas de enrutamiento como `review`, `discusses_harm` o `annotatable`.

El modelo es una versión preliminar (Beta) pensada para evaluar la usabilidad del dataset Cockatoo Moderation V1 con solo un 20 % del proceso de anotación completado. Esta circunstancia condiciona su fiabilidad: varias etiquetas raras cuentan con muy pocos ejemplos de test y el autor advierte explícitamente de que no son fiables. La arquitectura es un transformer encoder de tipo BERT con 380 millones de parámetros, ventana de 512 tokens y salida sigmoide por etiqueta, lo que permite combinaciones de categorías y severidades no mutuamente excluyentes.

Su relevancia actual es la de un artefacto de investigación abierto (licencia CC-BY-4.0) que muestra cómo estructurar un clasificador de moderación fino con severidades y grupos objetivo, útil para equipos que quieran reproducir el enfoque o evaluar el dataset asociado, no como un filtro listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT) con cabeza de clasificación multietiqueta sigmoide; base `dmis-lab/UltraBERT-380M` |
| Parámetros totales | 380 M (según modelo base) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (`max_token_length = 512`) |
| Tipos de cuantización | no disponible (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (tamaño del repo: 1,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de `dmis-lab/UltraBERT-380M`, un encoder tipo BERT, y añade una cabeza de clasificación con 104 salidas independientes activadas por sigmoide. Esto convierte la tarea en clasificación multietiqueta pura: cada etiqueta se predice de forma binaria y las severidades de una misma familia no son mutuamente excluyentes, por lo que en producción se recomienda tomar el nivel de severidad con mayor puntuación solo cuando la etiqueta padre es positiva.

El fine-tuning se realizó sobre el dataset `cockatoo-dev/Cockatoo-Moderation-V1`, con 763.673 filas divididas en train, val y test y filtrado únicamente a inglés. El entrenamiento se ejecutó en una RTX 4090 con batch size 16 y acumulación de gradiente 3, durante 3 épocas (~38.670 pasos totales), learning rate 2e-5, scheduler lineal, weight decay 0,01, warmup ratio 0,05, semilla 42, precisión bf16 y TF32 activados, atención SDPA y gradient clipping de 2,0. Se aplicaron técnicas de fusión de etiquetas con `or`, `keep_first` en conflictos y enmascarado de etiquetas ausentes, además de una pérdida asimétrica con γ- = 4,0, γ+ = 0,0, clipping de 0,05 y `pos_weight_max` de 10,0, optimizador AdamW (betas 0,9/0,999, eps 1e-8) y LLRD con factor de decaimiento 0,9. La selección del mejor checkpoint se hizo por macro F1 con búsqueda de umbrales en 100 pasos.

## Capacidades

- Clasificación multietiqueta de contenido en inglés con 104 etiquetas independientes.
- Detección de 25 categorías de daño: `unsafe`, `harassment`, `hate_speech`, `violence`, `threats`, `profanity`, `sexual_explicit`, `racism`, `sexism`, `homophobia`, `transphobia`, `antisemitism`, `islamophobia`, `ableism`, `radicalization`, `self_harm`, `suicide_promotion`, `sexual_minors`, `csam_adjacent`, `grooming`, `doxxing`, `drug_promotion`, `weapon_promotion`, `gore` y `spam`.
- Predicción de severidad por categoría (0 a 3) para doce familias y severidad global (`severity_overall_0..3`).
- Identificación de 20 grupos objetivo (`target_asian`, `target_black`, `target_muslim`, `target_trans`, `target_women`, etc.).
- Etiquetas de enrutamiento y metadatos: `review`, `discusses_harm`, `annotatable` y `harassment_target` (esta última no fiable).
- Salida sigmoide por etiqueta, apta para umbrales ajustados por categoría.
- No soporta tool calling, agentes, generación de texto, visión ni audio: es un clasificador puro.

## Casos de uso

- Filtrado previo de comentarios en foros y comunidades: el modelo clasifica cada mensaje en 512 tokens y devuelve categorías de daño con severidad, lo que permite enrutar automáticamente a revisión humana solo los casos con `review` positivo.
- Moderación de reseñas y UGC en plataformas de comercio: la etiqueta `spam` junto con `profanity` y `harassment` permite construir reglas de ocultación automática con umbrales por categoría ajustados sobre la salida sigmoide.
- Detección de discurso de odio dirigido: las 20 etiquetas `target_*` permiten agregar métricas por grupo protegido y priorizar colas de revisión para contenido contra colectivos concretos.
- Triaje de seguridad infantil: las etiquetas `sexual_minors`, `csam_adjacent` y `grooming` sirven como primera capa de alerta en plataformas con obligaciones de reporte, siempre con revisión humana obligatoria dada la naturaleza Beta del modelo.
- Anotación asistida y control de calidad: las etiquetas `annotatable` y `discusses_harm` permiten preetiquetar datasets de moderación y medir el acuerdo entre anotadores antes de la revisión final.
- Investigación sobre moderación: al estar liberado con CC-BY-4.0 y ligado a un dataset público, sirve como baseline reproducible para comparar arquitecturas de clasificación multietiqueta con severidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que las métricas del run `mango-cake-beta-1211` son visibles públicamente en `cockatoo.dev/machine-learning.html`, pero no se incluyen cifras concretas (macro F1, precision/recall por etiqueta) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 0,8 GB para los pesos (380 M de parámetros) más overhead de activaciones; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: RTX 4090 (usada para el fine-tuning), RTX 3090, RTX 4080, A10, L4, A100/H100 para despliegues de alto throughput.
- Cabe en GPU consumer: sí, incluso en tarjetas con 4-6 GB de VRAM en fp16 y en CPU con cuantización dinámica.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification`, `text-embeddings-inference` no aplica, `ONNX Runtime`, `TorchServe`, `Triton Inference Server`, `vLLM` no soporta clasificadores encoder de este tipo de forma nativa, `llama.cpp`/`Ollama` no aplican al no haber pesos GGUF publicados.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mango Cake Beta 1211 | 380 M | 512 tokens | Moderación multietiqueta (104 etiquetas) | CC-BY-4.0 | Hugging Face |
| `dmis-lab/UltraBERT-380M` (base) | 380 M | no disponible | Encoder general | no disponible | Hugging Face |
| `facebook/bart-large-mnli` | 406 M | 1024 tokens | Clasificación zero-shot | MIT | Hugging Face |
| `cardiffnlp/twitter-roberta-base-offensive` | 125 M | 512 tokens | Detección de ofensivo (binaria) | no disponible | Hugging Face |

La comparación con alternativas de moderación fina es limitada porque la mayoría de clasificadores públicos son binarios o de pocas etiquetas, mientras que Mango Cake cubre 104 salidas con severidades y grupos objetivo. No se dispone de métricas comparativas publicadas para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo Beta entrenado con solo el 20 % de progreso de anotación del dataset; varias etiquetas raras tienen muy pocos ejemplos de test y no son fiables.
- `harassment_target` no tiene ejemplos positivos en test y el autor planea eliminarla.
- Solo inglés: las filas multilingües del dataset fueron descartadas, por lo que el rendimiento en otros idiomas es desconocido y probablemente deficiente.
- Ventana de 512 tokens: textos largos se truncan y pueden perder contexto relevante para la clasificación.
- Las severidades no son mutuamente excluyentes por diseño sigmoide; un uso incorrecto (tomar todas las severidades positivas) produce salidas inconsistentes.
- Riesgo de falsos positivos y negativos en categorías sensibles (`csam_adjacent`, `grooming`, `sexual_minors`); no debe usarse como único filtro en producción sin revisión humana.
- Sesgos potenciales derivados del dataset de anotación, cuya composición y distribución no se detalla en la información disponible.
- Licencia CC-BY-4.0 permite uso comercial con atribución, pero el modelo se distribuye sin garantías y el autor lo presenta como preliminar.
- Sin métricas publicadas de benchmarks en la información disponible; la evaluación debe hacerse contra el propio conjunto de test del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cockatoo-dev/Mango-Cake-Beta-1211
- Dataset de entrenamiento: https://huggingface.co/datasets/cockatoo-dev/Cockatoo-Moderation-V1
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-380M
- Plataforma Cockatoo: https://cockatoo.dev/
- Métricas del run: https://cockatoo.dev/machine-learning.html

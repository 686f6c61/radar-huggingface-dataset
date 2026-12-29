# Kazuzon/Voxtral-Recall

## Resumen

Voxtral-Recall es un modelo de reconocimiento automático del habla (ASR) en japonés desarrollado por Kazuzon, resultado de un ajuste fino (fine-tuning) del modelo mistralai/Voxtral-Mini-3B-2507 de Mistral AI. Su función específica es el sesgo contextual (contextual biasing) restringido a nombres propios de personas: dado un listado de nombres (por ejemplo, una plantilla de empleados), el modelo corrige la transcripción para escribir los nombres tal y como aparecen en dicho listado, en lugar de la forma fonética que produce la decodificación estándar.

La propuesta es relevante porque resuelve un problema muy común en japonés: la transcripción homófona de nombres (varias grafías kanji comparten la misma lectura). Añade dos componentes sobre el modelo base: un retriever de 3,3M de parámetros que puntúa los nombres del listado con MaxSim estilo ColBERT, y un LoRA chooser de 27M de parámetros para una segunda pasada de decodificación. El listado puede cambiarse en inferencia sin reentrenamiento.

La arquitectura es la del Voxtral Mini original: encoder de audio de 32 capas (637M), proyector de 2 capas (25M) y un modelo de lenguaje decoder de 30 capas con 4,0B de parámetros y vocabulario de 131.072. El modelo está publicado con licencia Apache 2.0 y requiere procesar audio en fragmentos de 12 segundos o menos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio Transformer (32 capas, d=1280) + proyector MLP (2 capas, 5120→3072) + LM decoder (30 capas, d=3072, vocab 131072), con retriever Transformer encoder (2 capas, d=256, 4 cabezas) y LoRA chooser |
| Parametros totales | No disponible de forma fiable (el repo indica alcance sin verificar; la model card desglosa: audio encoder 637M, proyector 25M, LM 4,0B, retriever 3,3M, chooser 27M) |
| Parametros activos | No es MoE (no disponible) |
| Longitud de contexto | No disponible (audio limitado a fragmentos de 12 segundos o menos por inferencia) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; se menciona soporte de inferencia partida con `--split` para 8 GB de VRAM, sin especificar cuantizaciones) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model-*.safetensors de 9,36 GB; retriever/ 13 MB; chooser/ 108 MB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Voxtral Mini de Mistral: un encoder de audio de 32 capas con dimensión 1280 y 637M de parámetros, un proyector MLP de dos capas (5120→3072, 25M) y un LM decoder de 30 capas, dimensión 3072, vocabulario de 131.072 y 4,0B de parámetros. Sobre esto se añaden dos piezas propias. El retriever es un Transformer encoder de 2 capas, dimensión 256 y 4 cabezas (3,3M de parámetros), que puntúa los nombres del listado mediante MaxSim estilo ColBERT (arXiv:2004.12832) sobre los hidden states de la última capa de los tokens etiquetados como nombres. El chooser es un LoRA de rango 16 (27M de parámetros) aplicado únicamente en la segunda pasada de decodificación. El flujo (detección → recuperación → recodificación con candidatos) sigue el esquema de Lei et al. (arXiv:2409.15353), sustituyendo el búsqueda por distancia de edición de fonemas por el retriever basado en hidden states.

El entrenamiento se realizó en tres fases separadas con el encoder de audio congelado. Pass 1 se entrenó con cross-entropy sobre transcripciones con etiquetas de nombre, con LoRA r=8 (α=16) y entrenando también el proyector. El retriever se entrenó con softmax cross-entropy sobre 64 personas por pregunta (1 positiva, 16 negativas duras fonéticamente similares, 47 aleatorias), AdamW, lr 1e-3 y 12.000 pasos. El chooser se entrenó con cross-entropy sobre la secuencia de Pass 2, con peso 5 en los tokens de respuesta, LoRA r=16 (α=32), AdamW, lr 4e-5 y selección del paso 2.000 por validación. La fase final empleó unas 66.000 preguntas sintéticas, con cross-fitting para evitar sesgo en la recuperación de candidatos, un 27% de casos con respuesta correcta "ninguno" (para no corregir forzadamente nombres fuera del listado), intercambio de grafías con la misma lectura y negativas de la misma distribución.

## Capacidades

- Reconocimiento automático del habla en japonés con transcripción por fragmentos de 12 segundos o menos.
- Detección y etiquetado de nombres propios en la transcripción (Pass 1) mediante etiquetas de tipo `<人名>…</人名>`.
- Recuperación de candidatos del listado proporcionado en inferencia (Retriever, top-8) sin reentrenamiento.
- Recodificación con elección de la grafía correcta entre los candidatos (Pass 2 con LoRA chooser).
- Rechazo explícito de corrección cuando el nombre pronunciado no está en el listado (salida "ninguno").
- Procesamiento de audio en formato wav, flac y mp3; m4a si ffmpeg está disponible.
- Salida estructurada por nombre: transcripción original (`heard`), grafía escrita (`written`), persona elegida y lista de candidatos.
- Soporte de nombres de una o varias lecturas: maneja nombres con lecturas ambiguas y nombres "difíciles" (难読), aunque con menor precisión.
- No se documentan capacidades de tool calling, agentes, visión, razonamiento multi-step ni modo thinking.

## Casos de uso

- Transcripción de reuniones con asistencia de plantilla: se pasa como listado el directorio de empleados y el modelo corrige los nombres mencionados en la transcripción. Adecuado porque el listado se intercambia en inferencia sin reentrenamiento y el contexto de audio es de hasta 12 segundos por fragmento.
- Actas y notas de atención al cliente: en llamadas o grabaciones donde se citan nombres de clientes, el modelo selecciona la grafía correcta entre los candidatos del CRM y evita errores homófonos en documentación posterior.
- Generación de informes médicos o administrativos con nombres de pacientes: la recuperación en pass 2 reduce la probabilidad de escribir un kanji incorrecto, aunque la precisión en nombres no vistos es limitada (34,5% en nombres difíciles).
- Pipeline de subtitulado para medios japoneses: el modelo permite corregir automáticamente nombres de personas aparecidas en un guion o reparto antes de publicar los subtítulos, con rechazo explícito ("ninguno") cuando el nombre no está en el reparto.
- Indexación y búsqueda de archivos de audio por persona: al producir `heard`, `written` y `candidates` por nombre, se puede construir un índice de quién se menciona en cada fragmento para búsqueda posterior o cumplimiento de normativa.
- Transcripción de entrevistas y ruedas de prensa con lista de participantes: al proporcionar la lista de asistentes, el modelo normaliza las grafías de los nombres y reduce la necesidad de revisión manual.
- Evaluación de calidad de ASR en Japonés: el modelo y su retriever sirven como referencia para comparar el comportamiento de corrección contextual en nombres propio frente a pipelines genéricos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre datos no vistos de voz real (1.466 preguntas; listado de ~100 personas por pregunta; sólo se cuentan nombres etiquetados en Pass 1):

| Subconjunto | Preguntas | Recall@8 | Precisión de selección | Precisión de rechazo |
|---|---:|---:|---:|---:|
| Total | 1.466 | 97,3% | 84,4% | 90,7% |
| Apellidos | 900 | 98,8% | 93,2% | 92,1% |
| Nombres de pila | 566 | 94,9% | 70,3% | 88,5% |
| Grafías vistas en entrenamiento | 1.208 | 98,6% | 91,6% | 91,4% |
| Grafías no vistas (lectura común) | 93 | 96,8% | 78,5% | 89,2% |
| Grafías no vistas (lectura difícil) | 165 | 87,9% | 34,5% | 86,7% |

Datos adicionales reportados: intervalo de confianza del 95% (bootstrap por lectura) para la precisión de selección de 81,2–87,2% y para la de rechazo de 89,1–92,2%; de los 229 errores con la persona en la lista, 198 fueron rechazos ("ninguno") y sólo 31 (2,1% del total) eligieron a otra persona. La tasa de etiquetado en un recuento separado de 1.943 nombres fue del 91,3% (1.774). La model card no reporta benchmarks estándar tipo MMLU, HumanEval o GSM8K, ni WER/CER de la parte no relacionada con nombres.

## Requisitos de hardware

- VRAM estimada: el repo pesa 9,5 GB (safetensors de 9,36 GB más retriever y chooser). La model card indica que con `--split` sólo se cargan en GPU las partes necesarias, funcionando con 7,4 GB de VRAM.
- GPU recomendadas: no disponibles de forma explícita. Por tamaño de pesos, el modelo puede cargarse en GPU con 8 GB o más de VRAM usando el modo `--split`; un despliegue completo sin modo de carga parcial presumiblemente requiere más VRAM que 9,36 GB.
- Cabe en GPU de consumo: sí, según la model card, con 8 GB de VRAM (configuración `split`).
- Opciones de despliegue: biblioteca `transformers` (carga estándar de Voxtral, sólo Pass 1 con etiquetas) y el script propio `voxtral_recall.py` incluido en el repo (Pass 1 + retriever + chooser). Dependencias: torch, transformers, mistral-common[audio], safetensors, soundfile, soxr, numpy, huggingface_hub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | Idiomas | Licencia | Rendimiento en tarea |
|---|---|---|---|---|---|
| Kazuzon/Voxtral-Recall | ~4,7B en componentes (4,0B LM + 637M encoder + retriever/chooser) | Fragmentos ≤12 s | Japonés | Apache 2.0 | Recall@8 97,3%; selección 84,4%; rechazo 90,7% |
| mistralai/Voxtral-Mini-3B-2507 (base) | 3B (por el nombre del modelo) | No disponible en esta ficha | Multilingüe | Apache 2.0 | No documenta corrección contextual de nombres |
| ASR japonés genérico | No disponible | No disponible | Japonés | Variable | No disponible |

No se dispone de datos sobre otros modelos comparables de corrección contextual de nombres en japonés en la información proporcionada.

## Limitaciones y advertencias

- Nombres difíciles de leer: la precisión de selección cae al 34,5% en grafías no vistas con lectura difícil; en nombres no vistos de lectura común baja al 78,5%.
- Nombres de pila: la precisión de selección es del 70,3%, notablemente inferior a la de apellidos (93,2%).
- Cobertura de detección en Pass 1: sólo el 91,3% de nombres fue etiquetado; los no etiquetados no se corrigen.
- La precisión end-to-end es inferior a la de la tabla de benchmarks porque no se mide WER/CER de la parte no relacionada con nombres ni el caso de nombre completo.
- Sesgo y evaluación: los experimentos usan voces reales pero nombres sustituidos por grafías modernas de la misma lectura; no es un test sobre personas reales. No se probó reproducibilidad con otras semillas.
- Audio limitado a fragmentos de 12 segundos o menos; no se documenta manejo de audio largo.
- Homofonía no resoluble: en la evaluación se excluyeron personas con la misma lectura que la respuesta correcta, por lo que ese caso no queda cubierto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe mantener el aviso de licencia y el reconocimiento.
- En `transformers` estándar sólo se ejecuta Pass 1 (salida con etiquetas); la corrección con listado requiere el script `voxtral_recall.py`.
- El campo de parámetros del repo indica alcance sin verificar; no se debe inferir tamaño de pesos ni VRAM a partir de ese dato.
- La model card está parcialmente truncada en la información disponible, por lo que puede haber detalles adicionales no reflejados en esta ficha.

## Enlaces

- [Kazuzon/Voxtral-Recall en Hugging Face](https://huggingface.co/Kazuzon/Voxtral-Recall)
- [Modelo base mistralai/Voxtral-Mini-3B-2507](https://huggingface.co/mistralai/Voxtral-Mini-3B-2507)
- [ColBERT: Efficient and Effective Passage Search via Contextualized Late Interaction over BERT (arXiv:2004.12832)](https://arxiv.org/abs/2004.12832)
- [Lei et al., 2024 (arXiv:2409.15353)](https://arxiv.org/abs/2409.15353)
- [Referencia arXiv:2507.13264](https://arxiv.org/abs/2507.13264)
- [Referencia arXiv:2106.09685 (LoRA)](https://arxiv.org/abs/2106.09685)
- Archivos del repo: `voxtral_recall.py`, `example_roster.txt`, `retriever/`, `chooser/`, `model-*.safetensors`, `architecture.png`

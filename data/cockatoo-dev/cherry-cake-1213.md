# cockatoo-dev/Cherry-Cake-1213

## Resumen

Cherry Cake V1 es un modelo de clasificación de texto especializado en moderación de contenido, desarrollado por cockatoo-dev para su plataforma Cockatoo. Se trata de un fine-tune completo de `dmis-lab/UltraBERT-380M`, un encoder transformer de 377 millones de parámetros, y sustituye a la versión anterior Mango Cake V1. El modelo resuelve el problema de la moderación fina y multi-etiqueta: no solo detecta si un texto es dañino, sino que predice 102 etiquetas que incluyen categorías de daño, niveles de severidad por categoría, grupos objetivo y etiquetas de enrutamiento como `review` o `discusses_harm`.

La innovación principal respecto a su predecesor es una cabeza híbrida que combina sigmoides independientes para las etiquetas de daño, objetivo y enrutamiento con grupos softmax para las familias de severidad. De este modo, cada familia de severidad (`<categoria>_severity_0..3`) tiene exactamente un nivel activo, eliminando las contradicciones que podían aparecer cuando los niveles se predecían de forma independiente. Además, se ha limpiado el dataset, se ha sobremuestreado las etiquetas raras y se han eliminado dos etiquetas consideradas ruido (`harassment_target` y `annotatable`).

El modelo está pensado para integrarse en pipelines de moderación de contenido en inglés, con una ventana de contexto de 512 tokens, y se distribuye con licencia CC-BY-4.0. Es relevante ahora porque ofrece una granularidad de 102 etiquetas en un encoder compacto y desplegable en hardware de consumo, lo que facilita la moderación a escala sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (UltraBERT-380M) con cabeza de clasificación de secuencia con pooling CLS |
| Parametros totales | 377.642.086 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (`max_token_length = 512`) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Cherry Cake V1 es un fine-tune completo de los 377.642.086 parámetros de `dmis-lab/UltraBERT-380M`, un encoder transformer con cabeza de clasificación de secuencia y pooling CLS. La cabeza de salida es híbrida: las etiquetas de daño, objetivo y enrutamiento se predicen con sigmoides independientes con umbrales por etiqueta, mientras que las familias de severidad se agrupan en 14 grupos softmax con `allow_none = false`, de modo que cada familia tiene exactamente un nivel activo. Se usan pérdidas asimétricas con γ- = 3.5, γ+ = 0.0 y clipping de 0.05, optimizador AdamW con betas (0.9, 0.98) y eps 1e-6, y LLRD con factor de decaimiento 0.95.

El entrenamiento se realizó sobre el dataset `CM-V1-20-Oversampled-Split` (derivado de `cockatoo-dev/Cockatoo-Moderation-V1`), con 612.449 filas de entrenamiento sobremuestreadas, 79.690 de validación y 79.667 de test. Se ejecutaron 3 épocas, 38.280 pasos totales, batch size 24 con acumulación de gradiente 2 (batch efectivo 48), learning rate 8e-6, scheduler lineal, weight decay 0.1, warmup ratio 0.05 y semilla 42. Se usó bf16 y tf32, sin fp16 ni gradient checkpointing, con atención SDPA. La selección del mejor modelo se hizo por macro F1 con búsqueda de umbrales en 100 pasos. El fine-tune completo se ejecutó en una única RTX 5090 en aproximadamente 3,9 horas (13.890 s, ~132 muestras/s). Entre las técnicas aplicadas destacan la fusión de etiquetas con `or`, `keep_first` en conflictos, enmascaramiento de etiquetas ausentes y mezcla tras la fusión.

## Capacidades

- Clasificación multi-etiqueta de contenido dañino en inglés con 102 etiquetas de salida.
- Detección de 24 categorías de daño: `harassment`, `hate_speech`, `violence`, `threats`, `profanity`, `sexual_explicit`, `racism`, `sexism`, `homophobia`, `transphobia`, `antisemitism`, `islamophobia`, `ableism`, `radicalization`, `self_harm`, `suicide_promotion`, `sexual_minors`, `csam_adjacent`, `grooming`, `doxxing`, `drug_promotion`, `weapon_promotion`, `gore` y `spam`.
- Predicción de severidad por categoría con niveles 0 a 3 (0 = ninguna, 3 = más severa), garantizando un único nivel activo por familia mediante softmax; `self_harm` usa niveles 0 a 2 y existe además `severity_overall_0..3`.
- Detección de grupos objetivo: 20 etiquetas `target_*` que cubren origen étnico, orientación sexual, religión, discapacidad, género, edad e inmigración.
- Etiquetas de enrutamiento y meta: `unsafe`, `review` y `discusses_harm`, útiles para derivar casos a revisión humana o distinguir mención de daño frente a producción de daño.
- No soporta tool calling, function calling, agentes ni generación de texto: es un modelo exclusivamente de clasificación.
- Capacidad monolingüe (inglés).

## Casos de uso

- Moderación de comentarios en plataformas sociales: el modelo clasifica cada comentario en las 24 categorías de daño y asigna severidad, permitiendo ocultar, limitar o marcar contenido automáticamente según umbrales por etiqueta.
- Enrutamiento a revisión humana: la etiqueta `review` permite derivar los casos ambiguos a moderadores humanos, reduciendo la carga manual sobre el resto del volumen.
- Detección de discurso de odio dirigido: las etiquetas `target_*` permiten identificar a qué grupo se dirige el ataque, lo que facilita informes de incidentes y análisis de tendencias por colectivo.
- Filtrado de contenido en foros y comunidades: con 512 tokens de contexto, puede procesar publicaciones y mensajes de longitud media para bloquear spam, promoción de drogas o armas, y contenido sexual explícito.
- Moderación de contenido generado por usuarios en videojuegos y chats: el tamaño compacto (377M parámetros) permite desplegarlo en infraestructura propia con baja latencia por petición.
- Señalización de riesgo de autolesión: las etiquetas `self_harm`, `suicide_promotion` y `self_harm_severity_0..2` permiten activar protocolos de intervención o recursos de ayuda en plataformas de salud mental.
- Análisis de seguridad para datasets de entrenamiento: puede usarse para auditar corpus y filtrar muestras tóxicas antes de entrenar otros modelos, gracias a su granularidad de severidad y categoría.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,5 GB solo para pesos (377M parámetros × 4 bytes), más overhead de activaciones.
- VRAM estimada en bf16/fp16: aproximadamente 0,75 GB para pesos, más overhead; en la práctica, menos de 2 GB en total para batches pequeños.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, RTX 5090, así como en GPUs de datacenter (A100, H100) para despliegues de alto throughput.
- También puede ejecutarse en CPU para volúmenes moderados, dado su tamaño compacto.
- Opciones de despliegue: al ser un modelo de clasificación de texto con safetensors, es compatible con `transformers` (pipeline `text-classification`), con `Text Embeddings Inference` (TEI) de Hugging Face para servir clasificadores, y con frameworks de inferencia tipo ONNX Runtime tras conversión. No se documenta soporte nativo en vLLM, llama.cpp u Ollama, orientados a modelos generativos.
- Latencia y throughput: no se han publicado mediciones de inferencia; el entrenamiento reportó ~132 muestras/s en una RTX 5090, dato no extrapolable a inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cherry Cake V1 | 377M | 512 tokens | Clasificación multi-etiqueta de moderación (102 etiquetas) | CC-BY-4.0 | Hugging Face |
| Mango Cake V1 (predecesor, cockatoo-dev) | no disponible | no disponible | Moderación multi-etiqueta | no disponible | Hugging Face |
| dmis-lab/UltraBERT-380M (base) | 377M | no disponible | Encoder general purpose | no disponible | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de Cherry Cake V1 con alternativas de la misma categoría; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Modelo monolingüe: solo soporta inglés; su uso con textos en castellano u otros idiomas no está validado y producirá predicciones poco fiables.
- Ventana de contexto de 512 tokens: los documentos más largos deben truncarse o dividirse, lo que puede perder contexto relevante para la clasificación.
- Riesgo de falsos positivos y negativos inherente a la moderación automática; las etiquetas de severidad y los umbrales por etiqueta deben calibrarse para cada dominio de despliegue.
- El modelo se entrenó con un dataset propio (`cockatoo-dev/Cockatoo-Moderation-V1`) cuya composición y sesgos no se detallan en la información disponible; pueden existir sesgos hacia los grupos y temáticas sobrerrepresentados en dicho corpus.
- La etiqueta `csam_adjacent` y otras categorías sensibles requieren revisión humana obligatoria; no debe usarse como única barrera en producción para contenido de riesgo legal.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar las condiciones de atribución exigidas por el autor.
- No es un modelo generativo: no puede explicar sus decisiones ni generar texto; para trazabilidad en producción se necesita un sistema adicional de registro y auditoría.
- El modelo card no documenta métricas de evaluación ni curvas de calibración, lo que dificulta estimar su fiabilidad antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cockatoo-dev/Cherry-Cake-1213
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-380M
- Dataset de entrenamiento: https://huggingface.co/datasets/cockatoo-dev/Cockatoo-Moderation-V1
- Plataforma Cockatoo (métricas públicas de entrenamiento): https://cockatoo.dev/machine-learning.html
- Sitio de Cockatoo: https://cockatoo.dev/

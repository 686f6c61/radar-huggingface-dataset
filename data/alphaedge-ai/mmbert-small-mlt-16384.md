# alphaedge-ai/mmBERT-small-mlt-16384

## Resumen

mmBERT-small-mlt-16384 es una versión recortada (trimmed) del codificador multilingüe jhu-clsp/mmBERT-small, publicada por alphaedge-ai y optimizada específicamente para el idioma maltés (código ISO `mt`). El recorte consiste en reducir el vocabulario original de 256.000 tokens a 16.384, lo que elimina los tokens poco frecuentes en maltés y reduce el tamaño del modelo un 65,49 % (de 140.493.696 a 48.481.152 parámetros), con un repositorio de solo 0,2 GB.

El modelo mantiene la arquitectura ModernBERT del original y se distribuye para tareas de extracción de características y fill-mask mediante la librería transformers. Su relevancia radica en que permite desplegar un codificador multilingüe moderno en entornos con recursos limitados cuando el caso de uso está restringido al maltés, a costa de perder cobertura en el resto de idiomas.

La reducción de vocabulario se realizó con el método de trimming documentado por Hugging Face, usando 200.000 textos del conjunto lbourdois/fineweb-2-trimming para identificar los tokens relevantes en maltés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 48.481.152 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor indica relación `quantized` respecto al modelo base por reducción de vocabulario) |
| Idiomas soportados | maltés (mt) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del base jhu-clsp/mmBERT-small, un encoder transformer moderno diseñado para tareas de comprensión y extracción de representaciones. No se ha realizado un entrenamiento desde cero: la adaptación consiste en un recorte del vocabulario (trimming) que elimina los tokens no utilizados en maltés, pasando de 256.000 a 16.384 entradas en el vocabulario y reduciendo el número de parámetros en un 65,49 %.

El proceso de selección de tokens se basó en el análisis de 200.000 textos del dataset lbourdois/fineweb-2-trimming. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset original ni si se aplicaron técnicas de RLHF o DPO, ya que se trata de un encoder y no de un modelo generativo.

## Capacidades

- Extracción de características y representaciones vectoriales para texto en maltés (pipeline `feature-extraction`).
- Relleno de máscaras (pipeline `fill-mask`).
- Codificación de texto para tareas downstream como clasificación, NER o búsqueda semántica, siempre que el corpus esté en maltés.
- No soporta generación de texto autoregresiva, tool calling, agentes ni razonamiento multi-paso, al ser un encoder.
- Capacidad multilingüe muy limitada: el recorte de vocabulario elimina tokens de otros idiomas, por lo que su rendimiento fuera del maltés será degradado.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Clasificación de documentos en maltés: el modelo genera embeddings que pueden alimentar un clasificador ligero para categorizar noticias, formularios o correos en maltés, con un coste de memoria muy inferior al del modelo original.
- Búsqueda semántica en corpus malteses: los vectores producidos permiten construir índices de recuperación densa para bases documentales en maltés, aprovechando el reducido tamaño del repositorio (0,2 GB).
- Reconocimiento de entidades nombradas (NER): fine-tuning sobre el encoder para extraer entidades en textos malteses, tarea habitual en administración pública y medios locales.
- Relleno de máscaras para corrección o autocompletado: el pipeline fill-mask permite sugerir tokens en herramientas de edición de texto maltés.
- Análisis de sentimiento en redes sociales maltesas: el modelo sirve como base para fine-tuning en clasificación binaria o multiclase sobre publicaciones en maltés.
- Sistemas de moderación de contenido: embeddings para detectar similitud con textos de referencia en un idioma de bajos recursos donde los modelos grandes multilingües resultan sobredimensionados.
- Despliegue en dispositivos con recursos limitados: al ocupar 0,2 GB en disco y ~48 M de parámetros, puede ejecutarse en CPU o en GPUs de gama baja para servicios de inferencia en producción con latencia baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (48 M de parámetros ≈ 194 MB de pesos), aproximadamente 100 MB en fp16 y menos de 50 MB en cuantización int8.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso una GTX 1650 pueden ejecutar el modelo con holgura.
- Cabe en GPU consumer y en CPU: sí, en cualquier GPU consumer y en CPU con memoria RAM modesta.
- Opciones de despliegue: transformers (librería indicada por el autor), y por compatibilidad de formato safetensors, también servidores de inferencia estándar como TGI o vLLM; para CPU, ONNX Runtime o llama.cpp no aplican directamente al ser un encoder (aunque puede exportarse a ONNX).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño reducido se espera latencia de milisegundos por lote en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-small-mlt-16384 | 48,5 M | no disponible | maltés | MIT | Hugging Face |
| jhu-clsp/mmBERT-small (base) | 140,5 M | no disponible | multilingüe | no disponible en la información | Hugging Face |
| Modelos multilingües tipo XLM-R base | ~278 M | 512 tokens (típico) | multilingüe | MIT (según versión) | Hugging Face |

La ventaja principal del modelo recortado es su huella de memoria (65,49 % menor que el base) y su vocabulario reducido a 16.384 tokens, a cambio de perder cobertura multilingüe. Frente a un XLM-R base, es aproximadamente 5,7 veces más pequeño, aunque su especialización se limita al maltés.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens de otros idiomas, por lo que el rendimiento fuera del maltés será degradado y no debe usarse como modelo multilingüe general.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí puede producir representaciones pobres para dominios especializados en maltés si el corpus de trimming (fineweb-2) no cubre ese registro.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de un corpus web (fineweb-2), es esperable cierto sesgo de dominio.
- Restricciones de licencia: MIT, permite uso comercial sin restricciones significativas, siempre que se conserve el aviso de copyright.
- La longitud de contexto no está documentada en la ficha; conviene verificar la del modelo base (ModernBERT) antes de usarlo con secuencias largas.
- El pipeline declarado es `fill-mask`, pero la model card muestra uso con `AutoModel` para extracción de características; verificar la cabeza adecuada según la tarea.
- El modelo tiene pocas descargas (30) y ningún like, lo que sugiere poca validación comunitaria; conviene evaluar su calidad en el caso de uso concreto antes de llevarlo a producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-small-mlt-16384
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT: https://arxiv.org/abs/2509.06888

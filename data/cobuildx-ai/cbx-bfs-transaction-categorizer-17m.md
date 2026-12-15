# CobuildX-AI/cbx-bfs-transaction-categorizer-17M

## Resumen

El modelo `cbx-bfs-transaction-categorizer-17M` es un clasificador de texto encoder-only de 16,9 millones de parámetros, desarrollado por CobuildX-AI, especializado en categorización automática de transacciones bancarias. Está construido mediante fine-tuning del modelo base `jhu-clsp/ettin-encoder-17m`, una arquitectura ModernBERT de pequeño tamaño orientada a tareas de codificación de texto con buena relación rendimiento/coste computacional.

El problema que resuelve es concreto: dado el texto libre de una transacción bancaria (descripción del comercio, referencia, importe, etc.), asignarla a una categoría financiera predefinida. Por su tamaño reducido (17M de parámetros) y su formato safetensors, está pensado para inferencia de baja latencia y alto throughput en pipelines de procesamiento transaccional, no para generación de texto ni razonamiento general.

Su relevancia actual radica en que los modelos encoder pequeños fine-tuneados para clasificación ofrecen una alternativa eficiente frente a LLMs generativos en tareas de etiquetado estructurado, con costes de despliegue muy bajos. No obstante, la licencia es no productiva (`cbx-bfs-model-non-production`) y el acceso está restringido (gated), lo que condiciona su uso real en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder-only, fine-tuned desde jhu-clsp/ettin-encoder-17m) |
| Parametros totales | 16.877.367 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original) |
| Idiomas soportados | ingles (en) |
| Licencia | cbx-bfs-model-non-production (licencia "other", no productiva) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT, derivado directamente de `jhu-clsp/ettin-encoder-17m`. ModernBERT introduce mejoras sobre BERT clásico, como atención con rotaciones posicionales (RoPE), atención lineal parcial y un diseño optimizado para eficiencia en GPUs modernas. Con 16,9 millones de parámetros, es un modelo de escala muy reducida, adecuado para clasificación de secuencias cortas.

El entrenamiento corresponde a un fine-tuning supervisado sobre el modelo base para la tarea específica de clasificación de transacciones bancarias (pipeline `text-classification`). No se ha proporcionado información sobre el número de tokens de entrenamiento, la composición del dataset, el número de clases objetivo, ni si hubo técnicas de ajuste como RLHF/DPO (no aplicables en un encoder de clasificación). Tampoco se detalla el procedimiento de etiquetado ni métricas de validación durante el entrenamiento.

## Capacidades

- Clasificación de texto en una única pasada (encoder-only): asigna una etiqueta a descripciones de transacciones bancarias.
- Especialización en dominio financiero y bancario: categorización de movimientos, comercios y referencias transaccionales.
- Procesamiento de secuencias cortas típicas de descripciones bancarias.
- Compatible con `transformers` y con `text-embeddings-inference` según los tags del Hub.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No soporta generación de texto, razonamiento multi-paso, tool calling, agentes, visión ni audio.
- Capacidad multilingüe limitada: solo inglés (`en`).

## Casos de uso

- Categorización de extractos bancarios en pipelines ETL: el modelo recibe la descripción textual de cada transacción y devuelve una categoría, permitiendo clasificar automáticamente miles de movimientos por lote con coste computacional mínimo gracias a sus 17M de parámetros.
- Enriquecimiento de datos financieros para análisis de gasto: integrar el clasificador en un backend que etiqueta transacciones antes de agregarlas por categoría en dashboards de finanzas personales o empresariales.
- Preprocesado para modelos de riesgo y fraude: usar la categoría asignada como feature adicional en modelos downstream de scoring crediticio o detección de anomalías.
- Automatización contable en pymes: clasificar movimientos entrantes y salientes para conciliación bancaria y generación de asientos contables preliminares.
- Moderación y normalización de descripciones de comercios: agrupar variantes textuales de un mismo tipo de comercio en una taxonomía común antes de almacenarlas.
- Servicio de inferencia de baja latencia: desplegado con `text-embeddings-inference` o `transformers` en CPU/GPU pequeña para responder en milisegundos a peticiones de clasificación individuales.
- Prototipado de taxonomías de categorización: evaluar rápidamente el rendimiento de una taxonomía de categorías antes de invertir en modelos mayores o en anotación humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (16,9M de parámetros ocupan aproximadamente 68 MB en pesos fp32; el pico real depende del batch y de la longitud de secuencia). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU para cargas moderadas; también GPU de datacenter (A100, H100) si se busca máximo throughput en batch.
- Cabe en GPU consumer: sí, en todas las gamas actuales, y también en CPU.
- Opciones de despliegue: `transformers` (librería principal), `text-embeddings-inference` (según tags del Hub), endpoints de Hugging Face (`endpoints_compatible`). No se indica soporte para llama.cpp, Ollama, vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cbx-bfs-transaction-categorizer-17M | 16,9M | no disponible | Clasificacion de transacciones bancarias | cbx-bfs-model-non-production | Gated en Hugging Face |
| jhu-clsp/ettin-encoder-17m (modelo base) | ~17M | no disponible | Encoder general (embeddings/clasificacion) | no disponible en la informacion | Publico en Hugging Face |
| ModernBERT-base | ~149M | hasta 8K (segun version) | Clasificacion y embeddings generales | Apache 2.0 (segun version) | Publico en Hugging Face |

La comparativa se limita al modelo base y a la familia ModernBERT por falta de datos sobre alternativas específicas de categorización transaccional. El modelo destaca por su tamaño reducido frente a ModernBERT-base, a costa de una especialización muy estrecha en dominio y de una licencia no productiva.

## Limitaciones y advertencias

- Licencia no productiva (`cbx-bfs-model-non-production`): no está autorizado su uso en producción sin acuerdo adicional con el autor; revisar los términos exactos antes de cualquier despliegue comercial.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face para descargar los pesos, lo que añade fricción operativa.
- Solo inglés: las descripciones de transacciones en castellano u otros idiomas no están soportadas de forma declarada.
- Riesgo de alucinación de etiquetas: al ser un clasificador, puede asignar categorías incorrectas ante descripciones ambiguas, comercios desconocidos o textos fuera de distribución; se recomienda umbral de confianza y revisión humana en casos de baja probabilidad.
- Sesgos desconocidos: no se documenta la composición del dataset de entrenamiento ni la distribución de clases, por lo que pueden existir sesgos hacia categorías mayoritarias o hacia patrones de comercios concretos.
- Longitud de contexto no documentada: no se especifica la ventana máxima; descripciones muy largas podrían truncarse.
- Número de clases y taxonomía no disponibles: no se detalla el conjunto de etiquetas, lo que dificulta evaluar su encaje en una taxonomía propia sin consultar la model card completa.
- Sin benchmarks publicados: no hay evidencia cuantitativa de precisión, recall o F1 en la información disponible.
- Modelo de muy baja popularidad (24 descargas, 1 like): ecosistema y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/CobuildX-AI/cbx-bfs-transaction-categorizer-17M
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-17m

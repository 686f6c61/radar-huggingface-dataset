# MamunAktar/prompt-firewall-distilbert

## Resumen

`MamunAktar/prompt-firewall-distilbert` es un modelo de clasificación de texto alojado en Hugging Face por el usuario MamunAktar, construido sobre la arquitectura DistilBERT y publicado con la librería `transformers`. Por el nombre del repositorio, su propósito declarado parece ser actuar como un "cortafuegos de prompts" (prompt firewall), es decir, un clasificador que filtre o detecte entradas potencialmente maliciosas en sistemas basados en modelos de lenguaje. Sin embargo, la model card no aporta ninguna descripción funcional, datos de entrenamiento ni evaluación.

El repositorio contiene 66.955.010 parámetros según los metadatos del Hub, un tamaño de 0,3 GB y etiquetas que apuntan a `text-classification`, `safetensors` y compatibilidad con `text-embeddings-inference` y endpoints. No se declara licencia, idiomas ni información de entrenamiento. El modelo registra 0 descargas y 0 likes en el momento de la consulta, y su model card es la plantilla autogenerada por defecto sin rellenar.

Su relevancia es, por tanto, muy limitada: se trata de un artefacto sin documentación ni validación pública, por lo que cualquier evaluación rigurosa debe considerarse pendiente. Se describe aquí únicamente lo que los metadatos permiten afirmar con certeza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, destilado de BERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT estándar: 512 tokens; no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

La etiqueta `distilbert` indica que el modelo parte de la arquitectura DistilBERT, un transformer encoder de 6 capas obtenido mediante destilación de conocimiento de BERT-base, con aproximadamente 66 millones de parámetros. El número de parámetros reportado por el Hub (66.955.010) es coherente con una cabeza de clasificación añadida sobre el backbone DistilBERT.

No hay información disponible sobre el conjunto de datos de entrenamiento, el número de tokens, la composición del dataset, el uso de técnicas de ajuste fino supervisado, RLHF o DPO, ni sobre hiperparámetros de entrenamiento. La model card no documenta ninguna innovación técnica ni detalles del procedimiento de destilación o ajuste. Tampoco se especifica el número de clases de la tarea de clasificación ni el esquema de etiquetas.

## Capacidades

- Clasificación de texto (pipeline `text-classification`), presumiblemente orientada a detectar prompts maliciosos o inseguros según el nombre del repositorio.
- No hay evidencia documentada de generación de texto, razonamiento, código, matemáticas ni visión.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (es un clasificador, no un modelo generativo).
- Capacidades multilingües: no disponibles; no se declara ningún idioma.
- Capacidades especiales (modo thinking, audio, etc.): no disponibles.
- Compatibilidad declarada con `text-embeddings-inference` y endpoints del Hub mediante las etiquetas del repositorio.

## Casos de uso

- Filtrado de prompts en un gateway de LLM: el modelo podría colocarse delante de un modelo generativo para clasificar cada entrada del usuario y bloquear aquellas etiquetadas como maliciosas antes de reenviarlas, aprovechando su tamaño reducido para baja latencia. No obstante, al no haber métricas publicadas, el umbral de decisión tendría que calibrarse con datos propios.
- Moderación de contenido en aplicaciones de chat: como clasificador binario o multiclase, podría integrarse en un pipeline de moderación previa a la respuesta, siempre que se valide su precisión en el dominio objetivo.
- Detección de inyección de prompts en agentes: en un sistema con herramientas externas, un clasificador ligero puede inspeccionar instrucciones recuperadas de fuentes no confiables (documentos, correos, páginas web) antes de que el agente las procese.
- Preprocesado en pipelines de RAG: filtrar consultas o fragmentos recuperados sospechosos antes de construir el contexto enviado al modelo generativo.
- Clasificación por lotes en entornos con recursos limitados: con 67 millones de parámetros cabe en CPU y en GPUs de gama baja, lo que permite procesar grandes volúmenes de texto sin infraestructura dedicada.
- Servicio de inferencia compatible con Text Embeddings Inference: las etiquetas del repositorio indican que puede desplegarse mediante TEI para servir clasificaciones vía API HTTP.
- Base para ajuste fino: al ser un DistilBERT pequeño, puede servir como punto de partida para tareas de clasificación de seguridad en dominios específicos, aunque la falta de licencia declarada introduce incertidumbre legal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión, recall, F1, AUC ni comparaciones con otros clasificadores.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en fp32 (66,9 M de parámetros × 4 bytes ≈ 268 MB) más overhead de activaciones; en fp16 rondaría los 135 MB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) e incluso GPUs integradas; el modelo es lo suficientemente pequeño para ejecutarse en CPU con latencias de milisegundos por muestra.
- Cabe sin problemas en GPU consumer y en entornos sin GPU.
- Opciones de despliegue: `transformers` (librería declarada), Text Embeddings Inference (etiqueta `text-embeddings-inference`), endpoints compatibles del Hub; no se documenta soporte para vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles; para un DistilBERT de 67 M de parámetros en GPU moderna se esperaría un throughput de miles de muestras por segundo en lotes, pero no hay datos confirmados para este checkpoint concreto.

## Comparativa con modelos similares

No hay información suficiente para establecer una comparativa fiable, ya que el modelo carece de licencia, idiomas y métricas declaradas. Como referencia de la misma familia arquitectónica:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MamunAktar/prompt-firewall-distilbert | 66,9 M | no disponible | no disponible | Hub (0 descargas) |
| distilbert-base-uncased | 66,9 M | 512 tokens | Apache 2.0 | Hub, ampliamente usado |
| distilbert-base-multilingual-cased | 134 M | 512 tokens | Apache 2.0 | Hub |

La comparación con los modelos base de DistilBERT es solo orientativa por arquitectura y tamaño; no se dispone de datos de rendimiento del modelo evaluado que permitan comparar calidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al no documentarse el dataset de entrenamiento no puede evaluarse el sesgo.
- Riesgo de alucinación: no aplica directamente al ser un clasificador, pero sí existe riesgo de falsos positivos y falsos negativos en la detección de prompts maliciosos, sin métricas que lo cuantifiquen.
- Limitaciones de contexto o idioma: no se declara ningún idioma soportado; el backbone DistilBERT tiene una ventana típica de 512 tokens, pero esto no está confirmado en la ficha.
- Restricciones de licencia: la licencia no está declarada, lo que impide asumir uso comercial permitido; en producción habría que contactar con el autor o descartar el uso.
- La model card es la plantilla autogenerada sin contenido: no hay instrucciones de uso, ejemplos de código, esquema de etiquetas ni información de evaluación.
- El repositorio no registra descargas ni likes, por lo que no hay señales de adopción ni validación comunitaria.
- La fecha de creación/actualización indicada (2026-12-16) resulta inusual y no aporta información sobre la madurez del modelo.
- Para uso en producción como firewall de prompts sería imprescindible calibrar y validar el modelo con datos propios, dado que no existe ninguna evidencia pública de su eficacia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MamunAktar/prompt-firewall-distilbert
- Paper de DistilBERT (referenciado en las etiquetas del repositorio): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML (referenciada en la model card): https://mlco2.github.io/impact

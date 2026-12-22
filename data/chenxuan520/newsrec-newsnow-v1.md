# chenxuan520/NewsRec-NewsNow-v1

## Resumen

NewsRec-NewsNow-v1 es un paquete de modelos de recomendación de noticias en tiempo real, bilingüe (chino e inglés), diseñado para ejecutarse íntegramente en CPU. Lo desarrolla el usuario chenxuan520 como componente del proyecto `newsnow`, y combina dos piezas: un codificador de noticias basado en `xlm-roberta-base` cuantizado a INT8 en formato ONNX, y un ranker de tipo DIN (Deep Interest Network) con atención multi-cabeza orientada a candidatos.

El codificador genera para cada titular `[fuente] título` un vector semántico de 256 dimensiones normalizado L2, dos puntuaciones continuas (calidad y clickbait) y una distribución de 12 clases temáticas. El ranker, entrenado sobre registros reales de clics de MINDsmall, ordena más de 370 clústeres de candidatos en aproximadamente 6-10 ms por inferencia en CPU.

Su relevancia radica en que ofrece un pipeline completo de recomendación y detección de clickbait con requisitos de hardware mínimos (sin GPU), licencia Apache 2.0 y métricas publicadas sobre un conjunto de test ciego de 160 titulares bilingües.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador transformer `xlm-roberta-base` (encoder de noticias) + DIN con Multi-Head Candidate-Aware Target Attention (ranker) |
| Parametros totales | No disponible (el repo pesa 0,3 GB; el ONNX INT8 del encoder ocupa 268 MB y el ranker 624 KB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (encoder en ONNX); el ranker se distribuye en ONNX sin cuantizar |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`news_encoder_int8.onnx`, `din_ranker.onnx`) |

## Arquitectura y entrenamiento

El sistema se compone de dos modelos. El primero es un codificador `xlm-roberta-base` cuantizado a INT8 y exportado a ONNX que, a partir de un titular con formato `[fuente] título`, produce de forma conjunta: un embedding semántico de 256 dimensiones normalizado L2 para recuperación de eventos entre fuentes, puntuaciones continuas de calidad y clickbait en el rango 0-1, y logits de 12 clases temáticas (`ai_llm`, `dev_arch`, `chip_hw`, `us_macro`, `cn_finance`, `crypto`, `startup_biz`, `consumer_tech`, `world_politics`, `society_hot`, `gaming_ent`, `science`). El segundo es un ranker DIN (Deep Interest Network) con atención multi-cabeza orientada a candidatos, entrenado sobre registros reales de clics de Microsoft MINDsmall: 153.727 impresiones de entrenamiento y 231.530 pares de clic.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset del codificador ni si se emplearon técnicas de RLHF o DPO. El ranker sí documenta su fuente de datos (MINDsmall) y su esquema de evaluación sobre 12.000 impresiones no vistas del split de desarrollo.

## Capacidades

- Generación de embeddings semánticos de 256 dimensiones para titulares de noticias, orientados a recuperación de eventos entre fuentes distintas.
- Detección y puntuación continua de clickbait (regresión 0-1).
- Puntuación continua de calidad editorial (regresión 0-1).
- Clasificación temática en 12 categorías predefinidas.
- Ranking personalizado de candidatos mediante atención sobre el historial de clics del usuario (DIN).
- Procesamiento bilingüe chino-inglés en un único codificador.
- Inferencia exclusiva en CPU, sin dependencia de GPU.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio.

## Casos de uso

- Agregador de noticias en tiempo real: el codificador agrupa titulares de distintas fuentes que cubren el mismo evento gracias a su vector semántico de 256 dimensiones (R@1 = 0,8438 en test ciego), permitiendo deduplicar y clústerizar feeds antes de mostrarlos al usuario.
- Filtrado de clickbait en portada: la puntuación continua de clickbait (Pearson = 0,7567) permite aplicar un umbral configurable para degradar o excluir titulares sensacionalistas en un pipeline editorial automatizado.
- Ranking personalizado de feed: el ranker DIN ordena más de 370 clústeres de candidatos en 6-10 ms en CPU, lo que lo hace viable para servir recomendaciones por petición en un backend sin GPU.
- Enrutado temático de contenidos: los 12 logits de tema permiten asignar automáticamente cada titular a secciones (finanzas, cripto, política, IA, etc.) para construir feeds verticales o alertas por categoría.
- Monitorización de calidad editorial: la puntuación de calidad combinada con la de clickbait sirve para auditar fuentes y detectar medios con patrones sistemáticos de sensacionalismo.
- Despliegue en entornos con recursos limitados: al ser ONNX INT8 y funcionar solo en CPU, el paquete se puede integrar en contenedores pequeños, funciones serverless o dispositivos edge donde no hay GPU disponible.
- Prototipado de sistemas de recomendación: el ranker entrenado sobre MINDsmall sirve como línea base reproducible para comparar estrategias de ranking (MeanCos, MaxCos, DIN) antes de invertir en modelos propios.

## Benchmarks y rendimiento

Test ciego con 160 titulares bilingües (codificador de noticias):

| Metrica | Resultado | Baseline sin entrenar |
|---|---|---|
| Recuperación de eventos R@1 | 0,8438 | 0,5563 |
| Recuperación de eventos R@5 | 0,9750 | No disponible |
| ROC-AUC con negativos duros | 0,9103 | 0,6084 |
| Calidad: MAE | 9,16 | No disponible |
| Calidad: Pearson | 0,7653 | No disponible |
| Calidad: Spearman | 0,7802 | No disponible |
| Clickbait: MAE | 11,52 | No disponible |
| Clickbait: Pearson | 0,7567 | No disponible |

Evaluación del ranker en MINDsmall Dev (12.000 impresiones no vistas):

| Modelo | AUC | MRR | NDCG@5 | NDCG@10 |
|---|---|---|---|---|
| Random | 0,4999 | 0,2440 | 0,2205 | 0,2827 |
| MeanCos (NewsEncoder) | 0,6164 | 0,3264 | 0,3064 | 0,3703 |
| MaxCos (NewsEncoder) | 0,6320 | 0,3346 | 0,3151 | 0,3782 |
| NewsRanker-DIN | 0,6343 | 0,3449 | 0,3234 | 0,3876 |

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo está diseñado para inferencia exclusiva en CPU.
- Memoria RAM: el ONNX INT8 del encoder ocupa 268 MB y el ranker 624 KB, por lo que la huella en memoria es inferior a 1 GB en carga.
- GPU recomendadas: no aplica; no se documenta soporte GPU.
- Cabe en cualquier equipo consumer, incluidos portátiles y dispositivos edge, al no requerir GPU.
- Opciones de despliegue: runtime de ONNX (ONNX Runtime) en CPU; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: el ranker procesa más de 370 clústeres de candidatos en aproximadamente 6-10 ms por inferencia en CPU. No se publica latencia del codificador.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NewsRec-NewsNow-v1 | Encoder XLM-R INT8 + DIN | No disponible (268 MB ONNX encoder) | No disponible | R@1 0,8438; AUC 0,6343 en MINDsmall Dev | Apache 2.0 | Hugging Face |
| MeanCos / MaxCos (baselines del propio repo) | Baseline de ranking con NewsEncoder | No disponible | No disponible | AUC 0,6164 / 0,6320 | Apache 2.0 | Incluidos en el repo |
| Random (baseline) | Aleatorio | No aplica | No aplica | AUC 0,4999 | No aplica | Incluido en el repo |

No se dispone de datos de otros modelos comparables de recomendación de noticias en la información proporcionada para establecer una comparativa externa.

## Limitaciones y advertencias

- El test ciego del codificador es reducido (160 titulares), por lo que las métricas de recuperación, calidad y clickbait tienen un margen de incertidumbre considerable.
- El ranker se ha entrenado únicamente con MINDsmall (inglés); su generalización a tráfico real en chino no está documentada.
- No se detallan sesgos conocidos ni la composición del dataset de entrenamiento del codificador, lo que impide auditar sesgos temáticos o de fuente.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea en titulares ambiguos o de dominios no cubiertos por las 12 categorías.
- El soporte lingüístico se limita a chino e inglés; otros idiomas no están garantizados.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales documentadas, pero conviene verificar las condiciones de uso de MINDsmall si se redistribuyen datos derivados.
- No se documenta longitud de contexto máxima del encoder, lo que limita el diseño de pipelines con titulares muy largos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/chenxuan520/NewsRec-NewsNow-v1
- Proyecto newsnow: https://github.com/chenxuan520/newsnow

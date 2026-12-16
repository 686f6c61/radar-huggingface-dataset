# eppingt/Valrico-400M-v4

## Resumen

Valrico-400M-v4 es un encoder de decisión tipada de 400 millones de parámetros desarrollado por Timothy Epping (usuario `eppingt`), derivado del encoder ModernBERT `jhu-clsp/ettin-encoder-400m`. Su propósito no es generar texto libre, sino puntuar opciones discretas de forma calibrada en una sola pasada: dado un registro, una pregunta y un conjunto de opciones, devuelve una distribución de probabilidad sobre ellas. Está pensado para enrutamiento estructurado local, recorte de registros largos condicionado por la consulta y calibración opcional de flujos de trabajo.

El modelo se distribuye con código auxiliar (`valrico.py`, `valrico_engine.py`, `ops_router.py`, `record_trim.py`) que implementa un motor de decisión determinista con guardas de presencia de campos y recorte a 8.192 tokens. Frente a enfoques basados en LLM generativos, ofrece latencia de milisegundos —mediana de 8,8 ms en una RTX PRO 6000— y salidas calibradas, lo que lo hace relevante para pipelines de clasificación y enrutamiento de alto volumen donde la previsibilidad y la latencia importan más que la generación abierta. La familia incluye variantes mayores basadas en Gemma-4 (`Valrico-2B-v1` y `Valrico-26B-v1.0`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), derivado de `jhu-clsp/ettin-encoder-400m` |
| Parámetros totales | 395.892.737 (~400M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantización | No disponible (pesos safetensors en precisión completa; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 0,8 GB) |

## Arquitectura y entrenamiento

Valrico-400M-v4 es un encoder ModernBERT de ~400M de parámetros con ventana de contexto de 8.192 tokens, construido sobre `jhu-clsp/ettin-encoder-400m` y afinado desde `eppingt/Valrico-400M-v2`. La tarea es de token classification / puntuación de opciones: el modelo produce una puntuación calibrada para cada opción candidata en una única pasada de codificación, sin decodificación autoregresiva. El repo incluye módulos propios (`valrico.py`, `valrico_engine.py`, `ops_router.py`, `record_trim.py`) que añaden enrutamiento estructurado determinista, simetrización de puntuaciones, recorte de registros largos condicionado por la consulta y guardas de presencia de campos.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otras técnicas de alineación. Tampoco se detallan innovaciones técnicas específicas del afinado más allá de la calibración de las puntuaciones y el trims a 8.192 tokens. El modelo base Ettin-encoder-400m es Apache 2.0, y Valrico-400M-v4 mantiene esa misma licencia.

## Capacidades

- Puntuación calibrada de opciones discretas en una sola pasada (salida en forma de distribución de probabilidad sobre las opciones).
- Clasificación y enrutamiento estructurado de registros (tickets, formularios, documentos) hacia etiquetas predefinidas.
- Recorte de registros largos condicionado por la consulta, con ventana de 8.192 tokens.
- Guardas de presencia de campos (`FieldPresenceGuard`) para detectar datos faltantes antes de decidir.
- Simetrización opcional de puntuaciones (`symmetrize=True`) para reducir sesgos de orden entre opciones.
- Calibración opcional de flujos de trabajo mediante el motor `ValricoEngine`.
- Capacidades multilingües: no disponibles; el modelo está entrenado y documentado solo para inglés.
- No soporta generación de texto libre, tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket, una pregunta de política y las opciones de nivel de servicio (P1-P4), y devuelve la probabilidad de cada nivel. Es adecuado porque la decisión es de una sola pasada y la latencia mediana de 8,8 ms permite procesar miles de tickets por segundo en una sola GPU.
- Clasificación de formularios y solicitudes: con `FieldPresenceGuard` se detectan campos obligatorios ausentes antes de emitir una decisión, evitando clasificaciones sobre registros incompletos. Útil en back-office financiero o administrativo.
- Enrutamiento de consultas en pipelines de datos: dado un registro largo (hasta 8.192 tokens) y una pregunta, el modelo selecciona la categoría o ruta de procesamiento. El recorte condicionado por la consulta (`trim_long_records=True`) permite manejar documentos extensos sin perder la parte relevante.
- Moderación y triaje de contenido: puntuación calibrada de opciones como "permitir / revisar / bloquear" sobre textos de entrada, con umbrales ajustables gracias a la calibración de probabilidades.
- Extracción de decisiones en flujos de compliance: el motor determinista con simetrización reduce la sensibilidad al orden de las opciones, lo que resulta adecuado para auditoría y reproducibilidad en entornos regulados.
- Pre-filtrado antes de un LLM generativo: usar Valrico para descartar o enrutar la mayoría de casos con latencia de milisegundos y reservar el LLM caro solo para los casos de baja confianza, reduciendo coste y latencia global del pipeline.
- Evaluación automática de respuestas: puntuar opciones candidatas generadas por otro modelo frente a una rúbrica, aprovechando la salida calibrada para ranking.

## Benchmarks y rendimiento

Evaluado en la suite pública Decision Index `0.3` (140.178 ítems puntuables):

| Métrica | Valor |
|---|---|
| Decision Index | 26,94 (Raw: 45,07 · Breadth Skill: 23,77) |
| Area Skills (K / L / R / T / A) | 9,08 / 28,34 / 45,90 / 39,43 / 8,71 |
| Latencia en un proceso (1× RTX PRO 6000) | 8,8 ms mediana · 16,2 ms media · 38,8 ms p95 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,8 GB en precisión completa (fp32) para los pesos; con fp16/bf16 rondaría ~0,8 GB de pesos más activaciones, por lo que cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM; el autor reporta latencias en una RTX PRO 6000 (mediana 8,8 ms). En RTX 4090, RTX 3090 o A100 el rendimiento será del mismo orden o mejor en throughput por lote.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4060 Ti, RTX 4070, RTX 4090 y similares; también en CPU para cargas de baja concurrencia.
- Opciones de despliegue: `transformers` (librería declarada), con los módulos `valrico.py`, `valrico_engine.py`, `ops_router.py` y `record_trim.py` incluidos en el repo. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (el modelo es un encoder, no un modelo generativo, por lo que estos servidores no aplican directamente).
- Latencia y throughput estimados: mediana de 8,8 ms, media de 16,2 ms y p95 de 38,8 ms por decisión en una RTX PRO 6000 en un solo proceso. El throughput exacto por lote no está documentado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Valrico-400M-v4 | ~400M | 8.192 | Puntuación calibrada de opciones / enrutamiento | Apache 2.0 | Hugging Face (`eppingt/Valrico-400M-v4`) |
| Ettin-encoder-400m (base) | ~400M | 8.192 | Encoder general (embeddings/clasificación) | Apache 2.0 | Hugging Face (`jhu-clsp/ettin-encoder-400m`) |
| Valrico-2B-v1 | ~2B (Gemma-4) | No disponible | Puntuación calibrada de opciones | No disponible en la información | Hugging Face (`eppingt/Valrico-2B-v1`) |
| Valrico-26B-v1.0 | ~26B (Gemma-4) | No disponible | Puntuación calibrada de opciones | No disponible en la información | Hugging Face (`eppingt/Valrico-26B-v1.0`) |

La comparativa con encoders de clasificación genéricos (por ejemplo, DeBERTa o ModernBERT base) no está disponible en la información proporcionada; la diferencia principal de Valrico frente a su base Ettin es el afinado para puntuación calibrada de opciones y el motor determinista asociado.

## Limitaciones y advertencias

- Solo inglés: el modelo no está entrenado ni documentado para otros idiomas; su uso en castellano u otros idiomas no está soportado.
- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso; solo puntúa opciones discretas predefinidas.
- Riesgo de alucinación: al ser un clasificador, no "inventa" texto, pero puede asignar alta probabilidad a opciones incorrectas cuando el registro es ambiguo o la pregunta de política no está bien formulada.
- Sesgos conocidos: no se documentan sesgos específicos; la simetrización de puntuaciones mitiga el sesgo de orden de las opciones, pero no elimina sesgos del corpus de entrenamiento (no documentado).
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; el modelo deriva de `jhu-clsp/ettin-encoder-400m`, también Apache 2.0.
- Caveats para producción: la calibración de las probabilidades depende de la distribución de opciones y del tipo de registro; conviene validar umbrales en el dominio concreto. El recorte a 8.192 tokens puede descartar información relevante si la consulta no está bien alineada con el contenido. Los módulos auxiliares (`valrico_engine.py`, `ops_router.py`, etc.) son código del autor y deben auditarse antes de desplegar en entornos críticos.
- El modelo tiene muy pocas descargas (46) y 0 likes en el momento de la consulta; la comunidad de validación es mínima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eppingt/Valrico-400M-v4
- Modelo base Ettin-encoder-400m: https://huggingface.co/jhu-clsp/ettin-encoder-400m
- Versión anterior: https://huggingface.co/eppingt/Valrico-400M-v2
- Variante 2B: https://huggingface.co/eppingt/Valrico-2B-v1
- Variante 26B: https://huggingface.co/eppingt/Valrico-26B-v1.0

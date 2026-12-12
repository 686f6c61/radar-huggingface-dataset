# keinan21/saya-base-v2

## Resumen

Saya base v2 es un modelo de decisión en indonesio desarrollado por el usuario keinan21. No es un modelo generativo al uso: se trata de un clasificador de decisiones que emite una de tres salidas (`choice`, `noul` o `score`) a partir de un texto de entrada y una especificación de tarea en formato estructurado. Técnicamente es un híbrido que combina el encoder `indobenchmark/indobert-base-p1` con la cabeza de decisión (type_emb, transformer head de 2 capas, scorer y act_head) trasplantada desde `convaiinnovations/laya-multilingual`.

El modelo resuelve el problema de disponer de un cabezal de decisión tipo Laya para indonesio sobre un encoder ya entrenado en ese idioma, en lugar de depender del encoder multilingüe original. Se ha afinado sobre una mezcla de 15 tareas en indonesio (43.265 filas, 79.727 ítems de pregunta) y se ha evaluado en zero-shot sobre tareas retenidas, incluido un conjunto de 34.916 comentarios de apuestas ilegales (judol).

Es relevante por su enfoque poco habitual: separa el encoder del cabezal de decisión y demuestra que se puede trasplantar la cabeza de un modelo Laya multilingüe a un encoder específico de indonesio. Con 139,4 millones de parámetros y 0,3 GB de pesos, es ligero y desplegable en hardware modesto, aunque su naturaleza experimental y su calibración deficiente limitan su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder IndoBERT-base (transformer) + cabeza de decisión Laya (type_emb + transformer head de 2 capas + scorer + act_head) |
| Parametros totales | 139.410.694 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | Indonesio (entrenamiento y evaluación); el encoder base es multilingüe pero el ajuste es específico de indonesio |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (layout Laya: `rl_agent_config.json` + `model.safetensors` + `encoder/` + `tokenizer/`) |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer BERT-base (IndoBERT-base-p1) al que se le acopla la cabeza de decisión de Laya. Esta cabeza consta de un `type_emb`, un transformer head de 2 capas, un scorer y un `act_head`, y produce decisiones tipadas (`choice`, `noul`, `score`) condicionadas por una especificación de tarea que se pasa en la entrada. El checkpoint sigue el layout secuencial de Laya, con el encoder y el tokenizador empaquetados por separado.

El entrenamiento consistió en trasplantar la cabeza desde `convaiinnovations/laya-multilingual` a IndoBERT-base y afinar sobre una mezcla de 15 tareas en indonesio con 43.265 filas y 79.727 ítems de pregunta. El checkpoint es el mejor de tres ejecuciones (v2 secuencial, v3 format-fix y v4 paralelo); según la model card, las variantes paralela y de formato resultaron peores. La mezcla de entrenamiento combina datasets con licencias Apache-2.0, CC-BY, CC BY-SA y MIT, además de dos fuentes sin licencia clara usadas solo para entrenamiento interno y no publicadas. No se documentan detalles sobre número de tokens, uso de RLHF/DPO ni innovaciones de decodificación.

## Capacidades

- Clasificación de decisiones tipadas: emite `choice`, `noul` o `score` según la especificación de tarea proporcionada.
- Evaluación zero-shot sobre tareas retenidas, incluida detección de comentarios de apuestas ilegales (judol).
- Clasificación de idioma (tarea `bahasa_id`) con precisión limitada (0,326 en holdout).
- Razonamiento de elección entre criterios definidos en la especificación de tarea.
- No soporta generación de texto libre, tool calling, agentes ni razonamiento multi-paso.
- Sin capacidades de visión, audio ni modo thinking.
- Capacidad multilingüe no verificada: el ajuste es específico de indonesio.

## Casos de uso

- Moderación de comentarios de apuestas ilegales: el modelo puede puntuar comentarios (judol) con AUC de 0,771 en zero-shot, útil como filtro de ranking previo a revisión humana, aunque su precisión argmax (0,575) exige umbral calibrado manualmente.
- Clasificación de decisiones con criterios explícitos: en flujos donde se define una tarea con opciones `a`/`b` y criterios, el modelo devuelve una elección tipada, adecuado para enrutamiento simple de contenido en indonesio.
- Detección de idioma en pipelines de preprocesado: la tarea `bahasa_id` permite un primer filtro, aunque con precisión de 0,326 conviene combinarla con un detector dedicado.
- Investigación sobre trasplante de cabezas de decisión: sirve como artefacto reproducible para estudiar la portabilidad de cabezales Laya entre encoders.
- Etiquetado asistido en anotación: el modelo puede predecir decisiones para que anotadores humanos las revisen, reduciendo el esfuerzo en tareas de elección binaria o múltiple.
- Experimentación académica en zero-shot sobre dominios no vistos: su evaluación sobre tareas retenidas lo hace útil para estudiar generalización y calibración en indonesio.

## Benchmarks y rendimiento

| Tarea (holdout, zero-shot) | donor laya-ml | v1 lite (archivado) | v2 base (este modelo) |
|---|---:|---:|---:|
| judol AUC (34.916 completo) | 0,731 (subconjunto) | 0,354 | 0,771 |
| judol MCC / ECE | 0,057 / 0,650 | −0,093 / 0,113 | 0,268 / 0,052 |
| bahasa_id precisión | 0,224 | 0,331 | 0,326 |
| nli_wrete AUC | 0,900 | 0,481 | 0,540 |

La precisión argmax en judol es de 0,575, por debajo del clasificador mayoritario (0,842), porque el modelo predice la clase minoritaria con más frecuencia de la que corresponde a su prevalencia. La discriminación por ranking (AUC) es buena, pero la calibración del prior de clase no lo es. La tarea NLI zero-shot falla en todas las ejecuciones.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,6-1 GB en fp32 (139 M de parámetros), menos de 0,5 GB en fp16; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM (RTX 3060, RTX 4090, T4, A100, H100); no requiere aceleradores de gama alta.
- Cabe en GPU consumer: sí, en todas las GPU modernas e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: el modelo se carga mediante la librería `laya` (`laya.load("keinan21/saya-base-v2")`); al ser un checkpoint con layout propio, no es directamente compatible con vLLM, llama.cpp, Ollama o TGI sin conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saya base v2 | 139,4 M | No disponible | Clasificación de decisiones (indonesio) | Apache-2.0 | Hugging Face |
| convaiinnovations/laya-multilingual (donante) | No disponible | No disponible | Clasificación de decisiones multilingüe | Apache-2.0 | Hugging Face |
| indobenchmark/indobert-base-p1 (encoder base) | ~124 M (BERT-base) | 512 típico en BERT | Clasificación de texto en indonesio | MIT | Hugging Face |

La comparación con modelos de la misma categoría (cabezales de decisión Laya) es limitada porque el ecosistema público es reducido. Frente al donante multilingüe, Saya base v2 mejora el AUC de judol (0,771 frente a 0,731 en subconjunto) pero empeora en NLI (0,540 frente a 0,900). Frente a un clasificador BERT estándar, la diferencia es el formato de decisión tipada, no el rendimiento bruto.

## Limitaciones y advertencias

- Calibración deficiente: la precisión argmax en judol (0,575) está por debajo del clasificador mayoritario (0,842); el prior de clase no está bien calibrado.
- NLI zero-shot falla en todas las ejecuciones (AUC 0,540), por lo que no es fiable para inferencia de lenguaje natural.
- Precisión de detección de idioma baja (0,326), insuficiente como detector autónomo.
- Artefacto de investigación, no producto: la calibración en dominios fuera de la mezcla de entrenamiento no está verificada.
- La mezcla de entrenamiento incluye dos fuentes sin licencia clara; aunque no se publican como datos, conviene revisar la provenanza antes de uso comercial.
- Licencia Apache-2.0 en los pesos, pero los componentes derivados (encoder MIT, cabeza Apache-2.0) imponen obligaciones de atribución.
- Sin datos sobre longitud de contexto, cuantización o latencia, lo que dificulta planificar despliegues en producción.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de decisiones erróneas en dominios no cubiertos por el entrenamiento.
- El modelo está ajustado específicamente para indonesio; su uso en otros idiomas no está validado.

## Enlaces

- Hugging Face: https://huggingface.co/keinan21/saya-base-v2
- Encoder base: https://huggingface.co/indobenchmark/indobert-base-p1
- Modelo donante de la cabeza: https://huggingface.co/convaiinnovations/laya-multilingual
- Repositorio GitHub complementario (referenciado en la model card, `docs/11-ringkasan-hasil.md`): no disponible como URL directa en la información proporcionada.

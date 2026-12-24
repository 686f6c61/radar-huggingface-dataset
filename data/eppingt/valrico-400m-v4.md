# eppingt/Valrico-400M-v4

## Resumen

Valrico-400M-v4 es un encoder de 395,89 millones de parámetros entrenado para puntuar opciones de forma calibrada en una sola pasada (single-pass option scoring). Lo desarrolla Timothy Epping (usuario `eppingt` en Hugging Face) y deriva de `jhu-clsp/ettin-encoder-400m`, un encoder de la familia ModernBERT con ventana de 8.192 tokens y licencia Apache-2.0. El modelo está orientado a decisiones estructuradas: dado un registro (ticket, formulario, informe), una pregunta de política y un conjunto de opciones, devuelve una distribución de probabilidad sobre las opciones.

Su relevancia práctica radica en que sustituye a un LLM generativo en tareas de enrutamiento y clasificación con reglas, con una latencia muy baja: 8,8 ms de mediana en una RTX PRO 6000 en el proceso único evaluado por el autor. El repositorio incluye además código auxiliar (`valrico.py`, `valrico_engine.py`, `ops_router.py`, `record_trim.py`) para enrutamiento estructurado local, recorte de registros largos consciente de la consulta y guardas de campos ausentes.

El modelo está entrenado únicamente en inglés y se publica bajo licencia Apache 2.0. El autor recomienda la versión posterior Valrico-400M-v5 como reemplazo directo, con un Decision Index de 27,75 frente a 26,94 de esta versión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de tipo transformer (familia ModernBERT, derivado de `jhu-clsp/ettin-encoder-400m`) |
| Parametros totales | 395.892.737 (metadatos del Hub) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; no se documentan cuantizaciones específicas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`; tamaño del repositorio 0,8 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde a `jhu-clsp/ettin-encoder-400m`, un encoder ModernBERT de ~400 millones de parámetros con atención de contexto largo de 8.192 tokens. Sobre esa base, el autor ha realizado un ajuste fino orientado a token-classification y a puntuación calibrada de opciones en una única pasada, no a generación autoregresiva. El pipeline declarado en el Hub es `other`, y los tags incluyen `valrico`, `modernbert`, `decision`, `calibrated` y `long-context`.

El material disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo base declarado es `eppingt/Valrico-400M-v2`, a su vez ajustado sobre `jhu-clsp/ettin-encoder-400m`. Como innovaciones técnicas documentadas destacan: la puntuación de opciones calibrada en una sola pasada, el modo `symmetrize` del motor de inferencia, el recorte de registros largos (hasta 8.192 tokens) condicionado por la consulta y las guardas de presencia de campos (`FieldPresenceGuard`) para detectar información ausente antes de decidir.

## Capacidades

- Puntuación calibrada de opciones: devuelve probabilidades sobre un conjunto finito de opciones (por ejemplo, niveles de SLA P1-P4) dada una pregunta de política y un registro.
- Clasificación y enrutamiento estructurado: suitable para decidir categorías, prioridades o destinos en flujos operativos.
- Manejo de contexto largo: ventana de 8.192 tokens con recorte de registros largos consciente de la consulta (`trim_long_records`).
- Enrutamiento de operaciones (`ops_router`): decisión determinista con reglas y umbrales.
- Guardas de campos ausentes: detección de campos requeridos que faltan en el registro.
- Modo calibración simétrica (`symmetrize=True`).
- Inferencia de una sola pasada con latencia muy baja.
- Solo inglés; no se documentan capacidades multilingües.
- No se documentan tool calling, agentes ni razonamiento multi-paso generativo.

## Casos de uso

- Priorización de tickets de servicio: dado un ticket con número de clientes afectados y severidad, el modelo puntúa la opción de SLA (P1-P4) aplicando la política indicada en la pregunta; es adecuado porque la tarea es de elección entre opciones discretas y requiere baja latencia.
- Enrutamiento de incidencias en operaciones: con `ops_router` y `ValricoEngine`, se clasifica un registro en la cola o el equipo responsable usando reglas deterministas y umbrales de confianza.
- Clasificación de formularios o solicitudes con reglas de negocio: se formula la política como pregunta y las categorías como opciones, y se obtiene una distribución calibrada explotable como confianza.
- Detección de registros incompletos antes de decidir: con `FieldPresenceGuard`, el modelo evita emitir una decisión cuando faltan campos obligatorios (por ejemplo, clientes afectados o severidad).
- Procesamiento de registros largos en lote: el recorte condicionado por la consulta y la ventana de 8.192 tokens permiten procesar expedientes extensos en una sola pasada sin truncar la información relevante.
- Sustitución de un LLM generativo en pipelines de decisión sensibles a coste y latencia: al ser un encoder de ~400 M de parámetros con 8,8 ms de mediana, reduce el coste frente a un LLM para tareas de puntuación entre opciones.
- Auditoría y banca de pruebas de reglas: el modo de calibración `symmetrize` y la salida probabilística permiten evaluar umbrales y consistencia de políticas sobre conjuntos etiquetados.

## Benchmarks y rendimiento

Evaluación publicada por el autor sobre el conjunto público Decision Index 0.3 (140.178 ítems puntuables):

| Metrica | Valor |
|---|---|
| Decision Index | 26,94 |
| Raw | 45,07 |
| Breadth Skill | 23,77 |
| Area Skills (K / L / R / T / A) | 9,08 / 28,34 / 45,90 / 39,43 / 8,71 |
| Latencia en proceso único (1x RTX PRO 6000) | 8,8 ms mediana; 16,2 ms media; 38,8 ms p95 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible. La versión posterior Valrico-400M-v5 reporta un Decision Index de 27,75 sobre el mismo índice, frente a 26,94 de esta versión.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 0,8 GB en pesos de 8 bits y unas 1,6 GB en FP16 considerando solo los pesos (395,89 M de parámetros); el pico real depende del tamaño de lote y de los 8.192 tokens de contexto.
- GPU recomendadas: la evaluación publicada se realizó en una RTX PRO 6000. Por su tamaño, cualquier GPU con más de 2 GB de VRAM es suficiente para pesos en FP16, y una GPU de consumo (RTX 3060, RTX 4060, RTX 4090) puede ejecutarlo con holgura.
- Caben en GPU de consumo, incluso en modelos de portátil con 4 GB de VRAM en cuantizaciones de 8 bits, siempre que se ajuste el tamaño de lote.
- Opciones de despliegue: la librería `transformers` es la vía documentada; el modelo incluye código propio (`valrico.py`, `valrico_engine.py`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, por lo que no hay constancia de despliegue con esos motores.
- Latencia medida: 8,8 ms de mediana y 38,8 ms p95 en proceso único sobre una RTX PRO 6000. No se ha publicado throughput en tokens por segundo ni latencia en GPU de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decision Index | Licencia | Notas |
|---|---|---|---|---|---|
| Valrico-400M-v4 | 395,89 M | 8.192 | 26,94 | Apache 2.0 | Esta ficha |
| Valrico-400M-v5 | ~400 M (no detallado) | No disponible | 27,75 | Apache 2.0 | Reemplazo directo según el autor |
| jhu-clsp/ettin-encoder-400m | ~400 M | 8.192 | No disponible | Apache 2.0 | Modelo base, sin ajuste para elección calibrada de opciones |
| Valrico-2B-v1 | ~2B (no detallado) | No disponible | No disponible | No disponible en la información | Variante mayor basada en Gemma-4 |
| Valrico-26B-v1.0 | ~26B (no detallado) | No disponible | No disponible | No disponible en la información | Variante mayor basada en Gemma-4 |

No se dispone de comparativas con clasificadores de encoders estándar (DeBERTa, ModernBERT generalista) sobre el Decision Index porque ese índice solo se ha publicado para la familia Valrico.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el entrenamiento es solo en inglés, por lo que cualquier uso en otros idiomas no está soportado y puede degradar la calibración.
- Riesgo de alucinación: al ser un encoder de puntuación y no un generador, no produce texto libre; el riesgo principal es la sobreconfianza en la distribución de probabilidad cuando faltan campos, de ahí la guarda `FieldPresenceGuard`.
- Limitaciones de contexto: la ventana es de 8.192 tokens y la información indica recorte de registros largos; los tokens descartados por el recorte pueden contener datos relevantes.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y conservación del aviso; el modelo deriva de `jhu-clsp/ettin-encoder-400m`, también Apache-2.0.
- Caveat de versión: el autor indica que hay una versión más reciente (Valrico-400M-v5) como reemplazo directo, con mejor Decision Index; esta versión debería considerarse obsoleta para nuevos despliegues.
- Fiabilidad: el Decision Index de 26,94 y puntuaciones de área como 9,08 (K) y 8,71 (A) indican rendimiento muy desigual entre áreas; conviene validar con datos propios antes de llevarlo a producción.
- No se documenta cuantización oficial ni soporte de motores de inferencia como vLLM u Ollama, por lo que el despliegue debe hacerse con `transformers` y el código propio incluido.
- El código del motor (`valrico.py`, `valrico_engine.py`, `ops_router.py`, `record_trim.py`) se distribuye junto con el modelo; conviene revisarlo antes de ejecutarlo en entornos de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eppingt/Valrico-400M-v4
- Versión posterior recomendada: https://huggingface.co/eppingt/Valrico-400M-v5
- Modelo base (encaje previo): https://huggingface.co/eppingt/Valrico-400M-v2
- Modelo base de arquitectura: https://huggingface.co/jhu-clsp/ettin-encoder-400m
- Variante mayor: https://huggingface.co/eppingt/Valrico-2B-v1
- Variante mayor: https://huggingface.co/eppingt/Valrico-26B-v1.0

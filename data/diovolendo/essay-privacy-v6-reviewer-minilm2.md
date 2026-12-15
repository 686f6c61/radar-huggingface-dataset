# DIOVOLENDO/essay-privacy-v6-reviewer-minilm2

## Resumen

`essay-privacy-v6-reviewer-minilm2` es un clasificador de secuencias basado en MiniLM2, afinado por el usuario DIOVOLENDO a partir del modelo `cross-encoder/nli-MiniLM2-L6-H768`. Su tarea es revisar, en contexto local de ±160 caracteres, si un fragmento candidato a información personal identificable (PII) pertenece realmente al estudiante o remitente, o si por el contrario es una referencia pública, una cita académica, una dirección institucional o un marcador de ejemplo. Devuelve una de tres etiquetas: `PRIVATE`, `NON_PRIVATE` o `UNCERTAIN`.

El modelo se concibe como la mitad "revisora" de un sistema de dos piezas: un localizador (Model B, basado en DeBERTa) que detecta los fragmentos candidatos y este revisor que decide si deben protegerse o no. Se entrenó sobre 8.061 contextos que combinan pares de revisión de nombres y campos, pares de frontera `NAME_STUDENT`/`ID_NUM`, atribuciones académicas públicas reales del Essex Student Journal y contextos reales de `URL_PERSONAL` con contrastes duros de URL públicas.

Con 82,1 millones de parámetros, ventana de 192 tokens y licencia Apache-2.0, es un modelo pequeño y desplegable en CPU o en GPU de consumo, pensado para asistir en la revisión humana de redacciones en inglés, no para decidir de forma automática sobre redacciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo RoBERTa/MiniLM2 (secuencia, clasificación de 3 clases) |
| Parametros totales | 82.120.707 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 192 tokens (según ejemplo de uso con `max_length=192`); ventana de contexto local ±160 caracteres |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamaño del repo: 0,3 GB) |
| Modelo base | cross-encoder/nli-MiniLM2-L6-H768 |
| Pipeline | text-classification |
| Etiquetas de salida | 0 = PRIVATE, 1 = NON_PRIVATE, 2 = UNCERTAIN |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia MiniLM2 (6 capas, dimensión oculta 768, ~82 M de parámetros) derivado de `cross-encoder/nli-MiniLM2-L6-H768`, adaptado a una cabeza de clasificación de tres clases. Recibe como entrada una cadena que describe el tipo de entidad candidata seguido del contexto local (`±160` caracteres), y produce una distribución de probabilidad sobre `PRIVATE`, `NON_PRIVATE` y `UNCERTAIN`.

El conjunto de entrenamiento de la versión V6 reúne 8.061 contextos procedentes de cuatro fuentes: pares originales de revisión de nombres y campos de múltiples fuentes, `compact_boundary_r4/train` (960 pares públicos y 576 privados de frontera `NAME_STUDENT`/`ID_NUM`), 35 atribuciones académicas públicas reales del Essex Student Journal y contextos reales de `URL_PERSONAL` (PIILO y muestreo de `compact_r6`) emparejados con contrastes de URL pública difíciles. No se documentan detalles como número exacto de tokens de entrenamiento, función de pérdida, hiperparámetros ni si hubo RLHF o DPO; en un clasificador de este tipo no suele haberlos.

La mejora principal respecto a la versión V4 se centra en reducir falsos `NON_PRIVATE` sobre entidades realmente privadas: los `URL_PERSONAL` de oro marcados como `NON_PRIVATE` bajan de 45 a 0 en `CRAPII challenge`, de 64 a 0 en `external 556`, de 5 a 0 en `PIILO test` y de 4 a 0 en `real 60`; los `ID_NUM` de oro marcados como `NON_PRIVATE` bajan de 4 a 0 en `boundary 192` y de 6 a 0 en `external 556`.

## Capacidades

- Clasificación en tres clases de fragmentos candidatos a PII (`PRIVATE`, `NON_PRIVATE`, `UNCERTAIN`) en contexto local de ±160 caracteres.
- Revisión de siete tipos de entidad, entre ellos `NAME_STUDENT`, `ID_NUM` y `URL_PERSONAL`.
- Distinción entre datos del estudiante o remitente y referencias públicas (autores citados, direcciones institucionales, marcadores de ejemplo).
- Salida probabilística (softmax) que permite umbralizar la decisión, por ejemplo `PRIVATE` con confianza ≥ 0,95.
- Uso como asistente de revisión con humano en el bucle: `NON_PRIVATE` y `UNCERTAIN` se presentan como pistas de interfaz, no como borrado automático.
- Soporte de inferencia en CPU o GPU con `transformers` (AutoModelForSequenceClassification y AutoTokenizer).
- No documentado: tool calling, agentes, razonamiento multi-paso, visión, audio, modo thinking ni capacidades multilingües más allá del inglés.

## Casos de uso

- Revisión de redacciones académicas en inglés: integrar el modelo en un flujo donde un localizador propone fragmentos candidatos y este revisor decide si son `PRIVATE`, `NON_PRIVATE` o `UNCERTAIN` antes de mostrar sugerencias de redacción al estudiante o al corrector.
- Asistencia a la anonimización previa a evaluación: usar la probabilidad de `PRIVATE` como señal para resaltar nombres, identificadores y URLs personales en textos que se van a corregir a ciegas, dejando la decisión final a un revisor humano.
- Distinción de citas y referencias públicas: evitar que un sistema de privacidad marque como PII a autores citados, direcciones institucionales o URLs de referencia públicas, gracias a los pares de contraste de URL pública incluidos en el entrenamiento.
- Filtrado de falsos positivos en pipelines de DLP: como segunda etapa tras un detector de entidades, reducir el número de alertas sobre fragmentos que en realidad son referencias públicas o marcadores de ejemplo.
- Revisión de identificadores numéricos en entregas: detectar `ID_NUM` que no deben publicarse, un caso en el que la versión V6 elimina los falsos `NON_PRIVATE` documentados en `boundary 192` y `external 556`.
- Demo interactiva con Streamlit: el autor menciona una aplicación Streamlit donde el Model A opera de forma conservadora, añadiendo protección solo con `PRIVATE` de alta confianza y mostrando pistas de revisión para el resto.
- Etiquetado asistido para construir datasets de privacidad: usar las predicciones con umbral de confianza para preetiquetar contextos y acelerar la anotación humana de nuevos corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de reducción de falsos `NON_PRIVATE` sobre conjuntos internos (`CRAPII challenge`, `external 556`, `PIILO test`, `real 60`, `boundary 192`), sin valores de precisión, recall ni F1 globales.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (82 M de parámetros, ~330 MB de pesos); en fp16 o bf16, alrededor de 165 MB más el overhead de activaciones.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona sin problema en RTX 3060, RTX 4090, A100 o H100, aunque el modelo está sobredimensionado para estas últimas.
- Cabe en GPU de consumo y también en CPU: al ser un encoder de 6 capas con contexto de 192 tokens, la inferencia en CPU es viable para volúmenes moderados.
- Opciones de despliegue: `transformers` (AutoModelForSequenceClassification), y en principio cualquier servidor compatible con modelos de clasificación de Hugging Face (TGI, FastAPI con `transformers`, ONNX Runtime). No se documentan variantes GGUF para llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DIOVOLENDO/essay-privacy-v6-reviewer-minilm2 | 82,1 M | 192 tokens (±160 caracteres de contexto local) | Clasificación PII en 3 clases | Apache-2.0 | Hugging Face |
| cross-encoder/nli-MiniLM2-L6-H768 (modelo base) | ~82 M | 512 tokens (típico de MiniLM2) | NLI / inferencia de lenguaje natural | Apache-2.0 | Hugging Face |
| DIOVOLENDO/essay-privacy-v6-locator-deberta (Model B) | no disponible | no disponible | Localización de entidades PII | no disponible | Hugging Face |

El modelo base es un cross-encoder de NLI genérico; este fine-tuning lo especializa en la revisión de contexto de PII. El Model B del mismo autor es complementario (localiza), no alternativo: el flujo completo combina ambos. No se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- Diseñado exclusivamente para redacciones en inglés; no se documenta soporte para otros idiomas.
- La propia model card advierte de que no se use `NON_PRIVATE` para eliminar redacciones automáticamente sin revisión humana; el modelo es un asistente de revisión con humano en el bucle.
- Riesgo de alucinación y de clasificación errónea en contextos ambiguos: la clase `UNCERTAIN` existe precisamente para señalar esos casos, pero un umbral mal calibrado puede convertirla en `PRIVATE` o `NON_PRIVATE`.
- Ventana de contexto muy corta (±160 caracteres, 192 tokens): la decisión depende solo del entorno local del fragmento, sin información del documento completo.
- Sesgos conocidos: no se documentan sesgos específicos, pero el entrenamiento se apoya en fuentes concretas (Essex Student Journal, PIILO, `compact_boundary_r4`) que pueden no representar todos los dominios académicos.
- Licencia Apache-2.0: permite uso comercial con atribución; el modelo base también es Apache-2.0.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validación externa muy limitados.
- No se documentan cuantizaciones ni formatos alternativos a safetensors, lo que limita su despliegue en entornos sin PyTorch o `transformers`.

## Enlaces

- Hugging Face: https://huggingface.co/DIOVOLENDO/essay-privacy-v6-reviewer-minilm2
- Repositorio GitHub: https://github.com/DiovolendoQwQ/essay-privacy-check
- Modelo compañero (Model B, localizador): https://huggingface.co/DIOVOLENDO/essay-privacy-v6-locator-deberta
- Modelo base: https://huggingface.co/cross-encoder/nli-MiniLM2-L6-H768

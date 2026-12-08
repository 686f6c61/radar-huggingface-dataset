# lamialamia/rst-DeBERTA

## Resumen

rst-DeBERTA es un modelo de clasificación de secuencias basado en DeBERTa-v3-base, ajustado por el usuario lamialamia para la tarea de clasificación de relaciones de discurso bajo el formalismo RST (Rhetorical Structure Theory). El modelo resuelve un problema concreto de procesamiento del discurso: dado un par de unidades de discurso elementales (EDU), predecir cuál de las 22 relaciones retóricas las conecta (por ejemplo, elaboración, contraste o causa). Se distribuye con licencia Apache 2.0 y un total de 184.439.062 parámetros en formato safetensors.

El ajuste se realizó sobre pares de EDUs fusionados de los corpus GUM y SciDTB, con una partición estratificada 80/10/10 (semilla 42) y un conjunto de test de 2.045 pares. El repositorio incluye el tokenizador, los pesos del clasificador y un `label_encoder.pkl` que mapea los índices de salida a los nombres de las 22 etiquetas RST.

Es relevante para pipelines de análisis del discurso, resumen abstractivo y generación con coherencia estructural, donde la identificación de relaciones retóricas entre cláusulas es un paso previo habitual. No obstante, la model card no publica métricas de rendimiento finales (los campos de accuracy y F1-macro aparecen sin rellenar), por lo que su calidad debe validarse de forma independiente antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base) con atención disentangled y cabeza de clasificación de secuencias |
| Parametros totales | 184.439.062 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (la model card no especifica; DeBERTa-v3-base admite hasta 512 tokens de entrada) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en fp32/fp16) |
| Idiomas soportados | inglés (`language: en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea | Clasificación de relaciones de discurso RST (22 clases) |
| Corpus de entrenamiento | GUM + SciDTB (pares de EDUs fusionados) |
| Tamaño del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El modelo parte de DeBERTa-v3-base, un transformer encoder que sustituye la atención estándar por atención disentangled de dos componentes (contenido y posición relativa) y emplea una variante de embeddings de posición relativos. Sobre esta base se añade una cabeza de clasificación de secuencias con 22 salidas, una por cada relación RST del esquema utilizado.

El ajuste se realizó sobre pares de EDUs fusionados de los corpus GUM (géneros variados, principalmente inglés general) y SciDTB (discurso científico), con una partición estratificada 80/10/10 y semilla 42, generando un conjunto de test de 2.045 pares. El script de entrenamiento está disponible en el repositorio GitHub del autor (`training/fine_tune_deberta_rst_v2.py`). La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (poco habituales en tareas de clasificación). Tampoco se documentan innovaciones técnicas adicionales más allá del ajuste supervisado estándar con `AutoModelForSequenceClassification`.

## Capacidades

- Clasificación de relaciones de discurso RST en 22 clases a partir de un par de EDUs (premisa y hipótesis, o unidad núcleo y unidad satélite).
- Procesamiento de pares de textos en inglés mediante el tokenizador de DeBERTa-v3.
- Salida de logits por clase, compatible con `argmax` y con el `label_encoder.pkl` incluido para recuperar el nombre de la etiqueta.
- Integración directa con la librería `transformers` mediante `AutoTokenizer` y `AutoModelForSequenceClassification`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo discriminativo de clasificación.
- No dispone de capacidades multimodales (visión, audio) ni de modo thinking.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Análisis del discurso en artículos científicos: dado un par de cláusulas de un paper de SciDTB, el modelo predice la relación retórica (por ejemplo, evidencia o contraste), lo que permite construir árboles de discurso para estudiar la estructura argumentativa.
- Resumen abstractivo con coherencia estructural: integrado como módulo previo, identifica relaciones núcleo-satélite entre oraciones para decidir qué contenido conservar y qué descartar en la generación del resumen.
- Evaluación de coherencia en textos generados: comparar las relaciones RST predichas entre oraciones consecutivas de un texto sintético con las esperadas en un corpus de referencia para detectar incoherencias.
- Anotación asistida de corpus RST: el modelo propone etiquetas para pares de EDUs que un anotador humano revisa, reduciendo el coste de construir nuevos corpus de discurso.
- Análisis de argumentación en textos divulgativos: clasificar relaciones de contraste y concesión entre premisas para extraer la estructura argumental de un documento.
- Segmentación y enlazado en pipelines de NLP: como componente de un sistema mayor que primero segmenta el texto en EDUs y después usa este modelo para enlazarlas y construir el grafo de discurso.
- Filtrado de pares de oraciones en tareas de paráfrasis o entailment: la relación retórica predicha puede usarse como señal auxiliar para descartar pares con relaciones incompatibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye los campos `Test accuracy: [ACCURACY]` y `F1-macro: [F1-MACRO]` sin rellenar, por lo que no hay métricas verificables de accuracy ni de F1-macro sobre el conjunto de test de 2.045 pares. Tampoco se aportan comparaciones con otros modelos de clasificación RST.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,7 GB de pesos (184 M de parámetros), más activaciones; en la práctica, menos de 2 GB para batches pequeños.
- VRAM estimada en fp16: alrededor de 0,4 GB de pesos, holgadamente por debajo de 1 GB para inferencia en batch 1.
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060 de 12 GB o superior permite batches grandes. Para entrenamiento o fine-tuning, se recomienda una RTX 4090, A100 o H100.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: `transformers` con PyTorch nativo, `optimum` con ONNX Runtime, `text-embeddings-inference` no aplica (no es un modelo de embeddings), `vLLM` no es adecuado (modelo discriminativo), `llama.cpp` y `Ollama` no soportan esta arquitectura de clasificación.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al tratarse de un encoder de 184 M de parámetros, se espera un throughput alto en GPU (cientos de pares por segundo en batch), pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rst-DeBERTA | 184 M | no disponible | Clasificación RST 22 clases (GUM + SciDTB) | Apache 2.0 | Hugging Face |
| DeBERTa-v3-base (base sin ajustar) | 184 M | 512 tokens | Modelo base, sin cabeza de clasificación RST | MIT | Hugging Face (microsoft/deberta-v3-base) |
| Modelos RST basados en RoBERTa o BERT publicados en la literatura | variable | 512 tokens | Clasificación RST sobre RST-DT u otros corpus | variable | repositorios académicos |

No se dispone de datos de rendimiento comparativo entre rst-DeBERTA y alternativas, ya que la model card no publica métricas. La comparación con DeBERTa-v3-base es directa en arquitectura y tamaño, pero no en tarea. No se han identificado en la información disponible otros modelos públicos específicos de clasificación RST con 22 clases entrenados sobre GUM + SciDTB.

## Limitaciones y advertencias

- La model card no publica accuracy ni F1-macro, por lo que no es posible verificar la calidad del ajuste sin evaluarlo de forma independiente.
- El modelo está entrenado únicamente en inglés (`language: en`); su uso en castellano u otros idiomas no está respaldado por la documentación.
- El conjunto de entrenamiento combina GUM y SciDTB, lo que puede introducir sesgos de dominio hacia texto científico y géneros concretos; el rendimiento en otros dominios (conversación, redes sociales) es desconocido.
- Al ser un clasificador de 22 clases, puede confundir relaciones semánticamente próximas (por ejemplo, elaboración frente a circunstancia), especialmente en pares ambiguos.
- No es un modelo generativo: no produce texto, por lo que no puede alucinar contenido, pero sí puede asignar etiquetas erróneas con alta confianza.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar la procedencia de los corpus GUM y SciDTB para cumplir con sus respectivas licencias.
- El repositorio tiene solo 50 descargas y 0 likes, lo que indica poca validación por parte de la comunidad; se recomienda evaluar en un conjunto de test propio antes de integrarlo en producción.
- El contexto máximo no está documentado en la model card; se asume el límite de 512 tokens de DeBERTa-v3-base, pero no está confirmado por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lamialamia/rst-DeBERTA
- Repositorio GitHub con el script de entrenamiento: https://github.com/Lamia-dev-doc/discourse-graph-rst
- Modelo base DeBERTa-v3-base: https://huggingface.co/microsoft/deberta-v3-base

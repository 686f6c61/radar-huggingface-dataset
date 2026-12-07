# khushnuddurdana/fs-category-roberta

## Resumen

fs-category-roberta es un modelo de clasificación de texto multietiqueta desarrollado por el usuario de Hugging Face khushnuddurdana. Se trata de un fine-tuning de roberta-base (124,6 millones de parámetros) orientado a etiquetar fragmentos de documentos financieros —concretamente presentaciones a la SEC— con cuatro categorías de "banderas rojas" contables: reconocimiento de ingresos (revenue_recognition), empresa en funcionamiento (going_concern), partes relacionadas (related_party) y liquidez (liquidity). Forma parte de un proyecto mayor denominado "Feature 3: Red-Flag Category Tagger".

El modelo resuelve un problema acotado pero relevante en el análisis automatizado de informes financieros: dado un fragmento de texto ya marcado como sospechoso, asignarle una o varias categorías de riesgo contable. La aproximación es deliberadamente pragmática: las etiquetas de entrenamiento provienen de reglas de palabras clave, por lo que el modelo aprende esencialmente a reproducir esas reglas con tolerancia a variaciones de redacción.

Es relevante ahora por su transparencia metodológica: la model card documenta un fallo de colapso en el entrenamiento baseline (recall 0,00 en dos clases) y su corrección posterior mediante reponderación de clases, con métricas de verificación en un conjunto retenido de 81 filas. El modelo tiene un alcance limitado (inglés, dominio financiero muy específico, corpus de entrenamiento pequeño) y no debe confundirse con un sistema de detección de fraude de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa base), clasificación multietiqueta con activación sigmoide |
| Parametros totales | 124.648.708 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (roberta-base admite hasta 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | FacebookAI/roberta-base |
| Pipeline | text-classification |
| Etiquetas | revenue_recognition, going_concern, related_party, liquidity |
| Umbral de decisión | 0,5 (sigmoide por etiqueta) |
| Dataset de entrenamiento | amitkedia/Financial-Fraud-Dataset |
| Tamano del repositorio | 1,0 GB |
| Descargas | 54 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning estándar de roberta-base, un transformer encoder de 12 capas y 124,6 millones de parámetros. La cabeza de clasificación es multietiqueta: cada una de las cuatro categorías se predice de forma independiente mediante una sigmoide con umbral 0,5, de modo que un mismo fragmento puede recibir varias etiquetas simultáneamente. El texto de entrada se preprocesa de forma agresiva: minúsculas, sin puntuación, sin stopwords y sustitución de todos los números por el token `num`.

Los datos de entrenamiento son fragmentos de empresas fraudulentas que contienen al menos una palabra clave de categoría: 665 ejemplos de entrenamiento, 170 de evaluación y 81 de verificación. Las etiquetas se generan mediante reglas de palabras clave, no por anotación humana, lo que constituye la limitación metodológica central del modelo. El entrenamiento se realizó en dos fases documentadas: un baseline de 4 épocas que colapsó (recall 0,00 en going_concern y related_party, macro-F1 de 0,458) y una corrección de 8 épocas con reponderación de clases (pos_weight de 1,63 / 3,27 / 4,01 / 0,74), que recuperó las clases raras y elevó el macro-F1 a 0,884 en evaluación. Se probó también una variante entrenada con fragmentos de fraude más FiNER-139, pero rindió peor en verificación (macro-F1 0,727 frente a 0,771), por lo que el repositorio contiene únicamente el modelo "fraud-only fix". No se documenta uso de RLHF, DPO ni decodificación especulativa; no aplica al ser un modelo encoder de clasificación.

## Capacidades

- Clasificación multietiqueta de fragmentos financieros en cuatro categorías de riesgo contable: revenue_recognition, going_concern, related_party y liquidity.
- Asignación simultánea de varias etiquetas a un mismo fragmento (activación sigmoide independiente por clase).
- Procesamiento de texto financiero en inglés con normalización robusta a variaciones numéricas (todos los números se colapsan a `num`).
- Etiquetado de fragmentos previamente marcados como sospechosos dentro de un pipeline de análisis de presentaciones SEC.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agente.
- No dispone de modo de razonamiento (thinking mode), visión ni audio.
- Capacidad multilingüe: únicamente inglés.

## Casos de uso

- Triaje de fragmentos sospechosos en auditoría de presentaciones SEC: el modelo recibe fragmentos ya marcados por un detector previo y les asigna categorías de bandera roja, permitiendo priorizar la revisión humana por tipo de riesgo contable.
- Enrutamiento de alertas a equipos especializados: las etiquetas revenue_recognition o going_concern pueden dirigir el fragmento al equipo de auditoría correspondiente, mientras que liquidity lo envía al equipo de análisis de solvencia.
- Enriquecimiento de pipelines de extracción documental: las etiquetas generadas pueden almacenarse como metadatos junto a cada fragmento para facilitar búsquedas y filtrados posteriores en bases de datos financieras.
- Preetiquetado para anotación humana: el modelo puede generar etiquetas iniciales que los analistas revisan y corrigen, reduciendo el coste de anotación en la construcción de datasets supervisados de mayor calidad.
- Monitorización de cambios en informes periódicos: al aplicarse sobre los mismos fragmentos en informes sucesivos, permite detectar la aparición o desaparición de categorías de riesgo entre ejercicios.
- Filtrado en herramientas de due diligence: integrado en un flujo de revisión de empresas objetivo, ayuda a localizar rápidamente las secciones con señales de reconocimiento de ingresos agresivo o dudas sobre la continuidad del negocio.
- Investigación académica sobre detección de fraude financiero: sirve como baseline reproducible y documentado para comparar aproximaciones basadas en reglas frente a modelos supervisados.

## Benchmarks y rendimiento

Resultados reportados en la model card. El conjunto de evaluación contiene 170 filas de fraude y el de verificación 81 filas de fraude.

| Modelo | Conjunto | Accuracy | Macro-F1 |
|---|---|---|---|
| Baseline (4 épocas) | Evaluación (fraude) | No disponible | 0,458 |
| Fix (8 épocas, pos_weight) | Evaluación (fraude) | No disponible | 0,884 |
| Fraud-only fix (este repositorio) | Verificación | 0,840 | 0,771 |
| Combined fraud + FiNER | Verificación | 0,840 | 0,727 |

Recall por clase del modelo fix en evaluación: revenue_recognition 0,97; going_concern 0,62 (13 filas); related_party 0,78 (9 filas); liquidity 0,99. La model card indica una brecha de desequilibrio de 0,38 entre clases. No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K, ya que el modelo no está orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB de pesos (124,6 M de parámetros × 4 bytes), más overhead de activaciones y tokenizador; en la práctica cabe holgadamente en cualquier GPU consumer.
- En fp16: aproximadamente 0,25 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090, T4 o incluso CPU son suficientes para inferencia por lotes.
- Cabe en GPU consumer sin problema; también es viable en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (PyTorch), vLLM no aplica de forma habitual para encoders de clasificación, pero es compatible con Text Embeddings Inference (TEI) de Hugging Face y con ONNX Runtime; conversión a GGUF posible aunque no documentada por el autor.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en GPU (miles de fragmentos por segundo en lote) y decenas por segundo en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fs-category-roberta | 124,6 M | No disponible (roberta-base hasta 512) | Clasificación multietiqueta de banderas rojas financieras | MIT | Hugging Face |
| roberta-base (base) | 124,6 M | 512 tokens | Modelo base generalista, requiere fine-tuning | MIT | Hugging Face |
| FinBERT | ~110 M | 512 tokens | Análisis de sentimiento financiero | Apache 2.0 (según variante) | Hugging Face |
| Modelos de clasificación financiera multietiqueta de terceros | Variable | Variable | Etiquetado de riesgos contables | Variable | No disponible |

La comparación directa con alternativas específicas de etiquetado de banderas rojas contables no está disponible en la información proporcionada. FinBERT y roberta-base se incluyen como referencias de la misma familia y tamaño, pero no cubren la misma tarea.

## Limitaciones y advertencias

- Las etiquetas de entrenamiento provienen de reglas de palabras clave; el modelo aprende esencialmente a reproducir esas reglas, no a detectar fraude real.
- El modelo siempre emite categorías para un fragmento marcado, incluso cuando no hay ninguna palabra clave presente, lo que puede generar falsos positivos.
- Soportes de validación muy pequeños en dos clases: related_party tiene solo 4 filas de verificación y going_concern 13 en evaluación, por lo que sus métricas de recall son poco fiables (los scores pueden variar entre 8 y 11 puntos por fila).
- Persiste un desequilibrio entre clases (brecha de 0,38 en evaluación) pese a la reponderación.
- Corpus de entrenamiento reducido (665 ejemplos) y restringido a empresas fraudulentas, lo que limita la generalización a otro tipo de documentos o a empresas no fraudulentas.
- Solo inglés; no soporta otros idiomas.
- No debe utilizarse como sistema de detección de fraude autónomo ni como base para decisiones legales o de inversión sin revisión humana.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos al corpus de entrenamiento.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de etiquetado espurio en fragmentos sin señales reales.
- El repositorio tiene muy poca tracción (54 descargas, 0 likes), por lo que no existe validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/khushnuddurdana/fs-category-roberta
- Modelo base roberta-base: https://huggingface.co/FacebookAI/roberta-base
- Dataset de entrenamiento: https://huggingface.co/datasets/amitkedia/Financial-Fraud-Dataset
- Paper de RoBERTa: https://arxiv.org/abs/1907.11692
- Repositorio de referencia de RoBERTa (fairseq): https://github.com/facebookresearch/fairseq/tree/main/examples/roberta
- No se han encontrado papers, blogs, repositorios ni demos adicionales específicos del modelo en la información disponible.

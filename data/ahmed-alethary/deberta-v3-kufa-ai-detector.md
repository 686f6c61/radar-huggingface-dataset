# Ahmed-Alethary/deberta-v3-kufa-ai-detector

## Resumen

DeBERTa-v3 KUFA AI-text detector es un modelo de clasificación de texto desarrollado por Ahmed A. Alethary (y coautor Ahmed H. Aliwy) que parte de `microsoft/deberta-v3-base` y se afina sobre el dataset KUFA para distinguir documentos en inglés escritos por humanos (etiqueta 0) de documentos generados por IA (etiqueta 1). Está pensado para detección de texto generado por máquina a nivel de documento, con un pipeline de preprocesado reproducible y un umbral de decisión calibrado en validación (0,46, F1 de validación de 0,9964).

El modelo cuenta con 184.423.682 parámetros, una ventana de entrada de 512 tokens tras truncado y se distribuye en formato safetensors bajo licencia MIT. Su relevancia radica en que ofrece una alternativa abierta y ligera (repo de 0,7 GB) para tareas de moderación de contenido, control de integridad académica o filtrado de reseñas generadas automáticamente, con un flujo de normalización explícito que reduce la variabilidad del texto de entrada.

La ficha se basa únicamente en la información publicada en el Hub y en la model card; los apartados sin datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3 (transformer encoder con atención desacoplada), base fine-tuned para clasificación de secuencias |
| Parametros totales | 184.423.682 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (entrada truncada a `max_length=512`) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | `microsoft/deberta-v3-base` |
| Pipeline | text-classification |
| Dataset de entrenamiento | `Ahmed-Alethary/Kufa_Dataset` |
| Umbral de decisión | 0,46 (seleccionado en validación por F1 máximo) |
| Tamaño del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El modelo es un encoder DeBERTa-v3-base (arquitectura transformer con atención desacoplada y embeddings mejorados) adaptado a clasificación binaria mediante una cabeza de `AutoModelForSequenceClassification` con dos clases. Se ha afinado sobre el dataset KUFA con splits fijos de entrenamiento y validación. Los hiperparámetros documentados son: 5 épocas, batch size 32, learning rate 2e-5, entropía cruzada ponderada por clase (class-weighted cross-entropy) y semilla 42.

El flujo de inferencia exige aplicar una normalización determinista antes de tokenizar: eliminación de caracteres invisibles Unicode (zero-width y controles de dirección), sustitución de citas, URLs, correos y emojis por espacios, normalización NFKC, expansión de contracciones inglesas, eliminación de comas no numéricas, sustitución de signos de puntuación y colapso de espacios. Este preprocesado es parte del contrato del modelo y debe replicarse en producción para mantener las métricas esperadas. La model card cita el artículo asociado "SupCon-Attn: Supervised Contrastive Sentence Encoding with Attention-Pooled Document Classification for AI-Generated Text Detection and Sentence-Level Interpretation" (IJIES, 2027, doi:10.22266/ijies2027.0131.49).

## Capacidades

- Clasificación binaria de documentos en inglés: humano (0) frente a generado por IA (1).
- Salida de probabilidad (`p_ai`) mediante softmax sobre los logits, con umbral configurable (0,46 por defecto).
- Detección a nivel de documento (no por frase ni por token), con truncado a 512 tokens.
- Preprocesado reproducible incluido en la model card (normalización Unicode, eliminación de URLs, correos, citas y emojis, expansión de contracciones).
- Compatible con `transformers`, `text-embeddings-inference` y endpoints de Hugging Face.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Moderación de contenido en plataformas: clasificar reseñas, comentarios o publicaciones para marcar posibles textos generados automáticamente antes de revisión humana, aprovechando la salida probabilística para priorizar la cola de revisión.
- Integridad académica: filtrar ensayos o trabajos en inglés como primera señal de alerta ante posible generación por IA, usando el umbral 0,46 como punto de partida y ajustándolo según la tasa de falsos positivos tolerada.
- Detección de spam y contenido sintético en foros: aplicar el modelo en un pipeline de ingesta para etiquetar documentos sospechosos y enrutarlos a un clasificador secundario o a moderadores.
- Control de calidad en generación de contenidos: auditar lotes de artículos producidos por redactores humanos frente a los generados por modelos, comparando la distribución de `p_ai` por fuente.
- Análisis de datasets: etiquetar corpus en inglés para estimar la proporción de texto sintético antes de usarlos en entrenamiento o evaluación, evitando contaminación.
- Filtrado en pipelines de datos para LLM: descartar documentos con alta probabilidad de ser generados por IA en procesos de curación de corpus, con coste de inferencia bajo (modelo de 184 M de parámetros).
- Investigación en detección de IA: servir como baseline reproducible (normalización, umbral y semilla documentados) para comparar con detectores más grandes o multimodales.

## Benchmarks y rendimiento

La model card solo reporta la métrica de validación del umbral seleccionado:

| Metrica | Valor | Conjunto |
|---|---|---|
| F1 | 0,9964 | Validación (umbral 0,46) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Tampoco se reportan métricas en test independiente, precisión, recall ni AUC.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,75 GB solo para pesos (184 M de parámetros), más activaciones; en fp16/bf16 alrededor de 0,4 GB.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y similares, así como en CPU para cargas por lotes pequeñas.
- GPU recomendadas para servicio de alta concurrencia: A100, H100 o L4; para uso interactivo, cualquier GPU con al menos 2 GB de VRAM libre.
- Opciones de despliegue: `transformers` (referencia), `text-embeddings-inference` (etiqueta del Hub), endpoints de Hugging Face; no se documentan recetas para vLLM, llama.cpp u Ollama (no hay pesos GGUF publicados).
- Latencia y throughput: no disponibles en la información proporcionada; al tratarse de un encoder de 184 M de parámetros con entradas de hasta 512 tokens, se espera un coste de inferencia bajo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ahmed-Alethary/deberta-v3-kufa-ai-detector | 184,4 M | 512 tokens | Detección humano/IA (documento, inglés) | MIT | Hugging Face |
| microsoft/deberta-v3-base | 184,4 M | 512 tokens | Modelo base (encoder) | MIT | Hugging Face |
| Detectores de IA basados en RoBERTa (p. ej. fine-tunes de `roberta-base`) | ~125 M | 512 tokens | Detección humano/IA | Variable | Hugging Face (múltiples repos) |

La comparativa se limita a la categoría de encoders fine-tuned para detección de texto generado; no se dispone de métricas comparativas publicadas en la información proporcionada para establecer diferencias de rendimiento frente a alternativas concretas.

## Limitaciones y advertencias

- Entrada truncada a 512 tokens: documentos más largos se evalúan solo por su prefijo, lo que puede degradar la detección si la señal está al final del texto.
- Solo inglés: no hay soporte declarado para otros idiomas.
- El rendimiento depende críticamente de aplicar la normalización exacta de la model card; omitirla o modificarla puede alterar las predicciones.
- Riesgo de alucinación no aplica (es un clasificador), pero sí de falsos positivos y falsos negativos: el umbral 0,46 está calibrado en validación y no se reportan métricas en test independiente.
- Sesgos potenciales derivados del dataset KUFA y de los modelos generadores representados en él; no se documenta análisis de sesgo ni robustez frente a ataques de evasión (parafraseo, edición adversarial).
- Licencia MIT: permite uso comercial, pero se recomienda citar el artículo asociado según la model card.
- Uso responsable: la detección de texto generado por IA no es concluyente y no debería emplearse como única evidencia en decisiones académicas, legales o laborales.
- El modelo tiene un uso muy bajo en el Hub (42 descargas, 2 likes) y fue creado en diciembre de 2026; no hay evidencia pública de validación en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ahmed-Alethary/deberta-v3-kufa-ai-detector
- Dataset KUFA: https://huggingface.co/datasets/Ahmed-Alethary/Kufa_Dataset
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Artículo citado: A. A. Alethary and A. H. Aliwy, "SupCon-Attn: Supervised Contrastive Sentence Encoding with Attention-Pooled Document Classification for AI-Generated Text Detection and Sentence-Level Interpretation," International Journal of Intelligent Engineering and Systems, vol. 20, no. 1, pp. 1092–1113, 2027, doi: 10.22266/ijies2027.0131.49

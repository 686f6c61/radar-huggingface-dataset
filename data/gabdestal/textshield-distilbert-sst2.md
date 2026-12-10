# GabDestal/textshield-distilbert-sst2

## Resumen

TextShield DistilBERT SST-2 es un checkpoint de clasificación de sentimiento en inglés obtenido por ajuste fino de `distilbert-base-uncased` sobre el split de entrenamiento de SST-2 (GLUE). Lo publica GabDestal como parte de TextShield, un estudio sobre robustez adversarial en clasificación de texto, y sirve como uno de los dos modelos de referencia de la demo del proyecto. La tarea es binaria: `0` = negativo, `1` = positivo, con entradas en inglés limitadas a 128 tokens.

El modelo no busca competir en capacidad general, sino servir de línea base limpia (sin entrenamiento adversarial) frente a la que medir la degradación bajo ataques de TextAttack. Con 66.955.010 parámetros y un repositorio de 0,3 GB, es un artefacto pequeño y ligero, pensado para reproducibilidad de experimentos más que para despliegue en producción.

Su relevancia actual es metodológica: documenta con detalle el protocolo de evaluación (ASR bruto y ASR válido corregido por tasa de preservación de etiqueta), publica la semilla, la configuración de entrenamiento y un hash SHA-256 de integridad. Es, por tanto, una ficha útil para quien investigue robustez adversarial o necesite una referencia SST-2 bien trazada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilación de BERT-base) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima de entrada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | distilbert-base-uncased |
| Tarea | clasificación de texto binaria (sentimiento) |
| Etiquetas | 0 = negativo, 1 = positivo |
| Tokenizador | WordPiece, texto en minúsculas |
| Datasets de entrenamiento | stanfordnlp/sst2, SetFit/sst2 (evaluación) |
| Tamaño del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

DistilBERT es un encoder transformer de 6 capas obtenido por destilación de BERT-base, con la mitad de parámetros que este y sin embeddings de tipo de segmento. Sobre esa base se aplica una cabeza de clasificación de secuencia para dos clases. El tokenizador fuerza minúsculas y trunca a 128 tokens.

El ajuste fino se realizó sobre el split de entrenamiento de SST-2 (GLUE), con 66.977 ejemplos a nivel de frase tras deduplicación y eliminación de fugas, semilla 42, 3 épocas, batch 32, learning rate 2e-05, weight decay 0,01, warm-up del 10 %, longitud máxima 128 y precisión fp16. La selección del modelo se hizo por accuracy en el split de validación de GLUE (872 frases) con early stopping (paciencia de 6 evaluaciones). La configuración está publicada en `configs/distilbert_sst2.yaml` del repositorio del proyecto. No se documenta RLHF, DPO ni entrenamiento adversarial: es explícitamente un checkpoint "limpio" que sirve de contraste.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en frases y reseñas cortas en inglés.
- Salida de probabilidad por clase mediante `pipeline("text-classification")` de Transformers.
- Inferencia rápida y de bajo coste por su tamaño (67 M de parámetros).
- Compatible con Text Embeddings Inference y con endpoints de Hugging Face (`text-embeddings-inference`, `endpoints_compatible` en los tags).
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No soporta tool calling, function calling ni flujos de agentes.
- Multilingüismo: únicamente inglés; el tokenizador `uncased` no está entrenado para otras lenguas.
- Capacidad especial: ninguna más allá de la clasificación; su valor añadido es la trazabilidad de integridad (hash SHA-256 del checkpoint).

## Casos de uso

- Línea base en investigación de robustez adversarial: usar este checkpoint como referencia "limpia" y comparar su accuracy bajo ataques de TextAttack (DeepWordBug, TextFooler, PWWS, back-translation) con variantes entrenadas de forma adversarial. Es exactamente el uso para el que se publicó.
- Reproducción de experimentos académicos: la semilla, la configuración y el hash de integridad permiten replicar los resultados del proyecto TextShield y verificar que el checkpoint descargado es el mismo que se evaluó.
- Filtrado rápido de reseñas en inglés en prototipos: con 67 M de parámetros y 128 tokens de entrada, clasifica fragmentos de reseña de películas con una latencia muy baja en CPU, adecuado para pruebas de concepto y demos.
- Docencia y prácticas de NLP: ejemplo compacto de ajuste fino de un encoder con `Trainer` de Transformers, útil para ilustrar pipelines de clasificación y evaluación con macro-F1.
- Evaluación comparativa de tokenizadores y truncamiento: permite estudiar cómo afecta el límite de 128 tokens y el `uncased` a la clasificación de reseñas largas.
- Componente de un banco de pruebas de robustez: integrarlo en una batería automatizada que mida ASR bruto y ASR válido sobre un subconjunto fijo de test, como hace el autor con 500 frases.
- Verificación de integridad en pipelines MLOps: el hash SHA-256 publicado y el pinneo por commit en la demo sirven de ejemplo de control de procedencia de artefactos.

## Benchmarks y rendimiento

Evaluación sobre el test a nivel de frase de SST-2 (`SetFit/sst2`, 1.821 frases):

| Metrica | Valor |
|---|---|
| Accuracy (checkpoint, semilla 42) | 91,4 % |
| Macro-F1 (checkpoint, semilla 42) | 91,4 % |
| Accuracy media ± desv. (semillas 42/43/44) | 91,9 ± 0,4 % |

Robustez adversarial sobre un subconjunto fijo aleatorio de 500 frases de test, TextAttack 0.3.11, presupuesto de 2.000 consultas. ASR = éxitos / atacados correctamente clasificados antes del ataque; ASR válido = ASR × tasa de preservación de etiqueta estimada con 100 ataques etiquetados manualmente.

| Ataque | Accuracy bajo ataque | ASR | ASR válido | Palabras perturbadas (%) | ASR media 3 semillas |
|---|---|---|---|---|---|
| DeepWordBug (carácter) | 20,4 | 77,8 | 77,8 | 15,4 | 81,6 |
| TextFooler (palabra) | 6,0 | 93,5 | 55,0 | 15,5 | 94,9 |
| PWWS (palabra) | 13,8 | 85,0 | 67,0 | 13,7 | 86,6 |
| Back-translation (frase) | 80,2 | 12,8 | — | 31,9 | 13,5 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 270 MB de pesos (67 M de parámetros × 4 bytes), más activaciones mínimas; en fp16, unos 135 MB.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, GTX 1650, e incluso en CPU con latencias de milisegundos por frase.
- GPU de datacenter (A100, H100) innecesarias salvo para evaluación masiva por lotes o ataques adversariales con muchas consultas.
- Opciones de despliegue: `transformers` con `pipeline`, Text Embeddings Inference (tag `text-embeddings-inference`), endpoints de Hugging Face; no se documentan artefactos GGUF para llama.cpp ni Ollama.
- Throughput y latencia: no disponibles en la información proporcionada; por el tamaño, se espera un rendimiento alto en batch sobre GPU y suficiente para uso interactivo en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TextShield DistilBERT SST-2 (este) | 66,9 M | 128 tokens | 91,4 % (test SetFit/sst2) | Apache 2.0 | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | ~67 M | 512 tokens | no disponible en la información | Apache 2.0 | Hugging Face |
| BERT-base fine-tuned en SST-2 | ~110 M | 512 tokens | no disponible en la información | Apache 2.0 (BERT) | Hugging Face |
| RoBERTa-base fine-tuned en SST-2 | ~125 M | 512 tokens | no disponible en la información | MIT (RoBERTa) | Hugging Face |

La comparación cuantitativa con alternativas no puede completarse porque la información proporcionada no incluye sus resultados en el mismo protocolo. La diferencia principal frente a los checkpoints estándar de SST-2 es el límite de 128 tokens y la documentación exhaustiva de robustez adversarial.

## Limitaciones y advertencias

- Entrenado y evaluado solo en SST-2 (fragmentos de reseñas de películas en inglés): el rendimiento en otros dominios es desconocido.
- No es robusto: los ataques a nivel de palabra voltean la mayoría de las predicciones correctas (ASR de 93,5 % con TextFooler).
- El ASR válido usa una única tasa de preservación de etiqueta por ataque, agrupada sobre modelos (100 etiquetas en total), por lo que es una estimación.
- El autor lo describe como artefacto de investigación de un proyecto de curso, no como modelo de sentimiento para producción.
- Ventana de contexto de 128 tokens: las reseñas largas se truncan y pueden perder la información decisiva.
- Solo inglés y tokenizador `uncased`: no apto para otros idiomas ni para texto sensible a mayúsculas.
- Riesgo de alucinación no aplica en sentido estricto (no genera texto), pero sí de clasificaciones erróneas confiadas en dominios fuera de distribución.
- Sesgos: no se documentan análisis de sesgo; al entrenarse en reseñas de películas, puede heredar sesgos de ese corpus.
- Licencia Apache 2.0: permite uso comercial, pero la advertencia del autor sobre su carácter de artefacto de investigación debe tenerse en cuenta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GabDestal/textshield-distilbert-sst2
- Repositorio del proyecto (código, resultados e informe): https://github.com/GabDestal/textshield
- Dataset de entrenamiento: https://huggingface.co/datasets/stanfordnlp/sst2
- Dataset de evaluación: https://huggingface.co/datasets/SetFit/sst2
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Librería TextAttack: https://github.com/QData/TextAttack
- Paper de DistilBERT: https://arxiv.org/abs/1910.01108
- Paper de BERT: https://arxiv.org/abs/1810.04805

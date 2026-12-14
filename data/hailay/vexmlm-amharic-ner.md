# Hailay/VEXMLM-Amharic-NER

## Resumen

VEXMLM-Amharic-NER es un modelo de reconocimiento de entidades nombradas (NER) para amárico, obtenido mediante fine-tuning de `Hailay/VEXMLM`, una variante de XLM-R con vocabulario extendido para lenguas de escritura ge'ez. Lo desarrolla Hailay Kidu Teklehaymanot (junto con Debela Desalgn Yadeta y Wolfgang Nejdl en la publicación asociada) y resuelve la tarea de clasificación de tokens sobre el corpus MasakhaNER en amárico, con etiquetas PER, ORG, LOC y DATE en formato BIO (9 clases).

Su relevancia radica en dos factores. Primero, aborda una lengua de bajos recursos con una estrategia de expansión de vocabulario: al modelo base se le añadieron 30.000 subtokens ge'ez al SentencePiece original, alcanzando un vocabulario de 280.002 unidades, lo que reduce la fragmentación de palabras amáricas respecto a XLM-R estándar. Segundo, publica cinco checkpoints independientes (semillas 42 a 46) con resultados agregados como media ± desviación típica, una práctica poco habitual en NER de bajos recursos que permite evaluar la estabilidad del fine-tuning.

El repositorio ocupa 6,0 GB e incluye los cinco checkpoints, cada uno cargable mediante el argumento `subfolder`. La arquitectura es `XLMRobertaForTokenClassification` con todos los parámetros entrenables, licencia Apache 2.0 y uso previsto como componente de extracción de entidades en pipelines de procesamiento de texto amárico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (`XLMRobertaForTokenClassification`) |
| Parametros totales | no disponible (derivado de XLM-R base con vocabulario ampliado a 280.002) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización estándar de transformers, no documentada por el autor) |
| Idiomas soportados | amárico (entrenamiento); el modelo base cubre amárico y tigriña |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea | token-classification (NER) |
| Etiquetas | 9 clases BIO (PER, ORG, LOC, DATE) |
| Dataset de evaluacion | MasakhaNER (amárico), split de test |
| Checkpoints publicados | 5 (semillas 42, 43, 44, 45, 46) |
| Tamano del repositorio | 6,0 GB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia XLM-RoBERTa adaptado a clasificación de tokens con una cabeza lineal sobre las representaciones contextuales. El punto de partida, `Hailay/VEXMLM`, es un XLM-R cuyo tokenizador SentencePiece se amplió con 30.000 subtokens ge'ez (vocabulario final de 280.002) y que después recibió preentrenamiento MLM continuado. Esa expansión es la innovación central: acerca la segmentación a la morfología del amárico y reduce la proporción de palabras divididas en subtokens latinos irrelevantes.

El fine-tuning se realizó sobre MasakhaNER amárico con una única configuración: longitud máxima 256, batch 32, 4 épocas, learning rate 2e-5 con decaimiento lineal y 10 % de warmup, weight decay 0,01, clipping de gradiente 1,0, optimizador AdamW (β₁ 0,9, β₂ 0,999, ε 1e-8), precisión bf16 y todos los parámetros entrenables, sobre una NVIDIA A100. Los cinco runs son reproducibles bit a bit mediante `enable_full_determinism`, `CUBLAS_WORKSPACE_CONFIG=:4096:8` y `dataloader_num_workers=0`. No se realizó búsqueda de hiperparámetros ni se documenta RLHF/DPO, algo esperable en una tarea discriminativa.

## Capacidades

- Reconocimiento de entidades nombradas en amárico para cuatro tipos: persona (PER), organización (ORG), localización (LOC) y fecha (DATE), en esquema BIO de 9 clases.
- Clasificación a nivel de token con alineación palabra-subtoken mediante `word_ids`, tal como muestra el ejemplo de uso del autor.
- Procesamiento de texto con tokenización previa por palabras (`is_split_into_words=True`), adecuada para entrada ya segmentada.
- Extracción de spans de entidad sobre texto arbitrario en amárico para tareas de demostración.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada: el modelo base cubre amárico y tigriña, pero el fine-tuning solo se caracterizó en amárico.

## Casos de uso

- Extracción de entidades en noticias amáricas: el modelo identifica personas, organizaciones y localizaciones en artículos, útil para construir índices temáticos o grafos de entidades sobre corpus periodísticos en amárico.
- Anonimización y seudonimización de documentos: detectar spans PER en informes o historiales antes de compartirlos, sustituyéndolos por marcadores; la etiqueta PER permite localizar nombres propios de forma automática.
- Enriquecimiento de bases de datos gubernamentales o de ONG: procesar registros textuales en amárico para poblar campos estructurados de organización y localización, reduciendo la introducción manual de datos.
- Normalización de fechas en documentos: la clase DATE permite extraer expresiones temporales de comunicados y actas para su conversión a formato estructurado en pipelines de digitalización.
- Monitorización de medios y análisis de cobertura: agregar menciones de ORG y LOC a lo largo del tiempo para medir presencia de instituciones en la prensa amárica.
- Preprocesado para sistemas de búsqueda o RAG en amárico: usar las entidades detectadas como metadatos filtrables junto a embeddings, mejorando la recuperación sobre documentación en esta lengua.
- Etiquetado asistido para anotación humana: generar preanotaciones BIO sobre nuevos corpus amáricos y revisarlas manualmente, aprovechando la reproducibilidad de los cinco checkpoints para estimar el desacuerdo entre semillas.

## Benchmarks y rendimiento

Evaluación sobre el split de test de MasakhaNER (amárico), media ± desviación típica de cinco semillas:

| Metrica | Resultado |
|---|---|
| Entity-F1 | 63,47 ± 1,48 |
| Macro-F1 | 74,23 ± 1,22 |
| Accuracy | 94,13 ± 0,26 |

El autor indica que estas cifras provienen de la evaluación de cinco semillas y no de la inferencia interactiva. No se han publicado en la información disponible resultados comparativos frente a otros modelos en la misma tabla; la model card menciona que las comparaciones de línea base del artículo son de una sola semilla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al derivar de XLM-R base con vocabulario ampliado, la inferencia en fp32 requiere del orden de varios GB y en fp16/bf16 aproximadamente la mitad, aunque el autor no publica cifras.
- GPU de referencia para entrenamiento: 1× NVIDIA A100-PCIE-40GB, según la model card.
- GPU recomendadas para inferencia: A100 o H100 para lotes grandes; tarjetas consumer con 8-16 GB (RTX 3060, 4070, 4080, 4090) son suficientes para inferencia en precisión reducida con secuencias de hasta 256 tokens.
- Despliegue: compatible con el ecosistema `transformers` y con `endpoints_compatible`; puede servirse con Text Generation Inference no aplica (es encoder), pero sí con servidores de inferencia tipo TorchServe, FastAPI + transformers o infraestructura de Hugging Face Inference Endpoints. No se documenta soporte GGUF/llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VEXMLM-Amharic-NER | no disponible (XLM-R ampliado, vocab 280.002) | 256 | NER amárico (MasakhaNER) | Apache 2.0 | Hugging Face, 5 semillas |
| XLM-R base fine-tuned para NER amárico | ~278M (referencia de la familia) | 512 | NER multilingüe | MIT/Apache según checkpoint | Amplia en Hugging Face |
| AfroXLMR-based NER | ~278M (referencia) | 512 | NER lenguas africanas | MIT | Hugging Face |
| mBERT fine-tuned para NER amárico | ~178M (referencia) | 512 | NER multilingüe | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de resultados de estos modelos comparables sobre MasakhaNER amárico con la misma configuración, por lo que no se ofrece una comparación numérica de rendimiento.

## Limitaciones y advertencias

- Fine-tuning exclusivo en amárico sobre MasakhaNER; el rendimiento en otros idiomas, dominios o esquemas de etiquetas no está caracterizado.
- El modelo base cubre amárico y tigriña; otras lenguas de escritura ge'ez no formaron parte del preentrenamiento.
- El texto de preentrenamiento es de origen no documentado y licencia desconocida; incluye traducciones religiosas junto a prosa web general, por lo que el modelo puede reflejar esas distribuciones y sus sesgos.
- Estudio de configuración única: no hubo búsqueda de hiperparámetros y las comparaciones de línea base del artículo son de una sola semilla.
- Riesgo de alucinación y de falsos positivos en la detección de entidades fuera del dominio de MasakhaNER; las predicciones sobre texto arbitrario son demostraciones y no reproducen el benchmark.
- Límite de 256 tokens por secuencia, insuficiente para documentos largos sin fragmentación previa.
- La licencia Apache 2.0 permite uso comercial, pero la procedencia incierta de los datos de preentamiento introduce un riesgo jurídico que conviene evaluar antes de un despliegue en producción.
- Cifras de rendimiento moderadas (Entity-F1 63,47) que exigen revisión humana en flujos críticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hailay/VEXMLM-Amharic-NER
- Modelo base: https://huggingface.co/Hailay/VEXMLM
- Repositorio oficial: https://github.com/hailaykidu/VEXMLM
- Publicación asociada: Teklehaymanot, Yadeta y Nejdl, "Vocabulary Expansion for Low-Resource African Languages: A Case Study in Amharic and Tigrinya", LM4UC Workshop, IJCAI 2026.

# LABR-PEFT-Sent-Benchmark/CAMeLBERT_dora_100-shot_seed_456

## Resumen

CAMeLBERT_dora_100-shot_seed_456 es un adaptador PEFT (LoRA con variante DoRA) publicado por el usuario LABR-PEFT-Sent-Benchmark sobre el modelo base CAMeL-Lab/bert-base-arabic-camelbert-mix. Se trata, por tanto, de un checkpoint de ajuste fino ligero, no de un modelo completo: los pesos del repositorio son los del adaptador, que debe cargarse junto al backbone CAMeLBERT Mix para funcionar. El nombre sugiere un experimento de ajuste con 100 ejemplos por clase (100-shot) y semilla 456, presumiblemente orientado a una tarea de análisis de sentimiento en árabe, aunque la model card no lo confirma de forma explícita.

El modelo base CAMeLBERT Mix es un BERT-base entrenado por CAMeL Lab (Universidad de Nueva York en Abu Dabi) sobre una mezcla de corpus árabes (MSA, dialectal y clásico), con unos 110 millones de parámetros y una ventana de contexto de 512 tokens. Es un encoder bidireccional especializado en árabe, no un modelo generativo, por lo que su uso típico es la clasificación, el etiquetado de secuencias o la extracción de representaciones.

La relevancia de esta ficha es limitada y de carácter experimental: el repositorio no incluye documentación técnica, no declara licencia, no reporta métricas y acumula cero descargas. Resulta útil como ejemplo de adaptación DoRA sobre un encoder árabe y como referencia para reproducir experimentos de ajuste con pocos datos, pero no como artefacto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA/DoRA) sobre encoder Transformer BERT-base (CAMeLBERT Mix) |
| Parametros totales | No disponible (el adaptador es ligero; el backbone CAMeLBERT Mix ronda los 110 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en el adaptador; el backbone BERT-base admite 512 tokens |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el backbone admite cuantizacion estándar de transformers) |
| Idiomas soportados | No disponible declarado; el backbone está especializado en árabe |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT); requiere el backbone CAMeL-Lab/bert-base-arabic-camelbert-mix |

## Arquitectura y entrenamiento

El repositorio contiene únicamente los pesos del adaptador, generados con PEFT 0.22.0 y etiquetados como LoRA, aunque el nombre del modelo indica el uso de DoRA (Weight-Decomposed Low-Rank Adaptation), una variante que descompone la actualización de pesos en magnitud y dirección para mejorar la estabilidad del ajuste con pocos datos. El backbone es CAMeLBERT Mix, un BERT-base con 12 capas, 768 dimensiones ocultas y 12 cabezas de atención, preentrenado sobre una mezcla de corpus árabes (Modern Standard Arabic, dialectal y árabe clásico).

No se dispone de información sobre el dataset de ajuste, el número de tokens, la composición de las clases ni si se aplicaron técnicas de RLHF o DPO (poco habituales en encoders de clasificación). El sufijo "100-shot" sugiere un régimen de aprendizaje con 100 ejemplos por clase y la semilla 456 apunta a un experimento reproducible dentro de un benchmark de sentimiento; sin embargo, la model card no aporta detalles sobre hiperparámetros, régimen de precisión ni duración del entrenamiento.

## Capacidades

- Clasificación de texto: el adaptador está orientado, por el nombre del repositorio, a análisis de sentimiento; el backbone produce representaciones contextuales adecuadas para clasificación de secuencias.
- Extracción de representaciones: al ser un encoder BERT, puede emplearse para embeddings de frases o documentos en árabe.
- Etiquetado de secuencias: potencialmente reutilizable para NER o POS si se reajusta la cabeza de clasificación.
- Ajuste ligero reproducible: el adaptador puede combinarse con el backbone mediante PEFT para experimentos de few-shot learning.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades de agente: es un encoder, no un modelo causal.
- Capacidades multilingües: no declaradas; el backbone está centrado en árabe.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Clasificación de sentimiento en árabe con pocos datos: cargar el adaptador sobre CAMeLBERT Mix y evaluar su comportamiento en un conjunto de validación árabe; el régimen 100-shot lo hace adecuado para dominios donde no hay grandes corpus etiquetados.
- Reproducción de experimentos de PEFT: servir como punto de partida para comparar LoRA frente a DoRA en tareas de clasificación con presupuestos de datos reducidos.
- Análisis de opiniones en redes sociales árabes: el backbone CAMeLBERT Mix está entrenado con texto dialectal, lo que facilita su uso en comentarios y publicaciones informales.
- Filtrado de reseñas en pipelines de datos: integrar el adaptador como clasificador binario o multiclase en un proceso de limpieza de corpus árabes.
- Baseline para benchmarks internos: usar el checkpoint como referencia de few-shot en la evaluación de otros adaptadores del mismo repositorio LABR-PEFT-Sent-Benchmark.
- Investigación académica sobre adaptación eficiente: analizar el efecto de la semilla y del número de ejemplos en el rendimiento de DoRA sobre encoders árabes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone BERT-base en fp32 ocupa aproximadamente 440 MB; en fp16, unos 220 MB. El adaptador añade unos pocos megabytes. En la práctica, menos de 1 GB de VRAM para inferencia en fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque las GPU de gama alta están sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers con PEFT (carga del adaptador), vLLM no aplica (no es un modelo causal), llama.cpp/Ollama no soportan adaptadores PEFT de este tipo de forma nativa, TGI no está orientado a encoders de clasificación. La vía recomendada es transformers + peft.
- Latencia y throughput estimados: no disponibles en la información proporcionada; en una GPU moderna, un BERT-base procesa cientos de secuencias por segundo en lotes, pero no hay mediciones publicadas para este adaptador concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAMeLBERT_dora_100-shot_seed_456 (este) | Adaptador sobre ~110 M | 512 (backbone) | Clasificación / sentimiento (presunto) | No disponible | Hugging Face, 0 descargas |
| CAMeL-Lab/bert-base-arabic-camelbert-mix | ~110 M | 512 | Encoder árabe general | No disponible en la información | Hugging Face, modelo base |
| aubmindlab/bert-base-arabertv2 | ~110 M | 512 | Encoder árabe general | No disponible en la información | Hugging Face |
| UBC-NLP/MARBERTv2 | ~110 M | 512 | Encoder árabe multidioma | No disponible en la información | Hugging Face |

La comparación se limita al backbone y a encoders árabes equivalentes, ya que el adaptador no es un modelo autónomo. No hay datos de rendimiento publicados para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- No es un modelo completo: requiere cargar el backbone CAMeL-Lab/bert-base-arabic-camelbert-mix para funcionar; usarlo de forma aislada no produce resultados.
- Licencia no declarada: no se puede asumir uso comercial sin verificar los términos del modelo base y del adaptador.
- Sin documentación: la model card es una plantilla sin rellenar; no hay información sobre datos de entrenamiento, hiperparámetros ni evaluación.
- Riesgo de alucinación: al ser un encoder de clasificación, no genera texto libre, pero puede producir etiquetas erróneas con alta confianza en dominios alejados de los datos de ajuste.
- Sesgos: el backbone CAMeLBERT Mix puede heredar sesgos de los corpus árabes utilizados en su preentrenamiento (dialectos sobrerrepresentados, sesgos de género o regionales); no se han documentado evaluaciones de sesgo para este adaptador.
- Limitación de contexto: 512 tokens del backbone; textos más largos deben truncarse o dividirse.
- Cobertura lingüística: centrado en árabe; su rendimiento en otros idiomas no está garantizado ni documentado.
- Reproducibilidad: el sufijo "seed_456" indica un experimento concreto; los resultados pueden variar con otras semillas y no hay métricas publicadas para validar la robustez.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LABR-PEFT-Sent-Benchmark/CAMeLBERT_dora_100-shot_seed_456
- Modelo base: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix
- Paper de DoRA (Weight-Decomposed Low-Rank Adaptation): https://arxiv.org/abs/2402.09353
- Paper de LoRA: https://arxiv.org/abs/2106.09685
- Referencia citada en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Librería PEFT: https://github.com/huggingface/peft

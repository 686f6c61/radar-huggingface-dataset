# LABR-PEFT-Sent-Benchmark/CAMeLBERT_ia3_25-pct_seed_2024

## Resumen

CAMeLBERT_ia3_25-pct_seed_2024 es un adaptador PEFT del tipo IA3 (Infused Adapter by Inhibiting and Amplifying Inner Activations) entrenado sobre el modelo base CAMeL-Lab/bert-base-arabic-camelbert-mix, un transformer encoder de la familia BERT especializado en árabe. Lo publica la organización LABR-PEFT-Sent-Benchmark, cuyo nombre sugiere un banco de pruebas de adaptadores PEFT aplicados a análisis de sentimiento sobre modelos CAMeLBERT. El adaptador se ha entrenado con un 25 % de los datos (según el sufijo "25-pct") y una semilla fija (2024), lo que indica un experimento reproducible dentro de una comparativa más amplia.

El modelo base CAMeL-BERT mix es un BERT-base (12 capas, 768 dimensiones ocultas, 12 cabezas de atención, aproximadamente 110 millones de parámetros) desarrollado por el CAMeL Lab de la Universidad de Nueva York en Abu Dabi, preentrenado sobre una mezcla de datos árabes (MSA, dialectal y clásico). El adaptador IA3 congela los pesos del modelo base e inyecta vectores de escala entrenables en las activaciones internas, lo que reduce drásticamente el número de parámetros entrenables y el coste de almacenamiento.

La relevancia de esta ficha es limitada y de carácter experimental: se trata de un artefacto de investigación con cero descargas y sin model card sustantiva, por lo que muchos datos técnicos no están disponibles. Resulta útil como referencia para quienes replican experimentos de PEFT sobre árabe o comparan métodos de adaptación paramétricamente eficientes, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder) con adaptador IA3 sobre el modelo base CAMeL-BERT mix |
| Parametros totales | Aproximadamente 110 M en el modelo base; los parámetros entrenables del adaptador IA3 no están disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (valor típico de BERT-base; no confirmado en la información disponible) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Árabe (heredado del modelo base); no confirmado explícitamente |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre CAMeL-BERT mix, un transformer encoder con arquitectura BERT-base. La técnica IA3 no modifica los pesos originales: aprende tres vectores de escala que multiplican las activaciones de las claves y los valores en la atención y de la capa feed-forward, manteniendo congelado el resto del modelo. Esto supone un número de parámetros entrenables muy inferior al de un fine-tuning completo o incluso al de LoRA, y produce checkpoints de tamaño reducido.

Los detalles del entrenamiento no están disponibles: la model card es una plantilla sin rellenar. Por el identificador se deduce que se usó un 25 % del conjunto de datos y una semilla de 2024, pero se desconoce el corpus, el número de pasos, la tasa de aprendizaje, la función de pérdida y si la tarea era de clasificación de sentimiento. La librería declarada es PEFT 0.22.0 junto con transformers.

## Capacidades

- Codificación de texto árabe para tareas de comprensión del lenguaje natural (clasificación, análisis de sentimiento, inferencia).
- Extracción de representaciones contextuales del árabe, incluyendo variedades dialectales y árabe clásico gracias al preentrenamiento del modelo base.
- Adaptación paramétricamente eficiente: el adaptador puede combinarse con el modelo base congelado para una tarea concreta.
- No dispone de generación de texto libre, tool calling, capacidades de agente, visión ni audio.
- El soporte multilingüe se limita al árabe; no hay indicios de otras lenguas.
- No se ha documentado ningún modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificación de sentimiento en árabe: el adaptador puede cargarse sobre CAMeL-BERT mix para etiquetar reseñas o tuits en árabe; el nombre de la organización sugiere precisamente este uso, aunque la tarea exacta no está confirmada.
- Investigación en PEFT: sirve como punto de comparación en estudios que miden la eficacia de IA3 frente a LoRA o fine-tuning completo con distintos porcentajes de datos.
- Reproducibilidad de experimentos: la semilla fija y el porcentaje de datos permiten replicar resultados en entornos controlados.
- Análisis de redes sociales en árabe: el modelo base maneja dialectos, lo que lo hace útil para moderación o monitorización de opinión en plataformas.
- Prototipado rápido de clasificadores árabes: al ser un adaptador ligero, se puede desplegar junto al modelo base en CPU o GPU de gama baja para pruebas.
- Evaluación de robustez dialectal: útil para estudiar cómo se comporta un adaptador entrenado con pocos datos sobre variedades del árabe distintas de la estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 y alrededor de 0,25 GB en fp16 para el modelo base más el adaptador; cifras orientativas, no confirmadas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; también funciona en CPU para inferencia por lotes pequeños.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3060, RTX 4090) e incluso en Raspberry Pi para tareas de clasificación puntuales.
- Opciones de despliegue: transformers con PEFT, y exportación a ONNX o GGUF mediante herramientas de conversión para BERT; no se documenta soporte nativo en vLLM ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CAMeLBERT_ia3_25-pct_seed_2024 | ~110 M (base) + adaptador IA3 | 512 (típico) | No disponible | Hugging Face, 0 descargas |
| CAMeL-Lab/bert-base-arabic-camelbert-mix | ~110 M | 512 (típico) | No disponible | Hugging Face, modelo base |
| aubmindlab/bert-base-arabertv02 | ~135 M | 512 | Apache 2.0 | Hugging Face, ampliamente usado |
| UBC-NLP/MARBERT | ~110 M | 512 | No disponible | Hugging Face |

La comparación se limita a arquitectura y tamaño, ya que no hay datos de rendimiento publicados para el adaptador. ARABERT y MARBERT son alternativas consolidadas para árabe con mayor adopción y, en el caso de ARABERT, licencia permisiva.

## Limitaciones y advertencias

- La model card está vacía: no hay información sobre datos de entrenamiento, evaluación, sesgos ni uso previsto.
- Licencia no especificada: no se puede garantizar el uso comercial sin consultar al autor y al modelo base.
- El adaptador se entrenó con solo el 25 % de los datos, lo que probablemente limita su rendimiento frente a un fine-tuning completo.
- Riesgo de alucinación y sesgos heredados del corpus árabe de CAMeL-BERT mix, no evaluados.
- Contexto máximo de 512 tokens, insuficiente para documentos largos.
- Cero descargas y ausencia de validación comunitaria: no hay evidencia de que el adaptador funcione correctamente.
- No apto para generación, agentes ni tareas multimodales.
- El identificador sugiere un experimento de benchmark; conviene verificar la tarea y las métricas antes de reutilizarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LABR-PEFT-Sent-Benchmark/CAMeLBERT_ia3_25-pct_seed_2024
- Modelo base CAMeL-BERT mix: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix
- Paper de IA3: https://arxiv.org/abs/2205.05638
- Paper citado en los tags (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Librería PEFT: https://github.com/huggingface/peft

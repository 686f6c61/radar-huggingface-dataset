# Deeptanshuu/toxic-comment-multilingual-xlmr

## Resumen

Mill Screen es un modelo de clasificación multilingüe de toxicidad desarrollado por el usuario independiente Deeptanshuu. Se trata de un fine-tuning de XLM-RoBERTa-large (565 millones de parámetros) al que se le ha añadido un bloque de atención condicionado por idioma, y que devuelve seis probabilidades independientes de toxicidad por comentario en una sola pasada forward. Cubre inglés, ruso, turco, español, francés, italiano y portugués, con una ventana de 512 tokens.

El modelo aborda un problema clásico de moderación de contenido: clasificar comentarios en múltiples idiomas con etiquetas no excluyentes (toxic, severe_toxic, obscene, threat, insult, identity_hate), cada una con su propio umbral calibrado sobre validación. Frente a alternativas como Detoxify multilingual o textdetox XLM-R large, el autor reporta una ventaja en AUC sobre el subconjunto de test, a costa de un throughput menor (871 comentarios/s frente a 2.424 de Detoxify en una Quadro RTX 6000 en fp16).

Es relevante ahora porque la moderación multilingüe sigue siendo un cuello de botella para plataformas con audiencias en varios idiomas, y porque el autor documenta abiertamente un sesgo conocido: descripciones benignas y breves que nombran una identidad (orientación sexual, raza, discapacidad) se marcan como tóxicas con probabilidades de hasta 0,891. La licencia Apache 2.0 y el tamaño contenido del modelo lo hacen desplegable en hardware modesto, pero la advertencia de sesgo limita seriamente su uso sin revisión humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-large) con bloque de atención condicionado por idioma |
| Parametros totales | 565M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (el autor reporta inferencia en fp16; no se documentan GGUF ni otras) |
| Idiomas soportados | en, ru, tr, es, fr, it, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (safetensors/bin del repo de transformers); requiere `trust_remote_code` para `modeling_toxic_xlmr.py` |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/xlm-roberta-large, un encoder transformer multilingüe de 565 millones de parámetros, y le añade un bloque de atención condicionado por idioma que recibe un `lang_ids` entero por fila (0 para inglés, 1 ruso, 2 turco, 3 español, 4 francés, 5 italiano, 6 portugués). La cabeza de clasificación produce seis logits independientes, cada uno con su propia sigmoide y su propio umbral (entre 0,47 y 0,56), ajustados sobre el split de validación. El autor indica que la ablación no encontró coste de precisión al omitir `lang_ids` (todas las filas se puntúan como inglés con un aviso), y que los identificadores fuera del rango 0-6 se recortan.

El entrenamiento se realizó sobre un corpus derivado de Jigsaw en siete idiomas, con un split de test de 35.658 filas. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO (no aplicables en un encoder de clasificación, pero no se confirma el proceso de ajuste). El autor sí documenta explícitamente la causa del sesgo de identidad: el uso benigno de términos de identidad está prácticamente ausente de los datos de entrenamiento, lo que provoca falsos positivos en descripciones neutras que nombran una identidad.

## Capacidades

- Clasificación multi-etiqueta de toxicidad con seis categorías independientes: `toxic`, `severe_toxic`, `obscene`, `threat`, `insult`, `identity_hate`.
- Inferencia en una sola pasada forward con salida de probabilidades por clase y umbrales calibrados por clase.
- Cobertura multilingüe de siete idiomas con un único modelo, sin necesidad de modelos separados por lengua.
- Condicionamiento explícito por idioma mediante `lang_ids`, con degradación controlada a inglés si se omite.
- Extracción de características (feature-extraction) al ser un encoder, reutilizable para tareas derivadas.
- Procesamiento por lotes (el repo incluye `inference_example.py` como versión batcheada).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio: es un clasificador, no un modelo generativo.

## Casos de uso

- Triaje de comentarios en plataformas comunitarias: el modelo puntúa cada comentario con seis probabilidades y permite ordenar la cola de revisión por riesgo, de modo que los moderadores humanos atiendan primero los casos con `threat` o `identity_hate` elevados.
- Moderación multilingüe unificada: una plataforma con usuarios en inglés, español, francés, italiano, portugués, ruso y turco puede sustituir varios clasificadores monolingües por un solo modelo de 565M, reduciendo la superficie de mantenimiento.
- Filtrado previo en pipelines de ingestión de comentarios: dado su throughput de 871 comentarios/s en fp16 sobre una Quadro RTX 6000, puede actuar como primera etapa que descarta contenido limpio antes de un revisor más caro.
- Investigación en detección de discurso de odio: sirve como baseline reproducible con métricas publicadas (macro AUC 0,9852, macro F1 0,8814) y comparativas frente a Detoxify y textdetox.
- Señal auxiliar en sistemas de reputación: las probabilidades por clase pueden alimentar reglas de escalado (por ejemplo, exigir revisión humana cuando `severe_toxic` supera su umbral) sin automatizar sanciones.
- Análisis de toxicidad en corpus de investigación: al ser un encoder, permite extraer representaciones y analizar la distribución de etiquetas en grandes conjuntos de comentarios en siete idiomas.
- En ningún caso debe usarse para borrado, expulsión o penalización automática sin verificación humana, según la propia model card.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test retenido (35.658 filas, umbrales ajustados solo en validación). Ninguno está verificado de forma independiente.

| Metrica | Valor |
|---|---|
| Macro AUC-ROC | 0,9852 |
| Macro F1 (umbrales ajustados) | 0,8814 |
| Macro F1 (umbral 0,5) | 0,8821 |
| Exact match | 0,8772 |

Comparativa del autor frente a modelos públicos sobre las mismas filas de test (AUC de la clase `toxic`, una Quadro RTX 6000 en fp16, latencia mediana batch-1):

| Modelo | Tamano | AUC `toxic` | Comentarios/s | Latencia |
|---|---|---|---|---|
| Mill | 565M | 0,9921 | 871 | 11,8 ms |
| Detoxify multilingual | 278M | 0,9692 | 2.424 | 6,2 ms |
| textdetox XLM-R large | 560M | 0,9327 | 896 | 11,0 ms |
| citizenlab mDistilBERT | 135M | 0,8513 | 3.700 | 2,9 ms |
| toxic-bert (solo inglés) | 110M | 0,9797 | 1.362 | 5,5 ms |

El autor advierte de dos matices metodológicos: el 89% de las filas inglesas de test están en datos de Jigsaw sobre los que entrenaron los modelos Detoxify, y aun eliminándolas se mantienen las diferencias de AUC; además, Mill se entrenó sobre la distribución de ese test y los baselines no.

## Requisitos de hardware

- VRAM estimada: en fp16, unos 1,2-1,5 GB para los pesos (565M parámetros) más overhead de activaciones; en fp32, alrededor de 2,3 GB, coherente con el tamaño del repo.
- GPU recomendadas: Quadro RTX 6000 (la usada por el autor), A100, H100 o L4 para despliegues de alto throughput; cualquier GPU con al menos 4 GB de VRAM sirve para inferencia en fp16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti, RTX 4070, RTX 4090 y similares con 8 GB o más; incluso tarjetas de 4-6 GB pueden ejecutarlo en fp16 con lotes pequeños.
- Opciones de despliegue: transformers con `trust_remote_code` (o `load_model(path)` desde el repo descargado para evitar código remoto), y servidores de inferencia compatibles con modelos de transformers como TGI o vLLM (no confirmado explícitamente para esta arquitectura con código personalizado). No se documentan GGUF ni soporte de llama.cpp/Ollama.
- Latencia y throughput declarados: 11,8 ms de latencia mediana batch-1 y 871 comentarios/s en fp16 sobre Quadro RTX 6000; aproximadamente un tercio del throughput de Detoxify multilingual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AUC `toxic` | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mill Screen | 565M | 512 tokens | 0,9921 | 7 | Apache 2.0 | Hugging Face |
| Detoxify multilingual | 278M | 512 tokens (XLM-R) | 0,9692 | Multilingüe | Apache 2.0 (según su repo) | Hugging Face / pip |
| textdetox XLM-R large | 560M | 512 tokens | 0,9327 | Multilingüe | No disponible en la información | Hugging Face |
| citizenlab mDistilBERT | 135M | 512 tokens | 0,8513 | Multilingüe | No disponible en la información | Hugging Face |
| toxic-bert | 110M | 512 tokens | 0,9797 | Solo inglés | Apache 2.0 (según su repo) | Hugging Face |

Mill Screen ofrece la mayor AUC reportada del grupo a costa de un throughput inferior al de Detoxify y mDistilBERT. La ventaja de toxic-bert en inglés puro es marginal (0,9797 frente a 0,9797 de Mill en la misma comparación, según el autor), lo que sugiere que para despliegues exclusivamente ingleses un modelo de 110M puede ser suficiente.

## Limitaciones y advertencias

- Sesgo de identidad documentado: descripciones benignas y breves que nombran orientación sexual, raza, identidad LGBTQ o discapacidad se marcan como tóxicas con probabilidades de 0,891, 0,668, 0,612, 0,531 y 0,485 respectivamente, frente a controles de 0,067 y 0,038; el umbral de `toxic` es 0,472. En filas reales retenidas sin etiqueta positiva, las filas con términos de identidad se marcan 2,84 veces más (IC 95% [1,96, 3,82]).
- La causa es la ausencia casi total de uso benigno de términos de identidad en los datos de entrenamiento; añadir un párrafo de relleno neutro delante reduce la probabilidad del sondeo superior a 0,042, lo que indica sensibilidad a la longitud y al contexto.
- El autor recomienda explícitamente no ejecutarlo sobre contenido de usuarios sin mitigación o revisión humana.
- El abuso citado y el contra-discurso puntúan como abuso; los insultos reapropiados y el habla intra-grupo no están medidos.
- Las puntuaciones son rangos, no probabilidades calibradas.
- No usar para evaluación de amenazas ni escalado de seguridad, ni para idiomas fuera de los siete, documentos largos, spam, desinformación o autolesiones.
- Umbrales únicos por clase, sin ajuste por idioma: los falsos positivos de identidad varían de 0,41 (inglés) a 0,74 (portugués).
- Requiere `trust_remote_code` para cargar el modelo, lo que implica ejecutar código del repositorio; el autor ofrece la alternativa de descargar el repo y llamar a `load_model(path)`.
- Benchmarks no verificados de forma independiente y evaluados sobre una distribución con la que el modelo fue entrenado, lo que puede inflar las métricas frente a los baselines.
- Licencia Apache 2.0 permite uso comercial, pero el sesgo documentado hace desaconsejable su uso en producción sin auditoría y revisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Deeptanshuu/toxic-comment-multilingual-xlmr
- Repositorio del proyecto: https://github.com/Deeptanshuu/mill-screen
- Análisis del sesgo de identidad: https://github.com/Deeptanshuu/mill-screen/blob/main/experiments/identity_bias.md
- Detalles de los baselines: https://github.com/Deeptanshuu/mill-screen/blob/main/experiments/baselines.md
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Referencia citada por el autor (TypeSafe Jev): https://typesafe.ai/blog/introducing-system-one-models-and-jev

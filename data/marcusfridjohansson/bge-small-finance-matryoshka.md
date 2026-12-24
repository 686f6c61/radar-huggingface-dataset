# marcusfridjohansson/bge-small-finance-matryoshka

## Resumen

`bge-small-finance-matryoshka` es un modelo de embeddings de frases en inglés, desarrollado por marcusfridjohansson, especializado en recuperación de información (retrieval) sobre informes financieros. Se trata de un ajuste fino (fine-tune) del encoder BERT `BAAI/bge-small-en-v1.5`, con 33,36 millones de parámetros y una arquitectura transformer encoder de tipo sentence-transformers.

El modelo produce embeddings de 384 dimensiones y está entrenado con Matryoshka Representation Learning, lo que permite truncar los vectores a 256, 128 y 64 dimensiones con prefijos entrenados específicamente para cada tamaño. Su tarea principal es clasificar y rankear tablas financieras y párrafos frente a preguntas de negocio, facilitando la recuperación de evidencia en sistemas de pregunta-respuesta sobre informes.

Es relevante porque cubre un nicho concreto (retrieval financiero) con un modelo pequeño que se ejecuta en CPU, alcanzando un Recall@5 del 51,1% a 384 dimensiones frente al 33,2% del modelo base, una mejora de 17,9 puntos porcentuales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), sentence-transformers |
| Parametros totales | 33.360.000 |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens (configurado en `max_seq_length`; entradas superiores se truncan) |
| Tipos de cuantizacion | no disponible (pesos safetensors; admite cuantización estándar de sentence-transformers/BERT) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del encoder BERT `BAAI/bge-small-en-v1.5` (versión concreta `5c38ec7c405ec4b44b94cc5a9bb96e735b38267a`). Arquitectura transformer encoder de 33,36M de parámetros que genera embeddings densos de 384 dimensiones, con capacidad de truncamiento Matryoshka a 256, 128 y 64 dimensiones mediante prefijos entrenados.

El entrenamiento utilizó 17.643 pares pregunta-positivo del split de entrenamiento de TAT-QA, con una negativa minada por par, función de pérdida de ranking con múltiples negativas (*multiple-negatives ranking loss*) y Matryoshka loss. Se entrenaron dos épocas en una GPU Modal L4 con BF16, batch size 64, learning rate 5e-5 y 10% de warmup. La configuración se seleccionó entre cuatro alternativas mediante Recall@5 medio en desarrollo promediado sobre tres semillas. Esta variante corresponde a la semilla 0.

## Capacidades

- Generación de embeddings de frases para similitud semántica y recuperación de información (feature-extraction, sentence-similarity).
- Ranking de tablas financieras y párrafos frente a preguntas.
- Embeddings Matryoshka truncables a 256, 128 y 64 dimensiones.
- Recomendado para retrieval con prefijos de dimensión; sin prompt adicional, usando la misma codificación para preguntas y pasajes.
- Soporte de truncamiento seguido de normalización para búsqueda por coseno.
- Compatible con text-embeddings-inference y endpoints.
- No dispone de capacidades de generación, tool calling, agentes, visión ni audio.

## Casos de uso

- Recuperación de evidencia en sistemas de QA financiera: dado un corpus de tablas y párrafos de informes, el modelo rankea pasajes relevantes para una pregunta (por ejemplo, "What was card revenue in 2024?"), sirviendo como etapa de retrieval previa a un LLM que elabora la respuesta citada.
- Búsqueda semántica sobre informes anuales: indexación de tablas renderizadas como filas de celdas separadas por pipes y párrafos independientes, con búsqueda por coseno normalizado para localizar cifras concretas (ingresos, préstamos, cartera).
- Motores de búsqueda internos en banca o finanzas: el embedding Matryoshka de 128 o 64 dimensiones reduce el almacenamiento y el coste de búsqueda manteniendo Recall@5 del 49,0% y 45,4% respectivamente.
- Sistemas de pregunta-respuesta sobre informes con cálculo separado: el modelo actúa solo como recuperador; una aplicación compañera (learned-retrieval-policy) gestiona la parte aritmética y las respuestas citadas.
- Prototipado rápido en CPU: al ser un modelo de 33,36M de parámetros y ejecutarse en CPU con sentence-transformers, es adecuado para demos y validaciones sin GPU.
- Reranking de resultados de búsqueda financiera: integrado como segunda etapa para reordenar candidatos en pipelines de búsqueda con baja latencia.
- Extracción de contexto para análisis comparativo entre informes: localizar pasajes análogos de distintos ejercicios (2024 frente a 2023) en tablas y párrafos.

## Benchmarks y rendimiento

Evaluación de recuperación en test: 1.663 preguntas y 15.910 pasajes agregados de todos los splits de TAT-QA, con ranking por coseno exacto.

| Dimensiones | Recall@5 base | Recall@5 fine-tune |
|---:|---:|---:|
| 384 | 33,2% | 51,1% |
| 256 | 31,6% | 50,3% |
| 128 | 30,0% | 49,0% |
| 64 | 22,8% | 45,4% |

A ancho completo (384 dimensiones), la ganancia emparejada fue de 17,9 puntos porcentuales (intervalo bootstrap del 95%: +15,8 a +19,9).

## Requisitos de hardware

- Inferencia en CPU viable: el modelo tiene 33,36M de parámetros y los ejemplos de la model card se ejecutan con `device="cpu"`; el repo pesa 0,1 GB.
- VRAM estimada en GPU: unos 0,13 GB en FP32 (33,36M × 4 bytes) más overhead; en FP16/BF16 aproximadamente 0,07 GB de pesos; caben con holgura en cualquier GPU consumer.
- GPUs recomendadas: no se especifican; el entrenamiento se realizó en una Modal L4 con BF16. Cualquier GPU consumer (RTX 3090, RTX 4090, etc.) es más que suficiente; también A100/H100 si se usa dentro de un servicio mayor.
- Opciones de despliegue: sentence-transformers (≥6.3, <7), text-embeddings-inference, endpoints compatibles; no se indica soporte explícito de llama.cpp u Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Recall@5 (TAT-QA test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bge-small-finance-matryoshka | 33,36M | 512 tokens | 51,1% (384d), 45,4% (64d) | MIT | Hugging Face |
| BAAI/bge-small-en-v1.5 (base) | 33,36M | 512 tokens | 33,2% (384d) | MIT | Hugging Face |
| Otras alternativas financieras | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable con datos en la información proporcionada es el modelo base, del que este es un fine-tune. No se han publicado comparativas con otros modelos financieros en la información disponible.

## Limitaciones y advertencias

- La mayoría de las preguntas del benchmark omiten el emisor: una fila similar puede proceder del informe equivocado; hay que verificar empresa, fechas, escala y unidades.
- Las entradas superiores a 512 tokens se truncan.
- El rendimiento en otros tipos de filings, idiomas y tráfico de producción no está establecido.
- El modelo es un encoder: no puede verificar afirmaciones ni ofrecer asesoramiento financiero.
- Sin capacidades de generación, tool calling ni agentes; se limita a recuperación/ranking.
- Restricciones de licencia: MIT para el modelo base y el fine-tune; se incluye la licencia upstream FlagEmbedding. Los datos de entrenamiento (TAT-QA) están bajo CC BY 4.0 y no se empaquetan archivos del dataset.
- Alucinación: al ser un encoder no genera texto, pero un ranking incorrecto puede producir respuestas erróneas si se encadena con un LLM sin verificación de fuentes.
- Sesgos: no se documentan sesgos específicos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marcusfridjohansson/bge-small-finance-matryoshka
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- Aplicación compañera (learned-retrieval-policy): https://github.com/marcusjihansson/learned-retrieval-policy
- Estudio del modelo (resultados): https://github.com/marcusjihansson/learned-retrieval-policy/blob/v0.1.0/results/phase12b/README.md
- Código de entrenamiento: https://github.com/marcusjihansson/learned-retrieval-policy/blob/v0.1.0/src/learned_retrieval_policy/finance/finetune.py
- Licencia FlagEmbedding: https://github.com/FlagOpen/FlagEmbedding/blob/master/LICENSE
- TAT-QA (dataset): https://github.com/NExTplusplus/TAT-QA
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/

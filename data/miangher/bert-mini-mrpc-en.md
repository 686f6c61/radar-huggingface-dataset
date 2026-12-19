# miangher/bert-mini-mrpc-en

## Resumen

`miangher/bert-mini-mrpc-en` es un clasificador binario de paráfrasis en inglés obtenido al ajustar el modelo BERT-Mini de Google (`google/bert_uncased_L-4_H-256_A-4`) sobre el corpus MRPC (Microsoft Research Paraphrase Corpus) incluido en GLUE. El autor es Miguel Ángel Hernández Martínez (usuario `miangher`) y lo publica como práctica de los capítulos 3 y 4 del LLM Course de Hugging Face. Recibe dos oraciones en inglés y devuelve una etiqueta: `0 · distintas` o `1 · parafrasis`.

El modelo cuenta con 11.171.074 parámetros, cuatro capas de transformer y una dimensión oculta de 256, lo que lo sitúa en la gama ultraligera de BERT. Su relevancia es práctica: permite ejecutar detección de paráfrasis en CPU con latencia muy baja y sin GPU, lo que lo hace útil para experimentos docentes, filtros previos en pipelines de deduplicación de texto o prototipos de búsqueda semántica ligera.

No es un modelo generativo ni un LLM: es un encoder BERT con una cabeza de clasificación de dos clases. La longitud máxima de entrada recomendada en la model card es de 128 tokens. La licencia del modelo publicado no está declarada en la información disponible, aunque el modelo base de Google se distribuye bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), 4 capas, dimensión oculta 256, 4 cabezas de atención (configuración de `google/bert_uncased_L-4_H-256_A-4`) |
| Parametros totales | 11.171.074 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima usada en entrenamiento y en el ejemplo de la model card) |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en FP32/BF16; no se declaran versiones cuantizadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | no disponible en el repo; el modelo base es Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`, PyTorch) |
| Pipeline | `text-classification` (clasificación binaria de paráfrasis) |
| Dataset de ajuste | `nyu-mll/glue` (subconjunto MRPC) |
| Modelo base | `google/bert_uncased_L-4_H-256_A-4` |

## Arquitectura y entrenamiento

El modelo es un BERT-Mini con 4 capas de transformer encoder, dimensión oculta de 256 y 11.171.074 parámetros totales, al que se añadió una cabeza de clasificación binaria (2 etiquetas: `distintas` y `parafrasis`). Se ajustó el modelo completo sobre los 3.668 pares de entrenamiento de MRPC.

El ajuste se realizó con Transformers 4.57.6 y PyTorch 2.13.0 sobre una NVIDIA GeForce RTX 4090, usando el `Trainer` con AdamW, tasa de aprendizaje inicial de 0,00006, decaimiento lineal, 4 épocas, tamaño de lote 32, longitud máxima de 128 tokens, weight decay de 0,01, calentamiento del 8 % y semilla 42. El entrenamiento empleó precisión mixta. No se documenta RLHF, DPO ni ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.); se trata de un fine-tuning estándar de clasificación.

## Capacidades

- Clasificación binaria de paráfrasis en inglés: determina si dos oraciones expresan el mismo significado.
- Detección de similitud semántica a nivel de oración, útil como filtro previo en pipelines de deduplicación.
- Inferencia en CPU con bajo coste computacional (modelo de 11,2 M de parámetros).
- Soporte de `text-embeddings-inference` y endpoints compatibles, según los tags del Hub.
- Manejo de pares de oraciones con segmentación tipo BERT (dos segmentos separados por el tokenizador).
- No soporta generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe: no; únicamente inglés.
- No comprueba la veracidad de las afirmaciones: solo compara significado entre dos oraciones.

## Casos de uso

- Deduplicación de titulares o noticias: el modelo clasifica pares de titulares como paráfrasis o no, permitiendo agrupar noticias duplicadas antes de aplicar un modelo más costoso. Su tamaño (11,2 M de parámetros) permite procesar miles de pares por segundo en CPU.
- Filtro previo en búsqueda semántica: para candidatos recuperados por un retriever, el modelo reordena o descarta pares que no son paráfrasis antes de pasar a un reranker más pesado, reduciendo el coste total del pipeline.
- Detección de preguntas duplicadas en foros o sistemas de soporte: comparar la pregunta del usuario con las preguntas frecuentes existentes para evitar respuestas redundantes o enrutar a la respuesta ya publicada.
- Validación de reformulaciones en sistemas de aumento de datos: comprobar si una oración generada por un LLM parafrasea fielmente a la original antes de incorporarla a un dataset de entrenamiento.
- Prototipos docentes y experimentos de NLP: el modelo sirve como ejemplo reproducible de fine-tuning de BERT-Mini sobre GLUE, con métricas de validación documentadas (79,41 % de exactitud y F1 de 0,8581 en el split de validación de MRPC).
- Clasificación de pares en pipelines de moderación o control de calidad de contenido: detectar si dos mensajes distintos son en realidad la misma afirmación, por ejemplo para agrupar reportes duplicados.
- Evaluación de sistemas de resumen o reescritura: comparar una oración original con su versión reescrita para medir si preserva el significado, siempre que las oraciones sean breves (≤128 tokens) y en inglés.

## Benchmarks y rendimiento

Métricas publicadas en la model card sobre el split de validación de MRPC (408 pares). La clase positiva para el F1 es `parafrasis`. La referencia que predice siempre la clase más frecuente acierta el 68,38 %.

| Evaluación de los mismos pesos | Aciertos | Exactitud | F1 |
|---|---:|---:|---:|
| Trainer con precisión mixta en el entrenamiento | 323 / 408 | 79,17 % | 0,8567 |
| Modelo exportado en CPU con FP32 | 324 / 408 | 79,41 % | 0,8581 |
| Modelo exportado en CPU con BF16 | 323 / 408 | 79,17 % | no disponible |

Estas métricas corresponden al split de validación de MRPC y no a la prueba oficial de GLUE. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 100 MB en FP32 (11,2 M de parámetros × 4 bytes ≈ 45 MB de pesos, más activaciones y overhead del runtime). Cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU. Funciona en CPU; en GPU, cualquier tarjeta consumer (RTX 3060, RTX 4090, etc.) es sobrada. La model card documenta el entrenamiento en una RTX 4090, pero la inferencia no necesita GPU dedicada.
- Cabe en consumer GPU y en CPU: sí, en ambos casos con margen amplio.
- Opciones de despliegue: `transformers` (PyTorch), `text-embeddings-inference` (tag declarado en el Hub), endpoints compatibles con la API de Hugging Face. No se declaran versiones GGUF ni soporte explícito de llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera latencia de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, contexto, licencia y disponibilidad.

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `miangher/bert-mini-mrpc-en` | 11,2 M | 128 tokens | Clasificación de paráfrasis (MRPC) | No disponible (base Apache 2.0) | Hugging Face |
| `google/bert_uncased_L-4_H-256_A-4` | 11,2 M | 512 tokens (configuración BERT estándar) | Modelo base sin cabeza de clasificación | Apache 2.0 | Hugging Face |
| BERT-base fine-tuned en MRPC (referencia GLUE) | ~110 M | 512 tokens | Clasificación de paráfrasis | Apache 2.0 (base) | Hugging Face |
| RoBERTa-base fine-tuned en MRPC (referencia GLUE) | ~125 M | 512 tokens | Clasificación de paráfrasis | MIT (base) | Hugging Face |

El modelo aquí descrito es aproximadamente 10 veces más pequeño que BERT-base y RoBERTa-base, lo que reduce el coste de inferencia pero también la capacidad de representación. No se han publicado comparativas de rendimiento frente a esas alternativas en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card. Al estar entrenado solo con MRPC (pares de noticias en inglés), puede heredar los sesgos de ese corpus.
- Riesgo de alucinación: no aplica en sentido generativo, pero el modelo puede producir falsos positivos y falsos negativos en la clasificación; la model card advierte que puede confundir negaciones, cambios de cantidades y oraciones con muchas palabras en común.
- Limitaciones de contexto o idioma: solo inglés y entradas de hasta 128 tokens. Oraciones más largas se truncan. No es multilingüe.
- Restricciones de licencia para uso comercial: la licencia del modelo publicado no está declarada en la información disponible. El modelo base de Google es Apache 2.0, pero conviene verificar los términos antes de uso comercial.
- Calibración de probabilidades: la model card indica que las puntuaciones softmax requieren calibración antes de interpretarse como probabilidades fiables en otro dominio.
- Precisión numérica: la evaluación en CPU con BF16 produjo 323 aciertos frente a 324 en FP32, lo que indica que la precisión numérica puede afectar a decisiones cercanas al umbral.
- Veracidad: el modelo no comprueba si una afirmación es verdadera; solo estima si dos oraciones expresan el mismo significado.
- Métricas: los resultados publicados corresponden al split de validación de MRPC, no a la prueba oficial de GLUE, por lo que no son directamente comparables con cifras de leaderboard.
- Uso previsto: la model card lo describe como pensado para experimentos con pares breves en inglés; no hay garantías de rendimiento en dominios distintos al de MRPC.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/miangher/bert-mini-mrpc-en
- Modelo base: https://huggingface.co/google/bert_uncased_L-4_H-256_A-4
- Dataset MRPC en GLUE: https://huggingface.co/datasets/nyu-mll/glue/viewer/mrpc
- LLM Course (capítulo 4): https://huggingface.co/learn/llm-course/chapter4/1
- Perfil del autor en Hugging Face: https://huggingface.co/miangher
- GitHub del autor: https://github.com/miangher
- LinkedIn del autor: https://www.linkedin.com/in/miangher
- Paper de BERT-Mini (Turc et al., 2019): https://arxiv.org/abs/1908.08962
- Paper de MRPC (Dolan y Brockett, 2005): https://aclanthology.org/I05-5002/

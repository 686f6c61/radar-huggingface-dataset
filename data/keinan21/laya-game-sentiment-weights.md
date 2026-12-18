# keinan21/laya-game-sentiment-weights

## Resumen

`keinan21/laya-game-sentiment-weights` es un repositorio de pesos que agrupa siete modelos de clasificación de sentimiento binario (positivo/negativo) entrenados sobre reseñas de videojuegos en inglés. Lo publica el usuario `keinan21` como material complementario de un proyecto académico (LaYA) cuyo código y evaluación están en un repositorio de GitHub. El paquete incluye cinco transformadores clásicos de la familia encoder (DeBERTa-v3-base, RoBERTa-large, RoBERTa-base, DistilRoBERTa-base y DistilBERT-base), un clasificador lineal TF-IDF + regresión logística y un artefacto propio denominado LaYA, que combina un encoder ModernBERT-large con una cabeza de decisión.

El interés práctico no está en un único modelo, sino en la comparativa controlada: todos se entrenaron con el mismo corpus (61.482 reseñas de Steam de 2025, con 6.832 de validación) y se evaluaron sobre un conjunto externo de 7.079 reseñas de 13 juegos no vistos durante el entrenamiento. Los resultados sitúan a RoBERTa-large (macro-F1 medio de 0,9376) y DeBERTa-v3-base (0,9369) en cabeza, con LaYA en 0,9282, mientras que el clasificador TF-IDF alcanza 0,8621 con un coste de inferencia dos órdenes de magnitud menor.

El repositorio ocupa 4,1 GB y no está pensado para producción: el propio autor indica que es material de investigación de un trabajo de curso y que las etiquetas provienen de las recomendaciones de las plataformas (Steam y PlayStation Store), no de anotación humana experta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3, RoBERTa, DistilRoBERTa, DistilBERT, ModernBERT-large) + cabeza de clasificación; TF-IDF + regresión logística como baseline lineal |
| Parametros totales | Variable por submodelo: LaYA 421,3 M; DeBERTa-v3 184,4 M; RoBERTa-large 355,4 M; RoBERTa-base 124,6 M; DistilRoBERTa 82,1 M; DistilBERT 67,0 M; TF-IDF no aplica |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens para los baselines; 512 tokens para LaYA (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors en FP16/FP32; no se documentan variantes cuantizadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | `safetensors` para los transformadores; `joblib` para el modelo TF-IDF; artefacto propio de runtime LaYA (encoder, `questions.json`, `rl_agent_config.json`, tokenizer, `train_report.json`) |

## Arquitectura y entrenamiento

La mayoría de submodelos son encoders transformer estándar con cabeza de clasificación de secuencia (`AutoModelForSequenceClassification`), con `id2label` 0 = negativo y 1 = positivo. LaYA sustituye la cabeza convencional por una "decision head" sobre un encoder ModernBERT-large, y se carga mediante el paquete `laya` en lugar de `transformers`. El baseline TF-IDF usa `TfidfVectorizer` y `LogisticRegression` de scikit-learn.

El entrenamiento se realizó sobre 61.482 reseñas de Steam de 2025, con 6.832 reservadas para validación, y se evaluó en 7.079 reseñas externas de 13 juegos (Steam API y PlayStation Store). Los transformadores se entrenaron 2 épocas con `learning_rate` de 2×10⁻⁵ (2,5×10⁻⁵ para el encoder de LaYA), `batch_size` 64 y longitud máxima de 256 tokens (512 en LaYA). DeBERTa-v3 se entrenó en FP32; el resto en FP16 con micro-batch 4 y acumulación de gradiente 16. No se guardó el historial de pérdida por época, por lo que no hay curvas de entrenamiento disponibles.

## Capacidades

- Clasificación de sentimiento binario (positivo/negativo) sobre texto en inglés, específicamente reseñas de videojuegos.
- Inferencia por lotes con `transformers` (`AutoTokenizer` + `AutoModelForSequenceClassification`) para los cinco modelos encoder.
- Predicción con criterios declarativos en LaYA: se define una pregunta de tipo `choice` con instrucciones y criterios, y el agente devuelve la respuesta en `answers`.
- Baseline lineal ultraligero (8,8 MB) para escenarios con restricciones severas de cómputo o latencia.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe: limitada al inglés; no se documenta rendimiento en otros idiomas.

## Casos de uso

- Moderación y triaje de reseñas en tiendas de videojuegos: clasificar automáticamente reseñas de usuario en positivas y negativas para alimentar paneles de reputación o alertas de crisis, usando RoBERTa-large o DeBERTa-v3 por su macro-F1 superior a 0,93 en juegos no vistos.
- Análisis de sentimiento a escala en pipelines de datos: procesar lotes de decenas de miles de reseñas con TF-IDF + regresión logística a 1,08 ms por reseña en 2×T4, adecuado cuando el volumen prima sobre la precisión.
- Investigación académica sobre robustez de clasificadores: el repositorio ofrece siete modelos con el mismo protocolo de entrenamiento y evaluación externa por juego, útil para estudios comparativos con tests de Friedman, corrección de Holm y bootstrap.
- Monitorización de lanzamientos: evaluar el sentimiento de las reseñas de un juego recién publicado para detectar caídas de recepción en las primeras horas, con DeBERTa-v3 (11,96 ms/reseña) como compromiso entre precisión y coste.
- Clasificación en dispositivos con recursos limitados: DistilBERT (257 MB, 4,73 ms/reseña) o DistilRoBERTa (317 MB, 4,44 ms/reseña) permiten ejecutar el clasificador en GPUs modestas o en CPU con latencias aceptables.
- Extracción de señales para sistemas de recomendación: generar una etiqueta de polaridad por reseña que alimente un motor de recomendación o un sistema de ranking de juegos.
- Evaluación de preguntas declarativas con LaYA: usar el artefacto `laya_combined_v1` para definir criterios de clasificación en JSON y obtener respuestas estructuradas sin reentrenar.

## Benchmarks y rendimiento

Macro-F1 medio sobre el conjunto externo de 13 juegos (7.079 reseñas), según la model card:

| Modelo | Parametros (M) | Tamano | Macro-F1 medio (13 juegos) | Latencia (ms/reseña, 2×T4) |
|---|---|---|---|---|
| RoBERTa-large | 355,4 | 1,36 GB | 0,9376 | 24,55 |
| DeBERTa-v3-base | 184,4 | 712 MB | 0,9369 | 11,96 |
| LaYA (ModernBERT-large + decision head) | 421,3 | 842 MB | 0,9282 | 32,80 (p50 reportado por el autor en 1×T4, no medido en este pipeline) |
| RoBERTa-base | 124,6 | 479 MB | 0,9246 | 8,31 |
| DistilRoBERTa-base | 82,1 | 317 MB | 0,9134 | 4,44 |
| DistilBERT-base | 67,0 | 257 MB | 0,8986 | 4,73 |
| TF-IDF + regresión logística | — | 8,8 MB | 0,8621 | 1,08 |

Las latencias se midieron sobre 7.097 textos en 2×T4. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo es un clasificador de sentimiento, no un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,5 GB para DistilBERT, 0,6 GB para DistilRoBERTa, 1 GB para RoBERTa-base, 1,4 GB para DeBERTa-v3, 2,7 GB para RoBERTa-large y 1,7 GB para el encoder de LaYA, más overhead de activaciones y batch.
- GPU recomendadas: T4 (referencia de las mediciones del autor), A100, H100 o RTX 4090 para lotes grandes; cualquier GPU consumer con 4-8 GB de VRAM es suficiente para los modelos pequeños.
- Cabe en GPU consumer: sí, todos los submodelos caben en GPUs como RTX 3060, RTX 4060 o superiores; el baseline TF-IDF funciona en CPU.
- Opciones de despliegue: `transformers` con PyTorch para los encoders; el paquete `laya` para `laya_combined_v1`; scikit-learn o `joblib` para el baseline TF-IDF. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no son modelos generativos.
- Latencia y throughput: las latencias por reseña en 2×T4 van de 1,08 ms (TF-IDF) a 24,55 ms (RoBERTa-large); el throughput no se reporta explícitamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 (13 juegos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoBERTa-large (este repo) | 355,4 M | 256 tokens | 0,9376 | No disponible | Hugging Face |
| DeBERTa-v3-base (este repo) | 184,4 M | 256 tokens | 0,9369 | No disponible | Hugging Face |
| LaYA (este repo) | 421,3 M | 512 tokens | 0,9282 | No disponible | Hugging Face |
| RoBERTa-base (este repo) | 124,6 M | 256 tokens | 0,9246 | No disponible | Hugging Face |
| TF-IDF + LogReg (este repo) | — | No aplica | 0,8621 | No disponible | Hugging Face |

La comparativa interna muestra que DeBERTa-v3-base iguala prácticamente a RoBERTa-large (0,9369 frente a 0,9376) con la mitad de parámetros y la mitad de latencia, lo que lo convierte en la opción más eficiente del conjunto. No se dispone de comparación con clasificadores de sentimiento externos porque la información proporcionada no incluye resultados de terceros.

## Limitaciones y advertencias

- Etiquetas derivadas de las recomendaciones de Steam y PlayStation Store, no de anotación experta; el autor advierte de ruido en las etiquetas positivas.
- Entrenado exclusivamente en inglés; no hay evidencia de rendimiento en otros idiomas.
- Ventana de contexto limitada a 256 tokens (512 en LaYA), lo que trunca reseñas largas.
- Modelo de investigación de un trabajo de curso, no destinado a producción según el propio autor.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Riesgo de sobreajuste al dominio de reseñas de videojuegos; el rendimiento en otros dominios no está evaluado.
- No se guardó el historial de pérdida por época, lo que impide auditar la convergencia del entrenamiento.
- No se documentan sesgos específicos más allá del ruido de etiquetas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/keinan21/laya-game-sentiment-weights
- Código, informe y artefactos de evaluación: https://github.com/keinan21/laya-game-sentiment

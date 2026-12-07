# keinan21/laya-game-sentiment-weights

## Resumen

LaYA game sentiment weights es un repositorio de pesos que agrupa siete modelos de clasificación de sentimiento binario (positivo/negativo) entrenados específicamente sobre reseñas de videojuegos en inglés. Lo publica el usuario keinan21 como artefacto complementario de un proyecto académico alojado en GitHub, e incluye tanto baselines transformer clásicos (DeBERTa-v3, RoBERTa, DistilBERT) como un artefacto propio denominado LaYA, construido sobre ModernBERT-large con una cabeza de decisión y un agente de razonamiento.

El problema que aborda es acotado pero concreto: la clasificación de opiniones en un dominio con jerga propia, ironía frecuente y reseñas mixtas (por ejemplo, "Best gameplay with the absolute worst storyline"). El repositorio empaqueta los pesos en formato safetensors dentro de subcarpetas por modelo, con un total de 0,7 GB, y ofrece métricas de evaluación cruzada sobre 13 títulos no vistos durante el entrenamiento.

Es relevante ahora por dos motivos: por un lado, proporciona una comparativa controlada entre arquitecturas encoder de distinto tamaño (de 67 a 421 millones de parámetros) bajo el mismo protocolo de evaluación; por otro, el autor advierte explícitamente de que los pesos son para investigación y no para producción, lo que conviene tener en cuenta antes de integrarlos en cualquier sistema.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoders transformer (ModernBERT-large, DeBERTa-v3, RoBERTa, DistilRoBERTa, DistilBERT) y TF-IDF + regresión logística |
| Parámetros totales | De 67,0 M (DistilBERT) a 421,3 M (LaYA); DeBERTa-v3 184,4 M; RoBERTa-large 355,4 M; RoBERTa-base 124,6 M; DistilRoBERTa 82,1 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens para los baselines; 512 tokens para LaYA |
| Tipos de cuantización | No disponible (pesos en FP32 para DeBERTa-v3 y FP16 para el resto, según la model card) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors; el artefacto LaYA usa un formato propio de runtime cargable con el paquete `laya` |

## Arquitectura y entrenamiento

El repositorio contiene siete artefactos independientes. Seis de ellos son clasificadores de secuencia estándar de tipo encoder: DeBERTa-v3-base, RoBERTa-large, RoBERTa-base, DistilRoBERTa-base y DistilBERT-base, más un modelo TF-IDF con regresión logística implementado con scikit-learn. El séptimo, LaYA, combina un encoder ModernBERT-large con una "decision head" y un agente de razonamiento configurable mediante `questions.json` y `rl_agent_config.json`; no es un checkpoint de `transformers` al uso y requiere el paquete `laya` para cargarse.

El entrenamiento se realizó sobre 61.482 reseñas de Steam de 2025, con un conjunto de validación de 6.832 y un conjunto de test externo de 7.079 reseñas procedentes de 13 juegos (Steam API y PlayStation Store) no vistos durante el entrenamiento. Los transformers se entrenaron durante 2 épocas con learning rate de 2×10⁻⁵ (2,5×10⁻⁵ para el encoder de LaYA), batch size de 64 y longitud máxima de 256 tokens para los baselines y 512 para LaYA. DeBERTa-v3 se entrenó en FP32; el resto, en FP16 con micro-batch de 4 y acumulación de gradiente de 16. No se conservó el historial de pérdida por época, por lo que no hay curvas de entrenamiento disponibles. Las etiquetas provienen de las recomendaciones de las plataformas (Steam y PS Store), no de anotación humana experta.

## Capacidades

- Clasificación de sentimiento binario (negativo/positivo) sobre texto en inglés, con salida de probabilidad vía softmax.
- Procesamiento de reseñas de videojuegos con jerga del dominio y construcciones mixtas o irónicas.
- Evaluación cruzada entre arquitecturas: los siete modelos comparten protocolo, lo que permite comparar macro-F1 y latencia de forma directa.
- LaYA añade un modo de consulta estructurada mediante preguntas con criterios y tipos de respuesta definidos en JSON.
- No soporta tool calling, function calling, agentes multi-paso generales, visión, audio ni generación de texto libre.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Moderación y triaje de reseñas en tiendas de videojuegos: clasificar automáticamente el tono de las opiniones de usuarios para priorizar las negativas en colas de soporte, usando DeBERTa-v3 o RoBERTa-large por su macro-F1 (0,9369 y 0,9376 respectivamente).
- Análisis de recepción de un lanzamiento: procesar en lote las reseñas de un título recién publicado y agregar la proporción de sentimiento positivo por ventana temporal, con la ventaja de que el modelo se ha evaluado en 13 juegos fuera de entrenamiento.
- Investigación académica sobre clasificación de sentimiento en dominios específicos: el repositorio incluye baselines de distinto tamaño y un modelo TF-IDF de referencia (macro-F1 0,8621) que sirve como suelo para comparar mejoras arquitectónicas.
- Filtrado previo en pipelines de análisis de opinión a gran escala: el modelo TF-IDF, con 1,08 ms por reseña en 2×T4, permite descartar casos triviales antes de pasar el resto por un encoder más costoso.
- Despliegue en entornos con recursos limitados: DistilBERT (67,0 M de parámetros, 257 MB) o DistilRoBERTa (82,1 M, 317 MB) ofrecen latencias de 4,73 y 4,44 ms por reseña respectivamente, adecuadas para servicios con throughput alto y presupuesto de cómputo reducido.
- Extracción de señales para sistemas de recomendación: usar la probabilidad de sentimiento como característica adicional en un ranker de juegos, combinándola con metadatos de la reseña.
- Prototipado de agentes de análisis con LaYA: su modo de preguntas estructuradas permite formular consultas de clasificación con criterios explícitos, útil para experimentar con flujos de razonamiento sobre texto corto.

## Benchmarks y rendimiento

Resultados de la model card: macro-F1 medio sobre 13 juegos no vistos (7.079 reseñas) y latencia medida sobre 7.097 textos en 2×T4.

| Modelo | Parámetros | Tamaño | Macro-F1 medio | Latencia (ms/reseña) |
|---|---|---|---|---|
| RoBERTa-large | 355,4 M | 1,36 GB | 0,9376 | 24,55 |
| DeBERTa-v3-base | 184,4 M | 712 MB | 0,9369 | 11,96 |
| LaYA (ModernBERT-large + decision head) | 421,3 M | 842 MB | 0,9282 | 32,80 (p50 en 1×T4, no medido en este pipeline) |
| RoBERTa-base | 124,6 M | 479 MB | 0,9246 | 8,31 |
| DistilRoBERTa-base | 82,1 M | 317 MB | 0,9134 | 4,44 |
| DistilBERT-base | 67,0 M | 257 MB | 0,8986 | 4,73 |
| TF-IDF + regresión logística | — | 8,8 MB | 0,8621 | 1,08 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB para DistilBERT y DistilRoBERTa en FP16; en torno a 1,5 GB para DeBERTa-v3-base; cerca de 3 GB para RoBERTa-large; alrededor de 1,7 GB para el encoder de LaYA, aunque el runtime completo puede requerir más.
- GPU recomendadas: T4 es suficiente para todos los modelos (el autor midió latencias en 2×T4); A100 o H100 aportan margen para lotes grandes y despliegues concurrentes.
- Cabe en GPU de consumo: sí, cualquiera de los modelos cabe en tarjetas con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090).
- Opciones de despliegue: `transformers` con PyTorch para los seis clasificadores; el paquete `laya` para el artefacto LaYA; TF-IDF requiere scikit-learn y joblib. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que son modelos de clasificación y no de generación.
- Latencia y throughput: según la model card, de 1,08 ms (TF-IDF) a 24,55 ms (RoBERTa-large) por reseña en 2×T4; LaYA reporta 32,80 ms p50 en una T4, aunque esa cifra procede del desarrollador y no del pipeline de evaluación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro-F1 (13 juegos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LaYA (este repo) | 421,3 M | 512 | 0,9282 | No disponible | Hugging Face |
| DeBERTa-v3-base (este repo) | 184,4 M | 256 | 0,9369 | No disponible | Hugging Face |
| RoBERTa-large (este repo) | 355,4 M | 256 | 0,9376 | No disponible | Hugging Face |
| TF-IDF + logreg (este repo) | — | No aplica | 0,8621 | No disponible | Hugging Face |

La comparación se limita a los modelos del propio repositorio porque la información proporcionada no incluye referencias externas de la misma categoría con métricas equivalentes sobre este conjunto de evaluación. No disponible para alternativas de terceros.

## Limitaciones y advertencias

- Los pesos están entrenados para investigación de un trabajo de curso, no para producción, según advierte el propio autor.
- Las etiquetas provienen de recomendaciones de plataforma (Steam, PS Store), no de anotación experta, por lo que existe ruido de etiqueta, especialmente en la clase positiva.
- El modelo solo cubre inglés y está especializado en reseñas de videojuegos; su rendimiento fuera de ese dominio no está evaluado.
- La licencia no está especificada, lo que impide confirmar si se permite uso comercial.
- Riesgo de alucinación no aplica en sentido estricto al ser un clasificador, pero sí de clasificaciones erróneas en reseñas ambiguas, irónicas o mixtas.
- No se conservaron las curvas de pérdida ni los historiales de entrenamiento, lo que dificulta auditar la convergencia.
- Los resultados de LaYA (macro-F1 0,9282 y latencia p50) proceden del desarrollador y no de la misma medición que el resto, por lo que no son estrictamente comparables.
- El artefacto LaYA no es un checkpoint estándar de `transformers` y requiere el paquete `laya`, lo que añade dependencia y complejidad de despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/keinan21/laya-game-sentiment-weights
- Repositorio GitHub del proyecto (código, informe y artefactos de evaluación): https://github.com/keinan21/laya-game-sentiment

# mangaba-ai/Mangaba-JEPA-Fraude-Sparkov

## Resumen

Mangaba-JEPA-Fraude-Sparkov es un conjunto de cinco encoders (semillas 0 a 4) preentrenados mediante JEPA (Joint Embedding Predictive Architecture) sin etiquetas sobre secuencias de transacciones por tarjeta del conjunto Sparkov (CC0). Lo publica mangaba-ai como fase F4 de un estudio preregistrado con resultado negativo: se trata de un Transformer de 8 capas y 256 dimensiones con 6,5 millones de parámetros, entrenado con máscara aleatoria del 40 % y regularización VICReg durante 9.000 pasos en una DGX Spark.

El propósito del modelo es la detección de fraude en secuencias tabulares de tarjeta. El resultado principal es honesto y poco favorable: con ajuste fino y cabeza `last`, el encoder alcanza una precisión media (average precision, AP) de 0,890 en test, frente a 0,949 de un LightGBM con agregados de ventana sobre las mismas variables. Además, el preentrenamiento JEPA nunca aportó una mejora significativa frente al entrenamiento desde cero, y los embeddings usados como variable extra en LightGBM empeoran su AP (−0,016). Los pesos son, por tanto, material de investigación y reproducción, no un sustituto de gradient boosting en producción.

Es relevante ahora porque documenta de forma transparente un caso de JEPA aplicado a datos tabulares secuenciales con protocolo preregistrado, división temporal estricta (con un 23 % de tarjetas nunca vistas en test) y publicación de resultados negativos, algo poco habitual en modelos publicados en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer JEPA (encoder de contexto, 8 capas, 256 dimensiones) |
| Parametros totales | 6,5 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada en ventanas de transacciones por tarjeta; longitud concreta no publicada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no linguistico; entrada tabular numérica) |
| Licencia | cc0-1.0 |
| Formato de pesos | safetensors (`encoder_s0.safetensors` a `encoder_s4.safetensors`) + `config.json` |

## Arquitectura y entrenamiento

Encoder de tipo Transformer con 8 capas y dimensión de modelo 256 (≈6,5 M de parámetros), preentrenado con el framework JEPA: codificación numérica periódica de las variables de cada transacción, enmascarado aleatorio del 40 % de la secuencia y pérdida de predicción en espacio latente, regularizada con VICReg. El preentrenamiento se hizo sin etiquetas sobre ventanas de transacciones agrupadas por tarjeta del dataset Sparkov (CC0). Se publican cinco pesos independientes, uno por semilla (0 a 4), entrenados 9.000 pasos cada uno en DGX Spark entre julio y diciembre de 2026.

La partición temporal es 790.000 objetivos en entrenamiento, 208.000 en dev y 557.000 en test, con un 23 % de los objetivos de test pertenecientes a tarjetas nunca vistas. La cabeza de ajuste fino no se distribuye: para reproducir el 0,890 hay que ajustar con `--head last` durante 3 épocas. No hay información publicada sobre datos de entrenamiento lingüístico, RLHF/DPO ni decodificación especulativa, al no tratarse de un modelo generativo de texto.

## Capacidades

- Codificación de secuencias de transacciones tabulares por tarjeta en representaciones vectoriales de 256 dimensiones.
- Predictivos en espacio latente mediante JEPA; no genera texto ni secuencias de salida.
- Clasificación binaria de fraude mediante ajuste fino con cabeza de agregación `last` (3 épocas).
- Uso como extractor de embeddings de ventana para alimentar modelos de gradient boosting, aunque en el estudio empeora el resultado con LightGBM.
- Sin soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Sin capacidades multilingües, vision, audio ni modo de razonamiento (thinking).

## Casos de uso

- Investigación reproducible en aprendizaje autosupervisado tabular: los pesos permiten replicar la fase F4 del estudio preregistrado y comparar JEPA con entrenamiento desde cero.
- Estudio sistemático de semillas: los cinco archivos `encoder_s0`–`s4` permiten estimar la variabilidad entre semillas mediante bootstrap jerárquico pareado.
- Experimentación con arquitecturas JEPA para secuencias tabulares: base pequeña (6,5 M) y rápida de entrenar en una DGX Spark para validar variantes de máscara, codificación periódica o regularización VICReg.
- Análisis de fuga temporal: al estar separado el test por tiempo y con tarjetas no vistas, sirve como banco de pruebas para pipelines de evaluación de detección de fraude con separación estricta.
- Docencia y benchmark de métodos autosupervisados: contraste controlado entre gradient boosting, entrenamiento desde cero y preentrenamiento JEPA sobre el mismo dataset.
- Generación de embeddings como variables para modelos de tablas: únicamente en investigación, dado que en el propio estudio estos embeddings degradan el LightGBM (−0,016 de AP).
- No está recomendado para detección de fraude en producción: el propio autor indica que en fraude tabular-secuencial conviene usar gradient boosting.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card y en el model-index (no verificados). AP de test según bootstrap jerárquico pareado:

| Modelo | Contexto | AP test |
|---|---|---|
| LightGBM con agregados de ventana | Baseline sobre las mismas variables | 0,949 |
| Mangaba-JEPA-Fraude-Sparkov + ajuste fino (`--head last`) | Media de 5 semillas | 0,890 |
| Encoder menor de la fase F2 | Mismo enfoque, menor escala | 0,817 |

Observaciones del autor: el preentrenamiento JEPA no obtuvo ganancia significativa frente al mismo modelo entrenado desde cero, y con solo un 2–5 % de etiquetas el preentrenamiento empeoró el resultado. No se han publicado MMLU, HumanEval, GSM8K ni otros benchmarks lingüísticos en la información disponible.

## Requisitos de hardware

- VRAM de inferencia: muy baja, del orden de decenas de MB para un encoder de 6,5 M de parámetros en safetensors; no se ha publicado una cifra oficial.
- GPU recomendadas: no disponible; la arquitectura es tan pequeña que cabe en cualquier GPU consumer (incluso GTX 10xx o integradas) y en CPU para inferencia puntual.
- Entrenamiento referenciado por el autor: DGX Spark, 9.000 pasos por semilla.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un encoder y no un LLM, el despliegue esperado es mediante PyTorch/safetensors cargado en memoria.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AP test (Sparkov) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-JEPA-Fraude-Sparkov | 6,5 M | no disponible | 0,890 | CC0-1.0 | Hugging Face |
| LightGBM con agregados de ventana (baseline del estudio) | no disponible | no disponible | 0,949 | no disponible | no disponible |
| Encoder JEPA fase F2 (menor) | no disponible | no disponible | 0,817 | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de JEPA para datos tabulares secuenciales en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que el modelo no es adecuado para producción: un LightGBM con agregados de ventana lo supera (0,949 frente a 0,890).
- El preentrenamiento JEPA no mostró ganancia significativa frente a entrenar desde cero en el estudio y degradó el resultado con un 2–5 % de etiquetas.
- Usar los embeddings como variable extra en LightGBM empeora su rendimiento (−0,016, IC95 [−0,020; −0,011]).
- La cabeza de ajuste fino no se distribuye; sin ajustar con `--head last` durante 3 épocas no se reproduce el 0,890.
- Métricas no verificadas externamente (`verified: false`).
- El modelo opera únicamente sobre el dominio Sparkov; no hay información sobre transferencia a otros esquemas de datos de fraude ni a otros países o sectores.
- Riesgo de sesgo y de alucinación: no disponible en el contexto de un encoder tabular; la limitación práctica es la generalización fuera de distribución temporal y de tarjetas vistas.
- Licencia CC0-1.0: permite uso comercial, sin garantías ni responsabilidad del autor.
- No se especifica longitud de ventana máxima, tipos de cuantización ni soporte de librerías de inferencia optimizadas.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-JEPA-Fraude-Sparkov
- Dataset Sparkov (kartik2112/fraud-detection): no disponible como enlace directo en la información proporcionada.

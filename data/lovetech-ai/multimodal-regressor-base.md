# lovetech-ai/multimodal-regressor-base

## Resumen

`lovetech-ai/multimodal-regressor-base` es un encoder multimodal de 162,27 millones de parámetros desarrollado por LoveTech AI, especializado en regresión tabular continua y clasificación sobre tablas que combinan texto libre, variables numéricas y variables categóricas. Se presenta como un "regresor dedicado" dentro de una familia de encoders multimodales con la misma arquitectura (`A6_tri_k64`) y API común (`MultimodalTablePreprocessor`), pensada para escenarios empresariales donde el dato no es solo texto ni solo números.

El modelo deriva de `multimodal-classifier-base` mediante un ajuste de 1.200 pasos con decodificación HL-Gauss de 64 bins, destilación de distribuciones suaves con LightGBM out-of-fold en 4 pliegues y pérdidas específicas para variables numéricas (MFM, ColSwap, Panel-CF). Su objetivo es predecir objetivos continuos (precios, presupuestos, duraciones, daños, demanda y puntuaciones de riesgo) manteniendo la velocidad de un encoder de 162M (685 docs/s en GPU con L=512 y K=16 columnas).

Es relevante porque ofrece una alternativa de arquitectura única frente a pipelines híbridos GBDT + TF-IDF: según el autor, supera a LightGBM en 25 de 29 tablas selladas no vistas (9/9 en regresión) y obtiene 43,82 de R² en el conjunto de regresión sellado. La licencia Apache-2.0 y la ausencia declarada de datasets de entrenamiento no comerciales facilitan su evaluación en entornos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder multimodal `A6_tri_k64` con `TriViewNumEncoder`, empalme en capas 11/22, Tabular Skip y FiLM; atención global completa; Perceiver para compresión cuando K > 64 |
| Parametros totales | 162,27 M (162.265.180 según metadatos del Hub) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | Hasta 7.991 tokens de texto y K ≤ 64 columnas tabulares nativas |
| Tipos de cuantizacion | No disponible en la documentación; el repo incluye pesos safetensors (0,6 GB, compatible con fp32 de 649 MB y bf16 de 325 MB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 (atribución requerida mediante archivo `NOTICE`) |
| Formato de pesos | safetensors (librería `transformers`, código personalizado) |

## Arquitectura y entrenamiento

El modelo usa una arquitectura de encoder multimodal denominada `A6_tri_k64`. La parte numérica se procesa con `TriViewNumEncoder`, que representa cada valor numérico en tres vistas: embeddings posicionales de números (`PLE-32`), codificaciones `sin/cos/sign-log10` y el valor legible con tres cifras significativas. Esto permite al encoder interpretar magnitudes numéricas sin perder la información textual del formato original. Sobre esa base se aplica un empalme de las capas 11 y 22, una conexión residual tabular (Tabular Skip) y condicionamiento FiLM para integrar variables tabulares con la representación del texto.

El ajuste se realizó en 1.200 pasos de "cooldown" orientados a objetivos continuos, partiendo de `multimodal-classifier-base`. La receta combina decodificación HL-Gauss de 64 bins para convertir la regresión en una distribución, destilación de distribuciones suaves generadas por LightGBM out-of-fold con 4 pliegues y pérdidas de mayor peso para las variables numéricas (MFM, ColSwap y Panel-CF). El autor indica que este proceso añadió +0,69 de R² con N=1.000 y +0,50 de R² con N=500 en regresión real sellada, y que la decodificación HL-Gauss de 64 bins está activada por defecto. No se detallan en la información disponible el número total de tokens de entrenamiento, la composición del corpus ni si hubo RLHF o DPO, aunque se afirma que no se usaron datasets de entrenamiento no comerciales.

## Capacidades

- Regresión continua sobre tablas con texto libre, variables numéricas y variables categóricas, mediante decodificación HL-Gauss de 64 bins.
- Clasificación tabular en modalidades binaria, multiclase, ordinal y multietiqueta.
- Modo de texto puro con K = 0 columnas tabulares, sin necesidad de cambiar de modelo.
- Comprensión de contexto largo: hasta 7.991 tokens de texto con atención global completa.
- Manejo de tablas anchas: K ≤ 64 columnas nativas y compresión con Perceiver para K > 64.
- Representación numérica en tres vistas (PLE-32, sin/cos/sign-log10 y valor con 3 cifras significativas) orientada a preservar la semántica de magnitudes.
- No disponible: soporte de tool calling, function calling, comportamiento agente o razonamiento multi-paso paso a paso. El modelo es un encoder predictivo, no un generador de texto.

## Casos de uso

- Tarificación y seguros: predecir primas o severidad de siniestros a partir de la descripción textual del parte, importes, fechas y categorías del tomador. El modelo procesa conjuntamente texto largo (hasta 7.991 tokens) y columnas numéricas sin pipeline híbrido.
- Valoración de inmuebles: estimar precios de venta o alquiler combinando descripciones de anuncios, superficies, número de habitaciones y localización codificada. La salida continua con HL-Gauss y el rendimiento en regresión (R² de 43,82 en el holdout sellado) lo hacen adecuado para predicción de precios.
- Estimación de duraciones y presupuestos de proyectos: regresión sobre descripciones de partidas, horas estimadas, materiales y categorías de obra, útil en planificación de construcción o consultoría.
- Scoring de riesgo de crédito o fraude: combinar notas de analistas, importes, ratios y categorías de producto en una única pasada de encoder, con la modalidad de clasificación binaria o multiclase disponible.
- Predicción de demanda y pronóstico de ventas: usar datos tabulares históricos junto con comentarios o descripciones de producto para estimar volumen, con soporte de K ≤ 64 columnas y compresión Perceiver si hay más.
- Enrutado y priorización de tickets o reclamaciones: clasificar y puntuar urgencia a partir del texto libre del ticket más metadatos numéricos y categóricos (antigüedad, importe, canal), con despliegue en CPU a 202,3 ms por documento con L=128.
- Procesamiento por lotes a gran escala: tal y como declara el autor, 2.608 docs/s en RTX 5090 con L=128, K=16, lo que permite puntuar catálogos, registros clínicos u observaciones numéricas masivas sin coste de generación autoregresiva.

## Benchmarks y rendimiento

Los resultados siguientes proceden del `model-index` de la model card y están declarados por el autor del modelo; todos figuran como no verificados (`verified: false`).

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| Untouched 29-Table Mean (N=1.000, 3 semillas) | 47,41 | Sealed 29-Untouched-Table Real-World Multimodal Holdout (13 dominios) | Media en 29 tablas selladas |
| Untouched 29-Table Classification (N=1.000) | 49,03 (F1) | Mismo conjunto | Clasificación |
| Untouched 29-Table Regression R² (N=1.000) | 43,82 (R²) | Mismo conjunto | Regresión |
| Untouched 29-Table Mean (N=500, 3 semillas) | 43,87 | Mismo conjunto | Media con N=500 |
| All 31-Table Mean (N=1.000, 3 semillas) | 45,87 | LoveTech AI Sealed 31-Table Multimodal Suite | Media en las 31 tablas |

El autor también declara tasas de victoria sobre baselines en las 29 tablas no vistas con N=1.000: supera a LightGBM en 25/29 (9/9 en regresión), a LightGBM + TF-IDF en 23/29, a un híbrido GBDT de 4 pliegues en 19/29 y a un modelo solo-texto de 150M en 17/29. No se publican resultados de MMLU, HumanEval, GSM8K ni de benchmarks generativos, ya que el modelo no es un LLM generativo.

## Requisitos de hardware

- VRAM estimada: el autor indica 649 MB en fp32 y 325 MB en bf16 para los 162,27M de parámetros activos, sin sobrecarga de cabezales de entrenamiento; el repositorio ocupa 0,6 GB.
- GPU recomendadas: el modelo cabe en cualquier GPU consumer con varios GB de memoria. Los datos de throughput se proporcionan para RTX 5090 en bf16: 2.608 docs/s con L=128 y K=16, 685 docs/s con L=512 y 123,5 docs/s con L=2048.
- Cabe en GPU consumer: sí; con 325 MB en bf16 es viable en tarjetas de gama media y en GPU integradas en modo CPU-fallback, siempre que se disponga de memoria suficiente para el batch de entrada.
- CPU: 685 docs/s a L=128? No, la cifra declarada es 4,9 docs/s y 202,3 ms por documento con L=128 y K=16 en CPU. Ese throughput permite servicios de baja concurrencia sin GPU.
- Opciones de despliegue: librería `transformers` (requiere código personalizado por el tag `custom_code`), carga directa de safetensors y API `MultimodalTablePreprocessor`. No se mencionan en la información disponible integraciones específicas con vLLM, llama.cpp u Ollama, que no son adecuadas para un encoder de clasificación y regresión.
- Latencia y throughput: con K=16, 685 docs/s en GPU con L=512 (aproximadamente 1,46 ms por documento) y 202,3 ms por documento en CPU con L=128.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Sealed 29 (1k / 500) | Cls (1k) | Reg R² (1k) | Licencia |
|---|---|---|---|---|---|---|
| `lovetech-ai/multimodal-regressor-base` (este modelo) | 162,3M | 7.991 tokens + K≤64 columnas | 47,41 / 43,87 | 49,03 | 43,82 | Apache-2.0 |
| `lovetech-ai/multimodal-classifier-base` | 162,3M | 7.991 tokens + K≤64 columnas | 47,54 / 44,13 | 49,53 | 43,13 | Apache-2.0 |
| `lovetech-ai/multimodal-classifier-large` | 417,1M | 7.991 tokens + K≤64 columnas | 49,02 / 45,02 | 50,51 | 45,69 | Apache-2.0 |
| `lovetech-ai/multimodal-classifier-small` | 74,8M | 7.991 tokens + K≤64 columnas | 47,28 / 43,27 | 49,10 | 43,24 | Apache-2.0 |
| `lovetech-ai/multimodal-classifier-tiny` | 35,7M | 7.991 tokens + K≤64 columnas | 45,50 / 42,94 | 47,12 | 41,92 | Apache-2.0 |

La familia completa comparte arquitectura `A6_tri_k64`, la misma API y la licencia Apache-2.0. Los baselines externos citados por el autor (LightGBM, LightGBM + TF-IDF y un híbrido GBDT de 4 pliegues) se mencionan solo en forma de tasas de victoria, sin especificaciones técnicas detalladas en la información disponible. No se dispone de datos comparativos con modelos de terceros para tablas multimodales de esta categoría.

## Limitaciones y advertencias

- Solo soporta inglés (`en`) de forma declarada; no hay evidencia de rendimiento en castellano u otros idiomas.
- Los resultados de benchmarks están marcados como no verificados por el autor (`verified: false`) y proceden de un conjunto propietario (31 tablas selladas de LoveTech AI), lo que impide reproducir la evaluación de forma externa.
- Riesgo de alucinación: al ser un encoder de clasificación y regresión, el riesgo no es de texto generado sino de predicciones erróneas; conviene validar el modelo sobre datos propios antes de usarlo en producción, especialmente en dominios fuera de las 13 categorías evaluadas.
- La modalidad de texto puro requiere configurar K=0; no está documentado el comportamiento intermedio con columnas ausentes.
- El modelo necesita código personalizado (`trust_remote_code`) al cargarse con `transformers`, lo que exige revisar el código del repositorio antes de desplegarlo.
- La licencia Apache-2.0 permite uso comercial y modificación, pero exige atribución mediante el archivo `NOTICE` incluido en el repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y se creó el 23 de diciembre de 2026, por lo que no hay evidencia comunitaria de uso en producción.
- No se especifican sesgos conocidos ni la composición de los datos de entrenamiento; el autor afirma que no se emplearon datasets de entrenamiento no comerciales, pero no se detalla el conjunto de datos.
- No se documentan tipos de cuantización soportados, lo que limita las opciones de despliegue de baja precisión más allá de fp32 y bf16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lovetech-ai/multimodal-regressor-base
- Modelo base: https://huggingface.co/lovetech-ai/multimodal-classifier-base
- Familia `multimodal-classifier-large`: https://huggingface.co/lovetech-ai/multimodal-classifier-large
- Familia `multimodal-classifier-small`: https://huggingface.co/lovetech-ai/multimodal-classifier-small
- Familia `multimodal-classifier-tiny`: https://huggingface.co/lovetech-ai/multimodal-classifier-tiny
- Encoder de solo texto: https://huggingface.co/lovetech-ai/text-classifier-large

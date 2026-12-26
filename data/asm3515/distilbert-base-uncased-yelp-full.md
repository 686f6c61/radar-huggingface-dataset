# asm3515/distilbert-base-uncased-yelp-full

## Resumen

`asm3515/distilbert-base-uncased-yelp-full` es un modelo DistilBERT afinado completamente (full fine-tuning) para clasificacion de resenas de Yelp en cinco clases, correspondientes a las puntuaciones de 1 a 5 estrellas (`LABEL_0` a `LABEL_4`). Lo publica el investigador Ajinkya Shekhar More y parte del checkpoint base `distilbert/distilbert-base-uncased`. Con aproximadamente 66,9 millones de parametros y una longitud de contexto de 512 tokens, su tamano es lo bastante reducido como para ejecutarse con comodidad en hardware de consumo.

El modelo interesa menos por su rendimiento —69,2 % de accuracy y 0,694 de macro F1 en la particion de test de Yelp Review Full— y mas por su papel en la investigacion sobre robustez adversarial: se publica como referencia de comparacion frente a tecnicas de ajuste eficiente en parametros como LoRA. La licencia Apache 2.0 permite uso comercial sin restricciones de redistribucion, aunque el autor advierte de su falta de evaluacion de sesgos y de su vulnerabilidad ante cambios textuales pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado, 6 capas) |
| Parametros totales | 66.957.317 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors en float) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (0,3 GB en el repositorio) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un DistilBERT de 6 capas y ~67M de parametros que reduce a aproximadamente la mitad el tamano de BERT-base mediante destilacion de conocimiento. Sobre esa base se anade una cabeza de clasificacion de secuencia con 5 salidas (una por puntuacion de 1 a 5 estrellas) y se realiza un ajuste completo de todos los parametros, no una adaptacion con LoRA ni otro metodo PEFT.

El entrenamiento se hizo sobre Yelp Review Full (`Yelp/yelp_review_full`) durante 3 epocas, con tasa de aprendizaje 5e-05, tamano de lote 64, optimizador Adam y semilla 42. La perdida de validacion se registra por epoca: 0,7132 en la epoca 1, 0,7003 en la epoca 2 y 0,7287 en la epoca 3, lo que sugiere que el checkpoint guardado puede no corresponder a la ultima epoca. El propio autor indica que el modelo queda fuera de los resultados publicados de su trabajo y que forma parte de su investigacion sobre si el ajuste economico hace mas atacables a los modelos linguisticos.

## Capacidades

- Clasificacion de texto en 5 clases: etiqueta `LABEL_0` (1 estrella) hasta `LABEL_4` (5 estrellas).
- Inferencia de sentimiento y polaridad a partir de resenas en ingles.
- Funcionamiento como puntuador de texto dentro de pipelines de `transformers` (`pipeline("text-classification")`).
- Compatible con Text Embeddings Inference y endpoints de Hugging Face segun los tags del repositorio.
- No dispone de generacion de texto, razonamiento en varios pasos, tool calling, agentes ni capacidades multimodales.
- No se documenta modo de razonamiento, vision ni audio.

## Casos de uso

- Analisis de sentimiento en resenas de productos: el modelo devuelve una distribucion sobre cinco estrellas, util para agregar polaridad por producto en una base de datos de opinion.
- Monitorizacion de reputacion en fuentes de texto en ingles: se puede ejecutar en lote sobre cientos de miles de resenas cortas con un coste computacional minimo (67M de parametros).
- Investigacion sobre robustez adversarial: sirve como linea base completamente afinada frente a variantes con LoRA o adaptadores para medir degradacion bajo ataques de perturbacion de texto.
- Punto de partida para nuevos ajustes: dado que el autor documenta el proceso con Yelp Review Full, es un checkpoint de referencia para comparar hiperparametros y epocas en tareas de clasificacion de 5 clases.
- Preetiquetado de datos para construir un dataset mas pequeno y curado: se aplica sobre un corpus grande, se conservan las predicciones con alta confianza y se revisan manualmente las ambiguas.
- Pruebas de integracion en servicios de inferencia: al ser un modelo pequeno y con licencia Apache 2.0, encaja en despliegues de container o endpoints compatibles con Text Embeddings Inference para validar la infraestructura.
- Evaluacion de privacidad/seguridad interna: permite estudiar con un modelo barato y reproducible como cambian las predicciones ante perturbaciones controladas antes de desplegar sistemas mayores.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card, no verificados externamente.

| Conjunto de prueba | Ejemplos | Accuracy | Macro F1 |
|---|---|---|---|
| Yelp Review Full (test) | 50.000 | 0,6923 | 0,6941 |

El autor indica que la medicion se realizo en diciembre de 2026 sobre el conjunto completo, truncando el texto a 512 tokens.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,5-1 GB en fp32 (67M parametros × 4 bytes + activaciones), por debajo de 0,5 GB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna basta; no es necesaria A100 ni H100. Encaja en RTX 4090, RTX 3090, RTX 3060, T4 e incluso en CPU para lotes pequenos.
- Cabe en GPU integrada de portatiles con suficiente memoria compartida; en CPU el rendimiento es aceptable para inferencia en lote.
- Opciones de despliegue: `transformers` (pipeline), Text Embeddings Inference, servidores Triton u ONNX Runtime; el repo es compatible con endpoints de Hugging Face.
- Latencia y throughput: no disponibles. Por tamano, se esperan miles de inferencias por segundo en una GPU consumer con lotes adecuados, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en Yelp Full | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| asm3515/distilbert-base-uncased-yelp-full | 66,9 M | 512 | 0,6923 | Apache 2.0 | Hugging Face |
| distilbert-base-uncased (base, sin afinar) | 66,9 M | 512 | no disponible | Apache 2.0 | Hugging Face |
| bert-base-uncased afinado en Yelp Full | ~110 M | 512 | no disponible en la informacion | Apache 2.0 (base) | Hugging Face |
| Modelos de clasificacion de sentimiento en ingles de 5 clases | no disponible | no disponible | no disponible | variable | Hugging Face |

No se dispone de resultados publicados de otros modelos en el mismo conjunto dentro de la informacion proporcionada, por lo que la comparacion cuantitativa queda limitada al valor declarado por el autor.

## Limitaciones y advertencias

- Vulnerabilidad adversarial: el autor advierte de que pequenos cambios de formulacion pueden alterar la prediccion; no debe usarse en escenarios donde un usuario pueda intentar enganar al modelo sin defensas adicionales.
- Sesgos no evaluados: el modelo se publica con fines de investigacion y no se ha comprobado su comportamiento respecto a sesgos de genero, etnia u otros.
- Solo ingles: el entrenamiento se hizo exclusivamente con resenas de Yelp en ingles; el rendimiento sobre otros idiomas o dominios es previsiblemente bajo.
- Dominio restringido: la distribucion de etiquetas en Yelp Review Full esta equilibrada artificialmente (50.000 ejemplos por clase en el test), lo que puede no reflejar la distribucion real de resenas de produccion.
- Troncamiento a 512 tokens: las resenas mas largas se cortan y pueden perder informacion relevante para la puntuacion.
- Checkpoint sin verificar por terceros: las metricas son declaradas por el autor con `verified: false` en el model-index.
- El autor indica que el checkpoint guardado puede proceder de una epoca anterior a la ultima, ya que la perdida de validacion empeora en la tercera.
- Licencia Apache 2.0: permite uso comercial y modificaciones, pero se recomienda conservar los avisos de atribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asm3515/distilbert-base-uncased-yelp-full
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Conjunto de datos Yelp Review Full: https://huggingface.co/datasets/Yelp/yelp_review_full
- Articulo (IEEE SoutheastCon 2026): https://doi.org/10.1109/SoutheastCon63549.2026.11476532
- Tesis (Purdue University, 2025): https://doi.org/10.25394/PGS.29661128.v1
- Tablas de resultados en GitHub: https://github.com/Asm3515/masters-thesis-peft-adversarial-robustness
- Contacto del autor: https://www.theasmtheory.com/ · https://github.com/Asm3515 · https://linkedin.com/in/ajinkyasmore

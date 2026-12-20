# brittnismith/politeness-xlm-roberta-base-s2

## Resumen

`politeness-xlm-roberta-base-s2` es un modelo de clasificación de texto obtenido mediante ajuste fino (fine-tuning) de `FacebookAI/xlm-roberta-base`, publicado por el usuario `brittnismith` en Hugging Face. Su nombre sugiere que está orientado a la detección o clasificación de cortesía (politeness) en texto, aunque la model card no describe explícitamente la tarea ni las etiquetas del clasificador.

El modelo parte de la arquitectura XLM-RoBERTa base, un transformer encoder multilingüe de 278 millones de parámetros con alrededor de 125 millones de parámetros activos en la práctica habitual de este backbone. El ajuste se realizó durante 3 épocas con un learning rate de 2e-05, batch size de 8 y semilla 2, alcanzando una precisión de 0,8964 y una pérdida de validación de 0,4792 sobre un conjunto de evaluación no especificado.

Su relevancia es limitada y experimental: se trata de un checkpoint derivado de un entrenamiento automático con `Trainer`, sin documentación sobre el dataset, las etiquetas ni los casos de uso previstos. Resulta útil como referencia para quien quiera reproducir o adaptar un clasificador multilingüe de cortesía, pero no está pensado para producción sin una validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) |
| Parametros totales | 278.045.186 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el backbone XLM-RoBERTa soporta hasta 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización posible vía herramientas estándar) |
| Idiomas soportados | No disponible (el backbone XLM-RoBERTa es multilingüe, pero la model card no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1,1 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `FacebookAI/xlm-roberta-base`, un transformer encoder multilingüe preentrenado con enmascaramiento de tokens sobre 100 idiomas. Sobre ese backbone se añadió una cabeza de clasificación de secuencias (`text-classification`) y se entrenó con los siguientes hiperparámetros: learning rate 2e-05, batch size de entrenamiento y evaluación de 8, optimizador AdamW fused con betas (0,9, 0,999) y epsilon 1e-08, scheduler lineal, 3 épocas y semilla 2.

La evolución del entrenamiento fue la siguiente: en la época 1 se alcanzó una pérdida de validación de 0,5684 y una precisión de 0,8446; en la época 2, 0,4313 y 0,8860; y en la época 3, 0,4792 y 0,8964. El dataset de entrenamiento y evaluación no está identificado en la model card (aparece como "None dataset"), y no se documenta si hubo técnicas de regularización, aumento de datos o ajuste de umbrales. El entrenamiento se realizó con Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 2.21.0 y Tokenizers 0.23.3.

## Capacidades

- Clasificación de texto a nivel de secuencia (pipeline `text-classification`).
- Detección de cortesía o rasgos pragmáticos en texto, según sugiere el nombre del modelo (no confirmado en la documentación).
- Hereda del backbone XLM-RoBERTa la capacidad de procesar texto multilingüe, aunque la model card no declara idiomas concretos.
- No dispone de generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- No incluye modo de pensamiento ni capacidades de audio.

## Casos de uso

- Moderación de comunidades en línea: el modelo puede clasificar mensajes como corteses o descorteses para priorizar revisiones humanas o aplicar avisos automáticos, aprovechando su precisión declarada de 0,8964 en validación.
- Análisis de sentimiento y tono en atención al cliente: permite etiquetar conversaciones de soporte para detectar interacciones hostiles o excesivamente formales y enrutarlas al equipo adecuado.
- Investigación en pragmática computacional: sirve como línea base para estudios sobre cortesía en distintos idiomas, dado que parte de un backbone multilingüe.
- Filtrado de reseñas y comentarios: puede clasificar opiniones de productos o servicios según su nivel de cortesía para análisis de reputación.
- Detección de toxicidad complementaria: combinado con otros clasificadores, ayuda a distinguir entre crítica constructiva y ataque personal.
- Etiquetado de datasets para entrenamiento posterior: puede usarse como anotador automático de cortesía en corpus no etiquetados, siempre que se valide su precisión en el dominio objetivo.

## Benchmarks y rendimiento

La model card declara los siguientes resultados en el conjunto de evaluación, sin especificar el dataset ni las métricas por clase:

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,4792 |
| Accuracy (evaluacion) | 0,8964 |

Evolución durante el entrenamiento:

| Epoca | Step | Validation Loss | Accuracy |
|---|---|---|---|
| 1.0 | 217 | 0,5684 | 0,8446 |
| 2.0 | 434 | 0,4313 | 0,8860 |
| 3.0 | 651 | 0,4792 | 0,8964 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la información disponible. El campo `model-index` aparece vacío (`results: []`).

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB de pesos más overhead de activaciones, alrededor de 2-3 GB en total.
- VRAM estimada en fp16/bf16: aproximadamente 550 MB de pesos, en torno a 1-2 GB en total.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM, incluidas RTX 3060, RTX 4060, RTX 4090, A100 o H100.
- Cabe sin problemas en GPU de consumo: sí, en RTX 3060 o superiores; también puede ejecutarse en CPU con latencias mayores.
- Opciones de despliegue: `transformers` (pipeline de text-classification), TGI (Text Generation Inference no aplica por ser encoder), vLLM no aplica, ONNX Runtime, o exportación a TorchScript. No hay pesos GGUF publicados, aunque pueden generarse mediante conversión.
- Latencia y throughput estimados: no disponibles; al tratarse de un encoder de 278M de parámetros, se esperan decenas de milisegundos por secuencia en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| politeness-xlm-roberta-base-s2 | 278M | No disponible (backbone 512) | Clasificacion de cortesia (presunta) | MIT | Hugging Face |
| FacebookAI/xlm-roberta-base | 278M | 512 tokens | Modelo base multilingue | MIT | Hugging Face |
| cardiffnlp/twitter-roberta-base-offensive | 125M | 512 tokens | Clasificacion de toxicidad | MIT | Hugging Face |
| unitary/toxic-bert | 110M | 512 tokens | Clasificacion de toxicidad | Apache 2.0 | Hugging Face |

La comparación directa con clasificadores de cortesía específicos no está disponible en la información proporcionada. Frente al backbone base, este modelo añade una cabeza de clasificación entrenada; frente a clasificadores de toxicidad como `unitary/toxic-bert`, la diferencia principal es el backbone multilingüe y el dominio objetivo, aunque este último está mejor documentado.

## Limitaciones y advertencias

- La model card está generada automáticamente y contiene secciones sin completar ("More information needed"), por lo que se desconoce el dataset, las etiquetas y la tarea exacta.
- No se especifican los idiomas de entrenamiento ni la cobertura multilingüe real del ajuste fino.
- El conjunto de evaluación no está identificado; la precisión de 0,8964 puede no ser representativa de otros dominios.
- Riesgo de alucinación no aplica directamente por ser un clasificador, pero sí existe riesgo de clasificaciones erróneas en textos fuera de distribución.
- No hay información sobre sesgos demográficos, culturales o lingüísticos del modelo.
- Aunque la licencia es MIT y permite uso comercial, la ausencia de documentación sobre el dataset de entrenamiento impide verificar el cumplimiento de derechos de terceros.
- No se recomienda su uso en producción sin una evaluación previa en el dominio objetivo y sin revisar las etiquetas del clasificador.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/brittnismith/politeness-xlm-roberta-base-s2
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base

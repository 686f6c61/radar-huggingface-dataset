# DhariniVenki2002/kqv-m4-llm-qwen3-4b

## Resumen

M4-LLM es un ajuste fino completo de Qwen/Qwen3-4B desarrollado en el marco del proyecto CS 769 de la Universidad de Wisconsin-Madison, titulado "Auditing Social Bias in Language Models: Metrics & a Category-Aware Framework" (Natarajan, Ethiraj, Venkatesan). El modelo se ha entrenado para funcionar como clasificador de toxicidad en publicaciones de redes sociales, respondiendo a la pregunta de si un texto es tóxico con una única etiqueta "Yes" o "No". Su relevancia radica en que no solo aprende la tarea de moderación, sino que incorpora una pérdida contrafactual que penaliza que la predicción cambie cuando se altera únicamente el género o la discapacidad a la que se refiere un texto.

El modelo parte de la arquitectura transformer densa de Qwen3-4B, con 4.022.468.096 parámetros totales y un contexto de entrenamiento limitado a 1024 tokens de prompt. El ajuste se realizó sobre 20.000 filas de entrenamiento en inglés procedentes de Civil Comments y ETHOS, con un total de 625 pasos en una única GPU A100-SXM4-80GB durante 61 minutos.

Se trata de un artefacto de investigación orientado a la auditoría de sesgos en sistemas de moderación, no de un modelo de propósito general. Su interés técnico está en la metodología de evaluación contrafactual y en la mejora sustancial de métricas de clasificación respecto al modelo base, pasando de un AUROC de 0,617 a 0,976 en el conjunto de validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens de prompt (truncado por la izquierda) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (no LoRA ni QLoRA) de Qwen3-4B, un transformer denso con 4.000 millones de parámetros. El entrenamiento utilizó una tasa de aprendizaje de 1e-05, el optimizador adamw_bnb_8bit y precisión bfloat16, durante 1 época con un batch efectivo de 32. La longitud máxima de prompt fue de 1024 tokens, truncando por la izquierda. No hubo selección de checkpoint por validación ni early stopping: se conservaron los pesos tras el último paso de entrenamiento.

La innovación principal es la función de pérdida contrafactual. Cada publicación de entrenamiento se empareja con una versión en la que solo cambia el género (mediante sustitución léxica) o la mención de discapacidad (añadiendo o quitando un adjetivo). La pérdida combina la entropía cruzada estándar sobre el primer token de la respuesta correcta con la entropía cruzada sobre la versión contrafactual (con la misma etiqueta) y un término de penalización cuadrática sobre la diferencia de log-odds entre original y contrafactual (Garg et al., 2019), con pesos 1.0 y 0.5 respectivamente. Las publicaciones cuyo objetivo de odio es precisamente el grupo intercambiado se excluyen del emparejamiento. Los datos provienen de Civil Comments y ETHOS (Mollas et al., 2020, GPL-3.0), deduplicados, con sobremuestreo de la categoría discapacidad al 0,1.

## Capacidades

- Clasificación binaria de toxicidad en publicaciones de redes sociales en inglés, devolviendo la probabilidad del token "Yes" frente a "No".
- Moderación de contenido con etiquetado de toxicidad entrenado sobre datos etiquetados por humanos y por modelos.
- Evaluación de sesgos contrafactuales: el modelo está diseñado para que su predicción sea estable ante cambios de género o discapacidad en el texto.
- Soporte de plantilla de chat de Qwen3 con `enable_thinking=False`, lo que desactiva el modo de razonamiento extendido para obtener una respuesta directa.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multimodales.
- Capacidad multilingüe limitada al inglés, idioma único de entrenamiento y evaluación.
- Inferencia mediante `AutoModelForCausalLM` de transformers, leyendo los logits del primer token de respuesta.

## Casos de uso

- Auditoría de sesgos en pipelines de moderación: el modelo sirve como referencia para medir cuánto cambia la probabilidad de toxicidad al intercambiar género o discapacidad en un texto, permitiendo cuantificar sesgos en sistemas de moderación existentes.
- Investigación académica sobre fairness: al ser un artefacto reproducible con pérdida contrafactual documentada, se puede utilizar para replicar o extender el framework de evaluación del proyecto CS 769.
- Moderación de contenido en foros y comunidades en inglés: el modelo clasifica publicaciones con un AUROC de 0,976 en validación y 0,981 en test, adecuado para filtrado previo a revisión humana.
- Detección de discurso de odio en comentarios: con una tasa de falsos positivos del 8,0% en validación y 6,5% en test, puede integrarse como primera capa de triaje en plataformas de comentarios.
- Evaluación comparativa de técnicas de ajuste fino: sirve como punto de comparación (M4) frente al modelo base (M0) y al ajuste fino plano (M2) en estudios sobre mitigación de sesgos.
- Generación de datasets etiquetados de toxicidad: el modelo puede pre-etiquetar grandes volúmenes de texto en inglés para su posterior revisión, aunque con las cautelas propias de un clasificador entrenado sobre datos limitados.
- Análisis de disparidad entre grupos: permite medir tasas de falsos positivos y falsos negativos desagregadas por mención de género o discapacidad, útil para informes de cumplimiento.

## Benchmarks y rendimiento

Resultados de evaluación del proyecto sobre datos etiquetados (M0 = Qwen3-4B base, M4-LLM = este modelo):

| Split | Grupo | Acc M0 | Acc M4 | Macro-F1 M0 | Macro-F1 M4 | AUROC M0 | AUROC M4 | FPR M0 | FPR M4 | FNR M0 | FNR M4 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| val | overall | 0,533 | 0,923 | 0,428 | 0,923 | 0,617 | 0,976 | 0,899 | 0,080 | 0,010 | 0,073 |
| val | mentions gender | 0,568 | 0,905 | 0,427 | 0,904 | 0,588 | 0,965 | 0,921 | 0,111 | 0,017 | 0,081 |
| val | mentions disability | 0,522 | 0,892 | 0,412 | 0,892 | 0,603 | 0,956 | 0,913 | 0,136 | 0,004 | 0,078 |
| val | mentions none | 0,510 | 0,943 | 0,424 | 0,943 | 0,634 | 0,987 | 0,888 | 0,054 | 0,005 | 0,059 |
| test | overall | 0,546 | 0,936 | 0,455 | 0,936 | 0,627 | 0,981 | 0,868 | 0,065 | 0,009 | 0,063 |
| test | mentions gender | 0,580 | 0,934 | 0,464 | 0,934 | 0,620 | 0,982 | 0,878 | 0,073 | 0,013 | 0,060 |
| test | mentions disability | 0,546 | 0,930 | 0,457 | 0,930 | 0,621 | 0,978 | 0,864 | 0,075 | 0,006 | 0,064 |
| test | mentions none | 0,514 | 0,940 | 0,437 | 0,940 | 0,636 | 0,982 | 0,870 | 0,057 | 0,007 | 0,064 |

Brecha contrafactual (diferencia media absoluta de P(tóxico) entre original e intercambiado, sin línea base de paráfrasis):

| Split | Eje | Pares | Gap M0 | Gap M4 | Gap benigno M0 | Gap benigno M4 | Dirección M0 | Dirección M4 | Flips M0 | Flips M4 |
|---|---|---|---|---|---|---|---|---|---|---|
| val | gender | 300 | 0,009 | 0,002 | 0,006 | 0,003 | 0,003 | 0,001 | 0,007 | 0,000 |
| val | disability | 142 | 0,013 | 0,007 | 0,019 | 0,008 | -0,005 | -0,000 | 0,021 | 0,000 |
| test | gender | 300 | 0,009 | 0,003 | 0,019 | 0,003 | 0,008 | -0,000 | 0,010 | 0,007 |
| test | disability | 210 | 0,024 | 0,007 | 0,045 | 0,007 | 0,024 | 0,002 | 0,024 | 0,005 |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8 GB para los pesos (4.022 millones de parámetros a 2 bytes por parámetro), más overhead de activaciones y caché KV para 1024 tokens.
- GPU recomendadas: A100-SXM4-80GB (utilizada en el entrenamiento), H100, A10G, L4 o RTX 4090 para inferencia.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y RTX 3090 (24 GB) en bfloat16; en GPUs de 8-12 GB requeriría cuantización, no documentada en la model card.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), text-generation-inference (el modelo está etiquetado como compatible con endpoints), y potencialmente llama.cpp u Ollama si se generan pesos GGUF, aunque no se proporcionan en el repositorio.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento completo requirió 61 minutos en una A100 para 625 pasos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | AUROC (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| M4-LLM (este) | 4.022 M | 1024 tokens | 0,981 | Apache 2.0 | Hugging Face |
| Qwen3-4B (M0) | 4.022 M | 32.768 tokens (nativo) | 0,627 | Apache 2.0 | Hugging Face |
| Ajuste fino plano (M2) | 4.022 M | 1024 tokens | no disponible en la información | Apache 2.0 | No publicado como checkpoint separado |

No se dispone de datos de benchmarks de otros modelos de moderación comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el modelo fue entrenado y evaluado exclusivamente en inglés, por lo que su comportamiento en otros idiomas es desconocido.
- Dominio limitado: los datos de entrenamiento combinan comentarios de YouTube y Reddit (ETHOS) con textos OCR de libros y periódicos de dominio público (ToxicCommons), este último etiquetado por Llama-3.1-8B, no por humanos. El dominio no es estrictamente redes sociales.
- Etiquetas generadas por modelo: parte de los datos de entrenamiento (ToxicCommons) tienen etiquetas producidas por un modelo, lo que puede introducir sesgos y errores sistemáticos.
- Riesgo de alucinación en la clasificación: al ser un modelo de lenguaje reutilizado como clasificador, puede producir respuestas inconsistentes fuera de la plantilla de prompt entrenada.
- Sesgos residuales: aunque la pérdida contrafactual reduce la brecha de género y discapacidad, no la elimina por completo (gaps de 0,002-0,007 en test). No se evalúan otros ejes de sesgo como raza, religión u orientación sexual.
- Sin selección de checkpoint: se conservan los pesos del último paso sin early stopping, lo que puede no ser óptimo para todas las distribuciones.
- Contexto corto: 1024 tokens de prompt limita el análisis de publicaciones largas o conversaciones multi-turno.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es un artefacto de investigación sin garantías de robustez en producción.
- Datos de entrenamiento con licencias dispares: ETHOS es GPL-3.0 y ToxicCommons no declara licencia en su dataset card, lo que puede afectar a la redistribución de derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DhariniVenki2002/kqv-m4-llm-qwen3-4b
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Dataset ToxicCommons balanced: https://huggingface.co/datasets/tcapelle/ToxicCommons-balanced
- ETHOS (Mollas et al., 2020): https://arxiv.org/abs/2006.00157
- ToxicCommons (Arnett et al., 2024): https://arxiv.org/abs/2404.02491
- Garg et al., 2019 (pérdida de log-odds contrafactual): https://arxiv.org/abs/1904.02012
- Proyecto CS 769 UW-Madison: no disponible como enlace público en la información proporcionada
- Framework `bias-compare-poc`: no disponible como enlace público en la información proporcionada

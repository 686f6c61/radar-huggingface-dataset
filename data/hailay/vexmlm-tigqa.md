# Hailay/VEXMLM-TIGQA

## Resumen

VEXMLM-TIGQA es un modelo de respuesta extractiva a preguntas (extractive question answering) para tigriña, obtenido mediante fine-tuning de Hailay/VEXMLM, una variante de XLM-R con vocabulario extendido para lenguas de escritura ge'ez. Lo desarrolla Hailay Kidu Teklehaymanot (con Debela Desalegn Yadeta y Wolfgang Nejdl como coautores del artículo asociado) y se publica como material de reproducibilidad del trabajo "Vocabulary Expansion for Low-Resource African Languages: A Case Study in Amharic and Tigrinya", aceptado en el workshop LM4UC de IJCAI 2026.

El modelo resuelve la tarea de localizar un span de respuesta dentro de un contexto dado, no de generar texto libre. Su relevancia es fundamentalmente metodológica: documenta el resultado de aplicar un esquema estándar de fine-tuning de QA sobre un modelo base con vocabulario ampliado para una lengua de bajos recursos. El propio autor advierte que el rendimiento absoluto es bajo (Exact Match de 2,39 y F1 de 9,76 sobre el split de desarrollo) y que el checkpoint no debe emplearse como sistema de QA utilizable en producción.

Arquitectura XLMRobertaForQuestionAnswering sobre un XLM-R base con vocabulario de 280.002 subpalabras, contexto máximo de entrenamiento de 256 tokens y licencia Apache 2.0. El repositorio contiene cinco checkpoints independientes, uno por semilla (42 a 46), y la métrica publicada es la media ± desviación estándar de las cinco ejecuciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLMRobertaForQuestionAnswering (transformer encoder, XLM-R con vocabulario extendido) |
| Parametros totales | no disponible (repo de 6,0 GB con cinco checkpoints; el tamaño por checkpoint no se detalla) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud máxima de secuencia en fine-tuning) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | tigriña (ti); el modelo base cubre amhárico y tigriña |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer bidireccional de la familia XLM-R, con cabeza de QA extractiva (logits de inicio y fin de span). Parte de Hailay/VEXMLM, un XLM-R al que se le amplió el vocabulario hasta 280.002 subpalabras mediante la fusión de 30.000 tokens de escritura ge'ez en el modelo SentencePiece, seguido de preentrenamiento MLM continuado. El fine-tuning se realizó sobre el dataset TIGQA con todos los parámetros entrenables, longitud máxima de 256, batch de 32, 4 épocas, tasa de aprendizaje 2e-5 con decaimiento lineal y 10 % de warmup, weight decay 0,01, clipping de gradiente 1,0, optimizador AdamW y precisión bf16 sobre una NVIDIA A100.

El estudio emplea una única configuración de hiperparámetros (hash `ce27cc194946`), sin búsqueda de hiperparámetros, y las ejecuciones son reproducibles a nivel de bit mediante `enable_full_determinism`, `CUBLAS_WORKSPACE_CONFIG=:4096:8` y `dataloader_num_workers=0`. Se publican cinco semillas independientes (42 a 46); no existe un checkpoint único que represente al "modelo de cinco semillas", sino que la métrica reportada es la media sobre las cinco.

## Capacidades

- Respuesta extractiva a preguntas en tigriña: devuelve un span del contexto proporcionado, no texto generado.
- Localización de respuestas ante preguntas factuales sobre un pasaje dado (esquema SQuAD-like).
- Manejo de entradas de hasta 256 tokens; contextos más largos requieren truncado.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de razonamiento (thinking mode), visión ni audio.
- Capacidad multilingüe limitada: solo se ha caracterizado para tigriña; el modelo base se preentrenó con amhárico y tigriña.

## Casos de uso

- Reproducción de resultados de investigación: cargar una semilla concreta mediante el argumento `subfolder` y ejecutar el script de evaluación del repositorio oficial para regenerar la tabla de métricas del artículo.
- Estudio de referencia (baseline) en trabajos sobre QA en lenguas de bajos recursos: sirve como punto de comparación documentado y reproducible frente a propuestas que usen TiQuAD u otros datasets.
- Análisis de la brecha entre benchmark e inferencia interactiva: útil para ilustrar metodológicamente por qué una métrica de cinco semillas sobre 67 preguntas no se traslada al uso real.
- Validación de pipelines de evaluación de QA extractiva: el modelo permite comprobar el correcto funcionamiento de código de evaluación (cálculo de EM y F1, gestión de spans) antes de aplicarlo a modelos con mejor rendimiento.
- Docencia y formación en NLP de bajos recursos: ejemplo completo de fine-tuning determinista, con hiperparámetros, hardware y semillas publicados.
- Auditoría de sesgos en corpus de preentrenamiento no documentado: al proceder de texto de origen desconocido con traducciones religiosas y prosa web, permite analizar cómo esas distribuciones se reflejan en las predicciones.
- No se recomienda su uso como sistema de QA en producción, atención al cliente ni extracción de información real, según la propia model card.

## Benchmarks y rendimiento

Evaluación sobre el split de desarrollo de TIGQA (67 preguntas), media ± desviación estándar de cinco semillas (42 a 46), una única configuración, A100-PCIE-40GB:

| Metrica | Resultado |
|---|---|
| Exact Match | 2,39 ± 0,82 |
| F1 | 9,76 ± 0,97 |

No se han publicado en la información disponible resultados comparativos con otros modelos en esta tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 6,0 GB e incluye cinco checkpoints, por lo que cada uno sería sustancialmente menor. Un XLM-R base en fp32 ronda los 2,2 GB de pesos, pero esta cifra no la proporciona la model card.
- GPU de entrenamiento documentada: 1× NVIDIA A100 (PCIe, 40 GB) en bf16.
- GPU recomendadas para inferencia: no especificadas; por tamaño de encoder, cualquier GPU consumer con suficiente VRAM para el checkpoint debería bastar, aunque no hay datos publicados al respecto.
- Despliegue: transformers (`AutoTokenizer` y `AutoModelForQuestionAnswering` con `subfolder`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento QA tigriña | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VEXMLM-TIGQA | no disponible | 256 tokens | EM 2,39 / F1 9,76 (TIGQA dev, 5 semillas) | Apache 2.0 | Hugging Face |
| Hailay/VEXMLM-TiQuAD | no disponible | no disponible | no disponible en la información proporcionada | no disponible | Hugging Face |
| Hailay/VEXMLM (base) | no disponible | no disponible | no aplica (modelo MLM, sin cabeza de QA) | no disponible | Hugging Face |
| XLM-R base | no disponible | no disponible | no disponible | no disponible | Hugging Face |

El autor recomienda explícitamente VEXMLM-TiQuAD como alternativa para QA extractiva en tigriña, pero no se han publicado en la información disponible sus cifras de rendimiento.

## Limitaciones y advertencias

- Rendimiento muy bajo en términos absolutos: Exact Match de 2,39 y F1 de 9,76; el propio autor lo describe como no utilizable como sistema de QA en tigriña.
- El split de desarrollo de TIGQA contiene solo 67 preguntas, por lo que la métrica es muy difícil y de alta varianza; la desviación estándar entre semillas es considerable.
- Las predicciones sobre entradas arbitrarias del usuario son demostraciones y no reproducen la puntuación del benchmark.
- Fine-tuning exclusivamente en tigriña sobre TIGQA; no se caracteriza el comportamiento en otros idiomas, dominios o esquemas de etiquetas.
- El texto de preentrenamiento es de origen no documentado y licencia desconocida; incluye traducciones religiosas y prosa web general, y el modelo puede reflejar esas distribuciones y sus sesgos.
- Estudio de configuración única, sin búsqueda de hiperparámetros, y las comparativas del artículo son de una sola semilla.
- Riesgo de alucinación estructuralmente limitado al ser extractivo (solo devuelve spans del contexto), pero puede seleccionar spans incorrectos o vacíos con alta frecuencia dado su bajo rendimiento.
- Licencia Apache 2.0 heredada de xlm-roberta-base; la licencia del corpus de preentrenamiento no está aclarada, lo que conviene revisar antes de un uso comercial.
- No hay integraciones documentadas con servidores de inferencia de alto rendimiento; el despliegue requiere transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hailay/VEXMLM-TIGQA
- Modelo base: https://huggingface.co/Hailay/VEXMLM
- Alternativa recomendada para QA en tigriña: https://huggingface.co/Hailay/VEXMLM-TiQuAD
- Repositorio oficial (fine-tuning, evaluación y registros por ejecución): https://github.com/hailaykidu/VEXMLM
- Artículo: Teklehaymanot, Yadeta y Nejdl, "Vocabulary Expansion for Low-Resource African Languages: A Case Study in Amharic and Tigrinya", LM4UC Workshop, IJCAI 2026 (sin URL directa en la información disponible)

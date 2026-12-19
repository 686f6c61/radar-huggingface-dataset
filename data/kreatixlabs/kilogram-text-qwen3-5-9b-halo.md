# KreatixLabs/kilogram-text-qwen3.5-9b-halo

## Resumen

Kilogram text Qwen3.5-9B Halo es un adaptador LoRA de clasificación de texto publicado por KreatixLabs que convierte el modelo base Qwen/Qwen3.5-9B en un clasificador binario de secuencias para detectar texto generado por máquina. El adaptador se entrenó con la herramienta Halo para la competición White Circle Halo y forma parte del sistema unificado de detección de texto, imagen y vídeo con muestreo de fotogramas de Kilogram.

La tarea es `text-classification` con dos etiquetas: clase 1 para texto generado por máquina y clase 0 para texto escrito por humanos. El repositorio ocupa 0,3 GB y contiene únicamente los pesos del adaptador, no el modelo base completo, por lo que su despliegue requiere cargar Qwen/Qwen3.5-9B en paralelo.

Su relevancia es acotada pero clara: ofrece métricas de evaluación publicadas (accuracy 0,9304, AUROC 0,9873, MCC 0,8561) bajo licencia Apache 2.0, lo que permite integrarlo en pipelines de moderación de contenido o verificación de autoría. El modelo fue creado el 10 de diciembre de 2026 y actualizado el 12 de diciembre de 2026, con 0 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (modelo base Qwen/Qwen3.5-9B) |
| Parámetros totales | No disponible (el adaptador pesa 0,3 GB; el modelo base no se detalla en la información proporcionada) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) entrenado con Halo sobre el modelo Qwen/Qwen3.5-9B. La cabeza de clasificación se obtiene mediante `AutoPeftModelForSequenceClassification` de la librería PEFT, que añade una capa de clasificación de secuencia sobre el modelo base congelado. No se especifica el rango del adaptador, el número de parámetros entrenables ni la longitud de contexto efectiva.

El entrenamiento se realizó en el marco de la competición White Circle Halo. La model card no indica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste adicionales como DPO o RLHF. Tampoco se documenta ninguna innovación técnica más allá del propio uso de LoRA y la herramienta Halo.

## Capacidades

- Clasificación binaria de texto: devuelve clase 1 para texto generado por máquina y clase 0 para texto humano.
- Clasificación de secuencias completas (sequence classification), no generación de texto.
- Integración con PEFT y Transformers mediante `AutoPeftModelForSequenceClassification`.
- Componente de un sistema multimodal de detección que también cubre imagen y vídeo con muestreo de fotogramas, según la model card.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo explícito.

## Casos de uso

- Moderación de contenido en plataformas: el clasificador puede puntuar textos enviados por usuarios para marcar posibles envíos generados por IA antes de su publicación, usando el umbral de FPR 0,0153 a recall 0,90 como referencia de calibración.
- Verificación de autoría en publicaciones académicas o periodísticas: permite añadir una señal automática de probabilidad de texto generado por máquina a revisiones editoriales, combinándola con revisión humana.
- Detección de spam y contenido sintético en foros: el adaptador puede ejecutarse por lotes sobre publicaciones para priorizar la revisión de aquellas con alta probabilidad de ser generadas por máquina.
- Filtrado de datasets de entrenamiento: al clasificar grandes corpus, puede separar muestras humanas de muestras sintéticas antes de usarlas para entrenar otros modelos.
- Sistemas de integridad documental: en pipelines de recepción de documentos, el clasificador aporta una señal adicional sobre si el texto fue redactado por una persona o generado automáticamente.
- Componente de un sistema multimodal de detección: la model card lo describe como una pieza del sistema unificado de Kilogram para texto, imagen y vídeo, por lo que encaja en arquitecturas que combinan varios detectores.
- Evaluación comparativa de detectores: con métricas publicadas y licencia Apache 2.0, sirve como línea base reproducible en experimentos de detección de texto generado por IA.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---:|
| Accuracy | 0,9304 |
| AUROC | 0,9873 |
| Balanced accuracy | 0,9428 |
| F1 (clase machine) | 0,9455 |
| FPR a 90 % de recall de machine | 0,0153 |
| MCC | 0,8561 |

Los valores proceden del script de evaluación de la competición y del dataset indicado en los metadatos de la model card. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB en disco, pero la inferencia requiere cargar el modelo base Qwen/Qwen3.5-9B completo; la VRAM necesaria depende del tamaño y la cuantización de ese modelo base, datos no disponibles en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base y de su cuantización.
- Opciones de despliegue: PEFT y Transformers mediante `AutoPeftModelForSequenceClassification`; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Métricas publicadas | Disponibilidad |
|---|---|---|---|---|
| Kilogram text Qwen3.5-9B Halo | Adaptador LoRA de clasificación binaria sobre Qwen3.5-9B | Apache 2.0 | Accuracy 0,9304; AUROC 0,9873; MCC 0,8561 | Hugging Face (KreatixLabs) |
| Alternativas de detección de texto generado por IA | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al ser un clasificador binario entrenado en un dataset de competición, su comportamiento fuera de esa distribución es incierto.
- Riesgo de alucinación: no aplica como generador de texto, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación; la model card reporta un FPR de 0,0153 al 90 % de recall de machine.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles; no se garantiza el rendimiento en idiomas distintos de los del dataset de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-9B tiene su propia licencia que debe verificarse por separado.
- Caveats para producción: el adaptador no es autónomo; requiere el modelo base. Las métricas provienen de un script y dataset de competición concretos y pueden no trasladarse a datos reales. El repositorio no registra descargas ni likes, por lo que no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/KreatixLabs/kilogram-text-qwen3.5-9b-halo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B

# mhaugestad/trilinear-affinity-base

## Resumen

Trilinear Affinity Base es un checkpoint preentrenado desarrollado por mhaugestad para extracción de relaciones dirigidas mediante supervisión. Se construye sobre el encoder `distilbert-base-uncased` y añade tres proyecciones lineales (sujeto, objeto y relación) de 128 dimensiones que generan matrices de afinidad token-par mediante un producto trilineal. El modelo no es un extractor de relaciones zero-shot validado, sino una base para fine-tuning supervisado sobre datasets anotados de pares de entidades y descripciones de relación en lenguaje natural.

El checkpoint procede de un preentrenamiento sintético (EXP-006b) sobre el dataset `synthetic_gpt54_mini_combined_with_negatives`, con 66,6 millones de parámetros totales y un tamaño de repositorio de 0,3 GB en formato safetensors. Su relevancia radica en que propone una formulación trilineal explícita para el scoring de tripletas (sujeto, relación, objeto) que permite consultar relaciones descritas en lenguaje natural en lugar de depender de un conjunto fijo de etiquetas.

La información disponible es limitada: no se especifican licencia, idiomas soportados ni pipeline estándar de Hugging Face, y la librería es `custom`, lo que implica que la carga requiere código específico (`trilinear_affinity`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DistilBERT (`distilbert-base-uncased`) + proyecciones trilineales de 128 dimensiones |
| Parámetros totales | 66.658.560 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (encoder base en inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del encoder `distilbert-base-uncased` y añade tres cabezas de proyección de 128 dimensiones para sujeto, objeto y relación. Los logits de afinidad se calculan como `A[r,i,j] = sum(subject[i,p] * object[j,p] * relation[r,p])`, es decir, un producto trilineal entre las representaciones del token sujeto, el token objeto y la descripción de relación. La decodificación se realiza con un decoder de componentes conectados rectangulares ya existente. La función de pérdida es binary cross-entropy enmascarada sobre pares texto/token válidos.

El preentrenamiento corresponde al experimento EXP-006b sobre el dataset sintético `synthetic_gpt54_mini_combined_with_negatives`, con checkpoint en `epoch=4-step=13019`, learning rate 5e-5, positive weight 5.0, weight decay 0.01, batch size 16, 5 épocas, semilla 42 y umbral 0.50. Las métricas de validación del preentrenamiento son AP 86,78 % y pair F1 77,04 %. No se documenta el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Extracción de relaciones dirigidas entre pares de tokens a partir de descripciones de relación en lenguaje natural.
- Generación de matrices de afinidad token-par consultables por relación.
- Decodificación de regiones de afinidad mediante componentes conectados rectangulares.
- Fine-tuning supervisado sobre datasets anotados de relación-consulta (contrato PRE-001).
- No dispone de modo thinking, visión, audio ni tool calling documentados.
- Capacidad multilingüe no documentada; el encoder base es en inglés.

## Casos de uso

- Investigación en extracción de relaciones: usar el checkpoint como inicialización para experimentos supervisados sobre datasets anotados, aprovechando que la formulación trilineal permite consultar relaciones descritas en lenguaje natural sin reentrenar cabezas por etiqueta.
- Fine-tuning sobre CoNLL-04 u otros corpus anotados: el modelo reporta métricas de validación en CoNLL-04 (strict relation F1 52,71 %), por lo que sirve como punto de partida para ajuste supervisado con evaluación externa posterior.
- Extracción de relaciones en dominios con esquemas abiertos: al aceptar descripciones textuales de relación, puede adaptarse a esquemas personalizados definidos por el usuario en lugar de etiquetas fijas.
- Construcción de grafos de conocimiento a partir de texto: las matrices de afinidad token-par y el decoder de componentes conectados permiten derivar tripletas (sujeto, relación, objeto) para poblar grafos.
- Prototipado de pipelines de IE (information extraction): útil como componente base en entornos de investigación donde se requiere una representación explícita de la interacción sujeto-relación-objeto.
- Evaluación comparativa de formulaciones trilineales frente a clasificadores bilineales o basados en span: el código y el checkpoint permiten reproducir experimentos controlados con la misma configuración de entrenamiento.

## Benchmarks y rendimiento

| Evaluación | Métrica | Valor |
|---|---|---|
| Preentrenamiento sintético (validación) | AP | 86,78 % |
| Preentrenamiento sintético (validación) | Pair F1 | 77,04 % |
| CoNLL-04 validación (EXP-006b) | Token-pair AP | 68,56 % |
| CoNLL-04 validación (EXP-006b) | Token-pair F1 | 66,93 % |
| CoNLL-04 validación (EXP-006b) | Strict relation F1 | 52,71 % |
| CoNLL-04 validación (EXP-006b) | Relaxed relation F1 | 71,83 % |

Estos resultados son de validación, no de test independiente ni de benchmarks de despliegue. No hay comparación publicada con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en fp32 para los pesos (66,6 M de parámetros), más memoria de activaciones; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3060, RTX 4090, A100, H100). No requiere GPU de datacenter.
- Cabe en GPU consumer: sí, en todas las GPU consumer modernas e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: la librería es `custom` (`trilinear_affinity`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. El despliegue estándar sería mediante el paquete Python del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trilinear Affinity Base | 66,6 M | no disponible | Extracción de relaciones dirigidas | no disponible | Hugging Face (repo 0,3 GB) |
| DistilBERT base | 66 M | 512 tokens | Clasificación/encoder general | Apache 2.0 (upstream) | Hugging Face |
| Modelos de RE supervisados tipo SpERT | variable | 512 tokens | Extracción de relaciones con spans | variable | Hugging Face / GitHub |

La comparativa con alternativas específicas de extracción de relaciones no está disponible en la información proporcionada. El modelo comparte tamaño con DistilBERT pero añade cabezas trilineales específicas para afinidad token-par.

## Limitaciones y advertencias

- Los datos sintéticos y basados en reglas pueden contener errores de anotación y sesgos.
- La evidencia downstream pública se limita a una semilla y a la validación de CoNLL-04; no hay test independiente ni benchmark zero-shot validado por humanos.
- La extracción estricta de relaciones presenta fallos conocidos de relaciones espurias, problemas de frontera y relaciones faltantes.
- El decoder de componentes conectados puede fusionar o dividir regiones de afinidad incorrectamente.
- No es adecuado como clasificador zero-shot validado ni como sistema de producción legal o médico sin evaluación específica de la tarea.
- La licencia del modelo no está especificada; deben revisarse las licencias del encoder base (DistilBERT), del código fuente y del dataset sintético antes de cualquier publicación o uso comercial.
- No se documentan idiomas soportados; el encoder base es en inglés.
- El modelo no debe interpretarse como un extractor de relaciones completo ni como benchmark superado.

## Enlaces

- Hugging Face: https://huggingface.co/mhaugestad/trilinear-affinity-base
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.

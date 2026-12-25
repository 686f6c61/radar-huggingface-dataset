# HarshAsrani/atlas-mmbert

## Resumen

Atlas mmBERT name encoder es un conjunto de codificadores derivados de jhu-clsp/mmBERT-base, publicados por HarshAsrani, enfocados en la tarea de emparejamiento de nombres (name-matching). El paquete incluye tres checkpoints completos de cinco épocas de entrenamiento (`mmbert_base_f0`, `mmbert_base_f1` y `mmbert_base_f2`); no se seleccionó una semilla con el mejor resultado en test.

El modelo resuelve un problema de detección de variantes o duplicados en nombres mediante embeddings generados por un transformer multilingüe de tamaño base. Su relevancia actual es limitada: se trata de modelos de investigación, no de verificadores de identidad ni sistemas de cumplimiento normativo. El checkpoint por sí solo no constituye el sistema completo de cribado, ya que Atlas aporta el pooling, la normalización, la fusión de conjuntos de tokens y la puntuación de listas.

La información sobre el uso debe considerarse experimental. El autor indica que los ejemplos de evaluación fueron generados y auditados por el propietario, y no están verificados de forma independiente como identidades reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base: jhu-clsp/mmBERT-base) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | Máximo 48 tokens durante el entrenamiento |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Multilingüe |
| Licencia | Apache 2.0 (pesos derivados); base upstream con términos MIT incluidos |
| Formato de pesos | Safetensors (repositorio de 1,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base y fue ajustado completamente por Atlas con la receta de tripletas D-028 durante cinco épocas, batch 32, learning rate 2e-5 y longitud máxima 48. El cribado de lista completa utiliza embeddings normalizados con mean-pooling y fusión de conjuntos de tokens a 0,25.

No se registró la revisión histórica del modelo base; los hashes SHA-256 de los checkpoints guardados permiten su identificación. Se desconoce el número de tokens de entrenamiento, la composición del dataset y si se emplearon técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales en la información disponible.

## Capacidades

- Generación de embeddings multilingües para tareas de emparejamiento de nombres.
- Representación de texto mediante pooling de medias y normalización.
- Fusión de conjuntos de tokens para el cribado de listas.
- Uso como encoder base dentro del pipeline de Atlas, no como modelo generativo.
- Capacidades multilingües debido a su base mmBERT.
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Deduplicación de registros de clientes: el modelo puede generar embeddings normalizados de nombres para detectar duplicados aproximados en bases de datos de clientes, siempre que se implemente el pipeline completo de atlas.encoder.
- Cribado de listas de sanciones o entidades: la puntuación por listas permite comparar nombres de entrada frente a listas de referencia; el modelo es adecuado por su ventana de 48 tokens adaptada a nombres cortos.
- Normalización de nombres en procesos de KYC: se puede usar como componente de preselección de candidatos antes de una revisión humana, aunque no sustituye sistemas de verificación de identidad.
- Investigación académica en entity resolution: su multilingüismo y licencia Apache 2.0 facilitan la reproducibilidad en experimentos de emparejamiento de nombres.
- Limpieza de datasets multilingües: permite agrupar variantes de un mismo nombre en grandes corpus para reducir ruido antes del entrenamiento de otros modelos.
- Sistemas de búsqueda por nombre en archivos históricos: la fusión de conjuntos de tokens puede capturar diferencias de orden o variantes ortográficas en registros digitalizados.

## Benchmarks y rendimiento

En una evaluación complementaria congelada e independiente, la media de tres semillas alcanzó **76,9 % de recall de casos atacados al 1 % de FPR de panel** (desviación estándar 0,9 puntos, rango 76,0–77,8). El panel corregido de 2.947 negativos difiere del panel original D-028.

| Metrica | Valor |
|---|---|
| Recall de atacados al 1 % FPR de panel | 76,9 % (media de 3 semillas; SD 0,9) |
| Rango | 76,0–77,8 % |
| Panel | 2.947 negativos corregidos, distinto del panel D-028 original |

No se han publicado otros resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- No se dispone de estimaciones de VRAM proporcionadas por el autor.
- El repositorio ocupa 1,9 GB, lo que sugiere que la inferencia en precisión completa (fp32) puede requerir aproximadamente 1–2 GB de VRAM, aunque no está confirmado oficialmente.
- No se especifican GPU recomendadas (A100, H100, RTX 4090, etc.).
- No se confirma compatibilidad con GPU de consumo, aunque el tamaño del repositorio indica que probablemente cabe en tarjetas consumer con al menos 2–4 GB de VRAM.
- No se documentan opciones de despliegue como vLLM, llama.cpp, Ollama o TGI.
- No se informan latencias ni throughput estimados.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los modelos son de investigación y no deben usarse como verificadores de identidad ni sistemas de cumplimiento.
- La evaluación se basa en ejemplos generados y auditados por el propietario, no verificados independientemente como identidades reales.
- El recuerdo del 76,9 % al 1 % de FPR indica que existe un porcentaje significativo de casos no detectados; no es un sistema de detección perfecto.
- El checkpoint aislado no reproduce el sistema completo de cribado; requiere el código de Atlas para pooling, normalización, fusión y puntuación.
- No se registró la revisión histórica del modelo base, lo que puede afectar la reproducibilidad.
- Licencia Apache 2.0 en los pesos derivados, con inclusión de los términos MIT del modelo upstream.
- No se especifican sesgos conocidos ni riesgos de alucinación; al ser un encoder de embeddings, el riesgo de alucinación es bajo, pero no se documenta.
- No se dispone de información sobre rendimiento en idiomas específicos dentro del conjunto multilingüe.

## Enlaces

- Hugging Face: https://huggingface.co/HarshAsrani/atlas-mmbert
- Modelo base upstream: https://huggingface.co/jhu-clsp/mmBERT-base
- White paper de Atlas: https://github.com/HarshAsrani/Atlas/blob/main/WHITE_PAPER.md

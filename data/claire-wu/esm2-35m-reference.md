# claire-wu/esm2-35m-reference

## Resumen

`claire-wu/esm2-35m-reference` es un repositorio de Hugging Face presentado como línea base de representaciones de proteínas de mayor tamaño que un checkpoint de 8M, construido sobre el modelo ESM-2 de Meta (anteriormente Facebook AI Research), en concreto el checkpoint `esm2_t12_35M_UR50D`. El propio autor declara en la model card que se trata de un fixture ficticio de repositorio y que no se ha entrenado ni publicado ningún modelo derivado; el modelo real pertenece a su publicador original.

La relevancia técnica del checkpoint base es que ESM-2 es una familia de transformers preentrenados con enmascaramiento de tokens sobre secuencias de aminoácidos (idioma UR50D), utilizable para embeddings de proteínas, predicción de estructura a nivel de residuo con cabezas adicionales, anotación funcional y variantes de secuencia. Con 12 capas y aproximadamente 35 millones de parámetros, el checkpoint es ligero y apto para extracción de embeddings en CPU o GPU de consumo.

Dado que el repositorio analizado no publica pesos derivados, licencia propia, idiomas, pipeline ni benchmarks, esta ficha describe el repositorio como artefacto documental y detalla las características conocidas del checkpoint ESM-2 35M subyacente, señalando explícitamente todos los datos no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder de esm2-esmfold (ESM-2), con masked language modeling sobre secuencias de aminoácidos; 12 capas en el checkpoint t12 (no disponible en el repositorio analizado como detalle verificado) |
| Parámetros totales | Aproximadamente 35 millones (según el nombre del checkpoint `esm2_t12_35M_UR50D`) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 1022 tokens de secuencia (límite habitual de la serie ESM-2 UR50D; no disponible en la información del repositorio) |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | No disponible para el repositorio; el checkpoint base trabaja sobre secuencias de aminoácidos en el espacio UR50D, no sobre lenguaje natural |
| Licencia | No disponible para `claire-wu/esm2-35m-reference`; el autor remite a la licencia del modelo upstream `facebook/esm2_t12_35M_UR50D` |
| Formato de pesos | No disponible en el repositorio; los checkpoints habituales de ESM-2 en Hugging Face se distribuyen en formato PyTorch/safetensors (no verificado aquí) |

## Arquitectura y entrenamiento

El modelo base al que referencia el repositorio es `facebook/esm2_t12_35M_UR50D`, un transformer encoder tipo BERT con 12 capas, atención bidireccional y un vocabulario específico de proteínas (UR50D, 20 aminoácidos estándar más tokens especiales). ESM-2 se entrenó con masking de residuos individuales a gran escala sobre secuencias de proteínas, lo que produce representaciones contextuales de cada residuo y una representación global de la proteína.

La model card del repositorio analizado no aporta información sobre datos de entrenamiento, número de tokens, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas específicas del checkpoint derivado. El autor indica explícitamente que es un fixture ficticio y que no existe un modelo derivado entrenado, remitiendo a la licencia y condiciones de acceso del modelo upstream para cualquier consulta sobre entrenamiento y pesos.

## Capacidades

- Generación de representaciones (embeddings) por residuo y por secuencia de proteínas.
- Predicción de estructura proteica a nivel de residuo cuando se acompaña de las cabezas de ESMFold o cabezas añadidas equivalentes (no disponible en este repositorio).
- Clasificación y regresión sobre secuencias de aminoácidos tras fine-tuning.
- Predicción de efectos de variantes de aminoácidos (con cabezas específicas).
- Masked language modeling sobre secuencias de proteínas.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo de lenguaje generativo de uso general.
- Capacidades multilingües: no disponibles ni pertinentes; el dominio es secuencias de aminoácidos.
- Capacidad especial: el repositorio se presenta como referencia de comparación frente a un checkpoint de 8M en la misma serie.

## Casos de uso

No se han documentado casos de uso específicos en la información proporcionada para `claire-wu/esm2-35m-reference`. Como referencia del checkpoint base sobre el que declara estar construido, los usos realistas de un ESM-2 35M serían:

- Extracción de embeddings de proteínas para búsqueda de homólogos y clustering de familias: el modelo genera un vector por residuo y una representación global que puede indexarse en una base vectorial para recuperación rápida.
- Clasificación funcional de secuencias: fine-tuning ligero del encoder con una cabeza lineal para predecir familias enzimáticas o localización, aprovechando que 35M de parámetros permiten reentrenar en una GPU de consumo.
- Predicción de efectos de variantes: comparar la probabilidad de la secuencia mutada frente a la wild-type con el objetivo de masked language modeling para priorizar variantes de interés.
- Detección de péptidos anómalos o secuencias con baja naturalidad: usar la verosimilitud de la secuencia como puntuación para filtrar candidatos en cribado virtual.
- Acompañamiento de cabezas estructurales: servir como encoder compacto para un pipeline de predicción de estructura de bajo coste cuando no se dispone de checkpoints grandes.
- Línea base de comparación en experimentos: tal como indica el autor, servir como referencia de mayor tamaño frente a un checkpoint de 8M en evaluaciones de representación.
- Integración en pipelines de anotación a gran escala: al ser ligero, permite procesar conjuntos de millones de secuencias en CPU con batching moderado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible correspondiente a este repositorio. El repositorio no incluye tablas de evaluación y no atribuye métricas al modelo base.

## Requisitos de hardware

- No se dispone de mediciones de VRAM ni de latencia específicas para este repositorio.
- Como estimación orientativa para un transformer de ~35M de parámetros en fp32, los pesos ocupan del orden de 140 MB; en fp16 del orden de 70 MB; en cuantización de 8 bits, en torno a 35-40 MB, más buffers de activación. Esta cifra no procede de la información proporcionada y debe tratarse como orientativa.
- Cabe con holgura en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) y también en CPU para inferencia por lotes.
- Opciones de despliegue: los checkpoints ESM-2 están disponibles en la librería `transformers` de Hugging Face; `vLLM`, `llama.cpp`, `Ollama` y `TGI` no son opciones directamente aplicables por tratarse de un encoder de proteínas, salvo que exista soporte concretado fuera de la información aportada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `claire-wu/esm2-35m-reference` (repositorio documental) | ~35M (por herencia del checkpoint base) | No disponible | Referencia sobre proteínas | No disponible; remite al upstream | Repositorio en HF sin pesos derivados declarados |
| `facebook/esm2_t12_35M_UR50D` | ~35M | 1022 tokens (no verificado) | Proteínas (UR50D) | Fuente upstream; consultar condiciones | Disponible en HF |
| `facebook/esm2_t6_8M_UR50D` | ~8M | 1022 tokens (no verificado) | Proteínas (UR50D) | Fuente upstream; consultar condiciones | Disponible en HF |
| `facebook/esm2_t33_650M_UR50D` | ~650M | 1022 tokens (no verificado) | Proteínas (UR50D) | Fuente upstream; consultar condiciones | Disponible en HF |

No hay datos de rendimiento comparativo disponibles en la información proporcionada.

## Limitaciones y advertencias

- La model card califica explícitamente el repositorio como fixture ficticio y declara que no se ha entrenado ni publicado ningún modelo derivado; no debe usarse como si contuviera pesos reales.
- La licencia del repositorio analizado figura como no disponible; cualquier uso debe verificar la licencia del modelo upstream `facebook/esm2_t12_35M_UR50D`.
- No se documentan sesgos del checkpoint derivado. Los sesgos del checkpoint base sobre la composición de los conjuntos de entrenamiento de proteínas no están reflejados en la información disponible.
- Riesgo de alucinación: no aplica como tal a un modelo de representación; sí puede producir puntuaciones sobre secuencias anómalas o poco representadas en los datos, potencialmente calibradas de forma incorrecta. No hay datos disponibles al respecto.
- Limitaciones de contexto e idioma: el dominio es proteínas; la ventana de secuencia está limitada al contexto declarado en el checkpoint base (no disponible aquí).
- Para producción: al no haber pesos, benchmarks ni licencia declarados en el repositorio, no se recomienda su uso directo; en su lugar, evaluar el checkpoint upstream.

## Enlaces

- Repositorio analizado: https://huggingface.co/claire-wu/esm2-35m-reference
- Modelo base declarado (upstream): https://huggingface.co/facebook/esm2_t12_35M_UR50D
- Archivos del modelo upstream: https://huggingface.co/facebook/esm2_t12_35M_UR50D/tree/main

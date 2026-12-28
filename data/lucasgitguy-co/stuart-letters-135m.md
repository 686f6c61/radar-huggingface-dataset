# Lucasgitguy-co/Stuart-Letters-135M

## Resumen

Stuart Letters 135M es un ajuste fino completo de SmolLM2-135M (134.515.008 parámetros) desarrollado por Lucasgitguy-co, orientado a la generación de cartas ficticias con el estilo de la correspondencia real británica del siglo XVII. El modelo parte de una salutación y unas pocas palabras iniciales y continúa la carta, pudiendo añadir una firma. Resuelve un problema muy acotado: la generación de prosa epistolar en inglés moderno temprano (early modern English) con un estilo consistente, algo que los modelos base pequeños no reproducen de forma fiable sin un ajuste específico.

El modelo se entrenó sobre un corpus propio CC0 de 78 cartas (14 selecciones de la colección de George Bromley de 1787 y 64 cartas de Carlos I a Enriqueta María en la edición de John Bruce de 1856). La relevancia es experimental y de nicho: demuestra que un ajuste fino completo sobre 0,3 GB de pesos y un corpus de apenas decenas de cartas reduce la perplejidad un 36,5 % respecto al modelo base, lo que lo hace útil para prototipos de generación creativa histórica en entornos sin GPU de gran tamaño. No dispone de datos publicados sobre arquitectura más allá de la heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama, heredada de SmolLM2-135M) |
| Parámetros totales | 134.515.008 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usó hasta 512 tokens objetivo por fragmento) |
| Tipos de cuantización | no disponible para el checkpoint publicado (pesos en BF16; compatible con cuantización estándar de transformers/llama.cpp al ser arquitectura Llama) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint BF16); tamaño del repo 0,3 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Llama de SmolLM2-135M (transformer decoder-only con tokenizador propio de SmolLM2) y se ha sometido a un ajuste fino completo de todos los parámetros con AdamW (learning rate 0,000015, weight decay 0,01, recorte de norma de gradiente a 1). El entrenamiento se realizó con MLX sobre Apple silicon, semilla 1646, con 30 lotes de tres fragmentos agrupados por longitud por época, mezclados por lote, con hasta 512 tokens objetivo por fragmento, padding enmascarado y las cartas mantenidas separadas.

El corpus contiene 14 selecciones de la colección de George Bromley (1787) y 64 cartas de Carlos I a Enriqueta María procedentes de la edición de John Bruce (1856); de las 62 cartas de entrenamiento, 55 son de Carlos I y las otras siete de Carlos II, Jacobo II y Isabel de Bohemia. Solo se usó el texto de las cartas. Se seleccionó el checkpoint mediante perplejidad sobre siete cartas de validación: 43,34 antes del entrenamiento y 27,97, 27,20, 30,92 y 37,95 tras cada época; se conservó la época 2 porque las posteriores sobreajustaron. No se documenta uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Generación de texto en continuación (text completion) a partir de una salutación y unas pocas palabras iniciales.
- Producción de prosa epistolar en inglés moderno temprano, con salutaciones y cierres propios de la correspondencia británica del siglo XVII.
- Continuación de cartas a lo largo de varios párrafos y generación de firmas plausibles (aparece un ejemplo firmado como Charles).
- Generación de fechas y nombres verosímiles (aunque inventados).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el modelo está etiquetado únicamente como en).
- Modo de pensamiento, visión o audio: no disponible.

## Casos de uso

- Prototipos de ficción epistolar histórica: dada una salutación ("Dear Heart,\nI have received thy letter") el modelo continúa la carta con prosa del siglo XVII, aprovechando que reproduce el registro de Carlos I y de la correspondencia de Bromley.
- Generación de texto ambiente para juegos y narrativa interactiva ambientados en la Inglaterra del siglo XVII: el checkpoint BF16 ocupa 0,3 GB y puede ejecutarse en CPU, lo que lo hace adecuado para incrustarlo en clientes o servidores modestos.
- Demostraciones educativas sobre estilística histórica y evolución del inglés: permite mostrar diferencias de registro frente al inglés contemporáneo generando pares de cartas y comparing con fuentes primarias.
- Investigación sobre ajuste fino completo con corpus reducidos: el repositorio incluye el script de entrenamiento (MLX) y las métricas por carta, lo que sirve como caso reproducible de ajuste con 78 cartas y 9 cartas de validación/test.
- Creación de contenido de marketing temático o editorial: generar borradores de cartas ficticias para material promocional de eventos históricos, con revisión humana posterior (fechas y firmas son ficción).
- Benchmark rápido de generación en entornos sin GPU: por su tamaño, permite probar pipelines de transformers, text-generation-inference o endpoints compatibles sin requerir VRAM dedicada.
- Filtrado o puntuación de perplejidad de textos históricos: la métrica de perplejidad usada en el repositorio (27,31 en el conjunto combinado) puede reutilizarse como referencia de dominio para detectar anomalías estilísticas.

## Benchmarks y rendimiento

Se publican únicamente resultados de perplejidad sobre cartas completas de validación/prueba (lenguaje en inglés moderno temprano), calculados como exponencial de la pérdida media ponderada por número de tokens, con cómputo en float32 y token final de texto de evaluación puntuado:

| Subconjunto de prueba | Cartas | Tokens | SmolLM2 (perplejidad) | Stuart Letters (perplejidad) |
|---|---:|---:|---:|---:|
| Bromley (1787) | 2 | 352 | 30,52 | 21,06 |
| Bruce (1856) | 7 | 4.377 | 44,19 | 27,88 |
| Combinado | 9 | 4.729 | 42,99 | 27,31 |

El ajuste fino reduce la perplejidad un 36,5 % en el conjunto combinado y mejora en cada una de las nueve cartas de prueba. Perplejidad en validación: 43,34 antes del entrenamiento y 27,20 tras la época 2 (checkpoint seleccionado). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: pesos BF16 de ~0,27 GB (134,5 M de parámetros); en FP32, ~0,54 GB; en cuantización de 8 bits, ~0,14 GB; en 4 bits, ~0,07 GB (estimaciones calculadas a partir del número de parámetros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con más de 1 GB de VRAM; se menciona ejecución nativa en Apple silicon (MLX) para entrenamiento, y el ejemplo de inferencia funciona en CPU con PyTorch en float32.
- Cabe en cualquier GPU de consumo (por ejemplo, RTX 3060, RTX 4060, GTX 1660 y superiores) e incluso en portátiles integradas con cuantización de 4 u 8 bits.
- Opciones de despliegue: transformers (ejemplo incluido), text-generation-inference y endpoints compatibles (según las etiquetas del Hub); por arquitectura Llama y pesos safetensors, debería ser compatible con vLLM, llama.cpp/Ollama y TGI tras conversión estándar (compatibilidad no verificada en la información).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (perplejidad en cartas históricas) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Stuart Letters 135M | 134,5 M | no disponible | 27,31 (combinado, 9 cartas) | Apache 2.0 | Hugging Face |
| SmolLM2-135M (base) | 134,5 M | 8.192 tokens (modelo base) | 42,99 (combinado, 9 cartas) | Apache 2.0 | Hugging Face |
| Otros modelos de ajuste de estilo epistolar/early modern English | no disponible | no disponible | no disponible | no disponible | no disponible |

Frente a su modelo base, Stuart Letters 135M sacrifica generalidad por especialización: gana 15,68 puntos de perplejidad en el dominio de las cartas (36,5 % de mejora) sin cambiar de tamaño ni de licencia, pero no hay datos comparativos con otros ajustes de estilo o modelos de 100–200 M orientados a inglés moderno temprano.

## Limitaciones y advertencias

- El corpus es muy pequeño (78 cartas, 62 de entrenamiento, 9 de prueba) y procede de una colección editorial concreta; la distribución de estilos y autores es muy sesgada (55 de 62 cartas de entrenamiento son de Carlos I).
- El modelo inventa fechas, nombres, firmas y eventos: el propio autor advierte que puede usar una salutación de Jacobo y firmar como Carlos, o fabricar fechas como el "16th of November"; no debe usarse como fuente de afirmaciones históricas.
- Riesgo de alucinación alto en contenido factual, agravado por el tamaño de 135 M parámetros y el ajuste sobre un corpus diminuto.
- El modelo puede repetir frases o pasajes del corpus de entrenamiento (risco de memorización por las 30 repeticiones de lotes y 2 épocas).
- Las métricas son de perplejidad estilística: no establecen exactitud histórica, autenticidad ni autoría, y solo hay dos cartas de prueba del subconjunto Bromley.
- Sobreajuste observado a partir de la época 3 (perplejidad de validación sube a 30,92 y 37,95).
- Licencia Apache 2.0: permite uso comercial sin restricciones, pero el corpus de origen procede de ediciones de 1787 y 1856 y el autor ha liberado el conjunto de datos como CC0; conviene revisar el origen de los textos en usos comerciales.
- Muy limitado en idiomas (solo inglés) y sin soporte de tool calling ni agentes; no es adecuado para tareas de razonamiento general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Stuart-Letters-135M
- Conjunto de datos: https://huggingface.co/datasets/Lucasgitguy-co/Stuart-Letters
- Script de entrenamiento: https://huggingface.co/Lucasgitguy-co/Stuart-Letters-135M/blob/main/train.py
- Métricas por carta: https://huggingface.co/Lucasgitguy-co/Stuart-Letters-135M/blob/main/metrics.json
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M

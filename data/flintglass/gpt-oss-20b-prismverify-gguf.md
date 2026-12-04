# flintglass/GPT-OSS-20B-PrismVerify-GGUF

## Resumen

GPT-OSS-20B-PrismVerify es un ajuste fino del modelo abierto `openai/gpt-oss-20b` desarrollado por Flintglass Labs, especializado en la verificación de alucinaciones y la evaluación de groundedness en pipelines de generación aumentada por recuperación (RAG). El modelo parte de la arquitectura MoE de GPT-OSS-20B, con 20.914.757.184 parámetros totales y aproximadamente 3.600 millones de parámetros activos por token, y se distribuye bajo licencia Apache-2.0.

La variante aquí descrita, `GPT-OSS-20B-PrismVerify-GGUF`, es la conversión a formato GGUF del modelo base en BF16 fusionado, con cuantizaciones Q4_K_M y Q5_K_M verificadas en vivo mediante `llama-cli`. Esto permite ejecutar el modelo en GPUs de consumo y en entornos con memoria unificada, algo relevante para equipos que necesitan un verificador de fidelidad factual desplegado localmente junto a su stack RAG.

El modelo se posiciona como el miembro con mejor F1 global de la familia PrismVerify de Flintglass, con un F1 medio de alucinación de 0,7444 sobre 8.857 tareas de cinco benchmarks. Su función principal es clasificar si una respuesta generada está respaldada por el contexto recuperado, lo que lo convierte en una pieza de control de calidad en arquitecturas RAG de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE basada en GPT-OSS-20B (transformer con mezcla de expertos) |
| Parámetros totales | 20.914.757.184 (~20,9 B) |
| Parámetros activos | ~3,6 B |
| Longitud de contexto | 16.384 tokens en el ejemplo de despliegue; contexto nativo del modelo base no disponible en la información proporcionada |
| Tipos de cuantización | Q4_K_M (~12,1 GB), Q5_K_M (~14,4 GB); pesos base en BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo), safetensors (modelo base) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de mezcla de expertos de `openai/gpt-oss-20b`, con 20,9 B de parámetros totales y unos 3,6 B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. Sobre esa base, Flintglass Labs aplicó un ajuste fino orientado a la detección de alucinaciones y la verificación de groundedness, aunque la model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones de decodificación o atención específicas más allá de las propias del modelo base.

Las cuantizaciones GGUF se generaron a partir de los pesos BF16 fusionados con la herramienta upstream de `llama.cpp` y se validaron mediante ejecución real con `llama-cli`, lo que garantiza que los ficheros publicados cargan y generan correctamente. El modelo está etiquetado como compatible con endpoints y orientado a conversación, y conserva la etiqueta `moe` del modelo original.

## Capacidades

- Verificación de groundedness: clasifica si una respuesta está respaldada por el contexto recuperado en un pipeline RAG.
- Detección de alucinaciones: identifica afirmaciones no soportadas por las fuentes proporcionadas.
- Evaluación de pares documento-hipótesis (estilo DocNLI) y tareas de inferencia de lenguaje natural.
- Razonamiento sobre contexto largo: el benchmark LongRAG-Bench se evalúa con 8K de contexto y el modelo alcanza el 100 % de salida en JSON válido.
- Salida estructurada en JSON, adecuada para integración programática en pipelines.
- Capacidades multilingües limitadas al inglés según la model card.
- Soporte de tool calling y function calling: no documentado en la información proporcionada.
- Modo de razonamiento extendido (thinking): no documentado en la información proporcionada.

## Casos de uso

- Verificación de respuestas en RAG de atención al cliente: el modelo recibe el contexto recuperado y la respuesta generada, y devuelve una clasificación de fidelidad que permite filtrar o regenerar respuestas antes de mostrarlas al usuario.
- Control de calidad en pipelines documentales: integrado como paso de validación tras la generación, marca afirmaciones no soportadas en resúmenes de contratos o informes, reduciendo el riesgo de errores factuales.
- Auditoría de salidas en dominios financieros: el rendimiento en FinQA-OOD (F1 de 0,5047 en zero-shot) lo hace útil como primera capa de verificación en respuestas sobre datos financieros, siempre con revisión humana.
- Evaluación automática de asistentes conversacionales: se puede usar para puntuar la groundedness de respuestas de otros modelos en pruebas de regresión antes de desplegar cambios.
- Filtrado en bases de conocimiento: clasifica pares pregunta-respuesta para descartar entradas no respaldadas por la documentación fuente.
- Despliegue local en estaciones de trabajo: con Q4_K_M (~12,1 GB) cabe en GPUs de 16 GB o sistemas con 16-24 GB de RAM unificada, lo que permite verificar respuestas sin enviar datos a servicios externos.
- Moderación de contenido factual en foros o wikis internas: detecta afirmaciones sin respaldo en el material de referencia antes de publicar.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 8.857 tareas sin fuga de datos (zero-leakage). Se muestran dos métricas por benchmark cuando están disponibles (formato F1 / macro F1 según la tabla original).

| Benchmark (tareas) | Base `openai/gpt-oss-20b` | GPT-OSS-20B-PrismVerify | Delta |
|---|---:|---:|---:|
| Media 5 benchmarks, F1 de alucinación | 0,7375 | 0,7444 | +0,69 |
| Media 5 benchmarks, macro F1 | 0,7772 | 0,7836 | +0,64 |
| DocNLI Test (2.000) | 0,7842 / 0,7757 | 0,7996 / 0,7878 | +1,54 / +1,21 |
| FinQA-OOD zero-shot financiero (1.657) | 0,4939 / 0,6849 | 0,5047 / 0,6928 | +1,08 / +0,79 |
| LongRAG-Bench contexto 8K (1.000) | 0,9332 / 0,9320 | 0,9431 / 0,9420 | +0,99 / +1,00 |
| HaluEval Test (1.500) | 0,7143 / 0,6787 | 0,7159 / 0,6841 | +0,16 / +0,54 |
| RAGTruth Test (2.700) | 0,7617 / 0,8145 | 0,7587 / 0,8113 | -0,30 / -0,32 |

El modelo mejora al base en cuatro de los cinco benchmarks y solo retrocede ligeramente en RAGTruth. La mejora es modesta en términos absolutos, por lo que conviene valorar si el ajuste fino aporta ventaja suficiente frente al modelo base en el caso de uso concreto.

## Requisitos de hardware

- VRAM estimada: ~12,1 GB para Q4_K_M y ~14,4 GB para Q5_K_M, más overhead de contexto y KV cache.
- GPU recomendadas: 16 GB (RTX 4080, RTX 4090, A4000) para Q4_K_M; 24 GB (RTX 4090, A5000, L4) para Q5_K_M.
- Cabe en GPU de consumo: sí, con Q4_K_M en tarjetas de 16 GB; también en sistemas con memoria unificada de 16-24 GB.
- Opciones de despliegue: `llama.cpp` (servidor compatible con API OpenAI), Ollama, LM Studio.
- Ejemplo de servidor: `llama-server -hf flintglass/GPT-OSS-20B-PrismVerify-GGUF:Q4_K_M -c 16384 -ngl 99 --port 8080`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 alucinación (media 5 benchmarks) | Licencia | Formato |
|---|---|---:|---:|---|---|
| GPT-OSS-20B-PrismVerify | 20,9 B totales / 3,6 B activos | 16K en despliegue de ejemplo | 0,7444 | Apache-2.0 | GGUF, safetensors |
| `openai/gpt-oss-20b` (base) | 20,9 B totales / 3,6 B activos | No disponible | 0,7375 | Apache-2.0 | safetensors |
| Otros miembros de la familia Prism (PrismAgent, PrismSQL, PrismCode, PrismGuard) | 20,9 B totales / 3,6 B activos | No disponible | No disponible | Apache-2.0 | GGUF |

La comparación directa con verificadores de alucinaciones de otros fabricantes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El ajuste fino mejora al base de forma modesta (entre +0,16 y +1,54 puntos según benchmark); en RAGTruth empeora ligeramente, por lo que no es una mejora universal.
- El modelo solo declara soporte de inglés; su uso en castellano u otros idiomas no está validado.
- Riesgo de alucinación inherente al modelo base: el verificador puede producir falsos negativos o positivos, por lo que no debe sustituir la revisión humana en dominios críticos.
- El rendimiento en FinQA-OOD zero-shot es bajo (F1 de 0,5047), lo que limita su uso en dominios financieros sin ajuste adicional.
- La model card no documenta sesgos conocidos, composición del dataset de ajuste ni proceso de alineación, lo que dificulta evaluar riesgos específicos.
- Aunque la licencia es Apache-2.0, conviene revisar las condiciones del modelo base `openai/gpt-oss-20b` antes de un uso comercial.
- El contexto de despliegue recomendado es de 16.384 tokens; superarlo puede degradar el rendimiento o exceder la memoria disponible.
- Las cuantizaciones Q4_K_M y Q5_K_M introducen pérdida de precisión respecto a BF16, lo que puede afectar a la calibración de las puntuaciones de verificación.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/GPT-OSS-20B-PrismVerify-GGUF
- Modelo base del ajuste: https://huggingface.co/flintglass/GPT-OSS-20B-PrismVerify
- Modelo original: https://huggingface.co/openai/gpt-oss-20b
- PrismAgent: https://huggingface.co/flintglass/GPT-OSS-20B-PrismAgent-GGUF
- PrismSQL: https://huggingface.co/flintglass/GPT-OSS-20B-PrismSQL-GGUF
- PrismCode: https://huggingface.co/flintglass/GPT-OSS-20B-PrismCode-GGUF
- PrismGuard: https://huggingface.co/flintglass/GPT-OSS-20B-PrismGuard-GGUF

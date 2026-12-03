# egavrin/vera-v2-qwen3.5-0.8b-base

## Resumen

VERA v2 · Qwen3.5-0.8B es un ajuste fino de pesos completos (full-weight fine-tune) del modelo Qwen3.5-0.8B, desarrollado por el usuario egavrin para el arnés de evaluación VERA. El modelo es de tipo solo texto y está especializado en tareas de edición, refinamiento y reparación de código en el contexto de una aplicación concreta (un estudio de aplicaciones para OpenHarmony), no en conversación general. Se distribuye como un checkpoint base de lenguaje junto con dos adaptadores LoRA independientes (refine y repair) que se acoplan al mismo base.

El checkpoint seleccionado corresponde a la época 3 de la etapa de lenguaje, entrenada sobre 4.478 ejemplos con un límite de 8.192 tokens de secuencia. El modelo tiene 752 millones de parámetros en formato BF16 (2,2 GB de repositorio) y se ofrece tanto en safetensors para Transformers como en GGUF Q4_K_M para llama.cpp. Su relevancia es acotada: demuestra un flujo de ajuste fino orientado a un arnés de evaluación específico, con métricas de éxito publicadas por el autor, pero no es un modelo de propósito general.

La licencia es Apache 2.0 y el modelo base es Qwen/Qwen3.5-0.8B. Conviene subrayar que los resultados publicados son exclusivamente sobre el arnés VERA del autor y no sobre benchmarks estándar de la industria, por lo que su comparabilidad con otros modelos es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-0.8B, tag `qwen3_5_text`) |
| Parametros totales | 752.393.024 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso un limite de 8.192 tokens) |
| Tipos de cuantizacion | BF16 (safetensors) y Q4_K_M (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF (Q4_K_M), adaptadores LoRA en safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura decoder-only de Qwen3.5-0.8B y se ajusta con pesos completos (no es un adaptador sobre el base original, sino un checkpoint nuevo). Sobre ese base se entrenaron dos adaptadores LoRA independientes, ambos de rango 16 y alpha 32, aplicados sobre 150 capas lineales: uno para "refine" (ediciones solicitadas) y otro para "repair" (correcciones tras una comprobación fallida).

El entrenamiento se organizó en tres etapas, cada una de tres épocas, con un límite de secuencia de 8.192 tokens y exclusión de 2.721 ejemplos más largos (incluidos los ejemplos de widgets de pantalla de inicio). La etapa de lenguaje usó 4.478 ejemplos y 840 actualizaciones, con pérdida de validación que bajó de 1,2369 a 0,8194. La etapa refine usó 6.415 ejemplos y 1.203 actualizaciones (pérdida de 0,5154 a 0,1488) y la etapa repair 2.563 ejemplos y 483 actualizaciones (pérdida de 0,3730 a 0,0570). No se documentan datos sobre composición del dataset, tokenizador de entrenamiento ni uso de RLHF/DPO; el procedimiento se remite al repositorio de tuning del autor.

## Capacidades

- Generación de texto solo en inglés técnico orientado a tareas de edición de código en el arnés VERA (no se documentan capacidades multilingües).
- Edición de código dirigida: el adaptador refine aplica cambios solicitados sobre el código existente.
- Reparación de código: el adaptador repair corrige tras una comprobación fallida.
- Razonamiento multi-paso limitado al bucle editar-comprobar-reparar del arnés.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes autónomos fuera del arnés VERA.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).
- No se documenta una ventana de contexto efectiva distinta de la usada en entrenamiento (8.192 tokens).

## Casos de uso

- Reparación automática de código en pipelines de CI: el adaptador repair se activa cuando una comprobación falla y genera una corrección sobre el fragmento afectado; encaja en un bucle de "fallo -> parche -> revalidación" dentro de un runner.
- Edición asistida de código en un IDE o herramienta interna: el adaptador refine aplica cambios solicitados por el usuario sobre un fichero concreto, con el base y el adaptador cargados en llama.cpp o Transformers.
- Arnés de evaluación propio: sirve como modelo de referencia para medir la calidad de ediciones y reparaciones en un conjunto congelado de casos, replicando la metodología del autor.
- Generación de parches en un sistema de revisión automatizada: dado un diff fallido y el mensaje de error, el modelo propone una corrección acotada al contexto de 8.192 tokens.
- Prototipado de asistentes de código de bajo coste: con 752 M de parámetros y cuantización Q4_K_M, se puede desplegar en una GPU de consumo para experimentar con flujos de edición sin depender de APIs externas.
- Investigación sobre ajuste fino con LoRA sobre modelos pequeños: el repositorio documenta hiperparámetros (rango 16, alpha 32, 150 capas) y curvas de pérdida que sirven como referencia reproducible para experimentos similares.

## Benchmarks y rendimiento

Los únicos datos publicados son sobre el arnés VERA del autor, no sobre benchmarks estándar. Se presentan a continuación tal como los reporta la model card.

| Check | Qwen3.5-0.8B época 2 (GGUF) | VERA v2 bundle |
|---|---:|---:|
| Casos congelados con referencia comprobable | 200/313 | 205/313 |
| Escenarios de aplicación | 29/174 | 83/174 |
| Ediciones | 14/60 | 38/60 |
| Reparaciones | 12/37 | 27/37 |
| Subconjunto de widgets congelado | 17/30 | 0/30 |

Además, sobre los 170 casos de lenguaje congelados y medibles del arnés, los checkpoints GGUF de las épocas 1, 2 y 3 pasaron 91, 111 y 116 casos respectivamente. El autor indica que 41 casos congelados adicionales requerían fixtures de captura heredadas no disponibles. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 1,5 GB en BF16 (752 M de parámetros) y en torno a 0,5-0,7 GB en Q4_K_M, más overhead de contexto y del adaptador LoRA.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente. Para BF16 con contexto largo, una RTX 4090 o A100 no aporta ventaja significativa por el tamaño reducido del modelo.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU modernas de consumo, e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (versión b10358 evaluada por el autor), Transformers 5.20.2 con PEFT 0.22.0, y potencialmente Ollama o vLLM si se convierte el checkpoint, aunque no se documenta su uso.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| VERA v2 Qwen3.5-0.8B | 752 M | No disponible (entrenado a 8.192) | Apache 2.0 | Hugging Face (safetensors + GGUF) | Ajuste especializado en edición/reparación de código en arnés VERA |
| Qwen3.5-0.8B (base) | 800 M aprox. | No disponible | Apache 2.0 (según modelo base) | Hugging Face | Modelo generalista del que deriva; sin adaptadores refine/repair |
| Qwen3.5-0.8B época 2 (GGUF) | 800 M aprox. | No disponible | Apache 2.0 | Hugging Face | Checkpoint previo del mismo autor; sirve como línea base del bundle |

No se dispone de datos de benchmarks estándar para comparar con alternativas de la misma categoría (por ejemplo, modelos de 0,5-1 B orientados a código), por lo que la comparativa se limita a los checkpoints del propio autor y al modelo base.

## Limitaciones y advertencias

- El modelo está especializado en el arnés VERA y en tareas de edición/reparación de código; su rendimiento en conversación general o en otros dominios no está documentado y previsiblemente será pobre.
- El subconjunto de widgets congelado cayó de 17/30 a 0/30, lo que indica una regresión clara en esa capacidad tras el ajuste.
- Los 41 casos congelados que requerían fixtures de captura heredadas no se pudieron evaluar, por lo que la cobertura real del arnés es parcial (313 de 461 solicitudes).
- No se documentan sesgos conocidos, pero al ser un ajuste sobre un dataset propio y pequeño (4.478 ejemplos en la etapa de lenguaje) el riesgo de sobreajuste y de alucinación en dominios fuera del arnés es alto.
- El límite de entrenamiento de 8.192 tokens y la exclusión de 2.721 ejemplos más largos implican que el modelo no está entrenado para contextos extensos.
- No se documentan idiomas soportados; la model card está en inglés y los ejemplos del arnés son en inglés, por lo que el soporte de castellano no está garantizado.
- La licencia Apache 2.0 permite uso comercial, pero el autor remite a LICENSE para los términos exactos de la modificación de los pesos originales de Qwen3.5-0.8B.
- El modelo requiere versiones concretas de software (Transformers 5.20.2, PEFT 0.22.0, llama.cpp b10358); otras versiones pueden no cargar los adaptadores correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/egavrin/vera-v2-qwen3.5-0.8b-base
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Revisión del modelo base usada: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Guía de entrenamiento (revisión de datos): https://github.com/Stan1slavssKy/vera-tuning/blob/c2882c11664596deabf456a6382b3e5247abfcf3/docs/training.md
- Arnés VERA (revisión): https://github.com/Stan1slavssKy/deal-studio-ohos/tree/89d8b9b7b9300734cd6ac00ef333454023cebfe0/tools/vera-harness
- PR de scripts de entrenamiento: https://github.com/Stan1slavssKy/vera-tuning/pull/2

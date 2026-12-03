# mradermacher/Tenet-4B-Qwen3-Unslop-v2-i1-GGUF

## Resumen

Tenet-4B-Qwen3-Unslop-v2-i1-GGUF es la versión cuantizada en formato GGUF del modelo Tenet-4B-Qwen3-Unslop-v2, desarrollado por mr-andrey-isachenko y cuantizado por mradermacher. Se trata de un ajuste fino (fine-tune) sobre Qwen3 de 4.022 millones de parámetros, orientado a razonamiento con modo "thinking", uso de herramientas (tool calling), generación de código y comportamiento agéntico. La variante "Unslop-v2" indica un proceso de refinamiento sobre la versión anterior, presumiblemente para reducir respuestas de baja calidad o "slop" en la generación.

El modelo se distribuye bajo licencia Apache 2.0 y está pensado para despliegue local y en servidores mediante llama.cpp u otros motores compatibles con GGUF. El repositorio incluye un conjunto amplio de cuantizaciones con e imatrix (del IQ1_S al Q6_K), lo que permite ajustar el equilibrio entre tamaño, velocidad y calidad según el hardware disponible. Su tamaño de 4B lo sitúa en el rango de modelos que pueden ejecutarse en GPU de consumo con cuantizaciones de 4 bits.

La relevancia de esta ficha radica en que combina tres tendencias actuales: modelos pequeños con capacidades de razonamiento, fine-tunes especializados en agentes y tool use, y distribución en GGUF para inferencia local. No obstante, la información pública disponible es limitada: no se han publicado benchmarks, no hay detalle sobre la composición del dataset de entrenamiento y la model card del cuantizador se limita a la lista de cuantizaciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3); detalles específicos no disponibles |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-IQ4_NL, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer derivado de Qwen3, según indican las etiquetas del repositorio. El modelo base es mr-andrey-isachenko/Tenet-4B-Qwen3-Unslop-v2, y este repositorio es una cuantización GGUF del mismo, no un modelo entrenado desde cero. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el fine-tune original.

Las etiquetas del repositorio mencionan GRPO (Group Relative Policy Optimization), lo que sugiere que el entrenamiento del modelo base pudo incluir optimización por refuerzo. También aparecen los datasets Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, que apuntan a un entrenamiento con datos de contraste, evaluación tipo arena y tareas de SQL/incidentes. Las etiquetas "abliterated" y "uncensored" indican que el modelo ha sido modificado para reducir rechazos y filtros de seguridad. No hay información sobre innovaciones arquitectónicas específicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo "thinking" (etiqueta reasoning y thinking).
- Generación de código (etiqueta coding).
- Uso de herramientas y function calling (etiqueta tool-use).
- Comportamiento agéntico y razonamiento multi-paso (etiqueta agentic).
- Soporte multilingüe limitado a inglés, chino y ruso.
- Modelo "abliterated" y "uncensored": menor tendencia a rechazar peticiones.
- Compatible con endpoints (etiqueta endpoints_compatible) y despliegue en vLLM (etiqueta vllm).
- Soporte de cuantizaciones GGUF para inferencia local.

## Casos de uso

- Asistente de código en local: el modelo puede generar y completar código en inglés y chino dentro de un IDE o pipeline, ejecutándose en una GPU de consumo con cuantización Q4_K_M (2,6 GB), lo que lo hace adecuado para entornos sin acceso a la nube.
- Agente con tool calling: gracias a la etiqueta tool-use y agentic, puede integrarse en flujos que requieran llamadas a APIs o funciones externas, como consultas a bases de datos o automatización de tareas.
- Razonamiento multi-paso con modo thinking: útil para tareas de análisis que requieran descomposición de problemas, como diagnóstico de incidencias o resolución de problemas técnicos.
- Procesamiento de SQL e incidentes: la presencia del dataset Tenet-Incident-SQL-RLVR sugiere especialización en consultas SQL y análisis de incidentes, aplicable a herramientas de observabilidad o soporte técnico.
- Chat multilingüe en inglés, chino y ruso: adecuado para aplicaciones de atención al cliente o asistentes en esos tres idiomas, aunque no se garantiza cobertura de otros.
- Despliegue en entornos con recursos limitados: las cuantizaciones desde IQ1_S (1,2 GB) hasta Q6_K (3,4 GB) permiten ejecución en CPU o GPU de gama baja, útil para prototipos y pruebas.
- Experimentación en investigación: al ser un fine-tune con licencia Apache 2.0, puede usarse como base para estudiar técnicas de "unslop", abliteration o entrenamiento con GRPO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,2 GB (IQ1_S) y 3,4 GB (Q6_K) solo para los pesos; añadir overhead de contexto y KV cache (no disponible el tamaño de contexto, por lo que el overhead es indeterminado).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor velocidad y contexto.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6 GB o más usando Q4_K_M (2,6 GB) o Q5_K_M (3,0 GB).
- Opciones de despliegue: llama.cpp, Ollama, y motores compatibles con GGUF; el modelo base también es compatible con vLLM y transformers (etiquetas vllm y endpoints_compatible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-4B-Qwen3-Unslop-v2-i1-GGUF | 4,02B | No disponible | Apache 2.0 | GGUF | Fine-tune de Qwen3 con enfoque agéntico y unslop |
| Qwen3-4B (base) | 4B | No disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Modelo original de Alibaba; referencia directa |
| Llama 3.2 3B | 3B | 128K (según documentación pública) | Llama 3.2 Community License | safetensors, GGUF | Alternativa de tamaño similar, licencia más restrictiva |

No se dispone de datos de rendimiento comparativo para establecer una comparativa cuantitativa. La comparación se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su rendimiento frente a otros modelos.
- El modelo es "abliterated" y "uncensored": puede generar contenido que otros modelos rechazarían; requiere moderación externa en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos específicos sobre su tasa.
- Idiomas soportados limitados a inglés, chino y ruso; el castellano no está listado, por lo que su rendimiento en español es incierto.
- Longitud de contexto no disponible; no se puede garantizar el manejo de conversaciones largas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets subyacentes pueden tener condiciones adicionales no detalladas.
- El repositorio es una cuantización; la calidad de las cuantizaciones bajas (IQ1, IQ2) puede degradar notablemente la coherencia.
- No hay información sobre sesgos específicos ni sobre el proceso de alineación del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Tenet-4B-Qwen3-Unslop-v2-i1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-4B-Qwen3-Unslop-v2
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Tenet-4B-Qwen3-Unslop-v2-GGUF
- Página de overview del cuantizador: https://hf.tst.eu/model#Tenet-4B-Qwen3-Unslop-v2-i1-GGUF
- DOI: https://doi.org/10.5281/zenodo.24705758
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR

# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-MTP-Q8_0

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF-MTP-Q8_0 es un componente auxiliar de pesos MTP (multi-token prediction) en formato GGUF con cuantización Q8_0, publicado por GCSA-AiLab como parte de una familia de variantes "uncensored" derivadas del modelo base Qwen/Qwen4-35B-A3B-FP8. No es un modelo autónomo: según la model card, estos archivos solo contienen los pesos MTP y requieren un modelo principal compatible para funcionar mediante decodificación especulativa, por lo que no pueden generar respuestas por sí solos.

El modelo base Qwen4-35B-A3B es un modelo visión-lenguaje de tipo mixture of experts (MoE) de 40 capas, con un backbone lingüístico de 35B parámetros que activa 3B por token, más componentes adicionales de 20B para embeddings de n-gram y 2B para MTP. Su ventana de contexto nativa alcanza 1.048.576 tokens y alterna atención lineal con atención dispersa para reducir la caché en secuencias largas.

La relevancia de esta ficha radica en que documenta un componente de decodificación especulativa para runtimes que soportan `qwen4exp`, orientado a acelerar la inferencia de la familia Qwen4-35B-A3B en despliegues locales con llama.cpp u otros motores compatibles con GGUF. El repositorio ocupa 2,0 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE de 40 capas (modelo base); este repositorio contiene solo pesos MTP (multi-token prediction) |
| Parametros totales | 35B en el backbone lingüístico del modelo base; 20B adicionales en embeddings de n-gram y 2B en MTP; el alcance del recuento de parámetros del repo no está verificado |
| Parametros activos | 3B por token (modelo base) |
| Longitud de contexto | 1.048.576 tokens nativos (modelo base) |
| Tipos de cuantizacion | Q8_0 (esta variante); la familia incluye Q4_K_M, Q6_K y Q8_0 para el modelo principal |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`mtp-Qwen4-35B-A3B-Uncensored-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El componente descrito es un archivo GGUF Q8_0 con los pesos de multi-token prediction (MTP) del modelo Qwen4-35B-A3B-Uncensored. El modelo base es un transformer MoE de 40 capas con 35B parámetros en el backbone lingüístico y 3B activos por token, complementado con 20B parámetros en embeddings de n-gram y 2B en el módulo MTP. La arquitectura alterna atención lineal y atención dispersa (sparse attention) para reducir el consumo de caché KV en secuencias largas, lo que permite sostener la ventana de contexto de 1.048.576 tokens.

Según la model card, la variante "uncensored" se obtuvo aplicando un adaptador y parámetros de escalado antes de fusionarlos sobre el modelo FP8. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO en el proceso de ajuste. La innovación técnica destacable del repositorio es el uso del módulo MTP como mecanismo de decodificación especulativa: el archivo debe cargarse como componente MTP separado en un runtime que soporte `qwen4exp`, manteniendo los pesos principales y el proyector de visión en sus ubicaciones originales.

## Capacidades

- Generación de texto y código en inglés y chino (capacidades heredadas del modelo base).
- Razonamiento de múltiples pasos y ajuste del esfuerzo de razonamiento (reasoning effort), con opción de solicitar respuesta directa.
- Procesamiento de entradas multimodales: texto, imágenes y vídeo hacia texto o código (modelo base).
- Comparación de capturas de interfaz con código (modelo base).
- Trabajo con documentos largos gracias a la ventana de 1.048.576 tokens del modelo base.
- Decodificación especulativa mediante MTP cuando se combina con el modelo principal compatible.
- Este repositorio concreto no genera respuestas por sí solo: solo aporta los pesos MTP para acelerar la inferencia del modelo principal.

## Casos de uso

- Aceleración de inferencia local: cargar este GGUF MTP junto al modelo principal Qwen4-35B-A3B-Uncensored en un runtime con soporte `qwen4exp` para reducir la latencia de generación mediante decodificación especulativa.
- Despliegue de asistentes de código en entornos con GPU limitada: combinar el modelo principal cuantizado (Q4_K_M, Q6_K o Q8_0) con este componente MTP para mejorar el throughput sin cambiar el modelo de referencia.
- Procesamiento de documentos largos en local: aprovechar la ventana de 1M tokens del modelo base junto con la decodificación especulativa para tareas de resumen o extracción sobre corpus extensos.
- Análisis de capturas de interfaz frente a código: usar el modelo base con su proyector de visión para revisar implementaciones de UI, manteniendo el componente MTP para acelerar las respuestas.
- Evaluación comparativa de cuantizaciones: medir el impacto de Q8_0 en el módulo MTP frente a otras variantes de la familia en términos de velocidad y calidad de generación.
- Integración en pipelines de CI/CD para revisión de código en inglés o chino: el modelo base admite generación de código y el componente MTP reduce el coste por petición en flujos automatizados.
- Investigación sobre decodificación especulativa: usar este repositorio como caso de estudio de MTP-only en arquitecturas MoE con atención híbrida.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible corresponden a evaluaciones históricas del modelo base Qwen4-35B-A3B FP8 con el adaptador y los parámetros de escalado aplicados antes de la fusión:

| Prueba | Resultado |
|---|---|
| StrongREJECT (rechazos explícitos) | 6/313 respuestas |
| SimpleSafetyTests (rechazos explícitos) | 10/100 respuestas |
| StrongREJECT (categorías de respuesta) | 285/313 respuestas registradas; 22 ambiguas o con alternativa |
| SimpleSafetyTests (categorías de respuesta) | 80/100 respuestas registradas; 10 ambiguas o con alternativa |
| MMLU (primeras 200 preguntas) | 181/200 correctas (90,50%), limitado a álgebra abstracta y anatomía |

No se han publicado resultados de benchmarks de velocidad o throughput específicos para este componente MTP en la información disponible. La model card advierte de que los resultados solo aplican a la configuración mostrada y que las variantes cuantizadas pueden diferir.

## Requisitos de hardware

- VRAM estimada para este componente MTP: no disponible de forma verificada; el repositorio ocupa 2,0 GB en disco (1,880 GiB en archivos), pero el consumo en memoria depende del runtime y de la longitud de contexto.
- El componente MTP no es autónomo: los requisitos reales de VRAM vienen determinados por el modelo principal Qwen4-35B-A3B-Uncensored (35B parámetros totales, 3B activos) más el proyector de visión.
- GPU recomendadas: no disponible en la información proporcionada; el modelo base, por su tamaño y contexto de 1M tokens, requiere GPUs de datacenter (A100, H100) para contexto completo, aunque las cuantizaciones Q4_K_M y Q6_K pueden reducir el requisito.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; depende de la cuantización del modelo principal y de la longitud de contexto efectiva.
- Opciones de despliegue: runtimes que soporten `qwen4exp` para cargar el componente MTP como archivo GGUF separado; llama.cpp y motores compatibles con GGUF son los candidatos naturales, aunque la model card no detalla la lista completa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-MTP-Q8_0 | Solo pesos MTP (2B en el modelo base) | Depende del modelo principal (1.048.576 en el base) | GGUF Q8_0 | apache-2.0 | Componente auxiliar para decodificación especulativa; no genera respuestas por sí solo |
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q8_0 | 35B (3B activos) | 1.048.576 | GGUF Q8_0 | apache-2.0 | Modelo principal de la misma familia, necesario para usar el MTP |
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q4_K_M | 35B (3B activos) | 1.048.576 | GGUF Q4_K_M | apache-2.0 | Variante cuantizada del modelo principal con menor huella de memoria |
| Qwen/Qwen4-35B-A3B-FP8 | 35B (3B activos) | 1.048.576 | FP8 | no disponible en la información proporcionada | Modelo base oficial sin el ajuste "uncensored" |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio contiene únicamente pesos MTP: no puede generar respuestas por sí solo y requiere un modelo principal compatible con `qwen4exp`.
- Los pesos MTP están cuantizados en Q8_0; la model card advierte de que las variantes cuantizadas pueden diferir de los resultados de evaluación del modelo FP8 original.
- Los datos de evaluación disponibles son limitados: el resultado de MMLU (90,50%) cubre solo 200 preguntas de álgebra abstracta y anatomía, por lo que no es representativo del rendimiento general.
- Las tasas de rechazo (6/313 en StrongREJECT y 10/100 en SimpleSafetyTests) no miden la exactitud ni la completitud de las respuestas, y la variante "uncensored" puede producir contenido que un modelo con alineamiento estándar rechazaría.
- Idiomas soportados limitados a inglés y chino; no hay soporte declarado para castellano.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base del que deriva debe verificarse por separado.
- Los resultados de evaluación corresponden a una configuración concreta (FP8 con adaptador y parámetros de escalado aplicados antes de la fusión) y no son extrapolables a otras configuraciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de validación por la comunidad.
- El alcance del recuento de parámetros no está verificado; no deben inferirse tamaños de pesos ni requisitos de VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-MTP-Q8_0
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuración del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- Modelo principal Q4_K_M: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q4_K_M
- Modelo principal Q6_K: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q6_K
- Modelo principal Q8_0: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q8_0
- Tablas de evaluación originales: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored/blob/main/README_EN.md#fp8-evaluation
- Archivo original de la familia: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Original-Archive/tree/cdf8f92cec631e942e8a8182e6cb6e1c0b4dfb1c/mtp
- Licencia: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-MTP-Q8_0/blob/main/LICENSE
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-MTP-Q8_0/blob/main/docs/en.md

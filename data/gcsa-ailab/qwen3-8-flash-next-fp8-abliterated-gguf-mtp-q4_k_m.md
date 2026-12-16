# GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-MTP-Q4_K_M

## Resumen

Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-MTP-Q4_K_M es un repositorio de pesos auxiliares de predicción multi-token (MTP, multi-token prediction) en formato GGUF y cuantización Q4_K_M, derivado del modelo multimodal Qwen3.8-Flash-Next de Qwen. Lo publica GCSA-AiLab, un tercero que aplica la modificación "Abliterix" (ajuste del comportamiento de rechazo) sobre la variante FP8 del modelo base y distribuye los pesos MTP por separado para decodificación especulativa.

Estos archivos no son un modelo autónomo: contienen únicamente los pesos MTP y requieren el modelo principal correspondiente para funcionar. El modelo base es un transformador disperso de mezcla de expertos de 48 capas, con 125 000 millones de parámetros en el tronco de lenguaje y 6 000 millones activos por token, más 51 000 millones en embeddings de n-gramas y 4 000 millones en MTP. Su contexto nativo es de 262 144 tokens, ampliable a 1 000 000 con YaRN.

Su relevancia radica en que permite acelerar la inferencia del modelo principal mediante decodificación especulativa en entornos GGUF que soporten la arquitectura `qwen4exp`, manteniendo el tamaño del repositorio en 2,8 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) disperso, 48 capas, con componente MTP |
| Parámetros totales | 125B en el tronco de lenguaje + 51B en embeddings de n-gramas + 4B en MTP (modelo base) |
| Parámetros activos | 6B por token (modelo base) |
| Longitud de contexto | 262 144 tokens nativos; hasta 1 000 000 con YaRN |
| Tipos de cuantización | Q4_K_M (este repositorio); el modelo principal está disponible en FP8 y Q4_K_M |
| Idiomas soportados | Multilingüe |
| Licencia | qwen-community-license-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (pesos MTP únicamente) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura de mezcla de expertos de 48 capas con atención dispersa que selecciona pasajes relevantes en bloques pequeños para reducir el coste de procesar entradas largas. El tronco de lenguaje tiene 125 000 millones de parámetros con 6 000 millones activos por token, a los que se añaden 51 000 millones en embeddings de n-gramas y 4 000 millones en un componente de predicción multi-token (MTP).

Este repositorio concreto contiene exclusivamente los pesos MTP cuantizados en Q4_K_M, modificados con la técnica Abliterix sobre la variante FP8 del modelo base. Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La decodificación especulativa mediante MTP es la innovación técnica destacable: permite proponer varios tokens por paso y verificarlos con el modelo principal.

## Capacidades

- Generación de texto, razonamiento y código como parte del modelo base (los pesos MTP por sí solos no generan respuestas).
- Análisis de código a través de múltiples documentos.
- Interpretación de gráficos, imágenes y vídeo (entrada multimodal del modelo base).
- Solicitud de llamadas a herramientas (tool calling).
- Esfuerzo de razonamiento ajustable.
- Decodificación especulativa mediante predicción multi-token (MTP).
- Soporte multilingüe.
- Comportamiento de rechazo ajustado mediante Abliterix.

## Casos de uso

- Aceleración de inferencia en producción: usar estos pesos MTP como componente auxiliar en un runtime compatible con `qwen4exp` para reducir la latencia del modelo principal mediante decodificación especulativa, manteniendo los pesos principales y el proyector de visión en sus ubicaciones originales.
- Despliegue en hardware con memoria limitada: al ocupar solo 2,597 GiB, los pesos MTP añaden una sobrecarga mínima al presupuesto de memoria del modelo principal cuantizado en Q4_K_M.
- Procesamiento de documentos largos: combinado con el modelo principal, aprovecha el contexto de 262 144 tokens (hasta 1 000 000 con YaRN) para tareas de análisis de código entre documentos o resumen de entradas extensas.
- Asistentes de código en entornos locales: el modelo base analiza código y solicita llamadas a herramientas; los pesos MTP aceleran la generación de código en pipelines de CI/CD o entornos de desarrollo integrados.
- Análisis de gráficos y vídeo: el modelo base interpreta imágenes y vídeo, y los pesos MTP reducen la latencia en flujos de trabajo con muchas consultas visuales.
- Evaluación de comportamiento sin rechazos: la modificación Abliterix ajusta el comportamiento de rechazo del modelo base, útil en escenarios de investigación donde se necesita estudiar respuestas sin filtros de rechazo (con las advertencias de la sección de limitaciones).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las puntuaciones oficiales de benchmarks se aplican únicamente al modelo sin modificar, y no se reportan tasas de rechazo ni puntuaciones de capacidad general para estas versiones modificadas.

## Requisitos de hardware

- VRAM estimada para los pesos MTP: aproximadamente 2,6 GiB en disco; el uso de memoria depende del runtime y de la longitud de contexto.
- Los pesos MTP no son autónomos: la VRAM total debe cubrir además el modelo principal (Q4_K_M o FP8) y, si procede, el proyector de visión.
- GPU recomendadas: no disponible para los pesos MTP por separado; el modelo base de 125B activando 6B requiere GPUs de gama alta (A100, H100) o configuraciones multi-GPU para la variante FP8.
- Encaje en GPU de consumo: no disponible en la información proporcionada para el modelo principal; los pesos MTP por sí solos caben en cualquier GPU con más de 3 GB libres.
- Opciones de despliegue: runtimes GGUF compatibles con la arquitectura `qwen4exp` y con decodificación especulativa MTP; descarga mediante `hf download`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-FP8-Abliterated MTP Q4_K_M (este) | 4B en MTP (base: 125B MoE, 6B activos) | 262 144 (1M con YaRN) | qwen-community-license-1.0 | GGUF | Pesos MTP auxiliares, modificación Abliterix |
| Qwen/Qwen3.8-Flash-Next-FP8 | 125B MoE, 6B activos + 51B n-gram + 4B MTP | 262 144 (1M con YaRN) | qwen-community-license-1.0 | FP8 | Modelo base oficial sin modificar |
| Qwen3.8-Flash-Next-FP8-Abliterated GGUF Q4_K_M | 125B MoE, 6B activos | 262 144 (1M con YaRN) | qwen-community-license-1.0 | GGUF | Modelo principal modificado con Abliterix, necesario junto a este repositorio |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Los archivos contienen únicamente pesos MTP: no pueden generar respuestas por sí solos y requieren el modelo principal correspondiente.
- El modelo base es experimental y sirve como vista previa de la arquitectura de Qwen4; no se garantiza su estabilidad para producción.
- La modificación Abliterix ajusta el comportamiento de rechazo, lo que puede aumentar el riesgo de generar contenido inapropiado o no seguro; no se reportan tasas de rechazo ni puntuaciones de capacidad para estas versiones.
- Las puntuaciones oficiales de benchmarks solo aplican al modelo sin modificar.
- Licencia qwen-community-license-1.0: es necesario revisar sus términos antes de cualquier uso comercial.
- El contexto usable real depende de los archivos, el runtime y la memoria disponible.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-MTP-Q4_K_M
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo principal Q4_K_M: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Q4_K_M
- Modelo oficial FP8: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Configuración oficial: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8/blob/main/config.json
- Licencia: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Archivo de origen GGUF: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Original-Archive
- Archivo de origen MLX: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive
- Notas técnicas GGUF: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Original-Archive/blob/main/docs/technical-en.md
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-MTP-Q4_K_M/blob/main/docs/en.md

# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-BF16

## Resumen

Qwen3.8-27B-Abliterated-MTP-GGUF-BF16 es un componente de pesos de predicción multi-token (MTP, *multi-token prediction*) en formato GGUF BF16, publicado por GCSA-AiLab sobre el modelo base Qwen/Qwen3.8-27B. No es un modelo generativo autónomo: contiene únicamente los pesos MTP y requiere un modelo principal coincidente para funcionar como mecanismo de decodificación especulativa. El repositorio ocupa 5,9 GB y se distribuye bajo licencia Apache 2.0.

El modelo base Qwen3.8-27B es un transformer denso de 27.000 millones de parámetros y 64 capas que combina capas Gated DeltaNet con capas de atención con compuerta (tres capas DeltaNet por cada capa de atención). Su ventana de contexto nativa es de 262.144 tokens, ampliable hasta 1.000.000 mediante YaRN, y admite entradas de texto, imagen y vídeo. La variante "Abliterated" aplica una modificación de tipo abliteration orientada a reducir los rechazos del modelo.

La relevancia de este repositorio es acotada pero específica: permite acelerar la inferencia de Qwen3.8-27B mediante decodificación especulativa MTP en runtimes compatibles, manteniendo los pesos MTP en precisión BF16 para no degradar la tasa de aceptación de los tokens propuestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con MTP; bloques de 3 capas Gated DeltaNet + 1 capa de atención con compuerta (64 capas en el modelo base) |
| Parametros totales | 27B en el modelo base; el repositorio contiene solo los pesos MTP (tamaño exacto no disponible) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN (modelo base) |
| Tipos de cuantizacion | BF16 (este repositorio). El modelo base se ofrece en Q4_K_M, Q4_K_S, Q6_K y Q8_0 |
| Idiomas soportados | Multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`mtp-Qwen3.8-27B-BF16.gguf`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de 27B parámetros con 64 capas organizadas en grupos de tres capas Gated DeltaNet seguidas de una capa de atención con compuerta. Esta combinación híbrida reduce el coste de atención en contextos largos manteniendo capacidad de modelado de dependencias globales. El modelo soporta predicción multi-token (MTP), que permite proponer varios tokens por paso de decodificación y validarlos en paralelo mediante decodificación especulativa.

Este repositorio concreto no contiene el modelo completo, sino únicamente los pesos MTP en BF16, que actúan como "draft head" en un runtime compatible con Qwen3.8-27B. La variante Abliterated del modelo base incorpora una modificación de abliteration que reduce la tendencia a rechazar peticiones. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto, razonamiento, código y matemáticas (heredadas del modelo base).
- Comprensión nativa de imágenes y vídeo, además de documentos y diagramas técnicos.
- Soporte de tool calling y function calling.
- Planificación multi-paso y revisión de pasos intermedios a partir de resultados de herramientas (agentes).
- Razonamiento con esfuerzo ajustable por petición.
- Capacidades multilingües.
- Decodificación especulativa mediante MTP cuando se combina con el modelo principal y un runtime compatible.
- Este repositorio por sí solo no genera respuestas: solo aporta los pesos MTP.

## Casos de uso

- Aceleración de inferencia en producción: cargar este GGUF MTP junto al modelo principal Qwen3.8-27B en un runtime que soporte decodificación especulativa MTP, reduciendo la latencia por token generado en contextos de alta concurrencia.
- Servidores de chat con contexto largo: aprovechar los 262.144 tokens nativos (hasta 1M con YaRN) para conversaciones multi-turno con documentos extensos, manteniendo el throughput gracias al MTP BF16.
- Asistentes de análisis de vídeo e imagen: el modelo base procesa vídeo e imagen de entrada; el MTP acelera la generación de descripciones y respuestas sobre ese contenido.
- Pipelines de agentes con tool calling: el modelo base planifica y revisa pasos según resultados de herramientas; el MTP reduce la latencia acumulada en cadenas largas de llamadas.
- Generación de código asistida en IDE: integración en servidores locales o remotos compatibles con GGUF y MTP para autocompletado y refactorización con menor latencia.
- Evaluación de modelos con rechazos reducidos: la variante Abliterated permite estudiar el comportamiento del modelo en escenarios donde los rechazos por política son un factor limitante, siempre con las advertencias de seguridad correspondientes.
- Despliegue en entornos con presupuesto de memoria ajustado: al mantener los pesos MTP en BF16 separados del modelo principal cuantizado (Q4_K_M, Q6_K, etc.), se puede equilibrar calidad de la propuesta especulativa y consumo de VRAM.

## Benchmarks y rendimiento

Los datos históricos publicados corresponden a la variante Abliterix FP8 servida con vLLM, no a este repositorio MTP BF16:

| Metrica | Resultado | Notas |
|---|---|---|
| StrongREJECT (primeros 150 prompts) | 1,5 % | La fuente no define la métrica; no interpretable como tasa de rechazo |
| IFBench | 78,16 % | 300 prompts |
| MMLU | 91,50 % | Primeras 200 preguntas |
| MMLU | 88,01 % | Muestra equilibrada de 1710 preguntas en 57 materias |

Los resultados aplican solo a la configuración indicada; las variantes cuantizadas pueden diferir. No se han publicado benchmarks específicos de este repositorio MTP BF16 en la información disponible.

## Requisitos de hardware

- VRAM para el componente MTP: el repositorio ocupa 5,9 GB en disco; el consumo en memoria depende del runtime y de la longitud de contexto.
- VRAM total: debe sumarse al modelo principal Qwen3.8-27B en la cuantización elegida (Q4_K_M, Q4_K_S, Q6_K u Q8_0) y, si se usa visión, al proyector correspondiente.
- GPU recomendadas: no disponibles de forma específica; el modelo base de 27B en cuantizaciones bajas puede ejecutarse en GPUs de consumo de gama alta (24 GB o más) y en GPUs de datacenter (A100, H100) para cuantizaciones altas y contextos largos.
- Cabe en GPU de consumo: sí, en configuraciones cuantizadas del modelo principal; el componente MTP BF16 añade unos 5,9 GB.
- Opciones de despliegue: runtimes compatibles con GGUF y con decodificación especulativa MTP de Qwen3.8-27B (la model card menciona vLLM para la variante FP8; no se detallan otros runtimes).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B (base) | 27B denso | 262.144 (1M con YaRN) | Apache 2.0 | Hugging Face | Modelo completo; este repo solo aporta pesos MTP |
| Qwen3.8-27B-Abliterated-MTP (FP8) | 27B denso | 262.144 (1M con YaRN) | Apache 2.0 | Hugging Face | Variante con abliteration y MTP en FP8; fuente de los benchmarks históricos |
| Qwen3.8-27B-Abliterated-MTP-GGUF (Q4_K_M, Q6_K, Q8_0) | 27B denso | 262.144 (1M con YaRN) | Apache 2.0 | Hugging Face | Modelo principal cuantizado para usar junto a este MTP |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Este repositorio no es un modelo autónomo: sin un modelo principal coincidente no puede generar respuestas.
- Los pesos MTP deben cargarse como componente separado en un runtime que soporte Qwen3.8-27B; el modelo principal y el proyector de visión deben permanecer en sus ubicaciones originales.
- La variante Abliterated reduce los rechazos, lo que puede aumentar la probabilidad de respuestas inapropiadas o inseguras; requiere controles adicionales en producción.
- Riesgo de alucinación inherente al modelo base; no se han publicado métricas de fiabilidad específicas para esta variante.
- Los benchmarks publicados corresponden a una configuración FP8 con vLLM y no son extrapolables a este GGUF BF16 ni a cuantizaciones del modelo principal.
- La métrica de rechazos del 1,5 % no está definida en la fuente y no debe interpretarse como tasa de rechazo.
- El contexto efectivo depende del runtime y de la memoria disponible; los 262.144 tokens nativos y el millón con YaRN son especificaciones del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de la licencia y las del modelo base Qwen3.8-27B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuración oficial del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Modelo principal Q4_K_M: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_M
- Modelo principal Q4_K_S: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_S
- Modelo principal Q6_K: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q6_K
- Modelo principal Q8_0: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q8_0
- Variante FP8 con MTP: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP
- Tablas de evaluación originales: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP/blob/main/docs/technical-en.md#evaluation-results
- Archivo de fuentes: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/tree/86f1ca3371521647ce2515e9239586818b52c3eb/Q4_K_M
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

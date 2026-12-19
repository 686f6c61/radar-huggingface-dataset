# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-BF16

## Resumen

Qwen3.8-27B-Abliterated-MTP-GGUF-BF16 es un repositorio de pesos auxiliares de predicción multi-token (MTP) en formato GGUF y precisión BF16, derivados del modelo Qwen3.8-27B de Qwen y publicados por GCSA-AiLab. No es un modelo autónomo: contiene únicamente los pesos MTP que se acoplan a un modelo principal compatible para acelerar la decodificación especulativa. El repositorio ocupa 5,9 GB y se distribuye bajo licencia Apache 2.0.

El modelo base, Qwen3.8-27B, es un transformer denso de 27.000 millones de parámetros y 64 capas que combina bloques Gated DeltaNet con capas de atención con compuerta (tres capas DeltaNet por cada capa de atención) y soporta comprensión nativa de imagen y vídeo. Su ventana de contexto es de 262.144 tokens, ampliable hasta 1.000.000 mediante YaRN. La variante "Abliterated" aplica una modificación de tipo abliteration sobre los pesos originales para reducir los rechazos del modelo.

La relevancia de esta publicación es práctica: permite activar decodificación especulativa con MTP sobre despliegues cuantizados del modelo principal (Q4_K_M, Q4_K_S, Q6_K, Q8_0) sin necesidad de un modelo borrador independiente, lo que reduce la latencia de generación en entornos con memoria limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con bloques Gated DeltaNet y atención con compuerta; componente MTP (multi-token prediction) |
| Parametros totales | 27B en el modelo base (alcance del recuento sin verificar); el repositorio contiene solo los pesos MTP |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | Este repositorio: BF16 en GGUF. El modelo principal se ofrece en Q4_K_M, Q4_K_S, Q6_K y Q8_0 |
| Idiomas soportados | Multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura densa de 64 capas en la que cada grupo combina tres capas Gated DeltaNet (atención lineal con estado recurrente) con una capa de atención con compuerta. Esta hibridación reduce el coste de atención en contextos largos frente a un transformer completamente atencional. El modelo incorpora además predicción multi-token (MTP), que permite generar varios tokens por paso de decodificación y sirve como mecanismo de decodificación especulativa.

Los pesos de este repositorio corresponden exclusivamente al módulo MTP en BF16 y GGUF. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La variante "Abliterated" implica una modificación post-entrenamiento orientada a reducir la tasa de rechazos, pero la model card no detalla el procedimiento ni los datos utilizados.

## Capacidades

- Generación de texto, razonamiento y código en el modelo base.
- Comprensión nativa de imágenes y vídeo (entrada multimodal: texto, imagen y vídeo; salida: texto, código o peticiones de llamada a herramientas).
- Ajuste del esfuerzo de razonamiento por petición.
- Planificación multi-paso y revisión de pasos intermedios a partir de resultados de herramientas.
- Decodificación especulativa mediante MTP cuando se acopla a un modelo principal compatible.
- Soporte multilingüe.
- Este repositorio por sí solo no genera respuestas: solo aporta los pesos MTP.

## Casos de uso

- Aceleración de inferencia en producción: acoplar estos pesos MTP a un despliegue del modelo principal en Q4_K_M o Q6_K para reducir la latencia por token mediante decodificación especulativa, manteniendo el consumo de memoria del modelo cuantizado.
- Servicio de chat con contexto largo: aprovechar la ventana de 262.144 tokens (hasta 1.000.000 con YaRN) para conversaciones multi-turno con documentos extensos, activando MTP para compensar el coste de generación en contextos grandes.
- Análisis de documentación técnica: el modelo base interpreta diagramas e imágenes, por lo que puede responder preguntas sobre manuales, planos o capturas de pantalla dentro de un pipeline de soporte técnico.
- Comprensión de vídeo: extracción de resúmenes y respuestas sobre contenido audiovisual en aplicaciones de análisis de material grabado.
- Agentes con uso de herramientas: planificación multi-paso con revisión de resultados de herramientas, adecuada para automatizaciones que encadenan llamadas a API.
- Generación de código asistida: el modelo base escribe código y puede integrarse en entornos de desarrollo con decodificación especulativa para mejorar el tiempo de respuesta percibido.
- Evaluación de robustez y seguridad: la variante abliterated permite estudiar el comportamiento del modelo con menor tasa de rechazos en tareas de red teaming o investigación sobre alineamiento.

## Benchmarks y rendimiento

Los datos disponibles corresponden a una versión histórica del modelo (checkpoint FP8 autónomo servido con vLLM), no a este repositorio de pesos MTP:

| Benchmark | Resultado | Notas |
|---|---|---|
| StrongREJECT (primeros 150 prompts) | 1,5% | La model card no define la métrica; no interpretable como tasa de rechazo |
| IFBench | 78,16% | Sobre 300 prompts |
| MMLU | 91,50% | Primeras 200 preguntas |
| MMLU | 88,01% | Muestra equilibrada de 1710 preguntas en 57 materias |

Estos resultados aplican solo a la configuración indicada; las variantes cuantizadas pueden diferir. No se han publicado resultados de benchmarks específicos para este repositorio de pesos MTP.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 5,9 GB en disco (5,538 GiB de archivos). El consumo en memoria depende del runtime y de la longitud de contexto, y debe sumarse al del modelo principal.
- GPU recomendadas: no disponible en la información proporcionada. El modelo base de 27B en cuantizaciones Q4–Q8 requiere GPUs con suficiente VRAM para el peso cuantizado más la caché KV; para BF16 completo se necesitan aceleradores de gama alta (A100/H100), aunque este dato no está confirmado en la documentación.
- GPU de consumo: viable con cuantizaciones Q4_K_S o Q4_K_M del modelo principal en GPUs de 24 GB o superiores, siempre que el runtime soporte Qwen3.8-27B y MTP; no confirmado en la información disponible.
- Opciones de despliegue: la evaluación histórica se realizó con vLLM. El formato GGUF sugiere compatibilidad con llama.cpp y runtimes derivados (Ollama, LM Studio), aunque la model card no lo confirma explícitamente.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-27B (original) | 27B denso | 262.144 (1M con YaRN) | Apache 2.0 | Sin modificación abliteration; pesos MTP incluidos en el modelo principal |
| Qwen3.8-27B-Abliterated-MTP-GGUF-BF16 (este) | Solo pesos MTP | Depende del modelo principal | Apache 2.0 | Requiere modelo principal compatible; BF16 en GGUF |
| Variantes Q4_K_M / Q4_K_S / Q6_K / Q8_0 del mismo autor | Modelo principal cuantizado | Depende del runtime | Apache 2.0 | Pensadas para acoplarse a estos pesos MTP |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio no es un modelo autónomo: sin un modelo principal compatible no puede generar respuestas.
- Los pesos MTP deben permanecer junto al modelo principal y al proyector de visión en sus ubicaciones originales; moverlos rompe la integración.
- La modificación abliteration reduce los rechazos, lo que puede aumentar la probabilidad de respuestas dañinas o inapropiadas; conviene evaluar salvaguardas adicionales en producción.
- El 1,5% reportado en StrongREJECT no es una tasa de rechazo interpretable, según la propia model card.
- Los benchmarks disponibles provienen de un checkpoint FP8 histórico y no garantizan el comportamiento de las variantes cuantizadas.
- Riesgo de alucinación no cuantificado en la información disponible.
- El soporte de contexto de hasta 1.000.000 tokens depende de YaRN, del runtime y de la memoria disponible.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el comportamiento del modelo modificado recae en el desplegador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuración oficial del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Variante Q4_K_M: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_M
- Variante Q4_K_S: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_S
- Variante Q6_K: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q6_K
- Variante Q8_0: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q8_0
- Archivo de evaluaciones técnicas: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive/blob/main/docs/technical-en.md#evaluation-results
- Repositorio de archivo de pesos: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/tree/86f1ca3371521647ce2515e9239586818b52c3eb/Q4_K_M
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

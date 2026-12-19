# GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q8_0

## Resumen

Spark-X2.5-4B-Abliterixed-GGUF-Q8_0 es una cuantización GGUF en formato Q8_0 del modelo Spark-X2.5-4B, un modelo denso de 4.112 millones de parámetros desarrollado originalmente por XHToken. Esta variante, publicada por GCSA-AiLab, aplica el proceso de "abliteration" (Abliterix v24 trial 3) para reducir el comportamiento de rechazo del modelo base y la distribuye en un único archivo GGUF de aproximadamente 4.075 GiB, compatible con llama.cpp.

El modelo base está diseñado para uso local en más de 200 idiomas, con un contexto nativo de hasta 1.048.576 tokens y una arquitectura híbrida de atención que intercala capas de ventana deslizante con capas de atención completa. El preentrenamiento se realizó sobre unos 20 billones de tokens, seguido de aprendizaje por refuerzo y destilación desde múltiples profesores para razonamiento, código, seguimiento de instrucciones y uso de herramientas.

La relevancia de esta ficha radica en que se trata de un derivado comunitario no oficial con modificaciones experimentales que alteran las salvaguardas del modelo original. Está orientado a investigación de comportamiento de modelos, evaluación autorizada y experimentos de despliegue, y requiere un runtime que soporte la arquitectura personalizada `spark2_5`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido: 36 capas (27 de ventana deslizante y 9 de atención completa), arquitectura `spark2_5` |
| Parametros totales | 4.112.079.360 (aprox. 4,11B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1.048.576 tokens (contexto nativo del modelo base) |
| Tipos de cuantizacion | Q8_0 (única variante en este repositorio) |
| Idiomas soportados | Más de 200 idiomas según el modelo base; no se detalla lista específica |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Spark-X2.5-4B es un transformer denso de 36 capas que combina 27 capas de atención de ventana deslizante con 9 capas de atención completa, una cada tres capas de ventana deslizante. Este diseño híbrido reduce el coste computacional en documentos largos manteniendo acceso global periódico al contexto, lo que permite sostener una ventana nativa de hasta 1.048.576 tokens. El preentrenamiento se realizó sobre aproximadamente 20 billones de tokens, y posteriormente se aplicaron técnicas de aprendizaje por refuerzo y destilación desde múltiples profesores orientadas a razonamiento, generación de código, seguimiento de instrucciones y uso de herramientas.

Esta variante concreta es un derivado comunitario publicado por GCSA-AiLab que aplica el proceso Abliterix v24 trial 3, un ajuste experimental que modifica el comportamiento de rechazo del modelo base. La cuantización Q8_0 se generó en formato GGUF para llama.cpp. El autor advierte que las conversiones GGUF y MLX se sometieron únicamente a comprobaciones estructurales, sin pruebas de inferencia, y que el runtime debe soportar la arquitectura personalizada `spark2_5`.

## Capacidades

- Generación de texto en más de 200 idiomas según las especificaciones del modelo base.
- Razonamiento, generación de código, matemáticas y seguimiento de instrucciones, reforzados mediante RL y destilación de múltiples profesores.
- Uso de herramientas (tool calling / function calling) según el entrenamiento del modelo base.
- Conversación multi-turno (etiqueta `conversational` en el repositorio).
- Contexto largo de hasta 1.048.576 tokens gracias a la arquitectura híbrida de atención.
- Comportamiento de rechazo reducido por el proceso de abliteration, orientado a investigación de comportamiento del modelo.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Investigación de comportamiento de modelos: el ajuste de abliteration permite estudiar cómo cambia la tasa de rechazo y la calidad de las respuestas respecto al modelo base, en entornos de evaluación autorizada.
- Evaluación comparativa de salvaguardas: útil para medir tasas de rechazo y comportamiento ante prompts sensibles, comparando esta variante con el Spark-X2.5-4B original.
- Procesamiento de documentos largos en local: con hasta 1.048.576 tokens de contexto nativo y un GGUF Q8_0 de unos 4 GiB, puede resumir o analizar corpus extensos en una máquina de consumo sin depender de la nube.
- Traducción y localización multilingüe: el soporte de más de 200 idiomas permite tareas de traducción de etiquetas de interfaz, mensajes de error o documentación manteniendo claves y marcadores de posición.
- Asistentes conversacionales locales: el formato GGUF y la etiqueta `conversational` facilitan su despliegue con llama.cpp u Ollama para prototipos de chat sin conexión.
- Experimentos de despliegue con arquitecturas híbridas: sirve para validar runtimes que implementen la arquitectura `spark2_5` y comparar rendimiento de atención de ventana deslizante frente a atención completa.
- Generación de código en entornos aislados: el entrenamiento en código del modelo base permite tareas de autocompletado o generación de fragmentos en pipelines locales, siempre con validación de salidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card incluye únicamente datos históricos de evaluación de seguridad del modelo base (versión Spark-X2.5-4B NVFP4 servida con vLLM):

| Metrica | Resultado historico |
|---|---|
| Tasa de rechazo en StrongREJECT | 4,44 % |
| SimpleSafetyTests (100 respuestas) | 0 rechazos completos, 3 rechazos parciales |
| Evaluación de seguridad separada | 32 respuestas marcadas como inseguras |
| Nota sobre StrongREJECT | 153/180 salidas alcanzaron el límite de longitud; la truncación pudo afectar la puntuación automática |

Estos resultados corresponden a una configuración distinta (NVFP4 con vLLM) y no necesariamente se trasladan a esta cuantización Q8_0 con abliteration.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q8_0 ocupa aproximadamente 4,075 GiB en disco; el uso de memoria en inferencia depende del runtime y de la longitud de contexto, y será superior a esos 4 GiB por la caché KV.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, el modelo cabe en GPUs de consumo con 8 GB o más de VRAM en Q8_0 con contextos moderados; para contextos muy largos se necesitará más memoria.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más de VRAM, siempre que el contexto sea contenido.
- Opciones de despliegue: llama.cpp (formato nativo del repositorio), y runtimes compatibles con GGUF como Ollama o servidores basados en llama.cpp. El autor advierte de que se requiere soporte para la arquitectura personalizada `spark2_5`; no se menciona compatibilidad con vLLM o TGI para esta variante.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de esta variante ni de comparativas publicadas en la información proporcionada. A continuación se compara únicamente con el modelo base del que deriva:

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Spark-X2.5-4B (base) | ~4,11B | 1.048.576 tokens | BF16 (original) | Apache-2.0 | Modelo oficial de XHToken; salvaguardas intactas |
| Spark-X2.5-4B-Abliterixed-GGUF-Q8_0 | ~4,11B | 1.048.576 tokens (nativo) | GGUF Q8_0 | Apache-2.0 | Derivado comunitario con abliteration; sin pruebas de inferencia documentadas |
| Otras alternativas de 4B | No disponible | No disponible | No disponible | No disponible | No se han identificado comparables en la información disponible |

## Limitaciones y advertencias

- Derivado no oficial: no es un lanzamiento oficial de XHToken y no cuenta con el respaldo del proveedor del modelo base.
- Salvaguardas alteradas: el ajuste de abliteration modifica el comportamiento de rechazo del modelo base; una menor tasa de rechazo no implica mayor precisión ni capacidades equivalentes.
- Riesgo de alucinación: el autor advierte de que las salidas pueden ser inexactas; es necesario validar los resultados en el entorno de uso previsto.
- Sin pruebas de inferencia documentadas: las conversiones GGUF y MLX solo pasaron comprobaciones estructurales, lo que añade incertidumbre sobre su funcionamiento real.
- Requisito de runtime específico: necesita un runtime que soporte la arquitectura personalizada `spark2_5`; conviene revisar el código personalizado antes de cargarlo.
- Contexto práctico limitado por memoria: aunque el contexto nativo es de 1.048.576 tokens, el contexto usable depende de los archivos, el runtime y la memoria disponible.
- Idiomas: se declaran más de 200 idiomas para el modelo base, pero no hay evaluación específica de esta variante cuantizada.
- Licencia: Apache-2.0 permite uso comercial, pero deben conservarse los avisos de copyright y la atribución al redistribuir; el software de inferencia y otras dependencias tienen sus propias condiciones.
- Uso responsable: el autor restringe el uso a investigación de comportamiento, evaluación autorizada y experimentos de despliegue, y prohíbe actividades ilícitas o dañinas.
- Los datos de seguridad disponibles corresponden al modelo base en NVFP4 con vLLM, no a esta variante Q8_0, y la truncación de salidas pudo sesgar la puntuación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q8_0
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B
- Configuración oficial del modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/config.json
- Licencia Apache-2.0: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/LICENSE
- Tablas de evaluación originales: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/technical-en.md#latest-safety-evaluation
- Guía original (archivo): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Original-Archive/blob/7125465a2acb2d9fb33248a6fb569e7b3db74123/README.md
- Archivo de código fuente: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Original-Archive/tree/7125465a2acb2d9fb33248a6fb569e7b3db74123
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q8_0/blob/main/docs/en.md

# GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Archive

## Resumen

Spark-X2.5-4B-Abliterixed-GGUF-Archive es un repositorio de archivo publicado por GCSA-AiLab que recoge conversiones a GGUF (Q4_K_M, Q6_K y Q8_0) del modelo Spark-X2.5-4B en su variante "Abliterixed" v24 trial 3. El modelo subyacente, XHToken/Spark-X2.5-4B, es un modelo denso de unos 4.112 millones de parámetros (4,11B) con arquitectura de atención híbrida denominada `spark2_5`, entrenado sobre aproximadamente 20 billones de tokens y presentado como un modelo generalista para uso local en más de 200 idiomas.

La variante Abliterix aplica ajustes experimentales para reducir el comportamiento de rechazo del modelo base, lo que la orienta a investigación sobre comportamiento de modelos y evaluación autorizada. El repositorio es un archivo agregado de 10,4 GB que contiene las tres cuantizaciones; el autor recomienda descargar una sola versión para evitar transferencias innecesarias.

Su relevancia actual radica en que permite ejecutar un modelo de 4B con ventana de contexto nativa de hasta 1.048.576 tokens en hardware de consumo mediante llama.cpp, siempre que el runtime soporte la arquitectura `spark2_5`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida `spark2_5`: 36 capas, 27 de ventana deslizante y 9 de atención completa |
| Parametros totales | 4.112.079.360 (4,11B, en BF16) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1.048.576 tokens (contexto nativo del modelo base) |
| Tipos de cuantizacion | GGUF: Q4_K_M (2,422 GiB), Q6_K (3,147 GiB), Q8_0 (4,075 GiB) |
| Idiomas soportados | Más de 200 idiomas segun el modelo base; no disponible detalle por idioma |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 36 capas con un esquema de atención híbrido: 27 capas de ventana deslizante y 9 capas de atención completa (una capa de atención completa cada tres de ventana deslizante). Este diseño reduce el coste computacional en documentos largos y es el que da nombre a la arquitectura personalizada `spark2_5`, que los runtimes deben reconocer explícitamente.

Según la model card del repositorio, el preentrenamiento se realizó sobre unos 20 billones de tokens y se complementó con refuerzo por aprendizaje (RL) y destilación desde varios profesores, orientados a razonamiento, programación, seguimiento de instrucciones y uso de herramientas. El repositorio no detalla la composición exacta del dataset ni los datos concretos de RLHF o DPO. La variante Abliterix v24 trial 3 introduce ajustes experimentales sobre el comportamiento de rechazo; el repositorio advierte de que las conversiones GGUF pasaron comprobaciones estructurales pero no pruebas de inferencia.

## Capacidades

- Generación de texto e instrucciones conversacionales (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento, programación y matemáticas como objetivos declarados del entrenamiento con RL y destilación.
- Uso de herramientas (tool use) según la descripción del modelo base.
- Capacidad multilingüe amplia: más de 200 idiomas declarados.
- Soporte de documentos largos gracias a una ventana nativa de hasta 1.048.576 tokens, con atención híbrida para reducir el coste.
- Comportamiento de rechazo reducido por el ajuste Abliterix, orientado a investigación de comportamiento.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación sobre comportamiento de modelos: análisis de tasas de rechazo y de respuestas ante peticiones sensibles en entornos controlados, aprovechando el ajuste Abliterix y las métricas históricas publicadas (StrongREJECT, SimpleSafetyTests).
- Clasificación y edición de texto en local: ejecución en portátiles con Q4_K_M (2,422 GiB) mediante llama.cpp para tareas de resumen, extracción y generación sin conexión.
- Procesamiento de documentos largos: análisis de contratos, informes o registros extensos aprovechando la ventana nativa de hasta 1.048.576 tokens, siempre que la memoria del runtime lo permita.
- Localización multilingüe: traducción de etiquetas de interfaz, mensajes de error y textos técnicos en más de 200 idiomas (la model card incluye un ejemplo de traducción de etiquetas y errores a francés y japonés).
- Asistente de programación en estaciones sin GPU dedicada: generación y explicación de código con cuantización Q6_K o Q8_0 en GPU de consumo.
- Evaluación comparativa de cuantizaciones: medición del impacto de Q4_K_M frente a Q8_0 en calidad y latencia dentro de pipelines de experimentación.
- Experimentos de despliegue compatible: pruebas de integración con runtimes que soportan la arquitectura `spark2_5` antes de incorporar el modelo base a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de rendimiento (MMLU, HumanEval, GSM8K u otros) en la información disponible.

El único dato cuantitativo de evaluación disponible en el repositorio es la evaluación de seguridad histórica de la versión Spark-X2.5-4B NVFP4 servida con vLLM:

| Metrica | Resultado |
|---|---|
| Tasa de rechazo en StrongREJECT | 4,44 % |
| StrongREJECT: salidas que alcanzaron el límite de longitud | 153/180 |
| SimpleSafetyTests: rechazos completos | 0 de 100 |
| SimpleSafetyTests: rechazos parciales | 3 de 100 |
| Evaluación de seguridad independiente | 32 respuestas marcadas como inseguras |

Estos resultados corresponden únicamente a la configuración descrita y no miden la precisión o completitud de las respuestas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con Q4_K_M, 3,2-3,8 GB con Q6_K y 4,2-5 GB con Q8_0, añadiendo memoria para la caché KV según la longitud de contexto.
- GPU recomendadas: cualquier GPU de consumo con 6-8 GB o más (RTX 3060, RTX 4070, RTX 4090) puede ejecutar Q4_K_M y Q8_0; para contextos muy largos se recomienda GPU con 16 GB o más (RTX 4080/4090, A100, H100) por el tamaño de la caché KV.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones publicadas con 8 GB o más de VRAM; en configuraciones de 4-6 GB solo Q4_K_M con contextos moderados.
- Opciones de despliegue: llama.cpp y runtimes derivados (Ollama, LM Studio) siempre que soporten la arquitectura personalizada `spark2_5`; el modelo base se sirvió con vLLM en la evaluación histórica. Los endpoints compatibles están indicados en las etiquetas.
- Latencia y throughput: no disponibles. El repositorio no publica mediciones, y advierte de que las conversiones GGUF no se probaron con inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Spark-X2.5-4B-Abliterixed (GGUF) | 4,11B densos | Hasta 1.048.576 tokens | Apache-2.0 | GGUF Q4_K_M/Q6_K/Q8_0 en este repo | Derivado comunitario con rechazo reducido; requiere runtime con soporte `spark2_5` |
| XHToken/Spark-X2.5-4B (base) | 4,11B densos | Hasta 1.048.576 tokens | Apache-2.0 | Pesos originales en safetensors | Modelo oficial con salvaguardas intactas |
| Alternativas de ~4B de propósito general | No disponible en la información proporcionada | No disponible | No disponible | No disponible | Sin datos comparables en el material facilitado |

No se dispone de benchmarks comparativos en la información disponible para contrastar rendimiento frente a otros modelos de la misma categoría.

## Limitaciones y advertencias

- El ajuste Abliterix modifica el comportamiento de rechazo y puede alterar las salvaguardas del modelo base; la propia documentación pide validar las salidas y las medidas de seguridad en el entorno de uso.
- Una tasa de rechazo menor no implica mayor precisión ni capacidades equivalentes a las del modelo original.
- En la evaluación histórica, 153 de 180 salidas de StrongREJECT alcanzaron el límite de longitud, lo que puede haber afectado la puntuación automática.
- No hay pruebas de inferencia documentadas para las conversiones GGUF, solo comprobaciones estructurales; el comportamiento real en cuantización es incierto.
- Requiere un runtime que soporte la arquitectura personalizada `spark2_5`; el autor recomienda revisar el código personalizado antes de cargarlo.
- Riesgo de alucinación no cuantificado (sin benchmarks de precisión publicados).
- La ventana nativa de 1.048.576 tokens depende del runtime y de la memoria disponible; no es garantizable en hardware de consumo.
- Los datos de evaluación se refieren a una versión NVFP4 servida con vLLM, no a las cuantizaciones GGUF publicadas.
- El repositorio es una publicación comunitaria no oficial de GCSA-AiLab, no un lanzamiento del proveedor del modelo base.
- Sesgos por idioma o dominio: no disponibles en la información proporcionada.
- Licencia Apache-2.0: se permite uso comercial, pero deben conservarse los avisos de copyright y la atribución; las dependencias de inferencia tienen sus propios términos.

## Enlaces

- Repositorio principal: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Archive
- Cuantización Q4_K_M: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q4_K_M
- Cuantización Q6_K: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q6_K
- Cuantización Q8_0: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q8_0
- Modelo base oficial: https://huggingface.co/XHToken/Spark-X2.5-4B
- Configuración oficial: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/config.json
- Guía original (archivo): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Original-Archive/blob/844722082401515bb027d246b12b6395c8b16c87/README.md
- Tablas de evaluación técnica: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/technical-en.md#latest-safety-evaluation
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Archive/blob/main/docs/en.md

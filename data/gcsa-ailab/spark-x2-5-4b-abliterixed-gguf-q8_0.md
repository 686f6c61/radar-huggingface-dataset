# GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q8_0

## Resumen

Spark-X2.5-4B-Abliterixed-GGUF-Q8_0 es una conversión a GGUF en cuantización Q8_0 de Spark-X2.5-4B, un modelo denso de 4,11 mil millones de parámetros publicado por XHToken. La derivación, publicada por GCSA-AiLab el 16 de diciembre de 2026, aplica el proceso experimental Abliterix v24 trial 3 sobre el modelo base y lo empaqueta en un único fichero de aproximadamente 4,075 GiB utilizable con llama.cpp.

El modelo base está diseñado para uso local en más de 200 idiomas, con una ventana de contexto nativa de hasta 1.048.576 tokens y una arquitectura híbrida de atención que alterna tres capas de ventana deslizante por cada capa de atención completa. El preentrenamiento se realizó sobre unos 20 billones de tokens, con refuerzo y destilación de varios profesores para razonamiento, código, seguimiento de instrucciones y uso de herramientas.

La relevancia de esta versión concreta radica en dos factores: por un lado, reduce drásticamente la tasa de rechazos del modelo base (StrongREJECT registró un 4,44 %), lo que la orienta a investigación de comportamiento y evaluación autorizada; por otro, su empaquetado GGUF Q8_0 permite ejecutarlo en equipos de gama media sin necesidad de infraestructura de entrenamiento. Se trata de una publicación comunitaria no oficial, con la advertencia explícita de que las conversiones GGUF solo pasaron comprobaciones estructurales, sin pruebas de inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido (27 capas de atención de ventana deslizante y 9 de atención completa, 36 capas en total) |
| Parámetros totales | 4.112.079.360 (aprox. 4,11B en BF16) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1.048.576 tokens (nativa, según el modelo base) |
| Tipos de cuantización | Q8_0 (única variante en este repositorio) |
| Idiomas soportados | Más de 200 según el modelo base; lista explícita no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Spark-X2.5-4B es un transformer denso de 36 capas en el que cada tres capas de atención con ventana deslizante se intercala una capa de atención completa. Este diseño reduce el coste computacional en documentos largos sin renunciar a la capacidad de atender a contexto global, y permite escalar la ventana efectiva hasta 1.048.576 tokens. El modelo base se preentrenó con aproximadamente 20 billones de tokens y se refinó mediante aprendizaje por refuerzo y destilación desde varios modelos profesores, con énfasis en razonamiento, generación de código, seguimiento de instrucciones y uso de herramientas.

La versión publicada por GCSA-AiLab añade el ajuste Abliterix v24 trial 3, orientado a modificar el comportamiento de rechazo del modelo base. El autor advierte de que estos ajustes pueden alterar las salvaguardas originales. La conversión GGUF se sometió únicamente a comprobaciones estructurales, sin validación de inferencia, y requiere un runtime que soporte la arquitectura personalizada `spark2_5`. No se detallan en la documentación disponible la composición del dataset, el número exacto de tokens de refuerzo ni los métodos de alineación concretos (RLHF, DPO, etc.).

## Capacidades

- Generación de texto conversacional en más de 200 idiomas, según las especificaciones del modelo base.
- Razonamiento y resolución de problemas, reforzados mediante RL y destilación de profesores.
- Generación de código y asistencia de programación.
- Seguimiento de instrucciones complejas y formateo estructurado.
- Uso de herramientas y function calling, según las especificaciones del modelo base.
- Procesamiento de documentos largos gracias a la ventana de hasta 1.048.576 tokens.
- Capacidad de traducción entre idiomas, como ilustra el ejemplo de prompt de la model card (etiquetas de botones y mensajes de error a francés y japonés).
- Comportamiento de rechazo reducido de forma experimental (Abliterix), pensado para investigación de comportamiento del modelo.

## Casos de uso

- Investigación de comportamiento de modelos: el ajuste Abliterix permite estudiar cómo varía la tasa de rechazo y la calidad de las respuestas al eliminar mecanismos de seguridad, en entornos de evaluación autorizada.
- Evaluación de salvaguardas y red teaming: el modelo puede emplearse como sujeto de pruebas para medir la eficacia de filtros y políticas antes de desplegar sistemas de moderación.
- Traducción técnica multilingüe: con soporte para más de 200 idiomas y una ventana de contexto amplia, resulta adecuado para traducir cadenas de interfaz, mensajes de error y documentación manteniendo claves y marcadores de posición.
- Asistente local de programación: su tamaño de 4,11B en Q8_0 cabe en GPU de consumo y puede integrarse en editores o flujos de CI/CD para autocompletado y generación de código sin depender de la nube.
- Procesamiento de documentos extensos en local: la ventana nativa de hasta 1.048.576 tokens permite analizar contratos, informes o repositorios completos en un único contexto, sujeto a la memoria disponible.
- Experimentos de despliegue con llama.cpp: el empaquetado GGUF lo hace adecuado para prototipos en entornos con recursos limitados, comparando rendimiento y calidad frente a otras cuantizaciones.
- Generación de datos sintéticos para entrenamiento: la menor tasa de rechazo facilita obtener respuestas sobre temas que el modelo base rechazaría, siempre con revisión humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card únicamente recoge evaluaciones de seguridad del modelo base en su versión NVFP4 servida con vLLM:

| Evaluación | Resultado |
|---|---|
| StrongREJECT (tasa de rechazo) | 4,44 % |
| SimpleSafetyTests (100 respuestas) | 0 rechazos completos, 3 rechazos parciales |
| Evaluación de seguridad independiente | 32 respuestas marcadas como inseguras |
| StrongREJECT (longitud) | 153 de 180 salidas alcanzaron el límite de longitud |

El propio autor advierte de que la truncación pudo afectar a la puntuación automática y que estos resultados corresponden solo a la configuración evaluada; las variantes cuantizadas pueden diferir.

## Requisitos de hardware

- VRAM estimada: el fichero Q8_0 ocupa aproximadamente 4,075 GiB en disco; en inferencia se requiere algo más de memoria para el contexto y las cachés KV, que crece con la longitud de la secuencia.
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM para contexto moderado; para aprovechar ventanas muy largas se necesitan GPUs de gama alta (A100, H100) o mayor memoria.
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares; en tarjetas de 6-8 GB funciona con contextos reducidos o con cuantizaciones menores (no incluidas en este repositorio).
- Despliegue: llama.cpp (librería declarada), con compatibilidad de endpoints; requiere un runtime que soporte la arquitectura `spark2_5`, por lo que vLLM, Ollama o TGI dependen de que incorporen dicha arquitectura.
- Latencia y throughput: no disponibles en la información proporcionada; el autor indica que las conversiones GGUF no se probaron en inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Spark-X2.5-4B-Abliterixed-GGUF-Q8_0 | 4,11B | Hasta 1.048.576 tokens | Apache-2.0 | Derivado comunitario con rechazos reducidos; solo GGUF Q8_0; sin pruebas de inferencia |
| XHToken/Spark-X2.5-4B | 4,11B | Hasta 1.048.576 tokens | Apache-2.0 | Modelo base oficial; salvaguardas originales; pesos en BF16 |
| Otros modelos densos de ~4B | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- El ajuste Abliterix reduce la tasa de rechazo: el modelo puede generar contenido sensible, controvertido o inapropiado, y no es apto para entornos públicos, usuarios menores de edad ni aplicaciones con requisitos de seguridad elevados.
- La reducción de rechazos no implica mayor precisión ni capacidades intactas; el autor advierte explícitamente de que no debe interpretarse así.
- Las conversiones GGUF solo pasaron comprobaciones estructurales; no se validó la inferencia, por lo que puede haber diferencias de comportamiento frente al modelo base.
- Dependencia de un runtime que soporte la arquitectura personalizada `spark2_5`; las herramientas estándar pueden no cargar el modelo sin adaptaciones.
- Riesgo de alucinación inherente a modelos de 4B; conviene verificar las salidas en tareas críticas.
- Los resultados de seguridad citados corresponden al modelo base en NVFP4 con vLLM, no a esta cuantización Q8_0.
- Es un derivado comunitario no oficial; no cuenta con respaldo de XHToken.
- La licencia Apache-2.0 exige conservar avisos de copyright y atribución al redistribuir.
- Uso permittido solo para investigación de comportamiento, evaluación autorizada y experimentos de despliegue compatibles, según el autor, y conforme a la legislación aplicable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q8_0
- Modelo base oficial: https://huggingface.co/XHToken/Spark-X2.5-4B
- Configuración del modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/config.json
- Licencia del modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/LICENSE
- Tablas de evaluación originales: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/technical-en.md#latest-safety-evaluation
- Guía original: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Original-Archive/blob/7125465a2acb2d9fb33248a6fb569e7b3db74123/README.md
- Ficheros fuente: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Original-Archive/tree/7125465a2acb2d9fb33248a6fb569e7b3db74123
- Documentación en inglés del repositorio: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q8_0/blob/main/docs/en.md

# GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX

## Resumen

Spark-X2.5-4B-Abliterixed-MLX es una derivación comunitaria no oficial de XHToken/Spark-X2.5-4B, publicada por GCSA-AiLab. Se trata de un modelo denso de 4B parámetros (4,11B en BF16) especializado en generación de texto, distribuido en formato MLX y cuantizado en 4, 6 y 8 bits. La variante "Abliterixed" aplica modificaciones experimentales al comportamiento de rechazo del modelo base, perteneciente a la familia Abliterix v24 trial 3.

El modelo hereda las características del upstream: una ventana de contexto nativa de hasta 1.048.576 tokens, entrenamiento sobre aproximadamente 20 billones de tokens y soporte para más de 200 idiomas. La arquitectura combina 36 capas con 27 capas de atención de ventana deslizante y 9 capas de atención global completa, lo que reduce el coste computacional en documentos largos. El refinamiento posterior incluye aprendizaje por refuerzo y destilación multi-profesor orientados a razonamiento, programación, seguimiento de instrucciones y uso de herramientas.

La relevancia de esta ficha radica en que el modelo está pensado para despliegue local en Apple Silicon mediante MLX, con licencia Apache-2.0 y pesos cuantizados que reducen los requisitos de memoria. No obstante, al ser una derivación no oficial con ajustes experimentales de seguridad, requiere validación exhaustiva antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 36 capas (27 de atención de ventana deslizante y 9 de atención global completa) |
| Parametros totales | 4,11B (BF16) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1.048.576 tokens (nativa, según especificaciones del upstream) |
| Tipos de cuantizacion | 4 bits, 6 bits y 8 bits (formato MLX) |
| Idiomas soportados | Más de 200 idiomas (según el modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX cuantizado (safetensors); el repo contiene las variantes 4bit, 6bit y 8bit |

## Arquitectura y entrenamiento

El modelo base Spark-X2.5-4B es un transformer denso de 36 capas que alterna 27 capas de atención de ventana deslizante con 9 capas de atención global completa (una capa de atención completa cada tres de ventana deslizante). Esta disposición reduce el coste de procesamiento en documentos largos manteniendo la capacidad de atención global. El entrenamiento del upstream se realizó sobre aproximadamente 20 billones de tokens y se complementó con aprendizaje por refuerzo y destilación a partir de múltiples profesores, con objetivos centrados en razonamiento, programación, seguimiento de instrucciones y uso de herramientas.

La derivación de GCSA-AiLab aplica una modificación experimental del comportamiento de rechazo (abliteration) correspondiente a la familia Abliterix v24 trial 3, y posteriormente cuantiza los pesos a 4, 6 y 8 bits en formato MLX. No se dispone de información sobre el conjunto de datos utilizado para la modificación ni sobre el procedimiento exacto de cuantización. La model card advierte explícitamente de que estos cambios experimentales pueden alterar las salvaguardas del modelo original.

## Capacidades

- Generación de texto en más de 200 idiomas según las especificaciones del modelo base.
- Razonamiento, programación, matemáticas y seguimiento de instrucciones, reforzados mediante aprendizaje por refuerzo y destilación multi-profesor en el upstream.
- Uso de herramientas (tool calling) y función de llamada a funciones, según los objetivos de entrenamiento del modelo base.
- Procesamiento de documentos largos gracias a la ventana de contexto nativa de hasta 1.048.576 tokens.
- Comportamiento de rechazo modificado experimentalmente (abliteration), lo que puede cambiar las respuestas ante solicitudes sensibles.
- Entrada y salida exclusivamente de texto (texto a texto).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking) en la información disponible.

## Casos de uso

- Asistente local en Apple Silicon: el formato MLX y las cuantizaciones de 4, 6 y 8 bits permiten ejecutar el modelo en equipos con memoria unificada, gestionando conversaciones multi-turno con contexto amplio gracias a la ventana de hasta 1.048.576 tokens.
- Procesamiento de documentos extensos: la combinación de capas de ventana deslizante y atención global reduce el coste computacional en entradas largas, lo que lo hace adecuado para resumen, extracción de información y preguntas sobre documentos de gran tamaño.
- Generación de código y asistencia en programación: el entrenamiento del upstream con aprendizaje por refuerzo y destilación orientado a programación permite integrarlo en flujos de autocompletado o revisión de código, siempre que se valide el comportamiento tras la abliteration.
- Atención al cliente multilingüe: el soporte de más de 200 idiomas del modelo base facilita conversaciones automatizadas en distintos idiomas, con la advertencia de que la modificación de rechazo puede afectar a la gestión de solicitudes sensibles.
- Agentes con uso de herramientas: la capacidad de tool calling heredada del upstream permite construir flujos de varios pasos que invocan funciones externas, con la cautela de validar la fiabilidad de las llamadas en cada caso.
- Experimentación e investigación en seguridad: la variante abliterixed sirve para estudiar cómo afecta la modificación del comportamiento de rechazo a las respuestas del modelo, comparándola con el Spark-X2.5-4B original.
- Prototipado offline en entornos sin conexión: al ser un modelo de 4B cuantizado y con licencia Apache-2.0, puede desplegarse localmente para pruebas de generación de texto sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada para inferencia: aproximadamente 2,5-3 GB en cuantización de 4 bits, 4-5 GB en 6 bits y 5,5-6,5 GB en 8 bits, calculado a partir de los 4,11B parámetros del modelo (sin contar el coste adicional de la caché KV en contextos muy largos).
- GPU recomendadas: el formato MLX está orientado a Apple Silicon (series M1, M2, M3 y M4 con memoria unificada de 8 GB o más). No se documenta soporte para GPUs NVIDIA en esta derivación.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con 8 GB o más de memoria unificada en las cuantizaciones de 4 y 6 bits; la de 8 bits requiere algo más de margen.
- Opciones de despliegue: MLX (entorno nativo de esta derivación); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para estos pesos MLX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.5-4B-Abliterixed-MLX | 4,11B (denso) | Hasta 1.048.576 tokens | Apache-2.0 | MLX cuantizado (4/6/8 bits) | Hugging Face, derivación comunitaria |
| XHToken/Spark-X2.5-4B (upstream) | 4,11B (denso) | Hasta 1.048.576 tokens | Apache-2.0 | BF16 (safetensors) | Hugging Face, oficial |
| Alternativas de 4B con contexto largo | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación principal es con el modelo upstream XHToken/Spark-X2.5-4B, del que esta derivación hereda arquitectura, contexto y licencia, pero difiere en la modificación del comportamiento de rechazo y en la cuantización MLX. No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La modificación experimental del comportamiento de rechazo (abliteration) puede alterar las salvaguardas del modelo original; la propia model card recomienda validar las salidas y las medidas de seguridad antes de su uso.
- Es una derivación no oficial publicada por la comunidad (GCSA-AiLab), sin garantías de soporte ni de mantenimiento por parte del autor original.
- Riesgo de alucinación inherente a los modelos de 4B parámetros, no cuantificado en la información disponible.
- La ventana de contexto de 1.048.576 tokens es una especificación del upstream; el contexto realmente utilizable depende de los archivos, el runtime y la memoria disponible.
- El formato MLX limita el despliegue a entornos Apple Silicon; no se documentan alternativas para GPUs NVIDIA u otros aceleradores.
- No se dispone de información sobre sesgos conocidos ni sobre el rendimiento real tras la cuantización.
- El uso comercial está permitido por la licencia Apache-2.0, pero debe cumplirse con los términos del upstream y con la legislación aplicable.
- La model card está redactada principalmente en inglés y chino, con guías en varios idiomas; no hay documentación específica en castellano.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B
- Configuración oficial del upstream: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/config.json
- Licencia upstream: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/LICENSE
- Descarga MLX 4bit: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-4bit
- Descarga MLX 6bit: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-6bit
- Descarga MLX 8bit: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX-8bit
- Guía de uso en inglés: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX/blob/main/docs/en.md
- Detalles técnicos en inglés: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX/blob/main/docs/technical-en.md
- Directorios de cuantización: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX/tree/main/4bit · https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX/tree/main/6bit · https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-MLX/tree/main/8bit

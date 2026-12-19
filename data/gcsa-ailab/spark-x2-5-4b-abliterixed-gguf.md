# GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF

## Resumen

Spark-X2.5-4B-Abliterixed-GGUF es una derivación comunitaria no oficial del modelo XHToken/Spark-X2.5-4B, publicada por GCSA-AiLab. Se trata de un modelo denso de 4B parámetros (concretamente 4.112.079.360 pesos en BF16) orientado a generación de texto y distribuido en formato GGUF para su uso con llama.cpp. La variante "Abliterixed" procede de la familia Abliterix v24 trial 3, que aplica técnicas de abliteración para modificar el comportamiento de rechazo del modelo original.

El modelo base, Spark-X2.5-4B, es un modelo compacto de propósito general para uso local, entrenado con aproximadamente 20 billones de tokens y con soporte declarado para más de 200 idiomas. Su arquitectura combina 36 capas con 27 capas de atención de ventana deslizante y 9 capas de atención completa (una capa de atención global cada tres capas de ventana deslizante), lo que reduce el coste computacional en documentos largos. El contexto nativo declarado alcanza 1.048.576 tokens.

La relevancia de esta ficha radica en que el repositorio es un archivo público de cuantizaciones GGUF (Q4_K_M, Q6_K y Q8_0) que permite ejecutar un modelo de 4B con contexto muy largo en hardware de consumo. No obstante, al tratarse de una derivación no oficial con modificación experimental del comportamiento de rechazo, requiere validación de seguridad antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso; 36 capas (27 de atención de ventana deslizante y 9 de atención completa) |
| Parametros totales | 4.112.079.360 (aproximadamente 4,11B en BF16) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens nativos (según especificación del modelo base; el contexto usable depende del archivo, runtime y memoria) |
| Tipos de cuantizacion | GGUF: Q4_K_M (2,422 GiB), Q6_K (3,147 GiB), Q8_0 (4,075 GiB) |
| Idiomas soportados | Más de 200 idiomas según el modelo base; el repositorio derivado no declara lista de idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Spark-X2.5-4B emplea una arquitectura transformer densa de 36 capas con un esquema híbrido de atención: 27 capas de atención de ventana deslizante y 9 capas de atención completa, intercaladas de modo que cada tres capas de ventana deslizante hay una capa de atención global. Este diseño reduce el coste computacional en documentos largos manteniendo la capacidad de recuperar información a larga distancia, y es coherente con su ventana de contexto nativa de 1.048.576 tokens.

El entrenamiento del modelo base se realizó sobre aproximadamente 20 billones de tokens de texto, seguido de una fase de refuerzo (reinforcement learning) y destilación de múltiples profesores orientada a razonamiento, programación, seguimiento de instrucciones y uso de herramientas. La derivación publicada por GCSA-AiLab añade una modificación de comportamiento de rechazo mediante la técnica de abliteración (familia Abliterix v24 trial 3) y posterior cuantización a GGUF en tres precisiones. No se dispone de detalles adicionales sobre el dataset de entrenamiento, la composición de idiomas ni los hiperparámetros de la fase de RL.

## Capacidades

- Generación de texto en más de 200 idiomas según las especificaciones del modelo base.
- Razonamiento, programación, matemáticas y seguimiento de instrucciones, reforzados mediante RL y destilación de múltiples profesores.
- Uso de herramientas (tool calling / function calling) según el entrenamiento declarado del modelo base.
- Procesamiento de documentos largos gracias a la ventana de contexto nativa de hasta 1.048.576 tokens, con atención híbrida para reducir el coste.
- Conversación multi-turno (etiqueta `conversational` en el repositorio).
- Modificación experimental del comportamiento de rechazo (abolición de negativas) por la variante Abliterix; esto puede alterar las protecciones de seguridad del modelo original.
- Entrada y salida únicamente de texto (texto a texto); no se declaran capacidades de visión ni audio.

## Casos de uso

- Atención al cliente automatizada en local: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1.048.576 tokens, lo que permite incluir historiales extensos de cliente y documentación de producto sin truncar, ejecutándose en hardware de consumo gracias a las cuantizaciones Q4_K_M y Q6_K.
- Análisis de documentos largos en local: con la ventana de contexto nativa de 1M tokens y la atención híbrida, es adecuado para resumir o consultar contratos, informes o expedientes extensos en equipos sin GPU de datacenter.
- Generación de código asistida en entornos sin conexión: el entrenamiento del modelo base en programación y tool calling permite integrarlo en editores o pipelines locales para autocompletado y generación de funciones, siempre que se valide el comportamiento tras la abliteración.
- Prototipado de agentes y razonamiento multi-paso: el soporte declarado de tool use y el entrenamiento con RL permiten construir agentes sencillos que encadenen llamadas a herramientas, con la cautela de validar las salidas por el riesgo de alucinación propio de un modelo de 4B.
- Procesamiento multilingüe en local: el soporte de más de 200 idiomas del modelo base lo hace apto para traducción, clasificación y resumen de textos en idiomas minoritarios en despliegues con requisitos de privacidad.
- Evaluación de seguridad y red-teaming: al ser una variante con comportamiento de rechazo modificado, puede utilizarse como objeto de estudio para medir cómo la abliteración afecta a las salvaguardas, comparándola con el modelo base original en un entorno controlado.
- Despliegue en dispositivos con recursos limitados: las cuantizaciones de 2,4 a 4,1 GiB permiten ejecutar el modelo en portátiles con GPU consumer o incluso en CPU mediante llama.cpp para tareas de generación de texto de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con Q4_K_M (archivo de 2,422 GiB), 3,2-3,8 GB con Q6_K (3,147 GiB) y 4,1-4,8 GB con Q8_0 (4,075 GiB), añadiendo margen para la caché KV, que crece con la longitud de contexto.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4070) puede ejecutar Q4_K_M y Q6_K con contexto moderado; para contexto muy largo se recomienda 12 GB o más (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) o GPUs de datacenter (A100, H100) si se necesita throughput alto.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 6 GB o más usando Q4_K_M; con Q8_0 se recomienda al menos 8 GB.
- Opciones de despliegue: llama.cpp (librería declarada), Ollama, LM Studio, servidores compatibles con la API de llama.cpp; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI. No se declara soporte específico de vLLM o TGI para estos archivos GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El contexto de 1M tokens incrementa de forma significativa el consumo de memoria de la caché KV, por lo que el contexto usable real dependerá del runtime y la VRAM disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Spark-X2.5-4B-Abliterixed-GGUF (este) | 4,11B | 1.048.576 tokens (nativo del base) | Apache-2.0 | GGUF (Q4_K_M, Q6_K, Q8_0) | Derivación no oficial con abliteración |
| XHToken/Spark-X2.5-4B | 4,11B | 1.048.576 tokens | Apache-2.0 | BF16 (modelo base) | Modelo original sin modificación de rechazo |
| Qwen2.5-3B / 7B | 3B / 7B | 32.768 tokens (versiones estándar) | Apache-2.0 (mayoría de tamaños) | Safetensors, GGUF | Alternativa densa popular en el rango 3-7B; contexto estándar mucho menor |
| Llama 3.2 3B | 3,2B | 128.000 tokens | Llama 3.2 Community License | Safetensors, GGUF | Alternativa de tamaño similar con contexto amplio, pero licencia con restricciones adicionales |

La comparativa se basa en características públicas conocidas de los modelos citados; no se dispone de datos de benchmarks del modelo evaluado para comparar rendimiento numérico.

## Limitaciones y advertencias

- La abliteración modifica el comportamiento de rechazo del modelo original; las salvaguardas pueden verse alteradas y es obligatorio validar las salidas y las medidas de seguridad antes de cualquier uso.
- Riesgo de alucinación propio de un modelo de 4B parámetros; no debe usarse en dominios críticos sin verificación humana.
- El contexto nativo de 1.048.576 tokens es una especificación del modelo base; el contexto usable real depende del archivo GGUF, el runtime y la memoria disponible, y la caché KV a longitudes extremas puede agotar la VRAM.
- El repositorio derivado no declara lista de idiomas ni evaluación multilingüe propia; el soporte de más de 200 idiomas proviene de la documentación del modelo base y no está verificado en esta variante.
- Licencia Apache-2.0: permite uso comercial, pero deben respetarse los términos del modelo base y las obligaciones de atribución de la licencia.
- Es una derivación comunitaria no oficial; no hay garantía de mantenimiento, soporte ni paridad de comportamiento con el modelo original.
- El repositorio es un archivo público con múltiples cuantizaciones; conviene descargar solo la variante necesaria (Q4_K_M, Q6_K o Q8_0) para evitar descargar la colección completa de 10,4 GB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B
- Configuración del modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/config.json
- Licencia del modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/LICENSE
- Cuantización Q4_K_M: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q4_K_M
- Cuantización Q6_K: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q6_K
- Cuantización Q8_0: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q8_0
- Archivo original completo: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Original-Archive
- Documentación técnica (inglés): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Original-Archive/blob/main/docs/technical-en.md
- Guía de uso (inglés): https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Original-Archive/blob/main/docs/en.md
- Colección anterior multi-precisión: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Archive

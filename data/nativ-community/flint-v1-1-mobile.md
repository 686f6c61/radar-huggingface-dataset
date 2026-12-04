# nativ-community/flint-v1.1-mobile

## Resumen

Flint v1.1 Mobile es un checkpoint cuantizado en precisión mixta del modelo Recursive Flint v1.1, desarrollado por el colectivo nativ-community a partir del modelo base de RecursiveSI. Se trata de un modelo de mezcla de expertos (MoE) de solo texto, orientado a programación, razonamiento y uso de herramientas, con 39.785 millones de parámetros totales y aproximadamente 2.500 millones de parámetros activos por token. La conversión está pensada específicamente para la función Expert Streaming del SDK Nativ para Swift, lo que permite ejecutar el modelo en dispositivos Apple con memoria acotada.

La particularidad de este checkpoint es su esquema de cuantización diferenciado: los expertos enrutados se almacenan en 3 bits afines con tamaño de grupo 64, mientras que enrutadores, atención, expertos compartidos, embeddings y cabeza de salida se mantienen en 4 bits, y las capas de normalización, attention sinks y escalas de cuantización permanecen en BF16. El peso descargable es de 17,65 GB, aunque la memoria en tiempo de ejecución depende del tamaño de la caché de expertos, del contexto y de la carga de trabajo.

El modelo es relevante porque demuestra una vía práctica para desplegar un MoE de casi 40.000 millones de parámetros en hardware de consumo Apple mediante streaming de expertos desde disco, en lugar de requerir que todos los pesos residan en memoria. La licencia es Apache 2.0, heredada de la publicación fuente de Recursive, y el acceso al repositorio requiere una cuenta de Hugging Face autorizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, solo texto |
| Parametros totales | 39.785.299.488 (39,8 mil millones) |
| Parametros activos | Aproximadamente 2.500 millones por token |
| Longitud de contexto | 262.144 tokens (no evaluada en su totalidad segun la model card) |
| Tipos de cuantizacion | Mixta: expertos enrutados 3-bit affine (grupo 64); enrutadores, atencion, expertos compartidos, embeddings y cabeza de salida 4-bit affine (grupo 64); normalizacion, attention sinks y escalas en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX, expertos apilados en shards indexados), libreria mlx |

## Arquitectura y entrenamiento

El modelo base es Recursive Flint v1.1, un MoE de solo texto con 39,8 mil millones de parámetros totales y unos 2,5 mil millones activos por token, diseñado para programación, razonamiento y uso de herramientas. La model card del checkpoint no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron fases de RLHF o DPO; esa información corresponde al modelo fuente y no se incluye aquí. Tampoco se especifica el número de expertos, la dimensión oculta ni la configuración de atención más allá de la existencia de attention sinks.

La innovación de este checkpoint es la conversión a formato móvil. Se generó directamente desde el checkpoint BF16 verificado mediante la API nativa de conversión en Swift, con un predicado móvil explícito que sobrescribe la política por defecto de 8 bits para los enrutadores. Los expertos nativos de MLX se almacenan apilados en shards de safetensors indexados. Los tensores en coma flotante conservan BF16 y el cálculo de la proyección de salida sigue el valor por defecto de FP32 del runtime. El tokenizer, los valores por defecto de generación y la plantilla de chat se preservan byte a byte respecto al modelo original, y el modo de razonamiento (etiquetas think) no se desactiva en este checkpoint.

## Capacidades

- Generación de texto conversacional y de propósito general.
- Razonamiento complejo en varios pasos, con modo de razonamiento activado mediante etiquetas think.
- Generación de código, incluida la escritura de funciones y la resolución de problemas algorítmicos.
- Aritmética y operaciones matemáticas básicas, validadas en las pruebas funcionales del autor.
- Salida estructurada en formato JSON.
- Manejo de llamadas a herramientas y de resultados de herramientas (tool calling).
- Recuperación de información del prompt (prompt recall) sobre ventanas de contexto largas.
- Despliegue en dispositivos Apple mediante Expert Streaming, con carga selectiva de expertos en una caché acotada.

## Casos de uso

- Asistente de programación en el dispositivo: el modelo puede generar y completar funciones directamente en una app Swift para macOS o iOS, cargando solo los expertos necesarios en cada paso gracias al streaming, lo que permite trabajar con un MoE de 39,8 mil millones de parámetros sin mantener todos los pesos en memoria.
- Automatización de tareas con herramientas: su soporte de tool calling y de manejo de resultados permite construir agentes que invocan APIs, consultan datos o ejecutan acciones en el dispositivo, con el modelo decidiendo la secuencia de llamadas.
- Razonamiento multi-paso con contexto largo: la ventana de 262.144 tokens (aunque no evaluada en su totalidad) permite procesar documentos extensos, historiales de conversación largos o bases de código completas en una sola pasada.
- Generación de salida estructurada para integración: la capacidad validada de producir JSON lo hace adecuado para rellenar formularios, extraer campos de documentos o alimentar pipelines que requieren respuestas parseables.
- Asistente conversacional local con privacidad: al ejecutarse en hardware Apple con el SDK Nativ, los datos no salen del dispositivo, lo que resulta útil en entornos con requisitos de confidencialidad.
- Prototipado de investigación en MoE sobre hardware de consumo: sirve para estudiar el comportamiento de un MoE grande con streaming de expertos, ajustando el presupuesto de caché y el tamaño de lote de expertos para medir el equilibrio entre latencia y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe únicamente pruebas funcionales de humo (cobertura de shards e índices, tensores BF16 protegidos sin cambios, carga estricta, logits finitos en prefill y decode, aritmética, salida JSON, recuperación de prompt, código y manejo de tool calls) realizadas en un Mac con Apple silicon y el SDK Nativ para Swift con MLX-VLM. El autor advierte explícitamente que no son una evaluación completa de precisión ni una medición de rendimiento en iPhone.

## Requisitos de hardware

- Peso descargable de 17,65 GB; la memoria en tiempo de ejecución es distinta y depende de la caché de expertos, el contexto y la carga.
- La caché de expertos se configura en el SDK; el ejemplo de la model card usa 1.536 MiB (1,5 GiB) con prefetch activado y tamaño de lote de expertos de 8.
- Hardware objetivo: Apple silicon (Mac con chip de la serie M). El autor validó el funcionamiento en un Mac con Apple silicon; no se aportan mediciones en iPhone.
- No se especifican GPU NVIDIA ni requisitos de VRAM para CUDA, ya que el formato es MLX y el runtime es Swift.
- Despliegue mediante el SDK Nativ para Swift con soporte de Expert Streaming y MLX-VLM; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se publican cifras.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparación rigurosa. Como referencia, el propio modelo base RecursiveSI/flint-v1.1 en BF16 sería la alternativa directa (misma arquitectura y parámetros, sin cuantización móvil), pero no se dispone de sus cifras de benchmarks ni de requisitos de hardware en esta información.

## Limitaciones y advertencias

- La cuantización a 3 bits de los expertos enrutados puede afectar a la calidad de las respuestas, según advierte el propio autor.
- El contexto completo de 262.144 tokens no fue evaluado; el rendimiento real con ventanas muy largas es desconocido.
- Las pruebas realizadas son funcionales y no una evaluación de precisión; no hay benchmarks publicados.
- No se han medido el rendimiento ni el consumo en iPhone; la validación se hizo en un Mac con Apple silicon.
- El acceso al repositorio requiere una cuenta de Hugging Face autorizada, lo que limita su disponibilidad.
- El modelo es de solo texto; no soporta visión ni audio.
- Los idiomas soportados no están documentados en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0, que permite uso comercial, pero se remite a la model card del modelo fuente para las intenciones de uso y limitaciones originales.
- Dependencia del SDK Nativ para Swift y de MLX; no es portable directamente a otros runtimes sin conversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nativ-community/flint-v1.1-mobile
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- SDK Nativ para Swift: https://github.com/Neywa-Labs/nativ-sdk-swift

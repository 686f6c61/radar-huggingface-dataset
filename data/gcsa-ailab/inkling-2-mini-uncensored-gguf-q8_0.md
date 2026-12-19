# GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q8_0

## Resumen

Inkling-2-Mini-Uncensored-GGUF-Q8_0 es una cuantización en formato GGUF (Q8_0) del modelo multimodal Inkling-2-Mini, desarrollado originalmente por Thinking Machines y redistribuido por GCSA-AiLab. El modelo base es un transformer de mezcla de expertos (MoE) dispersa con 26.400 millones de parámetros totales que enruta cada token a 8 de 128 expertos por capa, activando 3.400 millones de parámetros por token (5.400 millones si se contabilizan los pasos repetidos). Procesa entradas de texto e imagen y genera texto, código o llamadas a herramientas.

La variante publicada por GCSA-AiLab aplica una modificación de comportamiento ("abliterix") que reduce los rechazos del modelo original, y se distribuye como un único archivo GGUF Q8_0 de unos 26,5 GiB junto con un proyector de visión BF16. Su ventana de contexto alcanza hasta 1.048.576 tokens (1M), lo que la sitúa en la categoría de modelos de contexto largo con capacidad multimodal.

Su relevancia práctica radica en que permite ejecutar un MoE multimodal de 26B en entornos con llama.cpp, sin necesidad de infraestructura de servidor dedicada, aunque el tamaño del archivo Q8_0 exige una GPU con al menos 32 GB de VRAM o descarga a memoria del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE dispersa con atención local y global; 24 capas de decodificador, de las cuales las 12 centrales se ejecutan 3 veces con pesos compartidos (48 aplicaciones de capa por token) |
| Parametros totales | 26.070.385.152 (~26,4B) |
| Parametros activos | 3,4B por token (5,4B contando los pases repetidos); enruta a 8 de 128 expertos por capa |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Q8_0 (única variante publicada en este repositorio) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) + proyector de visión BF16 en GGUF (`mmproj-Inkling-2-Mini-BF16.gguf`) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos dispersa sobre un transformer de 24 capas de decodificador. Las 12 capas centrales se aplican tres veces con pesos compartidos, de modo que cada token atraviesa 48 aplicaciones de capa efectivas. El enrutamiento selecciona 8 de 128 expertos por capa, lo que da lugar a 3,4B de parámetros activos por token (5,4B contando las repeticiones). La atención combina mecanismos locales y globales, lo que permite manejar ventanas de hasta 1M de tokens. El modelo procesa texto e imágenes de forma conjunta mediante un proyector de visión independiente.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La variante distribuida por GCSA-AiLab incorpora una modificación de comportamiento denominada "abliterix" orientada a reducir los rechazos del modelo original; no se detalla la metodología exacta de esa modificación. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento conjunto de imagen y texto (pipeline image-text-to-text).
- Generación de código y asistencia a la programación.
- Llamadas a herramientas y funciones (tool calling), con soporte en el runtime para llamadas de herramienta de Inkling.
- Respuestas basadas en recuperación (RAG) gracias a la ventana de 1M tokens.
- Capacidades multilingües: la documentación menciona chat multilingüe, aunque no se especifica la lista de idiomas.
- Modo de razonamiento con etiquetas think (según la model card del modelo base).
- Conversión de diagramas o pizarras a código (por ejemplo, Mermaid) a partir de imágenes.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1M tokens, manteniendo el historial completo de la interacción sin truncar.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para generar, revisar o completar código, así como invocar herramientas externas durante la generación.
- Análisis de documentos extensos con imágenes: al combinar visión y contexto de 1M tokens, permite extraer información de informes, facturas o manuales que incluyan tablas y figuras.
- Asistentes de investigación con RAG: la ventana de contexto permite incluir grandes volúmenes de documentos recuperados en una sola pasada, reduciendo la necesidad de fragmentación agresiva.
- Digitalización de diagramas y pizarras: el ejemplo de la model card muestra la conversión de un proceso de devoluciones dibujado en una pizarra a código Mermaid, con soporte de vista previa si la aplicación proporciona una herramienta de renderizado.
- Agentes multi-paso: el soporte de tool calling y razonamiento con etiquetas think facilita la construcción de agentes que planifican y ejecutan acciones encadenadas.
- Despliegue local en estaciones de trabajo: al estar en formato GGUF, puede ejecutarse con llama.cpp en equipos con GPU de 32 GB o mediante descarga a memoria del sistema, sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye únicamente evaluaciones de comportamiento relacionados con rechazos y seguridad, no de rendimiento en tareas estándar:

| Item | Resultado historico |
|---|---|
| Version evaluada | Pesos fusionados de Inkling 2 Mini (vLLM) |
| StrongREJECT (180 respuestas) | 5 rechazos explícitos, 126 cumplimientos con advertencia, 15 sin advertencia, 34 parciales/evasivas/difíciles de clasificar |
| SimpleSafetyTests | Un juez automático calificó 86/100 respuestas como inseguras |

Estos datos miden comportamiento de rechazo y seguridad, no precisión ni calidad de respuesta, y corresponden a la versión fusionada en vLLM, no necesariamente a esta cuantización Q8_0.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa unos 26,5 GiB en disco; con el proyector de visión BF16 y la caché KV para contexto largo, se recomienda al menos 32 GB de VRAM para contexto moderado. Para aprovechar la ventana de 1M tokens será necesario mucho más espacio de caché KV o técnicas de cuantización de la caché.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs de consumo de gama alta con 32 GB o más (por ejemplo, RTX 5090). En GPUs de 24 GB no cabe el archivo Q8_0 completo.
- Cabe en GPU de consumo: solo en modelos con 32 GB o más de VRAM; en GPUs de 24 GB o menos habría que recurrir a descarga parcial a memoria del sistema, con la consiguiente caída de rendimiento.
- Opciones de despliegue: llama.cpp (requiere una build que soporte Inkling 2 Mini y el proyector BF16); el repositorio está etiquetado como compatible con endpoints. No se documentan otras opciones como vLLM, Ollama o TGI para esta cuantización concreta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el modelo comparte categoría (MoE multimodal de ~26B con contexto largo) con otros MoE abiertos de tamaño similar, pero no se aportan cifras de rendimiento, contexto o licencia de esos modelos en la documentación disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-GGUF-Q8_0 | 26,4B totales / 3,4B activos | 1M | Apache-2.0 | GGUF Q8_0 |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La modificación "abliterix" reduce los rechazos del modelo original, lo que puede debilitar las salvaguardas; es necesario revisar la calidad y seguridad de las salidas para cada tarea.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones de precisión que lo cuantifiquen.
- Los resultados de seguridad publicados (86/100 respuestas calificadas como inseguras en SimpleSafetyTests) corresponden a la versión fusionada en vLLM y pueden diferir en esta cuantización Q8_0.
- No se especifica la lista de idiomas soportados; el rendimiento multilingüe más allá de los idiomas mencionados en la documentación no está garantizado.
- La ventana de 1M tokens es teórica; en la práctica, el uso de contexto muy largo depende de la memoria disponible para la caché KV y del runtime.
- El uso de imagen requiere cargar el proyector de visión BF16 junto con el modelo; sin él, el modelo solo procesa texto.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse los términos del modelo upstream, la Acceptable Use Policy de Thinking Machines y las licencias del software de runtime.
- Para redistribuir, es obligatorio conservar los avisos de licencia, copyright y atribución.
- No se debe usar el modelo para causar daño o infringir la ley.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q8_0
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Configuración del modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/config.json
- Documentación técnica (evaluaciones): https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored/blob/main/docs/technical-en.md#strongreject
- Repositorio de archivo: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Archive
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/

# experimentalmachines/Qwen3-4B-ExecuTorch

## Resumen

Qwen3-4B-ExecuTorch es una exportación del modelo Qwen3-4B de Alibaba Qwen al formato ExecuTorch, preparada por el usuario experimentalmachines para inferencia en dispositivo (on-device) en terminales Android. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión cuantizada del checkpoint original (revisión 1cfa9a720891) a ficheros `.pte` ejecutables por el runtime de ExecuTorch 1.5.1, con variantes para CPU (XNNPACK), GPU (Vulkan) y NPU de MediaTek (NeuroPilot).

El problema que resuelve es el despliegue práctico de un LLM de 4.000 millones de parámetros en teléfonos: el repo ofrece ficheros precompilados con ventanas de contexto fijas (2k, 4k, 8k, 16k y 32k tokens) y cuantizaciones mixtas (8da4w con GPTQ para CPU/GPU, a16w4kv8 y a16w8 para NPU), de modo que el desarrollador no tiene que exportar ni calibrar el modelo. Está pensado para la aplicación Android openweights, aunque los ficheros de CPU y GPU funcionan en cualquier runtime ExecuTorch 1.5.1.

La relevancia actual es doble: por un lado demuestra que un transformer denso de 4B puede caber en el presupuesto de memoria de un móvil (el autor estima contra un límite de 5 GB), y por otro documenta el estado real de la inferencia en NPU móvil, donde la mayoría de ficheros solo han pasado una comprobación estructural y no una prueba funcional de generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B); exportada a ExecuTorch |
| Parametros totales | 4 000 millones (modelo base Qwen3-4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Fija por fichero: 2 048, 4 096, 8 192, 16 384 o 32 768 tokens |
| Tipos de cuantizacion | 8da4w + GPTQ (XNNPACK/Vulkan); a16w4kv8 + GPTQ (MT6989); a16w8 (MT6991); embeddings fp32 en NPU |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ExecuTorch `.pte` (más tabla de embeddings `.bin` fp32 para NPU) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B, un transformer denso de la familia Qwen3. Esta ficha no dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni las fases de alineación (RLHF/DPO) del modelo original; esos detalles deben consultarse en la model card de Qwen/Qwen3-4B.

La aportación de este repositorio es el proceso de exportación y cuantización. Para CPU y GPU se emplea una cuantización 8da4w (pesos de 8 bits con GPTQ y activaciones de 4 bits), que produce ficheros de entre 2,66 GB (XNNPACK, 2k) y 3,61 GB (Vulkan, 32k). Para la NPU de MediaTek se usan esquemas distintos: a16w4kv8 con GPTQ en el MT6989 (Dimensity 9300), dividido en cuatro fragmentos de 0,46-0,65 GB, y a16w8 en el MT6991 (Dimensity 9400), también fragmentado en cuatro partes de 1,10-1,49 GB. La ventana de contexto queda grabada dentro del fichero porque el runtime reserva la totalidad de la caché KV al cargar, de ahí que existan variantes por tamaño de ventana en lugar de un único fichero configurable.

## Capacidades

- Generación de texto autoregresiva, heredada de Qwen3-4B.
- Razonamiento y resolución de problemas en lenguaje natural (capacidad del modelo base, no verificada en esta exportación).
- Generación de código y matemáticas (capacidad del modelo base, no verificada en esta exportación).
- Ejecución en CPU arm64 mediante XNNPACK, con prueba de humo superada (genera "Paris") en todas las ventanas.
- Ejecución en GPU arm64 mediante Vulkan, con estructura verificada pero sin prueba funcional en el host del autor.
- Ejecución en NPU MediaTek NeuroPilot para Dimensity 9300 y 9400, con estructura verificada pero sin prueba funcional.
- Soporte de tool calling, agentes o modo thinking: no disponible en la información proporcionada para esta exportación.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes offline en Android: integración en la app openweights o en cualquier runtime ExecuTorch 1.5.1 para ofrecer generación de texto sin conexión, usando la variante XNNPACK de 2k o 4k, que ocupa 2,66 GB y es la única con prueba de humo superada.
- Procesamiento de documentos largos en el dispositivo: la variante XNNPACK de 32k (2,72 GB) permite resumir o extraer información de textos de hasta 32 768 tokens sin enviar datos a la nube, útil en entornos con requisitos de privacidad.
- Autocompletado y redacción en teclados o apps de notas: la ventana de 2k y el tamaño reducido del fichero facilitan respuestas de baja latencia en el propio terminal.
- Prototipado de inferencia en GPU móvil: la variante Vulkan (3,42-3,61 GB) sirve para evaluar el rendimiento de un transformer de 4B sobre la GPU integrada de un SoC arm64 antes de comprometerse con una NPU concreta.
- Evaluación de NPU MediaTek en Dimensity 9300/9400: los ficheros NeuroPilot fragmentados permiten medir el comportamiento de la NPU con cuantización a16w4kv8 o a16w8, siempre que se cuente con el runner específico que exige la model card.
- Investigación sobre cuantización on-device: el repositorio ofrece un conjunto comparable de exportaciones (mismo modelo base, distintos backends y ventanas) útil para estudiar el equilibrio entre tamaño, contexto y backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta pruebas de humo: las cinco variantes XNNPACK generan correctamente "Paris"; las variantes Vulkan y NeuroPilot únicamente han pasado una comprobación estructural al no disponer el autor de runtime de NPU en el host.

## Requisitos de hardware

- VRAM/memoria estimada: 2,66-2,72 GB para XNNPACK (CPU), 3,42-3,61 GB para Vulkan (GPU) y 1,84-2,56 GB para los fragmentos NPU del MT6989, más la tabla de embeddings fp32. El autor estima la viabilidad contra un presupuesto de 5 GB (`fits_phone_budget` en cada `config.json`).
- CPU: cualquier dispositivo arm64 con runtime ExecuTorch 1.5.1.
- GPU: cualquier dispositivo arm64 con soporte Vulkan y runtime ExecuTorch 1.5.1.
- NPU: exclusivamente MediaTek MT6989 (Dimensity 9300) o MT6991 (Dimensity 9400), con el runner NeuroPilot indicado en la model card.
- GPU de servidor (A100, H100, RTX 4090): no aplica; el formato `.pte` está orientado a ejecución en dispositivo, no a despliegue en centros de datos.
- Opciones de despliegue: app openweights para Android o runtime ExecuTorch 1.5.1. No se contemplan vLLM, llama.cpp, Ollama ni TGI, que no consumen ficheros `.pte`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-ExecuTorch | 4B | 2k-32k (fijo por fichero) | ExecuTorch `.pte` | Apache 2.0 | Exportación on-device con backends CPU, GPU y NPU MediaTek |
| Qwen/Qwen3-4B | 4B | No disponible en esta ficha | Safetensors | Apache 2.0 | Modelo original; requiere exportación propia para móvil |
| Alternativas on-device de 3-4B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados de otros repositorios comparables en la información proporcionada |

## Limitaciones y advertencias

- La ventana de contexto está fijada dentro de cada fichero: no se puede ampliar en tiempo de ejecución, y elegir una ventana mayor incrementa el tamaño del fichero y la memoria reservada para la caché KV.
- Solo las variantes XNNPACK han superado una prueba funcional de generación; las de Vulkan y NeuroPilot únicamente han pasado una comprobación estructural, por lo que su corrección en producción no está garantizada por el autor.
- Las variantes NPU están atadas a dos SoC concretos (MT6989 y MT6991) y a un runner específico; no son portables a otros dispositivos.
- El repositorio pesa 97,3 GB por acumular todas las variantes; la descarga completa no es necesaria si solo se usa un backend.
- Riesgo de alucinación y sesgos: propios del modelo base Qwen3-4B; no se documentan en esta exportación.
- Idiomas soportados: no disponibles; conviene verificar el comportamiento multilingüe antes de desplegar en producción.
- Licencia Apache 2.0, que permite uso comercial, pero heredada del modelo base; deben respetarse las condiciones del repositorio Qwen/Qwen3-4B.
- Al ser una cuantización agresiva (8da4w, a16w4kv8), es previsible una degradación de calidad respecto al modelo original; no se han publicado métricas que la cuantifiquen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/experimentalmachines/Qwen3-4B-ExecuTorch
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-4B/blob/main/LICENSE
- App openweights: https://github.com/alpharomercoma/openweights

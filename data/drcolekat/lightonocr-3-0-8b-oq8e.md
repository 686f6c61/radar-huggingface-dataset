# drcolekat/LightOnOCR-3-0.8B-oQ8e

## Resumen

LightOnOCR-3-0.8B-oQ8e es una cuantización en formato MLX del modelo LightOnOCR-3, un modelo de reconocimiento óptico de caracteres (OCR) multimodal de aproximadamente 0,85 mil millones de parámetros construido sobre la arquitectura Qwen3.5. El trabajo de cuantización lo ha publicado el usuario drcolekat mediante la herramienta oQ de oMLX (versión v0.8.6rc1), que aplica cuantización de precisión mixta: la mayoría de los pesos del modelo de lenguaje se almacenan en 8 bits afines con grupos de 64, mientras que la torre de visión se mantiene en BF16.

El modelo resuelve la tarea de extracción de texto a partir de imágenes, combinando un codificador visual con un modelo de lenguaje de tipo transformer. Su interés práctico radica en que, al estar cuantizado para MLX, está pensado para ejecutarse de forma nativa en hardware Apple Silicon (chips M-series), lo que permite desplegar OCR de calidad en portátiles y equipos de sobremesa de Apple sin necesidad de GPUs dedicadas.

La información disponible sobre el modelo base es limitada: la model card del autor solo documenta el proceso de cuantización y el desglose de bits, sin detallar datos de entrenamiento, idiomas soportados, licencia ni resultados de benchmarks. El checkpoint ocupa aproximadamente 1 GB en disco, con un promedio efectivo de 9,389 bits por peso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5) con torre de visión y modelo de lenguaje |
| Parámetros totales | 852.985.920 (0,853B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8 bits afines con grupo de 64 (88,149% de los pesos) y BF16 (11,851%) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | MLX safetensors (repo de 1,0 GB; checkpoint de 0,932 GiB) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Qwen3.5, un transformer que en este caso incorpora una torre de visión (0,101B parámetros, almacenada en BF16) acoplada a un modelo de lenguaje (0,752B parámetros). La cuantización aplicada por oQ es de precisión mixta: los pesos del modelo de lenguaje se comprimen a 8 bits afines con tamaño de grupo 64, mientras que la torre de visión se preserva en BF16 para no degradar la calidad de la extracción visual. El resultado es un promedio efectivo de 9,389 bits por peso sobre el checkpoint completo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas del modelo base más allá de lo que implica la familia Qwen3.5. La model card del autor se limita a describir el proceso de cuantización y el desglose de almacenamiento, e indica que el modelo fue recuantizado con oMLX v0.8.6rc1 el 2026-12-12.

## Capacidades

- Reconocimiento óptico de caracteres (OCR): extracción de texto a partir de imágenes, que es la función principal del modelo.
- Procesamiento multimodal: combina entrada visual (torre de visión) con generación de texto (modelo de lenguaje).
- Generación de texto condicionada a imagen: el modelo de lenguaje produce la transcripción a partir de las representaciones visuales.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, audio, etc.): no disponible en la información proporcionada.

## Casos de uso

- Digitalización de documentos escaneados: el modelo puede transcribir facturas, contratos y formularios en papel a texto editable, aprovechando su torre de visión en BF16 para mantener la fidelidad en la extracción de caracteres.
- Extracción de texto en aplicaciones de escritorio para macOS: al estar cuantizado en MLX, puede integrarse en apps nativas de Apple Silicon que necesiten OCR local sin conexión a la nube.
- Procesamiento por lotes en equipos de sobremesa Apple: con un checkpoint de menos de 1 GB, es viable ejecutar la transcripción de grandes volúmenes de imágenes en un Mac con memoria unificada, sin GPU dedicada.
- Automatización de archivo y gestión documental: digitalización de expedientes y su indexación posterior, usando el modelo como primer paso de un pipeline de extracción de texto.
- Accesibilidad: conversión de imágenes con texto (capturas, carteles, documentos fotografiados) a texto legible por lectores de pantalla, ejecutándose localmente en el dispositivo.
- Prototipado e investigación en OCR: al ser un checkpoint pequeño y cuantizado, sirve para experimentar con pipelines de OCR multimodal en entornos MLX antes de escalar a modelos mayores.
- Preprocesamiento para RAG sobre documentos físicos: extracción de texto de imágenes escaneadas para alimentar un sistema de recuperación aumentada, manteniendo el procesamiento en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 0,932 GiB; en la práctica se necesita algo más de memoria para activaciones y caché, por lo que un presupuesto de 2-4 GB de memoria unificada es razonable, aunque no se dispone de cifras oficiales.
- GPU recomendadas: al ser un formato MLX, está diseñado para chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No está pensado para GPUs NVIDIA o AMD.
- ¿Cabe en GPU de consumo? Sí, en cualquier Mac con Apple Silicon; el tamaño del checkpoint (menos de 1 GB) lo hace viable incluso en equipos con 8 GB de memoria unificada.
- Opciones de despliegue: MLX (librería nativa de Apple) y el ecosistema oMLX/oQ del que proviene la cuantización. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LightOnOCR-3-0.8B-oQ8e | 0,853B | No disponible | MLX (8-bit mixto + BF16) | No disponible | Hugging Face (drcolekat) |
| LightOnOCR-3-0.8B (base) | ~0,85B | No disponible | Safetensors | No disponible | No disponible en la información |
| Alternativas OCR de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni del proceso de cuantización.
- Riesgo de alucinación: no evaluado en la información disponible; en tareas OCR, la cuantización a 8 bits puede introducir errores en caracteres ambiguos o texto de baja calidad.
- Limitaciones de contexto e idioma: no disponibles; se desconoce la ventana de contexto y los idiomas soportados.
- Restricciones de licencia: la licencia no está indicada, por lo que no se puede confirmar si el uso comercial está permitido; es necesario contactar con el autor o consultar el modelo base antes de usarlo en producción.
- El modelo está atado al ecosistema MLX y Apple Silicon; no es desplegable en infraestructura NVIDIA estándar sin reconversión.
- La cuantización mixta preserva la torre de visión en BF16, pero los pesos del modelo de lenguaje en 8 bits pueden degradar ligeramente la precisión de la transcripción frente al modelo original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor es un particular; no hay garantía de mantenimiento ni soporte.
- La model card indica que el modelo fue recuantizado el 2026-12-12 y recomienda volver a descargarlo si se tenía una copia anterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drcolekat/LightOnOCR-3-0.8B-oQ8e
- Herramienta oQ / oMLX: https://github.com/jundot/omlx

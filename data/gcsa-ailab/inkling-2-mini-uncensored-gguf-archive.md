# GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Archive

## Resumen

Inkling-2-Mini-Uncensored-GGUF-Archive es un archivo comunitario de cuantizaciones GGUF del modelo Thinking Machines Inkling-2-Mini, un modelo de lenguaje y visión (image-text-to-text) de arquitectura MoE dispersa con 26,4 mil millones de parámetros totales. El modelo base lo desarrolla Thinking Machines y está orientado a conversación multilingüe, asistencia de programación, respuestas basadas en recuperación y uso de herramientas. Esta variante, publicada por GCSA-AiLab el 25 de noviembre de 2026, elimina los filtros de seguridad del modelo original (etiquetada como "uncensored") y ofrece tres cuantizaciones para llama.cpp: Q4_K_M, Q6_K y Q8_0.

El interés principal de la ficha radica en su arquitectura poco habitual: de los 24 capas decodificadoras del modelo, las 12 centrales se ejecutan tres veces con pesos compartidos, lo que da 48 aplicaciones de capa por token y una computación efectiva de 5,4 mil millones de parámetros, con solo 3,4 mil millones activados. A ello se suma una ventana de contexto de hasta 1.048.576 tokens (1M), inusual para un modelo de este tamaño.

Al ser un derivado comunitario, la ficha debe leerse como referencia tanto del modelo base como de la variante GGUF. Las advertencias del autor sobre la reducción de filtros de seguridad son relevantes para cualquier evaluación en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE disperso (transformer decodificador) con 24 capas decodificadoras, de las cuales las 12 centrales se ejecutan tres veces con pesos compartidos (48 aplicaciones de capa por token); atención local y global; procesamiento conjunto de imagen y texto |
| Parámetros totales | 26,4B (26.070.385.152 según metadatos del Hub; el modelo base indica 26,4B) |
| Parámetros activos | 3,4B por token, equivalentes a 5,4B contando las pasadas repetidas; enrutamiento a 8 de 128 expertos por capa |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) |
| Tipos de cuantización | GGUF Q4_K_M (16,875 GiB), Q6_K (22,474 GiB), Q8_0 (26,507 GiB); proyector de visión BF16 separado (mmproj) |
| Idiomas soportados | no disponible (el modelo base se describe como multilingüe, sin lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors (no disponible el detalle exacto) |

## Arquitectura y entrenamiento

El modelo base, thinkingmachines/Inkling-2-Mini, es un transformer de tipo decodificador con mezcla de expertos dispersa (MoE). Emplea 24 capas decodificadoras; las 12 capas centrales comparten pesos y se aplican tres veces por token, de modo que cada token atraviesa 48 capas efectivas. El enrutamiento selecciona 8 expertos de 128 por capa. La atención combina mecanismos locales y globales para procesar texto e imágenes de forma conjunta. Según la model card del archivo, el modelo está destinado a chat multilingüe, asistencia de código, respuestas basadas en recuperación y llamadas a herramientas.

La variante de GCSA-AiLab es un derivado comunitario de cuantización y "abliteración" (eliminación de filtros de seguridad), por lo que no se debe asumir que conserva la alineación del modelo original. El archivo menciona "abliterix" en las etiquetas, algo que refuerza esta idea; no hay más detalle sobre el procedimiento. No se dispone de información sobre el conjunto de datos de entrenamiento, número de tokens, composición del dataset ni sobre el uso de RLHF o DPO en el modelo base en la información proporcionada. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal. Para las imágenes, el uso requiere un runtime compatible con el modelo y el archivo mmproj BF16 correspondiente al repositorio GGUF seleccionado.

## Capacidades

- Generación de texto conversacional multi-turno y respuesta a prompts generales.
- Procesamiento multimodal: entrada de imagen y texto, salida de texto.
- Razonamiento y asistencia de código (el modelo base se describe para programación).
- Respuestas basadas en recuperación (información recuperada como contexto).
- Uso de herramientas y llamadas a funciones (tool calling), incluidas las emitidas como código.
- Soporte multilingüe (según la descripción del modelo base; no hay lista de idiomas confirmada).
- Capacidad de contexto largo, hasta 1M de tokens, útil para documentos y conceptos amplios.

## Casos de uso

- Asistencia de código en entornos de desarrollo: el modelo puede generar y explicar código y emitir llamadas a herramientas, integrándose en flujos de revisión o script de automatización.
- Análisis de imágenes en investigación: con el mmproj BF16 se pueden pasar imágenes y preguntas para describirlas o extraer información, útil en pruebas de concepto controladas.
- Preguntas sobre documentación extensa: la ventana de 1M tokens permite pasar documentos muy largos, útil para recuperación y resumen en entornos con acceso a grandes corpus.
- Chat experimental multilingüe: evaluación de conversaciones en varios idiomas en laboratorio, sin fines de producción debido a los riesgos de contenido.
- Prototipado de agentes con uso de herramientas: las llamadas a funciones del modelo pueden probarse en entornos cerrados para validar cadenas de pasos.
- Respuestas con contexto de recuperación: combinar el modelo con un índice local para preguntas y respuestas en dominios restringidos, con revisión humana de salida.
- Investigación sobre seguridad de modelos abliterados: estudiar cómo cambia el comportamiento al eliminar filtros, en entornos aislados y con monitorización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el tamaño de los pesos GGUF es de 16,875 GiB (Q4_K_M), 22,474 GiB (Q6_K) y 26,507 GiB (Q8_0); sumar el proyector de visión BF16 y la memoria de la ventana KV, que con contexto de 1M tokens puede ser muy elevada y en la práctica limitar el contexto según la GPU.
- GPU recomendadas: no se especifican en la información; por tamaño, una RTX 4090 de 24 GB puede alojar Q4_K_M con margen limitado, y configuraciones de 32 GB o más (A6000, A100 40 GB) o H100 permiten Q6_K/Q8_0 y contexto más largo. Es una inferencia de esta ficha, no un dato oficial.
- Cabe en consumer GPU: Q4_K_M (16,875 GiB) entra en GPU de 24 GB, como RTX 3090/4090, siempre que se reserve memoria para el contexto y el proyector de visión; Q6_K y Q8_0 no caben en 24 GB.
- Opciones de despliegue: llama.cpp (el archivo está preparado para ello); require runtime compatible con este modelo base y con el proyector de visión para imágenes. El repositorio no detalla si funciona en vLLM, Ollama o TGI; no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini (base) | 26,4B totales, 3,4B activos | 1M | no hay benchmarks en la información | Apache-2.0 | Hugging Face |
| Inkling-2-Mini-Uncensored-GGUF-Archive (esta ficha) | 26,4B totales, 3,4B activos | 1M | no hay benchmarks en la información | Apache-2.0 | Hugging Face (GGUF) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos concretos de modelos comparables en la información proporcionada más allá del propio modelo base; no se pueden presentar números fiables.

## Limitaciones y advertencias

- El autor advierte de que los filtros de seguridad se han reducido significativamente, lo que puede generar contenido sensible, controvertido o inapropiado.
- No es adecuado para público general, menores ni aplicaciones que exijan alta seguridad, según la propia model card.
- Recomendado para investigación, pruebas o entornos controlados, evitando producción o aplicaciones públicas comerciales sin revisión.
- No hay garantías de seguridad por defecto y el autor no asume responsabilidad por consecuencias del uso.
- Riesgo de alucinación no cuantificado en la información, pero debe asumirse en un modelo de este tipo sin benchmarks publicados.
- Idiomas exactos no disponibles; no consta lista de idiomas soportados.
- El uso de imagen requiere el mmproj BF16 y un runtime compatible; un archivo no emparejado puede fallar.
- El contexto de 1M tokens es nominal; la memoria necesaria puede hacer inviable esa ventana en hardware consumer.
- La eliminación de filtros puede cambiar el comportamiento del modelo base; no debe asumirse equivalencia con Inkling-2-Mini original.

## Enlaces

- Repositorio: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Archive
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Configuración oficial del modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/config.json
- Cuantización Q4_K_M: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q4_K_M
- Cuantización Q6_K: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q6_K
- Cuantización Q8_0: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Q8_0
- Archivos del repositorio: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Archive/tree/main
- README en inglés: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Archive/blob/main/README.en.md
- README en chino simplificado: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Archive/blob/main/README.zh-CN.md
- README en chino tradicional: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Archive/blob/main/README.zh-Hant.md
- Guía en japonés: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Archive/blob/main/docs/ja.md
- Guía en coreano: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Archive/blob/main/docs/ko.md
- Guía en francés: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Archive/blob/main/docs/fr.md
- Guía en portugués: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-GGUF-Archive/blob/main/docs/pt.md
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/

# GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX

## Resumen

LFM3-VL-2B-Uncensored-MLX es una versión derivada de la comunidad del modelo multimodal LiquidAI/LFM3-VL-2B, desarrollada por GCSA-AiLab. Se trata de un modelo de imagen-a-texto (image-text-to-text) de aproximadamente 1.918 millones de parámetros, pensado para despliegue en el borde (edge) y empaquetado en formato MLX para su ejecución en hardware de Apple. La modificación principal consiste en la aplicación de la técnica Abliterix sobre las proyecciones de atención, un procedimiento orientado a reducir el comportamiento de rechazo del modelo base.

El modelo base, LFM3-VL-2B, pertenece a la familia Liquid Foundation Models de LiquidAI y combina entrada de imagen y texto. Esta versión comunitaria conserva la arquitectura y el pipeline del original, pero altera ciertos componentes de atención para modificar la conducta de rechazo ante determinadas peticiones. El autor advierte explícitamente de que estos cambios pueden afectar al comportamiento de rechazo y a las salvaguardas del modelo.

Es relevante para desarrolladores que necesiten un modelo visual compacto ejecutable en Mac con Apple Silicon mediante MLX, con soporte bilingüe inglés-chino y con un comportamiento de filtrado reducido. La ficha se limita a los datos publicados; muchos parámetros técnicos del modelo base no están detallados en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm3_vl (familia Liquid Foundation Models, multimodal imagen-texto) |
| Parametros totales | 1.918.181.888 (≈1,92 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (según tag del repo); otras cuantizaciones no disponibles |
| Idiomas soportados | en, zh |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | safetensors; variante MLX (4-bit) |

## Arquitectura y entrenamiento

El modelo se basa en LFM3-VL-2B de LiquidAI, un modelo de la familia Liquid Foundation Models con capacidad de procesar entradas de imagen y texto y generar texto. La información disponible no detalla la arquitectura interna exacta (si es transformer puro, híbrido u otra variante de la familia LFM), ni el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Estos datos deben consultarse en la model card del modelo base.

La modificación introducida por GCSA-AiLab es la aplicación de Abliterix sobre las proyecciones de atención. Esta técnica busca atenuar la dirección de rechazo en el espacio de activaciones, alterando las proyecciones de atención para reducir la probabilidad de respuestas de negativa. El autor no documenta en la información proporcionada el detalle del procedimiento, el número de capas afectadas ni el impacto cuantificado sobre el rendimiento. El empaquetado en formato MLX y la cuantización a 4 bits están orientados a la inferencia en hardware Apple.

## Capacidades

- Generación de texto a partir de entradas de imagen y texto (image-text-to-text).
- Comprensión de imágenes y descripción de contenido visual.
- Conversación multi-turno (tag conversational).
- Soporte bilingüe inglés y chino.
- Ejecución en hardware Apple mediante MLX.
- Comportamiento de rechazo reducido respecto al modelo base (efecto de Abliterix).
- Soporte de tool calling / function calling: no disponible en la información.
- Modo de razonamiento extendido (thinking): no disponible en la información.
- Capacidades de audio: no disponible.

## Casos de uso

- Descripción y etiquetado de imágenes en local: el modelo puede procesar imágenes y generar descripciones textuales ejecutándose en un Mac con Apple Silicon, sin depender de servicios en la nube, gracias al empaquetado MLX.
- Asistencia visual en aplicaciones de escritorio para macOS: integración en herramientas nativas que necesiten interpretar capturas de pantalla o imágenes del usuario y responder en inglés o chino.
- Prototipado rápido de pipelines multimodal en el borde: al ser un modelo de ~1,9 mil millones de parámetros cuantizado a 4 bits, permite iterar en equipos de desarrollo sin GPU dedicada.
- Extracción de información de documentos escaneados o fotografías: lectura de texto e interpretación de contenido visual en flujos de digitalización sobre hardware de consumo.
- Investigación sobre alineación y filtrado: el efecto de Abliterix sobre las proyecciones de atención lo convierte en un objeto de estudio para analizar cómo se modifica el comportamiento de rechazo en modelos multimodales pequeños.
- Aplicaciones conversacionales bilingües inglés-chino con soporte de imagen: atención al usuario en entornos donde se requiere alternar entre ambos idiomas y adjuntar imágenes, ejecutándose localmente por motivos de privacidad.
- Evaluación comparativa de derivados comunitarios: útil para medir diferencias de comportamiento frente al modelo base LiquidAI/LFM3-VL-2B en tareas visuales controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~1,9 mil millones de parámetros en 4 bits, el peso de los parámetros ronda los 1 GB; el consumo real depende del contexto y de los buffers de atención, no detallados en la información.
- Hardware objetivo: Apple Silicon (MLX); el formato no está pensado para GPU NVIDIA de forma nativa.
- GPU recomendadas: no disponible para CUDA; en el ecosistema Apple, cualquier chip de la serie M con memoria unificada suficiente.
- ¿Cabe en GPU de consumo? En el ecosistema Apple, sí, dado el tamaño reducido del modelo; para GPU NVIDIA se requeriría conversión a otro formato, no documentada.
- Opciones de despliegue: MLX (formato nativo del repo); vLLM, llama.cpp, Ollama o TGI no están indicados en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| LFM3-VL-2B-Uncensored-MLX (este) | ≈1,92 mil M | no disponible | en, zh | lfm1.0 | safetensors / MLX 4-bit |
| LiquidAI/LFM3-VL-2B (base) | ≈1,92 mil M | no disponible | en, zh | lfm1.0 | safetensors |
| Otras alternativas multimodales pequeñas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento comparado con otros modelos, por lo que la comparativa se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- La modificación Abliterix puede alterar el comportamiento de rechazo y debilitar las salvaguardas del modelo base; el autor recomienda validar el formato exacto en la tarea concreta antes de su uso.
- Riesgo de alucinación inherente a los modelos de lenguaje pequeños; no hay evaluación publicada que lo cuantifique.
- Sesgos conocidos: no documentados en la información disponible; al derivar de un modelo base, hereda los sesgos de este.
- Limitaciones de idioma: solo inglés y chino; no se garantiza un rendimiento adecuado en castellano.
- Restricciones de licencia: LFM Open License v1.0 (lfm1.0); es necesario revisar sus términos para uso comercial, ya que la licencia se etiqueta como "other" y puede imponer condiciones específicas.
- El formato MLX limita el despliegue a hardware Apple; no es directamente portable a CUDA sin conversión.
- La longitud de contexto no está documentada, lo que dificulta planificar cargas de trabajo con entradas largas.
- El repo tiene pocas descargas (92) y ningún "like", lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX/blob/main/README_zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX/blob/main/README_zh-Hant.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX/blob/main/docs/pt.md
- Notas técnicas (inglés): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX/blob/main/docs/technical-en.md
- Notas técnicas (chino): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX/blob/main/docs/technical-zh-CN.md
- Archivos del repositorio: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX/tree/main
- Licencia LFM Open License v1.0: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX/blob/main/LICENSE

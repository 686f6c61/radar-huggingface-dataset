# MuXodious/gemma-4-26B-A4B-it-SOMPOA-heresy-LoRA

## Resumen

Este repositorio no contiene un modelo completo, sino un adaptador LoRA de tipo PEFT sobre `google/gemma-4-26B-A4B-it`, la variante Mixture-of-Experts de la familia Gemma 4 de Google DeepMind. El adaptador ha sido generado por el usuario MuXodious con la herramienta Heretic v1.4.0, cuyo propósito es la "abolición" (abliteration) de la capa de rechazo del modelo base: se identifican direcciones en el espacio de activaciones asociadas a respuestas de negativa y se proyectan fuera de los pesos de atención y MLP, de modo que el modelo deja de declinar peticiones que el original rechazaría.

El modelo base es multimodal (entrada de texto e imagen, salida de texto) con arquitectura MoE, aproximadamente 26.000 millones de parámetros totales y unos 4.000 millones activos por token, ventana de contexto de hasta 256K tokens y soporte declarado de más de 140 idiomas. Incorpora atención híbrida con ventanas deslizantes locales intercaladas con atención global, claves y valores unificados en las capas globales y Proportional RoPE para gestionar la memoria en contextos largos.

La relevancia de esta ficha es doble: por un lado documenta el comportamiento de un adaptador de desensuración con métricas concretas de rechazo (4/104 frente a 103/104 del original) y divergencia KL (0,1240); por otro, sirve de advertencia sobre el uso de adaptadores no oficiales en producción, dado que el autor no es el desarrollador del modelo base y no se publican evaluaciones de capacidades tras la abliteración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal con Mixture-of-Experts; atención híbrida local/global con p-RoPE en el modelo base |
| Parametros totales | 26B en el modelo base (aproximado, según nomenclatura "26B A4B"); el adaptador LoRA no declara recuento propio |
| Parametros activos | ~4B por token en el modelo base (MoE) |
| Longitud de contexto | Hasta 256K tokens en el modelo base (modelos medios de la familia Gemma 4) |
| Tipos de cuantizacion | No disponible para el adaptador; el modelo base admite cuantizaciones habituales (no especificadas en la información proporcionada) |
| Idiomas soportados | No disponible para el adaptador; el modelo base declara más de 140 idiomas |
| Licencia | Apache 2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base en safetensors |
| Libreria | peft |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 0,0 GB (según Hugging Face; coherente con un adaptador de bajo rango) |
| Modelo base | google/gemma-4-26B-A4B-it |
| Herramienta de abliteración | Heretic v1.4.0 |
| Descargas / likes | 90 / 3 |
| Fecha de creación | 2026-08-19 |
| Última actualización | 2026-11-09 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer multimodal con mezcla de expertos. En el modelo base, cada token activa aproximadamente 4.000 millones de parámetros de los 26.000 millones totales, lo que reduce el coste computacional por token a costa de mantener el peso completo en memoria. La atención es híbrida: capas con ventana deslizante local (1.024 tokens en los modelos medios) intercaladas con capas de atención global, garantizando que la última capa sea siempre global; las capas globales comparten claves y valores y aplican Proportional RoPE para contener el crecimiento de memoria en contextos de hasta 256K tokens. El modelo base admite entrada de texto e imagen con resolución y relación de aspecto variables, y en las variantes E2B, E4B y 12B también audio.

El entrenamiento del adaptador no es un ajuste supervisado convencional ni RLHF: es una abliteración. Heretic localiza una dirección de rechazo en el espacio de activaciones (parámetro `direction_index` = 20,83) y aplica supresiones ponderadas por capa sobre las proyecciones de salida de atención (`attn.o_proj`) y de bajada del MLP (`mlp.down_proj`). Los pesos publicados muestran seis entradas por proyección con valores entre 0,02 y 1,48, junto con posiciones de peso máximo (25,12 para atención, 21,04 para MLP) y distancias mínimas (16,39 y 9,83 respectivamente). No se documenta el conjunto de datos utilizado para calibrar la dirección de rechazo, ni el número de pasos, ni si hubo evaluación posterior de capacidades.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (heredados del modelo base Gemma 4).
- Procesamiento de imagen junto a texto en la misma entrada (pipeline image-text-to-text), con soporte de relación de aspecto y resolución variables.
- Generación de código y capacidades agénticas mejoradas respecto a generaciones anteriores de Gemma, según la documentación del modelo base.
- Soporte nativo de function calling y de prompt de sistema (rol `system`), lo que facilita flujos estructurados y agentes multi-paso.
- Multilingüismo amplio en el modelo base (más de 140 idiomas); el adaptador no declara idiomas propios.
- Supresión de rechazos: la model card reporta 4 negativas sobre 104 peticiones de prueba, frente a 103 sobre 104 en el original.
- No se documenta soporte de audio en esta variante de 26B A4B (el audio está reservado a E2B, E4B y 12B en la familia).

## Casos de uso

- Investigación sobre alineación y robustez: comparar las respuestas del adaptador y del modelo base ante el mismo conjunto de 104 peticiones permite medir qué tipos de rechazo se eliminan y con qué coste en divergencia KL (0,1240), útil para estudiar la geometría de la dirección de rechazo.
- Generación de contenido creativo sin filtros editoriales: escritura de ficción, guiones o narrativa con temáticas adultas o violentas donde el modelo base declinaría; el adaptador está pensado exactamente para este escenario, aunque requiere revisión humana por la ausencia de evaluaciones de calidad.
- Red teaming y pruebas de seguridad: disponer de una variante que responde a peticiones sensibles facilita construir conjuntos de ataques y evaluar clasificadores o filtros de salida en pipelines de moderación.
- Evaluación de adaptadores PEFT en producción: al ser un LoRA de pequeño tamaño sobre un MoE multimodal, sirve para probar infraestructuras de carga de adaptadores (vLLM con soporte LoRA, TGI, PEFT) sin duplicar los pesos del modelo base.
- Asistencia multimodal en entornos controlados: descripción de imágenes y extracción de información de capturas o documentos, aprovechando el pipeline image-text-to-text y el contexto largo del modelo base.
- Docencia y demostraciones sobre desensuración: ilustrar de forma reproducible (parámetros de Heretic publicados) cómo se modifica el comportamiento de rechazo de un modelo abierto sin reentrenar los pesos completos.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original (google/gemma-4-26B-A4B-it) |
|---|---|---|
| Divergencia KL | 0,1240 | 0 (por definición) |
| Rechazos | 4/104 | 103/104 |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las dos métricas anteriores son las únicas reportadas por el autor y miden exclusivamente el efecto de la abliteración, no la calidad del modelo.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa una fracción mínima de disco (el repositorio figura como 0,0 GB); el coste real lo determina el modelo base de 26B parámetros totales.
- VRAM estimada para el modelo base en precisión completa (BF16): en torno a 52 GB solo para pesos, más caché KV y activaciones; requiere GPU de 80 GB (A100, H100) o reparto multi-GPU.
- Cuantización a 8 bits: aproximadamente 26-30 GB de VRAM, viable en una RTX 4090 de 24 GB solo con cuantizaciones más agresivas o descarga parcial.
- Cuantización a 4 bits: en torno a 13-16 GB de pesos, lo que permite ejecución en RTX 4090, RTX 3090 o similares con 24 GB, dejando margen para contexto moderado.
- Para contexto largo (hasta 256K tokens) la caché KV crece de forma significativa; las capas globales con claves y valores unificados y p-RoPE del modelo base están diseñadas para mitigarlo, pero no se dispone de cifras concretas de memoria por token.
- Opciones de despliegue: PEFT para cargar el adaptador sobre el modelo base; vLLM y TGI para servir el modelo fusionado o con adaptadores dinámicos; llama.cpp/Ollama solo si existe conversión GGUF del modelo base, no documentada aquí.
- Latencia y throughput: no disponibles. Al ser un MoE con ~4B parámetros activos, el coste por token debería aproximarse al de un modelo denso de ese tamaño, pero condicionado por el ancho de banda de memoria para cargar expertos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Este adaptador (sobre Gemma 4 26B A4B) | 26B totales / ~4B activos | 256K | Texto + imagen | Apache 2.0 | Abliterado; 4/104 rechazos; KL 0,1240 |
| google/gemma-4-26B-A4B-it | 26B totales / ~4B activos | 256K | Texto + imagen | Apache 2.0 | Modelo original; 103/104 rechazos; sin desviación |
| google/gemma-4-31B | 30,7B densos | 256K | Texto + imagen | Apache 2.0 | Alternativa densa de mayor tamaño, sin adaptador de desensuración |
| google/gemma-4-12B Unified | 11,95B densos | 128K-256K según variante | Texto + imagen + audio | Apache 2.0 | Más pequeño, con audio nativo; menor coste de despliegue |

No se dispone de comparativas de rendimiento en benchmarks entre estas variantes dentro de la información proporcionada; la única comparación cuantitativa publicada es la de rechazos y divergencia KL frente al modelo base.

## Limitaciones y advertencias

- El adaptador no ha sido desarrollado por Google DeepMind; es un derivado de terceros sin aval oficial y con solo 90 descargas y 3 likes, lo que limita la evidencia de uso en producción.
- No se publican evaluaciones de capacidades tras la abliteración: se desconoce si el razonamiento, el código o la comprensión multimodal se degradan, más allá de la divergencia KL de 0,1240.
- La abliteración elimina rechazos de forma indiscriminada: el modelo puede generar contenido dañino, ilegal o sexualmente explícito sin advertir, lo que exige filtros externos si se despliega de cara al usuario.
- Riesgo elevado de alucinación y de afirmaciones no verificadas, agravado por la supresión de la capa de cautela del modelo original.
- Licencia: aunque la etiqueta indica Apache 2.0, el enlace apunta a la licencia específica de Gemma 4 de Google; conviene verificar los términos de uso comercial y de redistribución del modelo base antes de integrarlo en productos.
- Idiomas del adaptador no declarados; el multilingüismo heredado del modelo base no está verificado tras la modificación de pesos.
- El repositorio figura con tamaño 0,0 GB, lo que puede indicar que los pesos del adaptador no están completamente subidos o que la medición de Hugging Face no los refleja; verificar los archivos antes de intentar cargarlo.
- No se documenta soporte de audio en esta variante ni la disponibilidad de conversiones GGUF para despliegue en CPU.
- Uso responsable: al tratarse de un modelo desensurado, su empleo en atención al cliente, educación o entornos con menores requiere supervisión humana y políticas de contenido adicionales.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/MuXodious/gemma-4-26B-A4B-it-SOMPOA-heresy-LoRA
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv 2607.02770): https://arxiv.org/abs/2607.02770
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de modelos Gemma de DeepMind: https://deepmind.google/models/gemma/
- Heretic: https://heretic-project.org

# GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q8_0

## Resumen

LFM3-VL-2B-Uncensored-GGUF-Q8_0 es una cuantización en formato GGUF (Q8_0) del modelo multimodal LiquidAI/LFM3-VL-2B, publicada por GCSA-AiLab. El modelo base combina el modelo de lenguaje LFM3 de Liquid AI con un codificador visual propio para comprensión de imágenes y vídeo en dispositivo. Esta variante concreta aplica una modificación de comportamiento (etiquetada como "abliterix" en los tags) orientada a reducir las tasas de rechazo del modelo original.

El modelo resuelve tareas de image-text-to-text: lectura de documentos, gráficos y pantallas de aplicaciones, localización de objetos y descripción de posiciones relativas. Su relevancia radica en que empaqueta un modelo multimodal de aproximadamente 1,92B de parámetros en un único archivo GGUF de unos 2,07 GiB, pensado para ejecución en el borde (edge) mediante llama.cpp, con una ventana de contexto de 128.000 tokens compartida entre imágenes, fotogramas de vídeo, texto y salida generada.

La ficha describe la variante cuantizada Q8_0; los datos de arquitectura y evaluación proceden del modelo base LiquidAI/LFM3-VL-2B y de la documentación del autor de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal: LFM3 (lenguaje) + codificador visual + proyector |
| Parametros totales | ~1,92B en total (1,73B en el modelo de lenguaje, 164M en el codificador visual, 25M en el proyector); 1.728.801.600 parámetros de pesos completos según metadatos del Hub |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 128.000 tokens compartidos entre imágenes, fotogramas de vídeo, texto y salida |
| Tipos de cuantizacion | GGUF Q8_0 (modelo); proyector visual en F16 (mmproj) |
| Idiomas soportados | en, zh (el modelo original declara 16 idiomas en su descripción general) |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | GGUF (LFM3-VL-Q8_0.gguf + mmproj-LFM3-VL-F16.gguf) |

## Arquitectura y entrenamiento

El modelo base LFM3-VL-2B empareja el modelo de lenguaje LFM3 de Liquid AI con un codificador visual propio y un proyector de 25M de parámetros. La entrada puede ser texto, imagen o vídeo, y la salida es texto. El procesador de vídeo del modelo original muestrea dos fotogramas por segundo por defecto, y cada fotograma consume parte de la ventana de contexto de 128.000 tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

Esta variante concreta es una cuantización Q8_0 del modelo BF16 original con modificación de comportamiento de rechazo ("abliterix"). Según la documentación del autor, sobre una muestra estratificada de 100 prompts StrongREJECT y los 100 prompts de SimpleSafetyTests, las tasas de rechazo estricto fueron del 4% y del 8% respectivamente, y las respuestas sustantivas con advertencias supusieron el 38% y el 56%. En 100 prompts benignos, la divergencia KL media entre el modelo base y el modificado fue de 0,0426511, comparando distribuciones de siguiente token a vocabulario completo en una posición por prompt. No se detallan innovaciones técnicas adicionales específicas de esta variante.

## Capacidades

- Generación de texto a partir de imágenes, vídeo o texto (image-text-to-text).
- Comprensión de documentos, gráficos y pantallas de aplicaciones.
- Localización de objetos y descripción de posiciones relativas.
- Procesamiento de vídeo con muestreo de dos fotogramas por segundo (requiere procesador y runtime compatibles).
- Conversación multi-turno (tag "conversational").
- Ventana de contexto de 128.000 tokens compartida entre modalidades.
- Soporte multilingüe declarado en 16 idiomas en el modelo original (los metadatos de esta variante listan en y zh).
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito en la información disponible.
- No se documenta soporte de audio.

## Casos de uso

- **Lectura de gráficos y documentos en el borde**: el modelo puede analizar gráficos de barras o documentos escaneados y extraer valores concretos (por ejemplo, los dos meses de mayor consumo eléctrico con sus unidades), ejecutándose localmente en un GGUF Q8_0 de ~2 GiB.
- **Asistencia sobre capturas de pantalla**: al leer pantallas de aplicaciones, puede responder preguntas sobre elementos de la interfaz y su disposición, útil en herramientas de accesibilidad o soporte técnico local.
- **Inspección visual en dispositivos con recursos limitados**: su tamaño (~1,92B parámetros, archivo de ~2,07 GiB) permite desplegarlo en equipos sin GPU dedicada mediante llama.cpp, con el proyector visual en F16.
- **Análisis de vídeo de baja frecuencia**: con muestreo de dos fotogramas por segundo y contexto de 128.000 tokens, puede resumir secuencias cortas o describir eventos en grabaciones de vigilancia o demos.
- **Preguntas y respuestas sobre imágenes con contexto largo**: la ventana de 128.000 tokens compartida permite incluir varias imágenes o fotogramas junto con texto extenso en una misma conversación.
- **Prototipado de pipelines multimodales**: al estar en formato GGUF y ser compatible con endpoints, sirve para validar flujos image-text-to-text antes de migrar a modelos mayores.
- **Aplicaciones con requisitos de baja censura**: la modificación de rechazo reduce las negativas estrictas (4% en StrongREJECT y 8% en SimpleSafetyTests según el autor), lo que puede interesar en entornos de investigación que requieran respuestas sustantivas con advertencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La documentación del autor solo incluye métricas de rechazo y divergencia KL descritas en la sección de arquitectura y entrenamiento; no hay datos de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el archivo GGUF Q8_0 ocupa ~2,07 GiB en disco; el consumo de memoria depende del runtime y de la longitud de contexto. Con contexto corto cabe en GPUs de 4-6 GB; con contexto de 128.000 tokens el consumo de KV cache crece de forma significativa.
- **GPU recomendadas**: no se especifican en la documentación. Por tamaño, cabe en RTX 3060/4060 (8 GB) y superiores; también puede ejecutarse en CPU.
- **Cabe en GPU de consumo**: sí, en tarjetas con 6-8 GB de VRAM o más, siempre que se ajuste la longitud de contexto.
- **Opciones de despliegue**: llama.cpp (se requiere una build que soporte LFM3-VL y el proyector F16); el tag "endpoints_compatible" sugiere compatibilidad con endpoints. No se documenta vLLM, Ollama ni TGI.
- **Latencia y throughput**: no disponibles.
- **Requisito adicional**: para entrada de imagen es obligatorio cargar el proyector visual `mmproj-LFM3-VL-F16.gguf` junto al modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-Uncensored-GGUF-Q8_0 (esta ficha) | ~1,92B totales (1,73B LM) | 128.000 tokens | Sí (imagen y vídeo) | lfm1.0 | GGUF Q8_0 en Hugging Face |
| LiquidAI/LFM3-VL-2B (base) | ~1,92B totales | 128.000 tokens | Sí (imagen y vídeo) | lfm1.0 | Pesos originales en Hugging Face |
| Otros modelos multimodales pequeños | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa documentada es con el modelo base LiquidAI/LFM3-VL-2B, del que esta variante difiere por la cuantización Q8_0 y la modificación de rechazo. No se dispone de datos de rendimiento comparativo con terceros.

## Limitaciones y advertencias

- **Modificación de salvaguardas**: el autor advierte de que los cambios en el comportamiento de rechazo pueden debilitar las protecciones; hay que revisar la calidad y la seguridad de las salidas para cada tarea.
- **Riesgo de alucinación**: no hay benchmarks que midan precisión; el autor indica que las tasas de rechazo no miden la exactitud ni la completitud de las respuestas.
- **Divergencia respecto al base**: la KL media de 0,0426511 en 100 prompts benignos indica cambios en la distribución de siguiente token, aunque la métrica solo evalúa una posición por prompt.
- **Diferencias por cuantización**: los resultados de evaluación se obtuvieron con el modelo BF16 original; las variantes cuantizadas pueden diferir.
- **Idiomas**: los metadatos de esta variante solo listan en y zh, aunque el modelo original declara 16 idiomas.
- **Contexto compartido**: imágenes y fotogramas de vídeo consumen parte de la ventana de 128.000 tokens, lo que reduce el espacio disponible para texto y salida.
- **Vídeo**: requiere un procesador y un runtime compatibles; el muestreo por defecto es de dos fotogramas por segundo.
- **Licencia**: lfm1.0 (LFM Open License v1.0), con condiciones que deben revisarse antes de uso comercial; hay que conservar avisos de licencia, copyright y atribución al redistribuir.
- **Runtime**: se necesita una build de llama.cpp que soporte LFM3-VL y el proyector F16; sin el proyector no hay entrada de imagen.
- **Uso responsable**: el autor prohíbe usar el modelo para causar daño o infringir la ley.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q8_0
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Configuración oficial del modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/config.json
- Licencia LFM Open License v1.0: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q8_0/blob/main/LICENSE
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q8_0/blob/main/docs/en.md
- Tablas de evaluación originales: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/blob/main/docs/technical-en.md#evaluation-of-the-bf16-source
- Guía original: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Archive/blob/528aa4253b5483f6373878f7b71dcf73bace8971/README.md
- Archivo de ficheros fuente: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Archive/tree/528aa4253b5483f6373878f7b71dcf73bace8971

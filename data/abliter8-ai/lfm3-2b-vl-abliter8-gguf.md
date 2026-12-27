# abliter8-ai/lfm3-2b-vl-abliter8-gguf

## Resumen
LFM3-VL-2B-Abliter8 (GGUF) es una versión "abliterated" —con la negativa a responder reducida— del modelo de visión y lenguaje LiquidAI/LFM3-VL-2B de Liquid AI, publicada por el usuario abliter8-ai en formato GGUF para su uso con llama.cpp. El modelo base tiene 1,92 mil millones de parámetros (1,73B de backbone de lenguaje, 164M de encoder visual y 25M de proyector) y una ventana de contexto de 128.000 tokens, orientado a comprensión de imagen y vídeo, OCR, grounding visual y uso de herramientas visuales.

La edición abliter8 elimina o atenúa las direcciones de activación responsables de las negativas del modelo original, de modo que el modelo responde con más franqueza ante contenidos que en la versión base podrían provocar rechazo (anatomía adulta, texto sensible en una imagen, material visual controvertido). Es relevante porque ofrece un VLM compacto con capacidades de OCR y ChartQA competitivas en su clase, ejecutable en hardware modesto (incluso en un portátil con Snapdragon X) gracias a las cuantizaciones de 0,98 a 3,23 GiB.

El repositorio GGUF contiene cinco archivos alternativos (Q4_0, Q4_K_M, Q6_K, Q8_0 y BF16) más un archivo de proyección multimodal `mmproj` de 0,35 GiB que debe cargarse conjuntamente cuando se envían imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de visión-lenguaje (VLM) con backbone de lenguaje transformer de 1,73B, encoder visual de 164M y proyector de 25M (detalles completos de la arquitectura base no disponibles) |
| Parametros totales | 1,92B según el autor; 1.728.801.600 pesos completos según metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128.000 tokens (según la model card del modelo base; no recualificada para esta edición) |
| Tipos de cuantizacion | Q4_0, Q4_K_M, Q6_K, Q8_0, BF16 (sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como `license: other`, `license_name: lfm1.0`) |
| Formato de pesos | GGUF (llama.cpp); existe también una versión en MLX publicada aparte |

## Arquitectura y entrenamiento
El modelo base LiquidAI/LFM3-VL-2B combina un backbone de lenguaje preentrenado multimodalmente con un encoder visual y un proyector que lo alinea con el espacio de representaciones del lenguaje. La edición abliter8 aplica una reducción de negativas ("abliteration") sobre el backbone de lenguaje del propio modelo, no sobre el modelo de texto separado de Liquid AI, de modo que conserva el alineamiento visión-lenguaje del modelo original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas como RLHF o DPO. La model card del autor indica que no se han repetido los benchmarks del modelo base sobre esta edición ni se ha recualificado la ventana de contexto a su longitud máxima. El modelo base admite un "modo pensamiento" (thinking) opcional que, según Liquid AI, mejora notablemente los resultados en tareas de documentos y gráficos.

## Capacidades
- Generación de texto a partir de entradas de texto e imagen (pipeline `image-text-to-text`).
- Comprensión de documentos, gráficos, capturas de pantalla y preguntas sobre imágenes.
- OCR y extracción de texto presente en imágenes.
- Grounding visual y uso de herramientas visuales (visual tool use) según la descripción del modelo base.
- Comprensión de vídeo (mencionada en la descripción del modelo base).
- Razonamiento con modo pensamiento (thinking) opcional en el modelo base.
- Capacidad conversacional multi-turno (etiqueta `conversational`).
- Compatible con endpoints del Hub (`endpoints_compatible`).
- Negativa reducida ante contenidos sensibles o controvertidos gracias a la ablación.
- No hay datos disponibles sobre soporte de tool calling ni de function calling.

## Casos de uso
- Extracción de texto de documentos escaneados: el modelo puede procesar imágenes de facturas, formularios o tickets y devolver el texto estructurado, aprovechando sus capacidades de OCR y su contexto de 128.000 tokens.
- Análisis de gráficos y dashboards: con resultados de ChartQA competitivos en su clase (92,7 en el modelo base con pensamiento activado), puede responder preguntas cuantitativas sobre gráficos de barras, líneas o dispersión.
- Asistente de capturas de pantalla para soporte técnico: interpreta capturas de errores o interfaces de usuario y describe la causa o el paso siguiente, ejecutable en portátiles modestos gracias a las cuantizaciones de 1 GiB.
- Aplicaciones en portátil sin GPU dedicada: el repositorio incluye un registro de ejecución con llama.cpp sobre Qualcomm Snapdragon X X1-26-100, por lo que es viable en equipos ARM con memoria unificada.
- Análisis de imágenes con contenido que dispararía negativas en modelos alineados (anatomía, texto sensible, material controvertido): es el caso de uso explícito de la edición abliterated.
- Prototipado rápido de asistentes visuales en local: con llama.cpp y el archivo mmproj de 0,35 GiB se obtiene un pipeline completo de VLM sin servidores externos.
- Moderación o auditoría de contenido visual: el modelo, al no rechazar material sensible, puede utilizarse para clasificar o describir imágenes que otros modelos rechazarían.

## Benchmarks y rendimiento
Los únicos resultados disponibles corresponden al modelo base sin editar (LiquidAI/LFM3-VL-2B) bajo los ajustes de evaluación de Liquid AI. El autor advierte explícitamente que no los ha repetido sobre la edición abliterated ni sobre las cuantizaciones.

| Benchmark | LFM3-VL-2B (base, thinking) | Qwen3.5-2B | Qwen3.5-4B |
|---|---|---|---|
| DocVQA | 96,7 | no disponible | 97,1 |
| ChartQA | 92,7 | no disponible | 85,8 |
| Media de categoría (VLM pequeño) | 71,4 | 64,0 | 73,4 |
| Media de categoría (sin thinking) | 62,1 | no disponible | no disponible |

No se han publicado resultados de benchmarks de la edición abliterated en la información disponible.

## Requisitos de hardware
- VRAM estimada: entre ~1 GiB (Q4_0) y ~3,23 GiB (BF16) para los pesos; añadir ~0,35 GiB para el proyector multimodal y espacio para la caché KV y el estado de contexto, que crecerá con la longitud de contexto utilizada.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4-6 GB de VRAM o en memoria unificada de Apple Silicon/Snapdragon X. Una RTX 3060/4060 o superior ejecuta la versión BF16 sin problemas.
- GPU recomendadas para producción: RTX 4090, RTX A6000, L40S, H100 o A100 — aunque el tamaño no las exige, permiten mayor longitud de contexto y mayor concurrencia.
- Opciones de despliegue: llama.cpp (formato nativo y probado por el autor), Ollama, LM Studio y cualquier servidor compatible con GGUF; existe una versión MLX propia para Apple Silicon.
- Motor registrado por el autor: llama.cpp en Qualcomm Snapdragon X X1-26-100, con una sola ejecución registrada.
- Latencia y throughput: no disponibles; el autor no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | DocVQA (thinking) | ChartQA (thinking) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LFM3-VL-2B-Abliter8 (este) | 1,92B | 128K | no re-evaluado | no re-evaluado | lfm1.0 | GGUF + MLX en el Hub |
| LiquidAI/LFM3-VL-2B (base) | 1,92B | 128K | 96,7 | 92,7 | lfm1.0 | Pesos originales en Hugging Face |
| Qwen3.5-2B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Qwen3.5-4B | no disponible | no disponible | 97,1 | 85,8 | no disponible | no disponible |

La comparación con Qwen3.5 procede de los datos publicados por Liquid AI en la model card del modelo base.

## Limitaciones y advertencias
- La reducción de negativas implica que el modelo puede generar contenido sensible o inapropiado sin filtrar; requiere moderación propia en producción.
- Riesgo de alucinación: es un VLM de ~2B parámetros, con menor fiabilidad de razonamiento comparado con modelos de mayor tamaño; los benchmarks citados son del modelo base sin cuantizar.
- La puntuación de categoría cae de 71,4 a 62,1 cuando el modo pensamiento está desactivado, por lo que se recomienda activarlo para tareas documentales.
- La ventana de 128.000 tokens no ha sido recualificada en esta edición; el comportamiento más allá de ciertas longitudes prácticas de contexto es incierto.
- No se declaran idiomas soportados; el sesgo o comportamiento multilingüe no está verificado.
- Licencia lfm1.0: se imponen condiciones específicas de uso (registro, restricciones a empresas por encima de ciertos ingresos y usos prohibidos). Debe revisarse el texto de la licencia antes de uso comercial.
- El modelo derivado no está revisado por Liquid AI ni tiene soporte oficial; los errores o anomalías introducidos por la ablación no están documentados.
- El autor solo ha registrado una ejecución de prueba (un único dispositivo); no hay validación exhaustiva de calidad de las cinco cuantizaciones.
- El registro de pesos del Hub (1.728.801.600) corresponde al backbone de lenguaje, no a los 1,92B totales que incluyen el encoder visual.

## Enlaces
- Repositorio GGUF: https://huggingface.co/abliter8-ai/lfm3-2b-vl-abliter8-gguf
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Licencia lfm1.0: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/LICENSE
- Versión MLX del mismo modelo: https://huggingface.co/abliter8-ai/lfm3-2b-vl-abliter8-mlx
- Colección LFM3-Abliter8: https://huggingface.co/collections/abliter8-ai/lfm3-abliter8
- Archivos de una revisión concreta: https://huggingface.co/abliter8-ai/lfm3-2b-vl-abliter8-gguf/tree/309df55dc02daf11e9c10e1bc11564e820190176
- Model card del base fijada por Liquid: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/f83d2b0a2296aaa277f394990a9b8b949ddf9691/README.md

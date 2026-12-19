# mogra-ai/Muse-Glimmer-1.5-30B-oQ5e

## Resumen

Muse-Glimmer-1.5-30B-oQ5e es una cuantización de precisión mixta en formato MLX del modelo vision-language Muse-Glimmer-1.5-30B, desarrollado por Meta Superintelligence Labs y publicado en Hugging Face por el usuario mogra-ai. Se trata de un modelo de unos 29,6 mil millones de parámetros (30.647.045.120 según la model card) capaz de procesar entradas de imagen y texto y generar respuestas conversacionales, con una longitud de contexto de aproximadamente 8K tokens evidenciada en las pruebas publicadas.

La relevancia de esta ficha concreta reside en su receta de cuantización: oQ5e, generada con oMLX 0.8.7, que aplica cuantización afín de 5 bits con group_size=64 calibrada mediante matriz de importancia (imatrix), manteniendo 24 módulos sensibles del modelo de lenguaje en 6 u 8 bits (lm_head a 8 bits, embed_tokens y proyecciones de atención seleccionadas a 6 bits) y la torre de visión, el adaptador y la proyección visual en BF16. El resultado es un checkpoint de 23,69 GB (22,07 GiB) en cinco shards safetensors, con una media de 6,18 bits por parámetro, pensado para inferencia local en Macs con Apple Silicon de 36 a 48 GB de memoria unificada.

El objetivo declarado por el autor es ofrecer una alternativa al build oQ6e (unos 27 GB) que reduzca el pico de memoria en aproximadamente 3,5 GB manteniendo respuestas equivalentes en pruebas de humo de texto e imagen. La licencia es Apache 2.0 y el pipeline es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (familia Muse-Glimmer); torre de visión con codificación posicional (i/j) y adaptador/proyección visual; detalles internos de capas no disponibles |
| Parametros totales | 30.647.045.120 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Aproximadamente 8K tokens (probado hasta 8.397 tokens de prompt); máximo oficial no disponible |
| Tipos de cuantizacion | oQ5e: cuantización afín de 5 bits, group_size=64, precisión mixta (lm_head a 8 bits, embed_tokens y proyecciones de atención seleccionadas a 6 bits); media de 6,18 bits por parámetro; visión en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards, 23.692.232.289 bytes), librería mlx |

## Arquitectura y entrenamiento

La información disponible describe un modelo vision-language de Meta Superintelligence Labs con una torre de visión, un adaptador de visión y una proyección de visión, más un modelo de lenguaje de unos 29,6B parámetros. La torre de visión emplea codificación posicional de posición de imagen (i/j), controlada por el parámetro de configuración `vision_config.use_ij_pos_encoding: true`, lo que exige versiones de mlx-vlm que soporten dicha opción. No se dispone de detalles sobre el número de capas, dimensión oculta, mecanismo de atención (estándar, lineal o híbrido) ni sobre el proceso de entrenamiento del modelo base.

Respecto a la cuantización, la model card detalla que se usó oMLX 0.8.7 con la receta oQ5e: cuantización afín con group_size=64 y bits base 5, calibrada con una matriz de importancia recogida sobre el conjunto `oqe_code_multilingual` (128 muestras de 512 tokens, 416 entradas de imatrix, documentadas en `oq_imatrix_report.json`). Se elevaron a mayor precisión 24 módulos del modelo de lenguaje, y las normas y otros pesos no lineales se mantuvieron en BF16. El checkpoint contiene 2.272 claves de tensor en `model.safetensors.index.json`. No se mencionan técnicas como RLHF, DPO ni decodificación especulativa en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat y parámetro `reasoning_effort` (probado con `reasoning_effort="low"`).
- Comprensión de imágenes y texto (image-text-to-text): lectura de texto en imágenes (OCR básico) y descripción de formas y colores.
- Generación de salida estructurada: en la prueba publicada devolvió JSON válido con las claves solicitadas.
- Razonamiento de sentido común en preguntas cortas (explicación de por qué el cielo es azul).
- Capacidad multilingüe: no disponible (no se documentan idiomas soportados; el conjunto de calibración se denomina `oqe_code_multilingual`, pero no se especifica el comportamiento multilingüe del modelo).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento: la plantilla de chat acepta `reasoning_effort`, lo que sugiere un modo de razonamiento configurable, aunque no se detallan sus niveles ni su comportamiento.
- Otras capacidades (audio, vídeo): no disponible.

## Casos de uso

- Asistente local de visión en Mac Apple Silicon: el modelo cabe en Macs de 36 a 48 GB de memoria unificada con un pico de 24,16 GB en texto y 24,75 GB con imagen, lo que permite ejecutar un VLM de 30B en local sin GPU dedicada.
- Descripción y análisis de imágenes en flujos de accesibilidad: el modelo lee texto y describe formas y colores en una imagen, por lo que puede generar descripciones alternativas para contenidos visuales en herramientas de escritorio.
- Extracción de texto de capturas y documentos sencillos: en la prueba de humo leyó correctamente el texto "HELLO MLX 42" de un lienzo sintético, lo que lo hace apto para OCR ligero en pipelines locales.
- Generación de JSON para integración con APIs: la prueba publicada devolvió JSON válido con claves predefinidas, útil para extraer campos estructurados de consultas en aplicaciones locales.
- Chat conversacional de contexto medio: con unos 8K tokens de contexto y un pico de 25,34 GB (FP16 KV) o 26,12 GB (KV de 8 bits), puede gestionar conversaciones multi-turno con historial moderado en local.
- Prototipado e investigación de cuantizaciones MLX: el checkpoint incluye el informe de imatrix y detalles de la receta oQ5e, lo que lo convierte en referencia para estudiar el impacto de la precisión mixta en modelos vision-language.
- Evaluación comparativa de cuantizaciones: al existir un build oQ6e del mismo modelo base, sirve para comparar calidad y memoria entre recetas en pruebas de humo reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye mediciones de rendimiento en inferencia local sobre un Apple M4 Max (Mac16,6) con 48 GB de memoria unificada, macOS 26.6.2, mlx-vlm 0.8.5 (commit fe418e09) y mlx 0.33.0, con decodificación greedy (`temperature=0.0`):

| Prueba | Tokens de prompt | Tokens generados | Prompt tok/s | Generación tok/s | Memoria pico |
|---|---|---|---|---|---|
| Texto | 167 | 127 | 175,0 | 19,7 | 24,16 GB |
| Imagen + texto | 912 | 142 | 140,6 | 19,2 | 24,75 GB |
| ~4K contexto, KV FP16 | 4293 | 32 | 166,5 | 19,0 | 25,23 GB |
| ~4K contexto, KV 8 bits | 4293 | 32 | 162,0 | 18,8 | 25,23 GB |
| ~8K contexto, KV FP16 | 8397 | 32 | 65,3 | 3,4 | 25,34 GB |
| ~8K contexto, KV 8 bits | 8397 | 32 | 70,8 | 6,6 | 26,12 GB |

Como referencia, el mismo equipo midió el build oQ6e con 27,64 GB de pico en texto y 28,23 GB en imagen+texto. El autor advierte de que son mediciones de una sola ejecución y que, en repeticiones posteriores con el escritorio ocupado, la generación bajó a unos 5-7 tok/s.

## Requisitos de hardware

- VRAM/memoria unificada estimada: pico de 24,16 GB en texto y 24,75 GB con imagen según las mediciones del autor; hasta 26,12 GB con contexto de ~8K y KV en 8 bits. El tamaño del repo es de 23,7 GB.
- GPU recomendadas: Apple Silicon con memoria unificada de 36 a 48 GB (el autor cita un M4 Max de 48 GB); no se documentan requisitos para GPU NVIDIA.
- Cabe en GPU de consumo: el checkpoint está en formato MLX y la model card solo documenta ejecución en Apple Silicon; no hay datos de ejecución en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: mlx-vlm (se requiere un build con soporte de codificación posicional i/j, por ejemplo el commit fe418e09cfbade5e3629ef0c4b3961571c6c8ebf de Neywa-Labs/mlx-vlm) y oMLX 0.8.7 (aunque el mlx-vlm 0.8.1 incluido en oMLX 0.8.7 no expone la opción de codificación i/j). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 19,7 tok/s en generación de texto y 19,2 tok/s con imagen a contexto corto; 3,4 tok/s (KV FP16) y 6,6 tok/s (KV 8 bits) a ~8K de contexto; prompt a 175 tok/s en texto y 140,6 tok/s con imagen, todo en M4 Max de 48 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mogra-ai/Muse-Glimmer-1.5-30B-oQ5e | 30,65B | ~8K probado | oQ5e, 6,18 bpw, 23,69 GB | Apache 2.0 | Hugging Face (MLX) |
| meta-models/Muse-Glimmer-1.5-30B (base) | ~29,6B | no disponible | Pesos sin cuantizar (no disponible) | Apache 2.0 (según el derivado) | Hugging Face |
| Build oQ6e de Muse-Glimmer-1.5-30B | ~29,6B | ~8K probado | oQ6e, ~27 GB | Apache 2.0 | Citado en la model card, sin enlace |

No se dispone de información sobre otros modelos comparables de la misma categoría (vision-language de ~30B) en la documentación proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- La cuantización no es una réplica numérica exacta del build oQ6e: en la prueba de JSON, oQ5e devolvió `population_millions: 9.7` para Tokio frente a `14.0` en oQ6e, ambos válidos como JSON pero con cifras distintas.
- Riesgo de alucinación en datos factuales: la discrepancia anterior en un dato numérico ilustra que las respuestas pueden contener cifras incorrectas.
- Las mediciones de rendimiento son de una sola ejecución y el propio autor reporta caídas a 5-7 tok/s bajo carga del sistema; el throughput a ~8K de contexto cae a 3,4-6,6 tok/s.
- La longitud máxima de contexto oficial no está documentada; las pruebas solo cubren hasta ~8.397 tokens de prompt.
- Idiomas soportados no disponibles; no hay garantía documentada de comportamiento multilingüe.
- Requiere una versión de mlx-vlm que soporte la codificación posicional i/j (`vision_config.use_ij_pos_encoding: true`); el mlx-vlm 0.8.1 incluido en oMLX 0.8.7 no expone esa opción, lo que puede impedir el uso de imagen sin actualizar la librería.
- El checkpoint está orientado a Apple Silicon (MLX); no hay documentación de despliegue en CUDA ni en otros runtimes.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base meta-models/Muse-Glimmer-1.5-30B, cuya model card no está incluida en la información disponible.
- El recuento de parámetros de la plataforma está marcado como no verificado; el dato de 30.647.045.120 procede de la model card del autor.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mogra-ai/Muse-Glimmer-1.5-30B-oQ5e
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Informe de imatrix: https://huggingface.co/mogra-ai/Muse-Glimmer-1.5-30B-oQ5e/blob/main/oq_imatrix_report.json
- MLX: https://github.com/ml-explore/mlx
- mlx-vlm (commit con soporte de codificación i/j): https://github.com/Neywa-Labs/mlx-vlm/commit/fe418e09cfbade5e3629ef0c4b3961571c6c8ebf
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm

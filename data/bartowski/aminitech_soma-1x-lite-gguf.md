# bartowski/AminiTech_Soma-1X-lite-GGUF

## Resumen

Soma-1X-lite es un modelo de visión-lenguaje (VLM) especializado en el análisis de documentos, desarrollado originalmente por AminiTech y publicado en formato GGUF por bartowski. Está afinado a partir de Qwen3.5-2B y su propósito es convertir páginas escaneadas o fotografiadas, formularios, tablas y texto manuscrito en texto estructurado, con bloques etiquetados, cajas delimitadoras (bounding boxes) y orden de lectura. Incluye soporte explícito para varias lenguas africanas, lo que lo distingue de la mayoría de VLMs orientados a documentos.

El modelo tiene 1.881.825.088 parámetros (aproximadamente 2B, según la model card del checkpoint original) y se distribuye bajo licencia Apache 2.0. La versión aquí descrita es la cuantización GGUF realizada con llama.cpp (release b12600) e imatrix, pensada para ejecución local eficiente. El repositorio ocupa 30,8 GB e incluye múltiples niveles de cuantización desde bf16 hasta IQ4_XS.

Es relevante ahora porque cubre un nicho poco atendido: el parseo de documentos con OCR, análisis de layout y reconocimiento de tablas en un modelo pequeño que cabe en hardware de consumo, con soporte multilingüe que incluye sw, yo, ha, wo, ln, xh, af, rw, ny y sg además de inglés, francés y español.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (VLM) basada en Qwen3.5-2B; transformer multimodal con proyector mmproj |
| Parametros totales | 1.881.825.088 (aprox. 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M, IQ4_NL, Q4_0, IQ4_XS |
| Idiomas soportados | en, fr, es, sw, yo, ha, wo, ln, xh, af, rw, ny, sg |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el checkpoint original) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer multimodal, y se ha afinado específicamente para tareas de parseo de documentos. La arquitectura incluye un componente de visión que se distribuye como archivo mmproj separado en el ecosistema GGUF, necesario para procesar imágenes. El modelo original es un checkpoint de aproximadamente 2B parámetros; la model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

Entre las características técnicas destacables, la model card indica que no usa decodificación especulativa y que las cuantizaciones se generaron con imatrix, lo que mejora la calidad de los cuantizados de baja precisión. El formato de prompt sigue el esquema de chat de Qwen con etiquetas de rol im_start/im_end y soporte de etiquetas think para razonamiento, además de un formato específico para definición y llamada de herramientas.

## Capacidades

- Parseo de documentos: convierte páginas escaneadas o fotografiadas en texto estructurado con bloques etiquetados, cajas delimitadoras y orden de lectura.
- OCR y reconocimiento de texto manuscrito.
- Análisis de layout de página (layout-analysis).
- Reconocimiento de tablas (table-recognition).
- Comprensión de imagen y texto conjuntamente (image-text-to-text).
- Soporte de tool calling / function calling mediante formato XML específico.
- Conversación multi-turno (tag conversational).
- Capacidades multilingües en 13 idiomas, con énfasis en lenguas africanas.
- Modo de razonamiento mediante etiquetas think.

## Casos de uso

- Digitalización de archivos históricos y administrativos: el modelo puede procesar páginas escaneadas y devolver texto estructurado con orden de lectura, adecuado para pipelines de digitalización masiva donde se necesita preservar la estructura del documento.
- Extracción de datos de formularios: convierte formularios fotografiados en campos etiquetados, útil en procesos de back-office y digitalización de solicitudes.
- Procesamiento de tablas en informes: reconoce tablas y las transforma en representaciones estructuradas, aplicable a la extracción de datos financieros o científicos de documentos PDF convertidos a imagen.
- Reconocimiento de manuscritos: transcribe texto manuscrito, útil para digitalizar notas, cartas o registros manuales.
- Procesamiento de documentos multilingües en África: su soporte de sw, yo, ha, wo, ln, xh, af, rw, ny y sg lo hace adecuado para digitalizar documentación en estas lenguas, un nicho poco cubierto por otros VLMs.
- Automatización de atención al cliente con documentos: integrado como herramienta de function calling, puede extraer información de imágenes enviadas por usuarios en un flujo conversacional.
- Ejecución local en entornos con recursos limitados: al caber en cuantizaciones de ~1,2 GB, permite desplegar OCR y parseo de documentos en equipos sin GPU dedicada o en el borde (edge).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~1,2 GB en Q4_K_M hasta ~3,8 GB en bf16, más el archivo mmproj para el componente de visión.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también funciona en CPU.
- Cabe en GPU consumer: sí, en todas las cuantizaciones, incluidas GPUs de gama baja con 4-8 GB de VRAM.
- Opciones de despliegue: llama.cpp (versión b12600 o superior), Ollama, y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia estándar.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Soma-1X-lite (este) | ~2B | no disponible | Parseo de documentos, OCR, lenguas africanas | Apache 2.0 | GGUF, safetensors |
| Qwen3.5-2B (base) | ~2B | no disponible | VLM generalista | no disponible | safetensors |
| Otros VLM de documentos pequeños | no disponible | no disponible | OCR/layout | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- No se han publicado métricas de benchmarks, por lo que el rendimiento real en tareas de OCR y layout no está cuantificado.
- La longitud de contexto no está documentada; puede limitar el procesamiento de documentos muy extensos o de muchas páginas en una sola pasada.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en la transcripción de texto poco legible o manuscritos.
- El soporte de lenguas africanas, aunque declarado, no está respaldado por evaluaciones públicas en la información disponible.
- Requiere el archivo mmproj para el procesamiento de imágenes; sin él, el modelo no puede procesar entradas visuales.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del checkpoint base Qwen3.5-2B.
- El repositorio GGUF es una cuantización de terceros (bartowski); la calidad final depende del proceso de cuantización y de la versión de llama.cpp empleada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/AminiTech_Soma-1X-lite-GGUF
- Modelo base: https://huggingface.co/AminiTech/Soma-1X-lite
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release de llama.cpp usada: https://github.com/ggml-org/llama.cpp/releases/tag/b12600
- Cuantización recomendada Q4_K_M: https://huggingface.co/bartowski/AminiTech_Soma-1X-lite-GGUF/blob/main/AminiTech_Soma-1X-lite-Q4_K_M.gguf

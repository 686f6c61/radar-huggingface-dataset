# fwgpiyawudk/MiniCPM-OCR-1.0-mlx-8bit

## Resumen

MiniCPM-OCR 1.0 MLX 8-bit es una conversión cuantizada del modelo openbmb/MiniCPM-OCR-1.0, publicada por el usuario fwgpiyawudk. Se trata de un modelo multimodal de tipo image-text-to-text especializado en OCR y parseo de documentos, orientado a la extracción de texto y estructura a partir de imágenes de páginas completas. La conversión está pensada para ejecutarse sobre el framework MLX de Apple, lo que permite desplegarlo en hardware de Apple Silicon.

El modelo base, desarrollado por OpenBMB, aborda el problema del reconocimiento óptico de caracteres en documentos complejos mediante un pipeline de dos etapas: detección de layout con PP-DocLayoutV3 y reconocimiento por regiones. Esta conversión no reentrena los pesos: únicamente transforma y cuantiza el modelo original, manteniendo el tower de visión y los mergers en bf16 mientras que las 96 capas lineales del modelo de lenguaje se almacenan en 8 bits con cuantización afín y tamaño de grupo 64.

Con aproximadamente 1.300 millones de parámetros totales y un repositorio de 2,3 GB, es un modelo compacto y adecuado para despliegues locales. Su licencia Apache-2.0 facilita el uso comercial, y su integración con el SDK oficial minicpm-ocr lo convierte en una opción práctica para pipelines de digitalización documental sobre macOS.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (modelo base MiniCPM-OCR 1.0); no disponible el detalle exacto de capas del modelo base |
| Parámetros totales | 1.300.434.160 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8 bits afín (group size 64) en las 96 capas lineales del LLM; tower de visión y mergers en bf16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura multimodal de tipo image-text-to-text, con un tower de visión que procesa la imagen de entrada y un modelo de lenguaje que genera la salida textual. El pipeline de OCR se organiza en dos etapas: primero se aplica detección de layout mediante PP-DocLayoutV3 para segmentar la página en regiones, y después se realiza el reconocimiento de texto región por región. Esta conversión MLX mantiene el tower de visión y los dos mergers en bf16, mientras que las 96 capas lineales del modelo de lenguaje se cuantizan a 8 bits con cuantización afín y tamaño de grupo 64.

No se ha reentrenado el modelo: la conversión únicamente transforma y cuantiza los pesos originales de openbmb/MiniCPM-OCR-1.0. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La conversión se realizó con mlx-vlm 0.8.1 mediante el comando `mlx_vlm convert` con `--q-bits 8 --q-group-size 64`.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos y páginas completas.
- Parseo de documentos con detección de layout previa (PP-DocLayoutV3) y reconocimiento por regiones.
- Procesamiento image-text-to-text conversacional.
- Soporte de los idiomas inglés y chino.
- Integración con el SDK oficial minicpm-ocr para orquestar el pipeline de dos etapas.
- Servido mediante `mlx_vlm.server` para su uso como endpoint compatible con el SDK.
- No se dispone de información sobre tool calling, function calling, capacidades de agente, razonamiento multi-paso, matemáticas o modo thinking en la información proporcionada.

## Casos de uso

- Digitalización de documentos escaneados: el modelo procesa páginas completas y extrae el texto estructurado, adecuado para archivos históricos o facturas en inglés y chino.
- Extracción de datos de facturas y recibos: mediante el pipeline de layout y reconocimiento por regiones se pueden aislar campos concretos (importes, fechas, emisores) para alimentar sistemas contables.
- Procesamiento de formularios: la detección de layout permite identificar bloques y casillas antes del reconocimiento, útil en la automatización de altas y solicitudes.
- Archivado y búsqueda documental: convertir lotes de PDFs e imágenes a texto indexable para motores de búsqueda internos, aprovechando la licencia Apache-2.0 para uso comercial.
- Despliegue local en macOS: al estar en formato MLX 8-bit, puede ejecutarse en equipos Apple Silicon sin depender de servicios en la nube, útil para entornos con requisitos de privacidad.
- Integración en pipelines de extracción con el SDK minicpm-ocr: servir el modelo con `mlx_vlm.server` y apuntar el SDK al endpoint para orquestar la detección de layout y el reconocimiento de regiones de forma programática.
- Procesamiento de documentación técnica bilingüe inglés-chino: adecuado para manuales y especificaciones que combinan ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 2,3 GB en disco; en ejecución, al tratarse de una cuantización de 8 bits de un modelo de 1.300 millones de parámetros con el tower de visión en bf16, se estima un consumo en torno a 2-3 GB de memoria unificada, aunque no se dispone de una cifra oficial.
- Hardware objetivo: Apple Silicon (MLX), dado que la conversión está pensada para el framework MLX de Apple.
- GPU recomendadas: no aplica para CUDA; el formato MLX requiere hardware Apple. No se dispone de información sobre su uso en A100, H100 o RTX 4090.
- ¿Cabe en GPU de consumo? Está diseñado para memoria unificada de equipos Apple Silicon; no se dispone de información sobre su funcionamiento en GPUs de consumo tipo RTX.
- Opciones de despliegue: `mlx_vlm.server` (mlx-vlm >= 0.8.1), con integración del SDK minicpm-ocr apuntando a `engine.server_url` y `engine.model_name` con `engine.type: vllm`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM-OCR 1.0 MLX 8-bit (esta ficha) | 1.300.434.160 | No disponible | en, zh | Apache-2.0 | safetensors MLX 8-bit |
| openbmb/MiniCPM-OCR-1.0 (modelo base) | No disponible | No disponible | en, zh | Apache-2.0 | No disponible |
| Otros modelos OCR de la familia MiniCPM | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente sobre alternativas comparables (parámetros, contexto, benchmarks) en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés y chino; no se ha validado su rendimiento en castellano ni en otros idiomas.
- Al ser una conversión cuantizada a 8 bits, puede existir una ligera pérdida de precisión respecto al modelo base en bf16, aunque no se han publicado métricas al respecto.
- Riesgo de alucinación inherente a los modelos generativos: puede producir texto que no aparece en la imagen, especialmente en documentos con baja calidad o ruido.
- Dependencia del pipeline de dos etapas: el rendimiento del OCR depende de la detección de layout con PP-DocLayoutV3 y del SDK minicpm-ocr.
- Requiere hardware Apple Silicon para su ejecución en formato MLX; no es directamente portable a CUDA sin reconversión.
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribución correspondiente.
- No se dispone de información sobre sesgos específicos, longitud de contexto máxima ni límites de tamaño de imagen.
- Repositorio con pocas descargas (43) y ningún like en el momento de la consulta; conviene validar su calidad antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fwgpiyawudk/MiniCPM-OCR-1.0-mlx-8bit
- Modelo base: https://huggingface.co/openbmb/MiniCPM-OCR-1.0
- SDK minicpm-ocr: https://pypi.org/project/minicpm-ocr/
- Librería mlx-vlm: no disponible enlace directo en la información proporcionada

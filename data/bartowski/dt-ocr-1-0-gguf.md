# bartowski/DT-OCR-1.0-GGUF

## Resumen

DT-OCR-1.0 es un modelo compacto de OCR y analisis de documentos desarrollado por inclusionAI, afinado a partir de la familia vision-language Qwen3.5. Su proposito es leer texto impreso, transcribir formulas matematicas a LaTeX y reconstruir la estructura de tablas en imagenes de documentos recortadas, tanto en ingles como en chino. El checkpoint base ronda los 752 millones de parametros, lo que lo situa en la categoria de modelos de ~1B pensados para ejecucion en local y en entornos con recursos limitados.

La ficha que nos ocupa corresponde a la version cuantizada publicada por bartowski en formato GGUF mediante llama.cpp (release b13714) con calibracion imatrix, lo que facilita su despliegue en CPU, Apple Silicon y GPUs de consumo. La licencia Apache 2.0 y la compatibilidad con endpoints hacen de este checkpoint una opcion practica para pipelines de digitalizacion documental sin dependencia de servicios en la nube. Su relevancia actual radica en la combinacion de tamano reducido (los GGUF parten de 0,46 GB en IQ4_XS), soporte multimodal imagen-texto via fichero mmproj y cobertura bilingue ingles-chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language (familia Qwen3.5), transformer multimodal con proyector -> texto; cuantizada a GGUF |
| Parametros totales | 752.393.024 (checkpoint base, segun metadatos del Hub; la model card indica "1B, source checkpoint") |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_1, Q4_K_L, Q4_0, Q4_K_M, IQ4_NL, Q4_K_S, IQ4_XS, IQ3_M, Q3_K_L (lista truncada en la informacion disponible) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); requiere fichero mmproj para entrada de imagen |

## Arquitectura y entrenamiento

Se trata de un modelo vision-language basado en la familia Qwen3.5, disenado para procesar imagenes de documentos (entrada texto + imagen con fichero mmproj) y generar texto y estructuras reconocibles como transcripciones, LaTeX y tablas. El checkpoint original fue publicado por inclusionAI y posteriormente cuantizado por bartowski con llama.cpp release b13714 aplicando calibracion imatrix para minimizar la perdida de calidad en las cuantizaciones de menor bit-width. La model card no detalla la longitud de contexto, el numero de tokens de entrenamiento ni si se emplearon tecnicas como RLHF o DPO, por lo que esos datos figuran como no disponibles.

La cuantizacion cubre desde bf16 (1,52 GB) hasta formatos de 3-4 bits en el entorno de 0,42-0,54 GB, con la variante Q4_K_M (0,51 GB) recomendada como equilibrio por defecto entre tamano y calidad. El uso de imatrix y la disponibilidad de variantes _K_L y _K_S permiten ajustar el compromiso calidad/huella de memoria segun el hardware. No se especifica decodificacion especulativa en la informacion disponible (la model card indica explicitamente "Speculative decoding: no").

## Capacidades

- OCR de texto impreso en imagenes de documentos recortadas, en ingles y chino.
- Transcripcion de formulas matematicas a formato LaTeX.
- Reconocimiento de estructura de tablas a partir de imagenes.
- Procesamiento multimodal imagen-texto (requiere fichero mmproj en el despliegue GGUF).
- Plantilla de prompt con etiquetas think y soporte documentado de tool calling / function calling en el formato de prompt.
- Conversacion multi-turno segun el formato de chat (conversational).
- Compatible con endpoints.

## Casos de uso

- Digitalizacion de facturas y recibos: extraer importes, fechas y lineas de detalle de imagenes recortadas por campo, aprovechando el reconocimiento de tablas y el OCR en ingles y chino para contabilidad automatizada.
- Conversion de articulos cientificos a LaTeX: transcribir formulas presentes en capturas de PDF a cadenas LaTeX listas para insertar en bibliotecas de preprints.
- Extraccion de tablas a CSV/JSON: procesar imagenes de tablas de informes y volcarlas a estructuras tabulares en pipelines ETL documentales.
- Indexacion de archivo historico o corporativo: OCR batch en local sobre CPU o GPUs de consumo gracias al pequeno tamano de los GGUF (0,46-0,81 GB), sin coste de API.
- Pipelines de CI/CD para extraccion documental: integrar el modelo via llama.cpp en contenedores ligeros para pruebas de regresion de calidad OCR con licencia Apache 2.0.
- Digitalizacion de manuales tecnicos bilingues (EN/ZH): extraer texto, formulas y tablas de documentacion tecnica en ambos idiomas para bases de conocimiento internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~0,5 GB con Q4_K_M (0,51 GB) hasta ~1,5 GB con bf16 (1,52 GB), mas overhead del fichero mmproj para vision no cuantificado en los datos disponibles.
- GPU recomendadas: cualquier GPU consumer con >=2 GB de VRAM es suficiente por peso; no requiere A100/H100 para el modelo en si.
- Cabe en consumer GPU: si, practicamente en toda GPU moderna (RTX 3060 y superiores sobradamente); tambien ejecutable en CPU y Apple Silicon (variantes Q4_1 y Q4_0 optimizadas para Apple silicon en cuanto a tokens/watt).
- Opciones de despliegue: llama.cpp (release b13714 como referencia), forks compatibles con GGUF y endpoints compatibles; no se reporta soporte especifico de vLLM/TGI/Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de informacion sobre modelos comparables en la informacion proporcionada. A modo de referencia estructural (sin cifras de benchmark):

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| DT-OCR-1.0 (este, GGUF) | ~752M (base) | no disponible | Apache 2.0 | GGUF |
| DT-OCR-1.0 (original inclusionAI) | ~752M-1B | no disponible | Apache 2.0 | safetensors (presumible, no confirmado) |
| Alternativas de OCR open source | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles y chino; no cubre castellano en OCR, por lo que no es adecuado para documentos en espanol.
- Disenado para "cropped document images" segun la model card; el rendimiento en paginas completas o escenas naturales no esta garantizado.
- Riesgo de alucinacion inherente a modelos generativos: puede producir texto o formulas plausibles pero incorrectas en OCR degradado; se recomienda validacion en produccion.
- Sesgos: no se documentan sesgos especificos, pero hereda los del modelo base Qwen3.5 y los datos de entrenamiento no detallados.
- Longitud de contexto no disponible: no se puede planificar uso con documentos o conversaciones muy largas.
- Despliegue multimodal: los GGUF requieren el fichero mmproj correspondiente; sin el, solo funciona como modelo de texto.
- Los ficheros cuantizados de baja precision (IQ3_M, Q3_K_L) pueden degradar la precision en formulas y tablas; la model card recomienda Q4_K_M o superiores.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar atribuciones del modelo base inclusionAI/DT-OCR-1.0.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/DT-OCR-1.0-GGUF
- Modelo base: https://huggingface.co/inclusionAI/DT-OCR-1.0
- llama.cpp: https://github.com/ggml-org/llama.cpp/
- Release de cuantizacion: https://github.com/ggml-org/llama.cpp/releases/tag/b13714
- Fichero recomendado (Q4_K_M): https://huggingface.co/bartowski/DT-OCR-1.0-GGUF/blob/main/DT-OCR-1.0-Q4_K_M.gguf

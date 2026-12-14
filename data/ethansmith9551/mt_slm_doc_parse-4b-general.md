# ethansmith9551/mt_slm_doc_parse-4b-general

## Resumen

p4 es un ajuste fino de Qwen/Qwen3.5-4B orientado a una tarea muy concreta: convertir la imagen de una pagina de documento en Markdown estructurado. Lo publica el usuario ethansmith9551 en Hugging Face y mantiene la misma arquitectura y configuracion que el modelo base, ya que el entrenamiento se hizo con LoRA sobre las capas de lenguaje y posteriormente se fusiono en pesos bf16, dejando el torre de vision sin modificar.

El modelo resuelve el problema del parseo de documentos (document parsing): a partir de una imagen de pagina reconstruye encabezados, orden de lectura, tablas, ecuaciones en LaTeX y graficos convertidos a tablas. Es relevante para pipelines de digitalizacion de PDF, extraccion de datos y generacion de corpus estructurados, donde se necesita salida Markdown limpia y con jerarquia semantica.

Con unos 4.660 millones de parametros y licencia Apache-2.0, se posiciona como una alternativa ligera frente a modelos de OCR y parseo de mayor tamano. El repositorio ocupa 18,7 GB y el modelo tiene muy poca traccion publica (4 descargas y 0 likes en el momento de la consulta), por lo que debe evaluarse con cautela antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (familia Qwen3.5), vision tower + capas de lenguaje |
| Parametros totales | 4.659.865.088 (aprox. 4,66 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el autor no documenta otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (revision 851bf6e8) y conserva su arquitectura y configuracion. El ajuste se realizo con LoRA unicamente sobre las capas de lenguaje, manteniendo intacto el torre de vision, y los adaptadores se fusionaron en pesos bf16. La tarea es de imagen de pagina a Markdown, con soporte de encabezados, orden de lectura, tablas, ecuaciones LaTeX y graficos representados como tablas.

Los datos de entrenamiento son paginas PDF renderizadas con sus transcripciones Markdown, procedentes de allenai/olmOCR-mix-1025 (licencia ODC-BY). El autor describe una progresion: p4 continua durante 700 pasos el modelo p3 (que a su vez era p1 mas tablas y graficos) sobre 4.500 muestras de pagina, e incorpora ademas las etapas de harness (split, extract, ground) de 800 ficheros sinteticos con prompts de harness y respuestas tomadas de la verdad exacta de los ficheros. No se documentan detalles sobre RLHF, DPO ni el numero total de tokens de entrenamiento.

## Capacidades

- Conversion de imagen de pagina de documento a Markdown con estructura: encabezados, parrafos y orden de lectura.
- Extraccion de tablas y representacion de graficos como tablas.
- Reconocimiento de ecuaciones y salida en LaTeX.
- Tarea de OCR implicita dentro del pipeline de parseo de documentos.
- Interfaz conversacional (tag conversational) y pipeline image-text-to-text.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Digitalizacion masiva de PDF: procesar pagina a pagina documentos escaneados y obtener Markdown con jerarquia de encabezados para alimentar un indice de busqueda o un CMS.
- Extraccion de tablas financieras: convertir tablas de informes anuales o balances en Markdown tabular para su posterior carga en bases de datos o hojas de calculo.
- Conversion de articulos cientificos: recuperar ecuaciones en LaTeX y el orden de lectura de papers para construir corpus de investigacion estructurados.
- Generacion de corpus para entrenamiento: transformar lotes de documentos en Markdown limpio que sirva como dataset de ajuste fino o de RAG.
- Procesamiento de graficos y figuras: al convertir graficos en tablas, permite indexar valores numericos que de otro modo quedarian solo como imagen.
- Pipelines de accesibilidad: generar versiones textuales estructuradas de documentos para lectores de pantalla o interfaces de solo texto.
- Etapas de harness (split, extract, ground): el propio autor entreno el modelo para estas etapas, por lo que puede integrarse en flujos de extraccion y verificacion de campos sobre documentos sinteticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 9-10 GB solo para pesos, mas el coste de activaciones y del procesamiento de imagenes; en la practica conviene reservar 12-16 GB.
- Cuantizacion a 8 bits: aproximadamente 5-6 GB de pesos; a 4 bits, en torno a 3 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100 o H100 para lotes grandes; RTX 4090 (24 GB) para inferencia en bf16 con margen; RTX 3090 o 4080 para cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16 y en tarjetas de 8 GB con cuantizacion, siempre que se disponga de una build compatible con la arquitectura Qwen3.5.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no estan confirmados para esta arquitectura en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| p4 (ethansmith9551/mt_slm_doc_parse-4b-general) | 4,66 mil millones | no disponible | Parseo de documentos a Markdown | Apache-2.0 | Hugging Face, 4 descargas |
| Qwen/Qwen3.5-4B (base) | 4 mil millones (aprox.) | no disponible | Multimodal general | no disponible en la informacion | Hugging Face |
| Modelos de OCR/parseo de mayor tamano | no disponible | no disponible | Parseo de documentos | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre p4 y sus alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado especificamente para parseo de paginas de documento; su uso fuera de esa tarea (chat general, codigo, matematicas) no esta validado y probablemente degrade respecto al modelo base.
- El torre de vision no se ajusto, por lo que la calidad depende de la del modelo base en imagenes de documentos.
- Riesgo de alucinacion en tablas, cifras y ecuaciones: el modelo puede generar contenido plausible pero incorrecto; se recomienda validacion automatica en produccion.
- Idiomas soportados no documentados; no se puede garantizar calidad en castellano ni en otros idiomas distintos del material de entrenamiento.
- Longitud de contexto no disponible, lo que impide planificar el procesamiento de paginas muy densas o de documentos multipagina en una sola pasada.
- Traccion minima (4 descargas, 0 likes) y sin benchmarks publicados: madurez y robustez no verificadas por la comunidad.
- Licencia Apache-2.0 permite uso comercial, pero al derivar de Qwen3.5-4B conviene revisar las condiciones del modelo base.
- No se publican cuantizaciones oficiales; el despliegue en hardware limitado requiere generarlas y validarlas por cuenta propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ethansmith9551/mt_slm_doc_parse-4b-general
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: allenai/olmOCR-mix-1025 (ODC-BY), referenciado en la model card

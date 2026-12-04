# mradermacher/olmOCR-7B-0225-preview-GGUF

## Resumen

olmOCR-7B-0225-preview es un modelo especializado en el reconocimiento optico de caracteres (OCR) y la conversion de documentos a Markdown, desarrollado originalmente por el Allen Institute for AI (Ai2) y publicado en febrero de 2025. Esta ficha concreta se refiere a la version cuantizada en formato GGUF producida por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo base parte de Qwen2.5-VL-7B-Instruct, un transformer multimodal de 7.615.616.512 parametros (aproximadamente 7,6 mil millones) con capacidad de procesamiento de imagen y texto.

La relevancia del modelo radica en su enfoque especifico: no es un OCR generico, sino un sistema entrenado para producir Markdown estructurado a partir de paginas de documentos escaneados o renderizados, incluyendo tablas, formulas, listas y jerarquia de encabezados. Esto lo hace especialmente util para pipelines de digitalizacion de documentos cientificos, tecnicos y administrativos. La version GGUF aqui descrita facilita su despliegue local en estaciones de trabajo sin GPU de datacenter, a costa de una perdida de precision variable segun el nivel de cuantizacion.

El modelo esta liberado bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas. Su idioma principal es el ingles, aunque al derivar de Qwen2.5-VL conserva cierta capacidad multilingue residual no garantizada para OCR. La ventana de contexto y los detalles de entrenamiento no se especifican en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), base Qwen2.5-VL-7B-Instruct |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj-fp16 para el codificador visual |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (multiples archivos por nivel de cuantizacion) |

## Arquitectura y entrenamiento

El modelo base allenai/olmOCR-7B-0225-preview es un transformer multimodal derivado de Qwen2.5-VL-7B-Instruct, con un codificador visual acoplado a un decodificador de lenguaje. Esta disenado para recibir como entrada una imagen de pagina de documento y generar como salida texto en Markdown que reproduce la estructura logica del original: encabezados, listas, tablas, ecuaciones y bloques de codigo. El conjunto de datos de entrenamiento declarado es allenai/olmOCR-mix-0225, un mix especifico para tareas de OCR y conversion a Markdown.

La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifican innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La version aqui descrita es una cuantizacion estatica (quantize_version 2, output_tensor_quantised 1) realizada por mradermacher sobre los pesos en formato Hugging Face, sin informacion sobre el proceso de calibracion mas alla de que existen variantes imatrix en un repositorio separado.

## Capacidades

- Conversion de imagenes de documentos a Markdown estructurado, preservando encabezados, listas, tablas y formulas.
- Reconocimiento optico de caracteres sobre paginas renderizadas o escaneadas en ingles.
- Procesamiento multimodal: entrada de imagen y texto, salida de texto.
- Generacion de tablas en formato Markdown a partir de tablas visuales.
- Manejo de ecuaciones y notacion matematica presente en documentos cientificos.
- Capacidad conversacional heredada de Qwen2.5-VL-Instruct, aunque el ajuste fino esta orientado a OCR.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas; el modelo declara solo ingles y el ajuste fino se orienta a ese idioma.
- Modo thinking, vision o audio adicional: vision si (entrada de imagen); audio no disponible.

## Casos de uso

- Digitalizacion de articulos cientificos: el modelo convierte paginas PDF renderizadas a Markdown con formulas y tablas, adecuado para construir bases de conocimiento y pipelines de ingestion en repositorios academicos.
- Conversion de documentacion tecnica a Markdown para wikis internas: permite migrar manuales escaneados a formatos editables preservando la jerarquia de secciones, util en equipos de documentacion.
- Extraccion estructurada de tablas financieras o administrativas: al generar tablas Markdown, facilita el post-procesado con parsers y la carga en hojas de calculo o bases de datos.
- Preprocesado para RAG sobre corpus escaneados: el Markdown generado se trocea y se indexa en sistemas de recuperacion aumentada, mejorando la calidad frente a OCR plano sin estructura.
- Archivado y preservacion digital: instituciones que necesitan convertir fondos documentales a texto estructurado pueden ejecutar la version GGUF en estaciones locales sin enviar documentos a servicios externos.
- Procesamiento por lotes en hardware de consumo: las cuantizaciones Q4_K_M (4,8 GB) y Q5_K_M (5,5 GB) permiten ejecutar el modelo en GPUs de gama media o incluso en CPU con llama.cpp, adecuado para digitalizacion de volumen moderado en pequenas oficinas.
- Validacion de pipelines OCR en desarrollo: al ser una cuantizacion, sirve para prototipar y comparar resultados antes de desplegar el modelo completo en fp16 o bf16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~3,1 GB; Q4_K_M ~4,8 GB; Q5_K_M ~5,5 GB; Q6_K ~6,4 GB; Q8_0 ~8,2 GB; f16 ~15,3 GB. Anadir ~1,5 GB para el proyector multimodal mmproj-fp16.
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_M y Q5_K_M; RTX 4090 24 GB para Q8_0 o f16 con margen; A100 o H100 para despliegues de alto throughput con el modelo base sin cuantizar.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para cuantizaciones Q4 y Q5; Q8_0 requiere 12 GB o mas; f16 requiere 16-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con la API de endpoints (el repo declara endpoints_compatible). Para el modelo base sin cuantizar, vLLM o TGI con soporte multimodal.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del hardware, del nivel de cuantizacion y de la resolucion de imagen de entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| olmOCR-7B-0225-preview (este, GGUF) | 7,6 B | no disponible | OCR a Markdown | Apache 2.0 | GGUF en HF |
| allenai/olmOCR-7B-0225-preview (base) | 7,6 B | no disponible | OCR a Markdown | Apache 2.0 | safetensors en HF |
| Qwen2.5-VL-7B-Instruct | 7,6 B aprox. | no disponible en esta ficha | Vision-lenguaje general | Apache 2.0 | safetensors y GGUF en HF |
| Mistral OCR (API) | no disponible | no disponible | OCR a Markdown | propietaria (servicio) | solo API |

La comparativa con alternativas de la misma categoria se limita a lo anterior; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo declara unicamente ingles; el OCR sobre documentos en castellano u otros idiomas puede degradarse de forma significativa.
- Al ser una cuantizacion, existe perdida de precision respecto al modelo base; las cuantizaciones Q2_K y Q3_K pueden producir errores en tablas y formulas complejas.
- Riesgo de alucinacion en contenido visual ambiguo: el modelo puede generar texto plausible no presente en la imagen, especialmente en documentos de baja calidad o con tipografias no latinas.
- No se especifica la longitud de contexto, lo que impide garantizar el procesamiento de documentos muy densos o de multiples paginas en una sola pasada.
- El ajuste fino esta orientado a OCR; su uso como modelo conversacional general puede dar resultados inferiores a Qwen2.5-VL-Instruct original.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y del dataset allenai/olmOCR-mix-0225.
- La fecha de actualizacion del repo (2026-12-04) es posterior a la de creacion; conviene comprobar la integridad de los archivos descargados.
- No hay informacion sobre sesgos especificos del ajuste fino; al derivar de Qwen2.5-VL puede heredar sesgos de ese modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/olmOCR-7B-0225-preview-GGUF
- Modelo base: https://huggingface.co/allenai/olmOCR-7B-0225-preview
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/olmOCR-7B-0225-preview-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#olmOCR-7B-0225-preview-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/olmOCR-mix-0225
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guia sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests

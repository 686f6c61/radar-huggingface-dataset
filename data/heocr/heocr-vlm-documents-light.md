# HeOCR/heocr-vlm-documents-light

## Resumen

HeOCR Light v4.0 es un adaptador LoRA de rango 16 publicado por HeOCR sobre el modelo base Qwen/Qwen3-VL-8B-Instruct. Su funcion es la lectura de documentos en hebreo en orden logico de lectura, con representacion de tablas en HTML que incluye atributos de combinacion de filas y columnas (rowspan y colspan). Se distribuye como adaptador PEFT (archivos `adapter_config.json` y `adapter_model.safetensors`) y no como pesos completos, por lo que requiere descargar el modelo base en una revision fijada.

El adaptador se entrena con 1.413 vistas de pagina procedentes de cuatro fuentes: 749 vistas de maquetas y paginas sinteticas en hebreo (CC0), 634 vistas de hojas de calculo renderizadas a partir de datos de la Oficina Central de Estadistica de Israel (licencia CBS Open Licence v2.1), 24 vistas de renders del Tanaj (CC0) y 6 vistas de ordenanzas municipales promulgadas. El contexto de entrenamiento es de 12.288 tokens y se ejecuta una sola epoca.

Es relevante porque cubre un nicho poco atendido: OCR de documentos hebreos con estructura de tablas compleja, un caso en el que los modelos multimodales genericos suelen fallar por la direccion de escritura de derecha a izquierda y por la perdida de filas en tablas largas. El modelo se integra en la herramienta HeOCR mediante el modo `--vlm-mode light`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer multimodal vision-lenguaje Qwen3-VL-8B-Instruct |
| Parametros totales | No disponible (el adaptador LoRA es de rango 16 con alpha 32 sobre las proyecciones query y value; el modelo base tiene 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 12.288 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | Apache 2.0 (adaptador y modelo base) |
| Formato de pesos | safetensors (adaptador PEFT: `adapter_model.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-VL-8B-Instruct, un modelo multimodal de tipo vision-lenguaje que recibe imagenes de pagina y texto. El adaptador LoRA tiene rango 16 y alpha 32, y se inserta unicamente en las proyecciones query y value de la atencion. El entrenamiento se realizo durante una epoca con una longitud de contexto de 12.288 tokens; las paginas con objetivos de al menos 2.000 tokens se programaron dos veces para equilibrar la distribucion de longitudes.

El manifiesto de entrenamiento contiene 1.413 vistas de pagina: 749 de maquetas y paginas sinteticas en hebreo generadas con hdocsyngen (CC0), 634 de hojas de calculo renderizadas desde la Oficina Central de Estadistica de Israel (CBS Open Licence v2.1), 24 de renders del Tanaj desde htext (CC0) y 6 de ordenanzas municipales promulgadas (amparadas por la seccion 6 de la Ley de Derechos de Autor de Israel). HeOCR vario la maquetacion y simulo condiciones de captura. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Lectura de documentos en hebreo en orden logico de lectura, procesando una pagina por vez.
- Reconocimiento de tablas con salida en HTML, incluyendo atributos de combinacion de filas y columnas (rowspan y colspan).
- Procesamiento de imagenes de pagina (pipeline `image-text-to-text`).
- Extraccion de texto y numeros de documentos escaneados o renderizados.
- Integracion con la herramienta HeOCR mediante el modo de lectura ligera (`--vlm-mode light`).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso ni agentes.
- No se documentan capacidades multilingues mas alla del hebreo; el autor advierte explicitamente sobre el tratamiento de salida en arabe y en escritura mixta.

## Casos de uso

- Digitalizacion de ordenanzas y boletines municipales en hebreo: el modelo lee cada pagina en orden logico y devuelve Markdown, lo que permite indexar normativa local en un buscador interno sin transcripcion manual.
- Extraccion de tablas estadisticas oficiales: las hojas de calculo de la Oficina Central de Estadistica de Israel se convierten a HTML con rowspan y colspan, lo que facilita su carga en bases de datos relacionales o en hojas de calculo.
- Conversion de PDF escaneados a Markdown estructurado: mediante `heocr scan.pdf -f markdown --vlm-mode light`, el adaptador produce texto con jerarquia de secciones y tablas, adecuado para pipelines de RAG sobre documentacion en hebreo.
- Revision de contratos y documentos administrativos: el modelo extrae clausulas y tablas de paginas individuales; al procesar una pagina por vez, encaja en flujos de revision donde se necesita trazabilidad por pagina.
- Procesamiento de textos religiosos y academicos en hebreo: los renders del Tanaj incluidos en el entrenamiento permiten transcribir paginas con tipografia hebrea clasica y maquetacion de columnas.
- Verificacion de cobertura numerica en pipelines de auditoria: HeOCR incorpora una comprobacion de cobertura numerica para decidir si conserva la primera lectura, util en flujos donde la perdida de filas en tablas largas es un riesgo critico.
- Extraccion de datos de formularios y cuadros de mando: las hojas de calculo renderizadas con condiciones de captura simuladas permiten reconocer tablas con encabezados combinados y celdas fusionadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de evaluacion OCR (como CER o WER), y advierte que algunas paginas de entrenamiento comparten familias de tablas con una coleccion de desarrollo, por lo que los resultados sobre esas maquetas relacionadas no permiten establecer el rendimiento en tablas desconocidas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20 GB en bfloat16, segun indica el autor para el lector ligero.
- GPU recomendadas: no se especifican modelos concretos; por el requisito de 20 GB encajan GPU de clase profesional como A100 40 GB, H100 o L40S, y GPU de consumo de gama alta con 24 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas con al menos 24 GB de VRAM (por ejemplo, RTX 3090 o RTX 4090) en bfloat16; no se documentan opciones de cuantizacion.
- Opciones de despliegue: PEFT con `PeftModel.from_pretrained` sobre el modelo base fijado, o la CLI de HeOCR (`heocr scan.pdf -f markdown --vlm-mode light --vlm-base ... --vlm-adapter ...`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HeOCR Light v4.0 | Adaptador LoRA sobre base de 8B | 12.288 tokens (entrenamiento) | OCR de documentos en hebreo con tablas en HTML | Apache 2.0 | Hugging Face (adaptador PEFT) |
| HeOCR Heavy (adaptador de 32B) | Adaptador sobre base de 32B | No disponible | Misma tarea, con base distinta | No disponible en la informacion | Hugging Face (rama v6.0) |
| Qwen/Qwen3-VL-8B-Instruct | 8B | No disponible en la informacion | Modelo multimodal generico vision-lenguaje | Apache 2.0 | Hugging Face |

El adaptador ligero se distingue del pesado por el modelo base (8B frente a 32B) y por el requisito de memoria (unos 20 GB en bfloat16 frente a lo que exija la variante de 32B, no documentado). Frente al modelo base sin adaptar, el ajuste LoRA aporta el formato de salida especifico de HeOCR (orden logico de lectura y tablas HTML con rowspan y colspan) y el dominio del hebreo documental.

## Limitaciones y advertencias

- Riesgo de perdida de filas en tablas largas: el autor advierte que una tabla extensa puede perder filas aunque la salida termine de forma limpia, y recomienda verificar numeros y limites de fila contra el documento original.
- Sesgo por solapamiento de datos: algunas paginas de entrenamiento comparten familias de tablas con una coleccion de desarrollo, por lo que el rendimiento en esas maquetas no es representativo de tablas desconocidas.
- Problemas con escritura arabe y mixta: en 30 paginas de entrenamiento procedentes de dos libros de trabajo, los glifos arabes se renderizaron como recuadros mientras su texto permanecia en la transcripcion; la salida en arabe y en escritura mixta requiere especial cuidado.
- Alcance idiomatico limitado: el modelo solo declara soporte de hebreo; no hay evidencia de rendimiento en otros idiomas.
- Procesamiento pagina a pagina: el lector ligero no mantiene contexto entre paginas, lo que limita la coherencia en documentos con referencias cruzadas entre paginas.
- Dependencia de una revision fijada del modelo base: la model card indica usar Qwen3-VL-8B-Instruct en la revision `0c351dd01ed87e9c1b53cbc748cba10e6187ff3b`; otras revisiones pueden alterar el comportamiento.
- Configuracion de entrenamiento con ruta relativa: `adapter_config.json` contiene la ruta relativa `work/base` usada en entrenamiento, por lo que al cargar con PEFT directamente hay que pasar el directorio del adaptador de forma explicita.
- Restricciones de licencia de las fuentes: aunque el adaptador y el modelo base son Apache 2.0, las fuentes de entrenamiento conservan sus propios terminos (CBS Open Licence v2.1 y la seccion 6 de la Ley de Derechos de Autor de Israel para las ordenanzas municipales); el repositorio no contiene documentos de entrenamiento.
- Sin datos de benchmarks publicados: no hay metricas objetivas de calidad OCR que permitan comparar el adaptador con alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HeOCR/heocr-vlm-documents-light
- Adaptador pesado de 32B (rama v6.0): https://huggingface.co/HeOCR/heocr-vlm-documents/tree/v6.0
- Modelo base Qwen/Qwen3-VL-8B-Instruct (revision fijada): https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct/tree/0c351dd01ed87e9c1b53cbc748cba10e6187ff3b
- Repositorio del proyecto HeOCR: https://github.com/HeOCR/heocr
- Licencia CBS Open Licence v2.1: https://www.cbs.gov.il/he/Pages/רישיון-שימוש.aspx

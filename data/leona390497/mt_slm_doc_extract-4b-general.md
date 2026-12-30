# Leona390497/mt_slm_doc_extract-4b-general

## Resumen

`mt_slm_doc_extract-4b-general` es un modelo especializado en extracción estructurada de documentos, publicado por el usuario Leona390497 bajo el paraguas de la arena `doc_extract-4b-general` de Microtensor. Se trata de un fine-tune con LoRA (rango 64) de Qwen/Qwen3.5-4B (revisión `851bf6e8`, Apache 2.0), con los adaptadores fusionados en los pesos base y guardados en safetensors bf16, de modo que el repositorio se carga igual que el modelo original sin código adicional.

El modelo resuelve una tarea muy concreta: recibe una imagen de página (escalada a unos 2.000 tokens de imagen mediante `preprocessor_config.json` con `size.shortest_edge = 2.000.000`) junto con un JSON Schema y notas de campo, y devuelve un único objeto JSON con la forma `{"output": ..., "citations": [...]}`, donde cada valor rellenado va acompañado de una cita con `path`, `page` y `bbox` (`[x, y, w, h]` como fracciones de página con tres decimales). Es relevante ahora porque cubre el caso de uso de extracción documental con trazabilidad visual (grounding por caja delimitadora) sobre un pipeline image-text-to-text, sin necesidad de ocupar un modelo de visión de mayor tamaño.

El modelo cuenta con 4.659.865.088 parámetros de pesos completos según los metadatos del Hub y un tamaño de repositorio de 74,6 GB. La arquitectura es exactamente la del base: todos los nombres y formas de tensor son los de Qwen3.5-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | La del modelo base Qwen/Qwen3.5-4B, sin cambios (todos los nombres y formas de tensor son los del base); entra en la familia de modelos image-text-to-text |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | No se documentan cuantizaciones publicadas; los pesos del repo están en bf16 safetensors |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16), con adaptadores LoRA rango 64 fusionados en los pesos base |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen/Qwen3.5-4B con LoRA de rango 64 aplicado sobre las proyecciones de atención y MLP del modelo de lenguaje. Los adaptadores se fusionaron posteriormente en los pesos base y se guardaron en safetensors bf16, por lo que la arquitectura resultante es idéntica a la del base y no requiere código extra para cargarse. El tokenizador y la plantilla de chat son los del base; `preprocessor_config.json` difiere del original en un único valor: `size.shortest_edge` pasa a 2.000.000, de forma que cada página se escala a aproximadamente 2.000 tokens de imagen (la página de la arena mide 1.280 px).

El entrenamiento se realizó en tres etapas. La etapa 1 usó el conjunto de entrenamiento público de la arena más páginas extra de artículos de investigación, durante cinco pasadas. La etapa 2 continuó desde esos pesos con una tasa de aprendizaje baja sobre el mismo conjunto, añadiendo más páginas extra de artículos de investigación y de artículos de investigación. La etapa 3 continuó durante 800 pasos con más páginas de tablas de los mismos artículos y con páginas de informes trimestrales recortadas del conjunto documental público del organizador; en esa etapa el modelo también leyó algunas cajas de filas de tabla ligeramente desplazadas mientras se entrenaba con las verdaderas (la data card explica el motivo). Las páginas extra son artículos públicos de arXiv y de PubMed Central impresos con el aspecto de las páginas de la arena (ver `training/data/data_card.md`). En las etapas 2 y 3, cuando se pide una lista de DOI, las respuestas del modelo listan el DOI primero (la data card explica el motivo). No se menciona RLHF, DPO ni ningún otro método de alineación en la información disponible. El registro completo (receta, fuentes de datos con data card, ajustes y curva de pérdida de cada etapa, y puntuaciones propias en las páginas de práctica de la arena) se encuentra bajo `training/`.

## Capacidades

- Extracción estructurada de documentos: a partir de una imagen de página y un JSON Schema, devuelve un objeto JSON con los campos bajo `output`.
- Trazabilidad visual: genera una cita por cada valor rellenado con `path`, `page` y `bbox` en fracciones de página (tres decimales), lo que permite localizar el dato en la imagen.
- Procesamiento de páginas de artículos de investigación (arXiv, PubMed Central) y de informes trimestrales, incluidos tablas y listas de DOI.
- Entrada image-text-to-text: consume imágenes de página escaladas a unos 2.000 tokens de imagen.
- Soporte de esquemas JSON arbitrarios suministrados en el prompt (con notas de campo), lo que permite adaptar la extracción a distintos formularios sin reentrenar.
- Modo conversacional (etiqueta `conversational` en el Hub), con plantilla de chat heredada del base.
- Soporte de tool calling / function calling, agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: no disponibles (no documentadas).
- Capacidades especiales (modo de pensamiento, visión generalista, audio): no documentadas; el modelo base es multimodal image-text, pero la ficha solo especifica la tarea de extracción.

## Casos de uso

- Extracción de campos de artículos científicos: se envía la página de un paper con un esquema que defina título, autores, DOI y resumen; el modelo devuelve el JSON con las citas `bbox` para que un revisor humano verifique cada valor directamente en la página.
- Digitalización de informes trimestrales: el modelo fue entrenado específicamente con páginas de informes trimestrales de la arena, por lo que encaja en pipelines de extracción de tablas financieras con localización de cajas de fila.
- Procesamiento de tablas documentales: los esquemas pueden definir filas y columnas y el modelo devuelve las celdas con `bbox` por valor, apto para pipelines de digitalización que requieren verificación visual.
- Enriquecimiento de bases de datos bibliográficas: con un esquema que pida una lista de DOI, el modelo lista primero el DOI (comportamiento inducido en las etapas 2 y 3), lo que simplifica el posterior resolución en Crossref o PubMed.
- Anonimización y revisión de contratos o formularios: al recibir un JSON Schema que defina los campos sensibles, el modelo devuelve los valores con su caja delimitadora para que el revisor confirme el dato exacto antes de actuar.
- Ampliación de datasets de entrenamiento: como el modelo emite JSON con citas, puede emplearse como anotador automático de páginas nuevas (por ejemplo, arXiv o PubMed Central) generando datos con estructura trazable para otros modelos.
- Automatización de formularios y facturas con esquema flexible: sirve para extraer campos definidos por el usuario (importes, fechas, identificadores) con evidencia visual, útil en procesos de back-office que necesitan auditoría de las extracciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona puntuaciones propias en las páginas de práctica de la arena, almacenadas bajo `training/`, pero no se han incluido sus cifras en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 4,66 mil millones de parámetros, en cuantizaciones habituales (por ejemplo, 8 o 4 bits) la memoria estaría en el orden de unos pocos GB para pesos, más los tokens de imagen y contexto; no obstante, el modelo no publica pesos cuantizados y la información disponible no da cifras.
- GPU recomendadas: no disponible (no documentado).
- ¿Cabe en GPU de consumo? No disponible; no se han publicado pesos GGUF ni guías de despliegue para el modelo.
- Opciones de despliegue: no se menciona ninguna; el repo se carga igual que el base, sin código adicional, y los pesos están en bf16 safetensors. El tamaño del repositorio (74,6 GB) es una referencia a tener en cuenta para el almacenamiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mt_slm_doc_extract-4b-general | 4.659.865.088 | no disponible | apache-2.0 | Hugging Face (0 descargas, 0 me gusta en el momento del registro) | Fine-tune de Qwen3.5-4B con LoRA fusionado, especializado en extracción documental con citas `bbox` |
| Qwen/Qwen3.5-4B | no disponible (en la informacion proporcionada) | no disponible | apache-2.0 | Hugging Face | Modelo base; el fine-tune hereda su arquitectura, tokenizador y plantilla, y añade la tarea de extracción con esquema |
| Otros fine-tunes de extracción documental | no disponible | no disponible | no disponible | no disponible | La información disponible no identifica comparables de la misma categoría |

Por la información disponible, el único comparable claro es el propio modelo base Qwen/Qwen3.5-4B. No se han identificado otros modelos de extracción documental con citas `bbox` que permitan una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al tratarse de un fine-tune de Qwen3.5-4B hereda los del base, que la información disponible no detalla.
- Riesgo de alucinación: el modelo puede rellenar campos del esquema con valores no presentes en la página; las citas `bbox` deberían usarse como control de verificación y no como garantía, ninguna métrica de fiabilidad se publica en la información disponible.
- Limitaciones de contexto e idioma: longitud de contexto e idiomas soportados no disponibles. La tarea está definida sobre páginas de artículos de investigación y de informes trimestrales, por lo que la generalización a otros tipos de documento (facturas, formularios manuscritos, recibos) no está documentada.
- Dominio de entrenamiento sesgado: en las etapas 2 y 3 el modelo fue entrenado para listar el DOI primero en páginas que piden una lista de DOI, y en la etapa 3 se entrenó con cajas de fila de tabla ligeramente desplazadas; estos comportamientos pueden ser indeseados en esquemas personalizados.
- Restricciones de licencia: Apache 2.0, permite uso comercial con las obligaciones habituales de atribución y aviso de licencia; el modelo base es también Apache 2.0, lo que no añade restricciones adicionales.
- Caveats de producción: se recomienda usar el prompt de la arena (`slm_prompt`), temperatura 0 y parada en `<|im_end|>`; desviarse de esta configuración no está probado. El modelo requiere imagen y esquema concretos; la salida es un único objeto JSON con `output` y `citations`.
- Repositorio de gran tamaño: 74,6 GB en safetensors bf16, lo que afecta al almacenamiento y a la descarga; no hay versión cuantizada publicada en la información disponible.
- Modelo con 0 descargas y 0 me gusta en el momento del registro (creado el 28 de diciembre de 2026, actualizado el 29 de diciembre de 2026): sin validación externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/Leona390497/mt_slm_doc_extract-4b-general
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B (revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`)
- Documentación de entrenamiento en el repo: `training/recipe.json`, `training/data/data_card.md` y curvas de pérdida y puntuaciones en las páginas de práctica de la arena
- Arena: doc_extract-4b-general (Microtensor); el enlace a la arena no se proporciona en la información disponible

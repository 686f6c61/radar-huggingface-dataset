# atamtensor/mt_slm_doc_extract-4b-general

## Resumen

`mt_slm_doc_extract-4b-general` es un modelo de extracción de documentos desarrollado por `atamtensor` que toma como entrada una imagen de una página más un esquema JSON y devuelve un objeto JSON con los campos rellenos según el esquema (`null` cuando la página no muestra el valor) junto a citas con la caja de página correspondiente a cada valor. Está construido sobre Qwen/Qwen3.5-4B y funcionalmente actúa como un extractor estructurado multimodal: imagen a texto estructurado con grounding espacial.

Técnicamente es un ajuste fino LoRA (rango 64, alfa 128) aplicado a las proyecciones de atención y MLP del modelo de lenguaje, entrenado únicamente sobre los tokens de respuesta y fusionado en los pesos base. El resultado son 4.659.865.088 parámetros en safetensors bf16 con los nombres y formas de tensor del modelo base.

Su relevancia inmediata está en la tarea de extracción de datos con trazabilidad: no solo devuelve los valores del esquema, sino también la localización de cada valor en la página. El salto de rendimiento declarado frente al base es enorme: en 301 páginas públicas held-out pasa de una puntuación media de 0,026 (0,960 de respuestas inválidas) a 0,948 (0,007 de respuestas inválidas).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen/Qwen3.5-4B, con LoRA fusionado en las proyecciones de atención y MLP del modelo de lenguaje |
| Parametros totales | 4.659.865.088 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la información proporcionada (pesos publicados en bf16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16; 48 tensores pequeños que el base almacena en F32 se almacenan en BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`, Apache 2.0). Sobre las proyecciones de atención y MLP del modelo de lenguaje se aplica un LoRA de rango 64 y alfa 128, entrenado solo sobre los tokens de respuesta y posteriormente fusionado en los pesos base. La torre de visión y el resto de tensores no tocados por el adaptador son los del modelo base. El resultado se distribuye con los nombres y formas de tensor del base.

El entrenamiento usó el conjunto público de la arena `doc_extract-4b-general`, publicado como `microtensor-io/doc-extract-4b-general` (revisión `e4ee532e193502e1908ac39cd147c0819ba829e3`): imágenes de página con un esquema JSON, los valores verdaderos y una caja de página por valor. La ejecución final (`training/runs/h`) consta de 302 pasos con 8 páginas por paso, 2416 páginas en total, y un pico de learning rate de 5e-05, continuando desde `training/runs/a` (800 pasos).

Un detalle operativo relevante es el tamaño de página: `preprocessor_config.json` exige al menos 2 300 000 píxeles por página vía `size.shortest_edge`, frente a los 65 536 del modelo base. La última ejecución se entrenó a ese tamaño y el motor de servicio lee el mismo fichero, por lo que la resolución no es un detalle opcional en la puesta en producción.

## Capacidades

- Extracción de campos estructurados desde una imagen de página guiada por un esquema JSON: devuelve un objeto JSON que rellena los campos del esquema.
- Manejo explícito de ausencias: los campos que la página no muestra se devuelven como `null` en lugar de inventarse.
- Grounding espacial: genera `citations` con una caja de página (page box) para cada valor extraído.
- Entrada multimodal imagen-texto bajo la etiqueta de pipeline `image-text-to-text`, con carga mediante `AutoModelForImageTextToText`.
- Conversacional: el repositorio está etiquetado como modelo conversacional.
- Capacidades de razonamiento general, generación de texto, código o matemáticas fuera de la tarea de extracción: no disponibles en la información proporcionada (solo se documenta el uso con esquema y página).
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking explícito: no disponible.

## Casos de uso

- Digitalización de facturas y albaranes: se envía la imagen de la página junto con un esquema JSON con campos como número de factura, fecha, base imponible, IVA y total; el modelo devuelve los valores y la caja de cada uno, lo que permite a un revisor humano verificar visualmente cada campo extraído.
- Extracción de datos de formularios administrativos: con esquemas definidos por procedimiento, el modelo distingue campos ausentes (devuelve `null`) de campos presentes, evitando el error típico de rellenar casillas que el documento no contiene.
- Enriquecimiento de repositorios documentales: procesar lotes de páginas escaneadas para poblar bases de datos estructuradas, usando las citas como metadatos de procedencia para auditoría posterior.
- Verificación de contratos y pólizas: extracción de partes, vigencias y cláusulas a partir de un esquema de campos fijo, con localización en página para señalar al operador dónde está cada valor.
- Generación de conocimiento junto a un motor de servicio compatible con `preprocessor_config.json`: al requerirse 2 300 000 píxeles por página, el caso de uso natural es el procesado de documentos a resolución alta en lugar de capturas de baja calidad, algo crítico en texto de fuente pequeña.
- Automatización de back-office con revisión selectiva: combinando el campo `null` y las citas, un pipeline puede enrutar automáticamente las extracciones con todos los campos presentes y enviar a cola humana solo las que contienen valores ausentes.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, sobre 301 páginas públicas held-out:

| Métrica | Base (Qwen/Qwen3.5-4B) | h1 (mt_slm_doc_extract-4b-general) |
|---|---|---|
| Puntuación media de página | 0,026 | 0,948 |
| Value F1 | 0,034 | 0,951 |
| Grounded F1 | 0,000 | 0,943 |
| Respuestas inválidas | 0,960 | 0,007 |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente en la información proporcionada. Con 4,66 mil millones de parámetros en bf16, los pesos ocupan aproximadamente 9,3 GB; el repositorio ocupa 18,7 GB porque incluye el registro de entrenamiento bajo `training/`.
- GPU recomendadas: no disponibles en la model card. El entrenamiento se realizó sobre el modelo base Qwen/Qwen3.5-4B, pero no se especifica el hardware usado.
- Encaje en GPU de consumo: no disponible como dato publicado. Una GPU con al menos 12 GB de VRAM sería el suelo razonable dado el tamaño en bf16 de los pesos, pero no se confirma en la información disponible.
- Opciones de despliegue: no disponibles en la información proporcionada. Sí se indica que el modelo se carga con `AutoModelForImageTextToText` y que existe un "serving engine" de Microtensor que lee `preprocessor_config.json` para la resolución de página.
- Latencia y throughput: no disponibles. Hay que prever un coste alto por página dado el requisito de 2 300 000 píxeles por imagen y la generación de citas con cajas por cada valor.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros modelos de la misma categoría; el único punto de referencia documentado es el propio modelo base, Qwen/Qwen3.5-4B, frente al cual el ajuste LoRA eleva la puntuación media de página de 0,026 a 0,948 en el conjunto held-out de la arena.

## Limitaciones y advertencias

- Alcance restringido: el modelo está especializado en la tarea de la arena `doc_extract-4b-general` (una página y un esquema JSON como entrada); no hay evidencia publicada de sus capacidades fuera de ese formato.
- Riesgo de alucinación mitigado pero no nulo: el 0,007 de respuestas inválidas en held-out indica que todavía puede producir salidas no conformes al esquema; conviene validar la salida contra el JSON Schema antes de consumirla.
- Requisito duro de resolución: `preprocessor_config.json` exige un mínimo de 2 300 000 píxeles por página; servir el modelo con un tamaño menor altera el régimen de entrenamiento y no está cubierto por las métricas publicadas.
- Idiomas soportados no disponibles: no se documenta qué idiomas cubre el ajuste, por lo que no se puede asumir el multilingüismo del modelo base tras el fine-tuning.
- Licencia: Apache 2.0, heredada del modelo base; incluye uso comercial, pero conviene revisar las condiciones del conjunto de datos `microtensor-io/doc-extract-4b-general` si se va a reentrenar o redistribuir datos derivados.
- Señales de adopción: 0 descargas y 0 likes en el Hub en el momento de la consulta; el modelo es reciente (creado el 29 de diciembre de 2026) y no hay comunidad que haya reportado problemas en producción.
- Los pesos en BF16 sin cuantizar limitan su despliegue en entornos con VRAM reducida; no se publican variantes GGUF ni AWQ/GPTQ.
- No se documenta el comportamiento con páginas que contengan varias regiones del mismo tipo (tablas, repeticiones de un campo), un caso frecuente en documentos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atamtensor/mt_slm_doc_extract-4b-general
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/microtensor-io/doc-extract-4b-general

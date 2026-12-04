# nativ-community/granite-docling-v2-500m-mxfp4

## Resumen

Granite Docling V2 500M en formato MXFP4 es una cuantizacion de 4 bits del modelo multimodal de IBM `ibm-granite/granite-docling-v2-500m`, publicada por la comunidad nativ-community y empaquetada para MLX, el framework de Apple para ejecutar modelos en silicio de Apple (chips M-series). El modelo resuelve un problema muy concreto: convertir imagenes de paginas de documentos (PDF renderizado a imagen) en DocLang, un formato estructurado que preserva texto, disposicion, tablas y formulas matematicas. No es un modelo conversacional general, sino un modelo de tarea con prompts documentados.

La relevancia de esta version concreta esta en el empaquetado: reduce los pesos a 0,52 GB mediante cuantizacion MXFP4 con tamano de grupo 32, manteniendo el stack de vision en BF16. Esto permite ejecutar conversion de documentos de forma totalmente local en un Mac, sin GPU dedicada ni servicios en la nube, algo relevante para flujos de trabajo con documentos sensibles. El contexto declarado es de 32.768 tokens, suficiente para paginas densas con tablas grandes.

El modelo base tiene 543.529.218 parametros reales segun los safetensors del repo, una ventana de contexto de 32.768 tokens y licencia Apache 2.0. Soporta doce idiomas declarados (en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt) y su pipeline es image-text-to-text. Esta ficha describe la version cuantizada MXFP4 para MLX, no el checkpoint original de IBM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision encoder + decoder de lenguaje), formato MLX; detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 543.529.218 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | MXFP4 (4 bits, group size 32); stack de vision en BF16 |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), tamano de pesos 0,52 GB |

## Arquitectura y entrenamiento

El modelo base es un sistema multimodal de IBM disenado para comprension de documentos: recibe una imagen de pagina y genera una secuencia estructurada en DocLang que codifica texto, jerarquia de layout, tablas y formulas. La model card de esta version cuantizada no detalla la arquitectura interna del checkpoint original (numero de capas, dimension del encoder de vision, mecanismo de atencion), por lo que esos datos se marcan como no disponibles. Lo que si se explicita es que la cuantizacion MXFP4 se aplica a los pesos del decoder mientras el stack de vision permanece en BF16, una decision coherente con la sensibilidad del encoder visual a la precision.

Sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no hay informacion en la documentacion proporcionada; habria que consultar la model card de `ibm-granite/granite-docling-v2-500m`. Un detalle tecnico relevante: estos checkpoints son de generacion estandar y no incluyen los pesos del drafter MTP (multi-token prediction) por separado, por lo que no se puede aplicar decodificacion especulativa con el drafter original. La exportacion fue verificada funcionalmente con conversion de pagina completa y de solo tablas, pero el autor aclara explicitamente que son comprobaciones funcionales, no una evaluacion de benchmarks.

## Capacidades

- Conversion de documentos: transforma imagenes de paginas en DocLang, preservando texto, estructura de layout, tablas y formulas.
- Reconocimiento de layout: identifica la disposicion de bloques en la pagina.
- Reconocimiento de tablas: con el prompt `<doclang> [<table>]` genera solo la tabla de la pagina.
- Reconocimiento de formulas: incluye formulas matematicas en la salida estructurada.
- OCR multilingue: doce idiomas declarados, incluido el espanol.
- Entrada multimodal: pipeline image-text-to-text, con imagenes de pagina como entrada principal.
- No es un modelo conversacional: la model card indica usar los prompts de tarea documentados en lugar de preguntas abiertas.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, audio o video: no disponible; no se declara ninguna de estas capacidades.

## Casos de uso

- Digitalizacion de archivos en local: renderizar PDFs a imagen y convertirlos a DocLang en un Mac, sin enviar documentos a servicios externos. Adecuado para expedientes con datos personales o confidenciales.
- Extraccion de tablas financieras: usando el prompt de solo tabla, se aísla la tabla de un balance o estado de resultados para alimentar un pipeline de analisis de datos.
- Conversion de papers cientificos: el modelo preserva formulas y estructura, lo que permite reconstruir articulos con ecuaciones en formatos posteriores (Markdown, HTML) sin perder notacion matematica.
- Pipeline de ingesta documental: integracion en un flujo ETL que convierte lotes de facturas o contratos escaneados a texto estructurado para indexacion en un buscador o base de datos.
- Procesamiento de documentacion tecnica multilingue: con soporte para doce idiomas, cubre manuales en aleman, frances, japones o coreano dentro de un mismo flujo.
- Prototipado en Apple silicon: investigadores que quieran evaluar Docling en un portatil antes de decidir si despliegan el modelo completo en servidor; los 0,52 GB de pesos caben en cualquier Mac reciente.
- Aplicaciones de escritorio offline: integracion en herramientas nativas de macOS que necesiten conversion de documentos sin conexion, gracias al runtime MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor de la cuantizacion indica que las comprobaciones realizadas son funcionales (conversion de pagina completa y de tablas) y no una evaluacion de rendimiento. Para metricas del modelo base, consultar la documentacion de `ibm-granite/granite-docling-v2-500m`.

## Requisitos de hardware

- VRAM/ memoria unificada: los pesos MXFP4 ocupan 0,52 GB; con overhead del runtime MLX y el encoder de vision en BF16, el consumo total estimado se situa en el rango de 1 a 2 GB, aunque no hay cifras oficiales publicadas.
- GPU compatibles: requiere Apple silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el uso de MLX; no esta pensado para GPUs NVIDIA o AMD.
- Consumer GPU: si, en cualquier Mac con chip M-series; el modelo cabe holgadamente en la memoria unificada incluso de los modelos base.
- Despliegue: `mlx-vlm==0.8.2` con Pillow; el ejemplo de la model card usa `load` y `generate` con `temperature=0.0` y `max_tokens=16384`.
- Latencia y throughput: no disponibles; dependen del chip concreto y del tamano de pagina. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Docling V2 500M MXFP4 (esta ficha) | 543,5 M | 32.768 | MLX safetensors, 0,52 GB | Apache 2.0 | Hugging Face |
| ibm-granite/granite-docling-v2-500m (base) | 543,5 M | 32.768 | safetensors (BF16), mayor tamano | Apache 2.0 | Hugging Face |
| Otros modelos de conversion de documentos de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con alternativas de la misma categoria (por ejemplo, modelos OCR o de comprension de documentos de ~500 M) no esta cubierta por la informacion proporcionada. La diferencia principal frente al modelo base es el formato y el tamano: misma arquitectura y mismos parametros, con pesos cuantizados a 4 bits para MLX.

## Limitaciones y advertencias

- Modelo de tarea, no conversacional: usarlo con preguntas abiertas produce resultados pobres; hay que emplear los prompts documentados (`<doclang>`, `<doclang> [<table>]`).
- Requiere preprocesado: las paginas PDF deben renderizarse a imagen antes de la inferencia.
- Cuantizacion de 4 bits: aunque el stack de vision se mantiene en BF16, la cuantizacion del decoder puede degradar la precision en documentos muy densos; no hay evaluacion publicada que lo cuantifique.
- Sin drafter MTP: no se incluyen los pesos del drafter de decodificacion especulativa, por lo que no se puede acelerar la generacion con esa tecnica.
- Dependencia de plataforma: atado a MLX y Apple silicon; no es portable a CUDA sin reconvertir los pesos.
- Alucinacion: como todo modelo generativo aplicado a documentos, puede inventar texto o malinterpretar tablas complejas; se recomienda validacion en produccion.
- Sesgos: no hay informacion sobre sesgos conocidos en la documentacion proporcionada.
- Idiomas: el espanol esta declarado, pero no hay datos sobre calidad relativa por idioma.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base de IBM.
- Madurez de la publicacion: el repo registra 0 descargas y 0 likes en el momento de la consulta; es una cuantizacion reciente de la comunidad, no una publicacion oficial de IBM.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/nativ-community/granite-docling-v2-500m-mxfp4
- Modelo base de IBM: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Prompts de tarea y formatos de salida: https://huggingface.co/ibm-granite/granite-docling-v2-500m#task-prompts
- Repositorio MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- Nativ (plataforma del autor): https://runnativ.ai/

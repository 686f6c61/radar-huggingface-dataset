# nativ-community/granite-docling-v2-500m-nvfp4

## Resumen

Granite Docling V2 500M NVFP4 es una cuantización en formato NVFP4 (4 bits, group size 16) del modelo IBM Granite Docling V2 500M, publicada por la comunidad nativ-community para su ejecución en Apple Silicon mediante la librería MLX y el stack MLX-VLM. El modelo original es un sistema image-text-to-text especializado en conversión de documentos: recibe imágenes de páginas y las transforma en DocLang, un formato de marcado que preserva texto, estructura de layout, tablas y fórmulas matemáticas.

El modelo base cuenta con 543.529.218 parámetros (aproximadamente 500M, como indica su nombre) y una ventana de contexto de 32.768 tokens. Esta versión cuantizada reduce el peso de los pesos a 0,53 GB, manteniendo el stack de visión en BF16, lo que la hace adecuada para inferencia local en equipos Mac con memoria unificada. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual radica en la combinación de un modelo de conversión documental con una cuantización de muy bajo peso y un pipeline de inferencia optimizado para hardware de consumo Apple. No obstante, se trata de un checkpoint de generación estándar: no incluye los pesos del drafter MTP (multi-token prediction) que sí podrían estar disponibles por separado en el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (base: IBM Granite Docling V2) |
| Parametros totales | 543.529.218 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | NVFP4 (4 bits, group size 16); stack de visión en BF16 |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); tamano del repo 0,5 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo image-text-to-text orientado a la conversión de documentos. Procesa imágenes de páginas (típicamente renderizadas desde PDF) y genera una secuencia en DocLang que codifica el contenido textual junto con la estructura del documento: orden de lectura, jerarquía de layout, tablas y fórmulas. La arquitectura combina un stack de visión con un decoder de lenguaje; en esta cuantización NVFP4, el stack de visión se mantiene en BF16 para preservar la calidad de la extracción visual.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card del export cuantizado indica que se realizaron comprobaciones funcionales de conversión de página completa y de solo tablas, pero no una evaluación de benchmarks. Tampoco se incluyen los pesos del drafter MTP (multi-token prediction) para decodificación especulativa, por lo que esta versión es un checkpoint de generación estándar.

## Capacidades

- Conversión de imágenes de páginas a DocLang, preservando texto, layout, tablas y fórmulas.
- Reconocimiento de layout y orden de lectura en documentos complejos.
- Reconocimiento de tablas mediante el prompt específico `<doclang> [<table>]`.
- Reconocimiento de fórmulas matemáticas.
- OCR multilingüe en 12 idiomas: inglés, chino, japonés, coreano, árabe, alemán, español, francés, italiano, neerlandés, polaco y portugués.
- Soporte de prompts de tarea documentados (página completa o solo tablas) en lugar de preguntas conversacionales.
- Inferencia local en Apple Silicon mediante MLX-VLM.

## Casos de uso

- Digitalización de archivos PDF en pipelines documentales: se renderizan las páginas a imagen y el modelo genera DocLang estructurado, apto para indexación posterior o conversión a otros formatos.
- Extracción de tablas de informes financieros: usando el prompt `<doclang> [<table>]` se obtiene la representación estructurada de tablas sin procesar el resto de la página.
- Procesamiento de documentación técnica con fórmulas: el modelo reconoce fórmulas matemáticas y las preserva en la salida, útil para manuales científicos o ingenieriles.
- Digitalización multilingüe de contratos y expedientes: la cobertura de 12 idiomas permite procesar lotes heterogéneos sin cambiar de modelo.
- Preprocesado para RAG sobre documentos escaneados: la salida DocLang conserva la estructura necesaria para chunking semántico y recuperación precisa.
- Inferencia local en Mac para prototipado: con 0,53 GB de pesos y MLX-VLM, permite validar flujos de conversión documental en un portátil Apple sin GPU dedicada.
- Automatización de archivística y cumplimiento: conversión por lotes de documentos a un formato estructurado y auditable, con licencia Apache 2.0 que facilita el despliegue comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del export indica únicamente comprobaciones funcionales de conversión de página completa y de solo tablas, sin evaluación comparativa.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 0,53 GB de pesos en NVFP4 más overhead de activaciones y del stack de visión en BF16; en la práctica, varios GB de memoria unificada para inferencia cómoda.
- Hardware objetivo: Apple Silicon (MLX). No está pensado para GPUs NVIDIA en este formato, aunque el modelo base sí puede ejecutarse en otros stacks.
- GPU de consumo: cabe holgadamente en cualquier Mac con memoria unificada moderna; no se especifican requisitos mínimos exactos.
- Despliegue: MLX-VLM 0.8.2 o superior (requiere `pip install "mlx-vlm==0.8.2" pillow`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nativ-community/granite-docling-v2-500m-nvfp4 | 543,5M | 32.768 | NVFP4 (MLX) | Apache 2.0 | Hugging Face |
| ibm-granite/granite-docling-v2-500m | no disponible | 32.768 (heredado) | safetensors (BF16) | Apache 2.0 | Hugging Face |
| Otros modelos de conversión documental | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación principal es con el modelo base sin cuantizar, del que este export deriva. No se dispone de datos de benchmarks para comparar el rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un modelo de conversión documental, no conversacional: debe usarse con los prompts de tarea documentados (`<doclang>` o `<doclang> [<table>]`), no con preguntas abiertas.
- Requiere renderizar previamente las páginas de PDF a imágenes; no procesa PDF directamente.
- La cuantización NVFP4 puede introducir pérdida de calidad frente al modelo base en BF16; no se han publicado métricas que cuantifiquen esa degradación.
- No incluye los pesos del drafter MTP, por lo que no se beneficia de decodificación especulativa multi-token en esta versión.
- El formato NVFP4 y la librería MLX limitan su ejecución a Apple Silicon; para otros hardware debe usarse el modelo base.
- Riesgo de alucinación en la transcripción de texto o en la reconstrucción de tablas y fórmulas, especialmente en documentos de baja calidad o layouts atípicos.
- No se dispone de información sobre sesgos específicos del modelo.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original.
- La fecha de creación del repositorio (2026-12-03) y el hecho de que no tenga descargas ni likes sugieren que es un export reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/granite-docling-v2-500m-nvfp4
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Prompts de tarea del modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-500m#task-prompts
- Repositorio MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- Licencia Apache 2.0: https://huggingface.co/nativ-community/granite-docling-v2-500m-nvfp4/blob/main/LICENSE
- Nativ: https://runnativ.ai/

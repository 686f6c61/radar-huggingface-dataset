# nativ-community/granite-docling-v2-2b-mxfp4

## Resumen

Granite Docling V2 2B MXFP4 es una cuantización en formato MXFP4 del modelo IBM Granite Docling V2 2B, publicada por la comunidad nativ-community para su ejecución en Apple Silicon mediante MLX. El modelo original es un sistema de conversión de documentos desarrollado por IBM Research que transforma imágenes de páginas (típicamente PDF renderizados a imagen) en DocLang, un formato de marcado que preserva el texto, la estructura de layout, las tablas y las fórmulas matemáticas de la página. No es un modelo conversacional generalista, sino una herramienta especializada de OCR estructurado y análisis de documentos.

La relevancia de esta variante concreta es práctica: reduce los pesos a 1,86 GB en MXFP4 (grupo de 32), lo que permite ejecutar un modelo de 2.201.851.376 parámetros en portátiles y equipos de sobremesa con chip Apple M-series sin GPU dedicada. La pila de visión se mantiene en BF16 para preservar la calidad de reconocimiento visual, mientras que el resto de pesos se cuantizan a 4 bits. El modelo conserva la ventana de contexto de 131.072 tokens del original.

El modelo base emplea una arquitectura de transformer multimodal orientada a image-text-to-text, con un codificador visual acoplado a un decoder de lenguaje. Esta cuantización está pensada para flujos de trabajo locales de digitalización de documentos, extracción de tablas y conversión de artículos científicos, donde la privacidad de los datos y la ausencia de costes de API son prioritarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (vision encoder + decoder de lenguaje) |
| Parametros totales | 2.201.851.376 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | MXFP4 (4 bits, group size 32); pila de vision en BF16 |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura multimodal de tipo image-text-to-text: un codificador de visión procesa la imagen de la página y proyecta las representaciones visuales en el espacio del decoder de lenguaje, que genera la secuencia DocLang. Esta variante cuantizada mantiene la pila de visión en BF16 y aplica cuantización MXFP4 con tamaño de grupo 32 al resto de los pesos, lo que da como resultado un checkpoint de 1,86 GB. El repositorio ocupa 1,9 GB en total.

Los checkpoints exportados son de generación estándar: no incluyen los pesos del drafter MTP (multi-token prediction) del modelo original, por lo que no se puede aprovechar la decodificación especulativa nativa del modelo base en esta distribución. La model card indica que cada exportación se recargó y verificó mediante conversión de documentos de página completa y de solo tablas, pero se trata de comprobaciones funcionales, no de una evaluación de benchmarks.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo base.

## Capacidades

- Conversión de imágenes de páginas a DocLang, preservando texto, estructura de layout, tablas y fórmulas matemáticas.
- OCR estructurado con reconocimiento de layout (layout-analysis) y de tablas (table-recognition).
- Reconocimiento y serialización de fórmulas matemáticas (formula-recognition).
- Modo de conversión de página completa mediante el prompt `<doclang>`.
- Modo de extracción de solo tablas mediante el prompt `<doclang> [<table>]`.
- Procesamiento de documentos multilingües en 12 idiomas: inglés, chino, japonés, coreano, árabe, alemán, español, francés, italiano, neerlandés, polaco y portugués.
- Soporte de contexto largo de hasta 131.072 tokens, adecuado para páginas densas o documentos de varias páginas en una sola pasada.
- No es un modelo conversacional: está diseñado para usar sus prompts de tarea documentados, no para preguntas abiertas.

## Casos de uso

- Digitalización de archivos PDF en local: se renderizan las páginas a imagen y se convierten a DocLang con MLX-VLM en un Mac, sin enviar documentos confidenciales a servicios en la nube. La licencia Apache 2.0 y el tamaño de 1,86 GB lo hacen viable en un portátil.
- Extracción de tablas de informes financieros: usando el prompt `<doclang> [<table>]` se obtiene únicamente la representación estructurada de las tablas, lo que simplifica el postprocesado a CSV o bases de datos.
- Conversión de artículos científicos: el modelo reconoce fórmulas matemáticas y las serializa junto con el texto, lo que permite reconstruir publicaciones con notación preservada para repositorios o sistemas de gestión bibliográfica.
- Pipeline de accesibilidad documental: conversión de documentos escaneados a un formato estructurado que después puede transformarse a HTML o texto enriquecido para lectores de pantalla, aprovechando el reconocimiento de layout.
- Procesamiento de documentación multilingüe: al cubrir 12 idiomas, un mismo despliegue puede procesar contratos, manuales o facturas en español, alemán, japonés o árabe sin cambiar de modelo.
- Archivística y preservación digital: conversión masiva de fondos escaneados a DocLang como formato intermedio canónico, con contexto de 131.072 tokens que permite manejar páginas de gran densidad sin truncamientos.
- Automatización en estaciones de trabajo Apple: integración en scripts o aplicaciones macOS mediante MLX-VLM para flujos de extracción de datos recurrentes, con latencia local y sin coste por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las comprobaciones realizadas son funcionales (conversión de página completa y de solo tablas), no una evaluación comparativa.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: el checkpoint pesa 1,86 GB en MXFP4; con overhead de ejecución y la pila de visión en BF16, se recomienda al menos 4-6 GB de memoria unificada disponible.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No está pensado para GPUs NVIDIA o AMD en este formato.
- Cabe en equipos de consumo: sí, en cualquier Mac con Apple Silicon y 8 GB o más de memoria unificada; con 16 GB se dispone de margen para lotes y contexto largo.
- Opciones de despliegue: MLX-VLM (librería indicada en la model card); para el modelo original en otros backends, consultar la model card de IBM (vLLM, TGI u otros según disponibilidad).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Granite Docling V2 2B MXFP4 (esta ficha) | 2,2 B | 131.072 | MLX safetensors, MXFP4 | Apache 2.0 | Optimizado para Apple Silicon; sin drafter MTP |
| ibm-granite/granite-docling-v2-2b | 2,2 B | 131.072 | safetensors (BF16) | Apache 2.0 | Modelo base oficial; mayor peso en disco y memoria |
| Alternativas de OCR/documento de otros fabricantes | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

## Limitaciones y advertencias

- No es un modelo conversacional: usarlo con preguntas abiertas en lugar de los prompts de tarea documentados produce resultados fuera de su dominio de diseño.
- Requiere renderizar previamente las páginas PDF a imágenes; no procesa PDF directamente.
- Esta distribución no incluye los pesos del drafter MTP, por lo que se pierde la decodificación especulativa del modelo original y el rendimiento en tokens por segundo puede ser inferior.
- La cuantización MXFP4 puede introducir degradación en la fidelidad de transcripción respecto al modelo BF16 original, especialmente en tablas complejas o fórmulas densas; no se han publicado métricas que cuantifiquen esta pérdida.
- Riesgo de alucinación inherente a los modelos generativos: puede inventar celdas, fórmulas o texto en regiones de baja calidad de imagen.
- Solo funciona en el ecosistema MLX/Apple Silicon; no es portable a CUDA sin reconversión.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales de IBM antes de un despliegue en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y las comprobaciones del autor no constituyen una validación independiente.
- Idiomas cubiertos limitados a los 12 listados; otros idiomas pueden degradar la calidad del OCR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/granite-docling-v2-2b-mxfp4
- Modelo base oficial: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Prompts de tarea y formatos de salida del modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b#task-prompts
- Repositorio MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- Plataforma Nativ: https://runnativ.ai/

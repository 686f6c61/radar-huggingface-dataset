# ehzawad/chandra-ocr-2-GGUF

## Resumen

Chandra OCR 2 es un modelo de visión-lenguaje especializado en OCR de documentos, desarrollado por Datalab. Esta ficha cubre la versión cuantizada en formato GGUF publicada por el usuario ehzawad, pensada para ejecutarse con llama.cpp en entornos locales y con recursos limitados. El modelo base cuenta con aproximadamente 4.962 millones de parámetros y está orientado a la extracción de texto e imágenes de documentos, con soporte declarado para bengalí e inglés dentro de un pipeline image-text-to-text.

La relevancia de esta publicación radica en que permite desplegar un OCR multimodal de casi 5.000 millones de parámetros en hardware de consumo mediante cuantización GGUF con imatrix, sin depender de APIs externas. El repositorio está sujeto a acceso restringido (gated) y se distribuye bajo licencia OpenRAIL, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline image-text-to-text; pesos en formato GGUF para llama.cpp) |
| Parametros totales | 4.962.050.048 (~4,96 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado (generado con imatrix); niveles concretos no disponibles |
| Idiomas soportados | Multilingüe; bengalí (bn) e inglés (en) declarados |
| Licencia | OpenRAIL |
| Formato de pesos | GGUF (librería gguf, compatible con llama.cpp) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (datalab-to/chandra-ocr-2): no se especifica si emplea un transformer multimodal estándar, un encoder de visión acoplado a un decoder de lenguaje ni el esquema de atención. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Lo que sí se conoce es que la versión publicada es una cuantización GGUF con imatrix, técnica que ajusta la cuantización por capas usando una matriz de importancia derivada de datos de calibración, con el objetivo de preservar la calidad del modelo original a menor precisión. El repositorio ocupa 4,8 GB, coherente con pesos cuantizados de un modelo de ~5.000 millones de parámetros. El pipeline declarado es image-text-to-text, es decir, entrada de imagen con salida de texto, propio de tareas OCR y de comprensión de documentos.

## Capacidades

- OCR de documentos: extracción de texto a partir de imágenes, según el pipeline image-text-to-text y las etiquetas del repositorio (ocr, document-ocr).
- Procesamiento multimodal imagen-texto: el modelo acepta imágenes como entrada y genera texto.
- Soporte multilingüe declarado, con bengalí (bn) e inglés (en) explícitamente listados.
- Compatibilidad con llama.cpp y con endpoints compatibles (etiqueta endpoints_compatible).
- Modo conversacional (etiqueta conversational en el repositorio).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, visión adicional, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Digitalización de documentos en bengalí: el modelo puede procesar imágenes de documentos escritos en bengalí y convertirlos a texto editable, aprovechando el soporte declarado de ese idioma en un pipeline imagen-texto.
- Extracción de datos de facturas y formularios: al ser un modelo OCR de documentos, puede emplearse para extraer campos de imágenes de facturas o formularios en inglés y bengalí, integrándose en pipelines de contabilidad o gestión documental.
- Despliegue local en hardware de consumo: al estar en formato GGUF y ser compatible con llama.cpp, permite ejecutar OCR sin conexión a Internet ni APIs de terceros, útil en entornos con requisitos de privacidad o sin conectividad.
- Procesamiento por lotes de archivos escaneados: la cuantización reduce el requisito de memoria, lo que facilita el procesamiento secuencial de grandes volúmenes de documentos en una sola máquina.
- Integración en aplicaciones de escritorio o edge: la compatibilidad con llama.cpp y con endpoints compatibles permite incrustar el modelo en herramientas de escritorio o dispositivos edge para digitalización de documentos sobre la marcha.
- Archivado y búsqueda de documentos históricos: el modelo puede convertir colecciones de imágenes escaneadas en texto indexable, habilitando búsqueda full-text sobre archivos históricos en inglés y bengalí.
- Evaluación comparativa de cuantizaciones: al ser una cuantización con imatrix de un modelo OCR conocido, sirve para medir la pérdida de calidad frente al modelo base en tareas de OCR reales antes de adoptarlo en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 4,8 GB en disco, por lo que la cuantización cabe en GPUs con al menos ~6 GB de VRAM, aunque el dato exacto por nivel de cuantización no se proporciona.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en consumer GPU: previsiblemente sí, dado el tamaño de 4,8 GB del repositorio GGUF, aunque no se confirman modelos concretos.
- Opciones de despliegue: llama.cpp (etiqueta gguf, llama.cpp) y endpoints compatibles (etiqueta endpoints_compatible). Otras opciones como vLLM, Ollama o TGI no están confirmadas para este repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas de alternativas en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ehzawad/chandra-ocr-2-GGUF | ~4,96 mil millones | no disponible | OpenRAIL | GGUF | Cuantización imatrix de Chandra OCR 2 |
| datalab-to/chandra-ocr-2 (base) | ~4,96 mil millones | no disponible | no disponible | no disponible | Modelo base del que deriva esta cuantización |
| Alternativas OCR multimodales | no disponible | no disponible | no disponible | no disponible | Sin datos en la información proporcionada |

## Limitaciones y advertencias

- Acceso restringido (gated): el repositorio requiere aceptar condiciones en Hugging Face antes de descargarlo, lo que puede complicar la automatización de despliegues.
- Licencia OpenRAIL: impone restricciones de uso (uso responsable) que deben revisarse antes de un despliegue comercial; no es una licencia permisiva estándar como Apache 2.0 o MIT.
- Cuantización: al tratarse de una versión GGUF cuantizada, es esperable cierta pérdida de precisión frente al modelo base, especialmente en documentos con texto denso o ruido; no se han publicado métricas que cuantifiquen esa pérdida.
- Idiomas: solo se declaran bengalí e inglés; el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación: como modelo generativo de imagen-texto, puede producir texto inexistente en la imagen; no se documentan medidas de mitigación.
- Contexto: la longitud de contexto no está disponible, lo que impide planificar el procesamiento de documentos muy largos o de múltiples páginas.
- Madurez del repositorio: 10 descargas y 0 likes en el momento de la consulta; es una publicación reciente y de terceros, no oficial de Datalab, por lo que conviene validar su calidad frente al modelo base.
- Sesgos: no se documentan sesgos conocidos en la información disponible.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/ehzawad/chandra-ocr-2-GGUF
- Modelo base: https://huggingface.co/datalab-to/chandra-ocr-2
- Datalab (desarrollador del modelo base): https://huggingface.co/datalab-to

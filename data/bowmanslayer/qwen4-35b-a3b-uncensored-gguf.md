# bowmanslayer/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una cuantización en formato GGUF del modelo Qwen4-35B-A3B, publicada por el usuario bowmanslayer. Se trata de una variante "abliterated" (también etiquetada como "uncensored") del modelo base de Alibaba Qwen, en la que se han eliminado o atenuado los mecanismos de rechazo y alineación de seguridad del modelo original. El resultado es un modelo que responde a peticiones que el modelo base rechazaría por sus políticas de contenido.

El modelo base Qwen4-35B-A3B es un transformer de tipo mezcla de expertos (MoE) con aproximadamente 55.500 millones de parámetros totales y unos 3.000 millones de parámetros activos por token, según se deduce de la nomenclatura "35B-A3B" y del recuento real de parámetros en safetensors. Está diseñado para tareas multimodales de imagen-texto a texto, con soporte conversacional y capacidades de razonamiento.

La relevancia de esta ficha radica en que se trata de una publicación de terceros no oficial, con acceso restringido (gated) y orientada a usos de investigación sobre alineación y seguridad. Su licencia declarada es Apache 2.0, heredada del modelo base, aunque la modificación "abliterated" plantea dudas sobre la aplicabilidad de dicha licencia a los pesos modificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal (imagen-texto a texto) |
| Parametros totales | 55.518.065.792 (~55,5 mil millones) |
| Parametros activos | ~3 mil millones (según nomenclatura A3B; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones múltiples; no se detallan los niveles exactos en la información disponible) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base; aplicabilidad a los pesos modificados no confirmada) |
| Formato de pesos | GGUF (librería llama.cpp); el modelo base está en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) dentro de un transformer multimodal. Con 55.500 millones de parámetros totales y aproximadamente 3.000 millones activos por token, sigue el patrón de eficiencia computacional típico de los modelos MoE de la familia Qwen: solo se activa una fracción de los expertos en cada paso de inferencia, lo que reduce el coste de cómputo frente a un modelo denso del mismo tamaño total. El pipeline declarado es image-text-to-text, lo que indica que el modelo acepta entradas de imagen y texto y genera texto.

La variante publicada por bowmanslayer es una versión "abliterated" del modelo base. La técnica de abliteración consiste en identificar las direcciones en el espacio de activaciones asociadas al comportamiento de rechazo y proyectarlas fuera, de modo que el modelo deja de negarse a responder ciertas peticiones. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento del modelo base, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se especifican innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de entradas multimodales (imagen y texto) con salida de texto, según el pipeline image-text-to-text.
- Razonamiento y respuesta a instrucciones, con los mecanismos de rechazo atenuados o eliminados respecto al modelo base.
- Capacidades de razonamiento de varios pasos propias de la familia Qwen4 (no verificadas en la información disponible).
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo "thinking" o razonamiento extendido: no confirmado en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo se comporta un modelo sin mecanismos de rechazo, comparándolo con el modelo base alineado, para analizar sesgos y riesgos de contenido dañino en entornos controlados.
- Evaluación de técnicas de abliteración: sirve para medir el impacto de la eliminación de la dirección de rechazo sobre la calidad general, la coherencia y la utilidad del modelo en tareas neutras.
- Generación de contenido creativo sin restricciones temáticas: escritura de ficción, guiones o narrativa que aborde temas sensibles que el modelo base rechazaría, en contextos editoriales que requieran libertad expresiva.
- Procesamiento de imágenes con descripción textual: al ser multimodal, puede emplearse para generar descripciones, análisis o resúmenes de imágenes en local mediante llama.cpp.
- Despliegue local en hardware de consumo: el formato GGUF permite ejecutar el modelo cuantizado en estaciones de trabajo con GPU de consumo, útil para prototipado sin depender de APIs.
- Análisis de contenido sensible en investigación de ciencias sociales: estudio de discursos, textos o imágenes que contengan material que los modelos alineados filtrarían, siempre en un marco de revisión ética.
- Pruebas de robustez y red teaming: uso del modelo como adversario para generar respuestas problemáticas y evaluar la eficacia de filtros y clasificadores de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta. Con ~55,5 mil millones de parámetros totales, una cuantización Q4_K_M requeriría del orden de 30-35 GB de VRAM o memoria unificada; una Q8 rondaría los 55-60 GB. Estas cifras son estimaciones orientativas basadas en el tamaño del modelo, no datos confirmados.
- GPU recomendadas: para cuantizaciones altas, GPU de centro de datos como A100 80 GB o H100; para cuantizaciones bajas (Q4 o inferiores), posible uso en RTX 4090 (24 GB) solo si se aplica offloading parcial a RAM o se usan cuantizaciones muy agresivas.
- ¿Cabe en GPU de consumo? Parcialmente: en RTX 4090 (24 GB) no cabe completo en cuantización Q4 sin offloading; en configuraciones multi-GPU o con memoria unificada (Apple Silicon de gama alta) podría ejecutarse con cuantizaciones reducidas.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio, llama-cpp-python); el tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI. vLLM y TGI no soportan GGUF de forma nativa generalizada para este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (este) | ~55,5 B totales / ~3 B activos | no disponible | Apache 2.0 (heredada) | GGUF | Variante abliterated, acceso gated |
| Qwen4-35B-A3B (base) | ~55,5 B totales / ~3 B activos | no disponible | Apache 2.0 | safetensors | Modelo oficial alineado, multimodal |
| Otras variantes abliterated de la familia Qwen | no disponible | no disponible | variable | GGUF / safetensors | Publicaciones de terceros con modificaciones similares |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de esta variante con alternativas de la misma categoría.

## Limitaciones y advertencias

- La abliteración elimina o atenúa los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido dañino, ofensivo o ilegal. No es apta para aplicaciones de producción orientadas al público sin filtros adicionales.
- Riesgo elevado de alucinación y de respuestas incoherentes en temas sensibles, ya que la modificación puede degradar la calidad del modelo en dominios relacionados con la seguridad.
- Sesgos conocidos: no documentados en la información disponible, pero heredados del modelo base y potencialmente amplificados por la modificación.
- Idiomas soportados y longitud de contexto no confirmados; no se recomienda asumir las capacidades del modelo base sin verificación empírica.
- Licencia: aunque se declara Apache 2.0, la aplicabilidad de la licencia original a los pesos modificados es dudosa; conviene consultar con asesoría legal antes de un uso comercial.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su distribución y automatización.
- Publicación de terceros no oficial: no hay garantías de calidad, mantenimiento ni soporte por parte de Alibaba Qwen.
- El repositorio ocupa 313 GB, lo que implica requisitos de almacenamiento considerables para descargar todas las cuantizaciones.

## Enlaces

- [Hugging Face: bowmanslayer/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/bowmanslayer/Qwen4-35B-A3B-Uncensored-GGUF)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.

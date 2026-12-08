# 42ailab/AIWriter-V1-4B-Typeset-Preview

## Resumen

AIWriter-V1-4B-Typeset-Preview es un modelo de lenguaje especializado en composición tipográfica (typesetting) desarrollado por 42ailab. Su función concreta es transformar la intención de maquetación de un documento en código fuente Typst compilable, cubriendo tanto libros como artículos académicos en chino simplificado. Se trata de un fine-tuning del modelo base Qwen3-4B, con 4.022.468.096 parámetros y una ventana de contexto de 16.384 tokens.

La relevancia del modelo reside en su enfoque de evaluación: el autor optimiza la tasa de renderizado (que el código generado compile correctamente) como métrica principal, en lugar de limitarse a una puntuación de maquetación. Según la model card, alcanza un 94% de render rate y 76,12 de puntuación global en el benchmark StructEval-Typst. La lógica es razonable: una salida tipográfica que no compila carece de utilidad práctica, independientemente de su elegancia estructural.

El modelo se distribuye en formato GGUF con cuantización Q8_0 (4,28 GB) y está empaquetado para el motor de inferencia local 42model, lo que permite ejecutarlo en un portátil convencional y sin conexión. La licencia AIWriter Model License 1.0 permite uso académico y personal gratuito, pero exige permiso escrito previo para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de Qwen3-4B) |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | GGUF Q8_0 (unica publicada) |
| Idiomas soportados | chino (zh); simplificado segun la model card |
| Licencia | AIWriter Model License 1.0 (uso academico y personal gratuito; comercial con permiso) |
| Formato de pesos | GGUF (`AIWriter-V1-4B-Typeset-Q8_0.gguf`, 4,28 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de 4B parámetros bajo licencia Apache-2.0, sobre el que 42ailab aplica un fine-tuning orientado a la generación de código Typst. La model card no detalla la composición del dataset de entrenamiento ni el número de tokens utilizados, aunque sí indica que el proceso combina una señal de entrenamiento basada en el éxito de compilación con aprendizaje por refuerzo (reinforcement learning). Los detalles completos del recetario de entrenamiento y las ablaciones se remitirán a un informe técnico y papers acompañantes que aún no se han publicado.

La innovación metodológica declarada es el uso de la compilación como señal de recompensa: el modelo se optimiza para producir Typst que renderice, no solo para generar estructuras plausibles. La salida recomendada es de 900 tokens, lo que condiciona el diseño de la aplicación que lo integra, ya que un libro completo debe segmentarse en fragmentos. No se especifica si el entrenamiento incluyó RLHF o DPO en el sentido convencional, ni la composición lingüística exacta del corpus.

## Capacidades

- Generación de código Typst compilable para maquetación de libros y artículos académicos.
- Composición de libros en chino: sangría de primera línea, marcas de título, puntos de énfasis y mezcla de caracteres CJK con latinos.
- Composición académica: ecuaciones numeradas, tablas con booktabs, referencias a figuras y bibliografías.
- Generación de código en sentido amplio (etiqueta `code-generation` en el repositorio).
- Escritura y generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Ejecución totalmente local y offline mediante el motor 42model.
- No soporta tool calling ni function calling según la información disponible.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada: el entrenamiento se dirige a chino simplificado y no se han evaluado otras lenguas.

## Casos de uso

- Maquetación de libros en chino: el modelo convierte instrucciones de estructura (capítulos, sangrías, títulos) en fuente Typst que compila, adecuado para editoriales que trabajan con manuscritos en chino simplificado y necesitan automatizar la primera pasada de composición.
- Preparación de artículos académicos: genera ecuaciones numeradas, tablas booktabs y bibliografías en Typst, lo que permite a investigadores producir plantillas conformes sin dominar el lenguaje de marcado.
- Integración en el escritorio AIWriter: la aplicación descubre el motor local automáticamente y compila el resultado antes de mostrarlo, de modo que la salida defectuosa no llega al usuario; el modelo actúa como backend de generación de maquetación.
- Flujos de trabajo con datos sensibles: al ejecutarse offline en un portátil, el manuscrito no abandona la máquina, lo que encaja en entornos con requisitos de confidencialidad documental.
- Prototipado de plantillas Typst: un desarrollador puede pedir variantes de maquetación para un mismo contenido y comparar el código generado antes de fijar una plantilla definitiva.
- Automatización de pipelines editoriales: al producir código compilable, la salida puede encadenarse con el compilador Typst en un pipeline de CI para validar maquetaciones de forma masiva.
- Docencia y evaluación de herramientas tipográficas: el modelo sirve como referencia para comparar la calidad de generación de Typst frente a modelos generalistas, dado su benchmark público StructEval-Typst.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el benchmark público StructEval-Typst:

| Modelo | Tamano | Overall | render |
|---|---:|---:|---:|
| AIWriter-V1-4B-Typeset-Preview | 4B | 76,12 | 94% |

El autor advierte que la puntuación de maquetación utiliza un modelo multimodal abierto como aproximación, mientras que el protocolo oficial emplea jueces de la clase GPT-4o; las puntuaciones de render y de palabras clave siguen la lógica oficial exacta. Se reserva un conjunto de test retenido para la evaluación cerrada de la versión estable. No se publican resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,3 GB para el único archivo publicado (Q8_0, 4,28 GB), más overhead de contexto; no se dispone de estimaciones oficiales por cuantización inferior.
- GPU recomendadas: no se especifican; por tamaño, cabe en GPUs de consumo con 6-8 GB de VRAM o más (por ejemplo, RTX 3060, RTX 4060, RTX 4090).
- Cabe en GPU de consumo: sí, según el tamaño del archivo y la afirmación de la model card de que funciona en un portátil convencional.
- Opciones de despliegue: motor local 42model (recomendado por el autor) y, por el formato GGUF, llama.cpp y otras herramientas compatibles con GGUF; no se documenta soporte explícito de vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. La model card señala que los modelos públicos especializados en composición tipográfica compleja son escasos y que los modelos generalistas ven poco TeX en entrenamiento y aún menos Typst, pero no ofrece cifras frente a alternativas concretas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AIWriter-V1-4B-Typeset-Preview | 4B | 16.384 | AIWriter Model License 1.0 | GGUF en Hugging Face y ModelScope |
| Qwen3-4B (base) | 4B | no disponible | Apache-2.0 | Hugging Face |
| Alternativas especializadas en Typst | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Lanzamiento preview: la versión V1 no es definitiva; la estable se publicará como `42ailab/AIWriter-V1-4B-Typeset` tras el evento de lanzamiento y este repositorio quedará marcado como superado, aunque se conserva por reproducibilidad.
- Contexto de 16.384 tokens con salida recomendada de 900 tokens: un libro completo debe segmentarse desde la aplicación.
- Compilar no equivale a ser fiel: el código Typst puede compilar y aun así haber omitido o alterado texto, por lo que la aplicación debe verificar la fidelidad del contenido.
- El entrenamiento se dirige a libros y artículos académicos en chino simplificado; otras lenguas y tradiciones de maquetación no se han evaluado sistemáticamente.
- El modelo no escribe contenido, solo maquetación.
- Licencia restrictiva para producción: el uso comercial requiere permiso escrito previo de 42ailab; la licencia no concede derechos de patente y la metodología, construcción de datos y diseño de evaluación siguen siendo propiedad de 42ailab.
- Riesgo de sesgos y alucinación: no documentado en la información disponible.
- La evaluación de maquetación usa un modelo multimodal abierto como aproximación, no el protocolo oficial con jueces GPT-4o, lo que limita la comparabilidad directa de la puntuación overall.

## Enlaces

- Hugging Face: https://huggingface.co/42ailab/AIWriter-V1-4B-Typeset-Preview
- ModelScope: https://modelscope.cn/models/42ailab/AIWriter-V1-4B-Typeset-Preview
- Web de 42ailab: https://42ailab.com
- Motor de inferencia 42model: https://42model.com
- Aplicación AIWriter: https://aiwriter.cn
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Benchmark StructEval: https://github.com/Leezekun/StructEval
- Typst: https://typst.app

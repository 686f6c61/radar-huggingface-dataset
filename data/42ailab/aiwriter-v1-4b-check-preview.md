# 42ailab/AIWriter-V1-4B-Check-Preview

## Resumen

AIWriter-V1-4B-Check-Preview es un modelo de corrección de texto en chino simplificado desarrollado por 42ailab, un laboratorio centrado en herramientas de escritura local. Se trata de un ajuste fino (finetune) del modelo base Qwen3-4B, con 4.022.468.096 parámetros totales, especializado en detectar y corregir erratas, uso incorrecto de palabras, errores gramaticales y de puntuación en prosa formal china. Su propuesta diferencial no es tanto la capacidad de encontrar errores como la de no inventarlos: el modelo está entrenado para devolver intacta una frase correcta, con una tasa de falsa edición del 19,92% sobre frases sin errores.

El modelo se distribuye en formato GGUF, con dos cuantizaciones publicadas (Q8_0 de 4,28 GB y Q5_K_M de 2,89 GB), y está pensado para ejecutarse íntegramente en local a través del motor de inferencia 42model y la aplicación de escritorio AIWriter, de modo que el manuscrito del usuario nunca abandona su máquina. La longitud de contexto es de 4.096 tokens y el modelo opera a nivel de frase, no de documento completo.

Esta versión es una preview: la release estable se publicará como `42ailab/AIWriter-V1-4B-Check` tras el evento de lanzamiento de AIWriter, y este repositorio se conservará por reproducibilidad marcado como superado. La licencia AIWriter Model License 1.0 permite uso académico y personal gratuito, pero exige licencia específica para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B) |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | GGUF Q8_0 (4,28 GB) y Q5_K_M (2,89 GB) |
| Idiomas soportados | Chino simplificado (zh) |
| Licencia | AIWriter Model License 1.0 (uso académico y personal gratuito; comercial requiere licencia) |
| Formato de pesos | GGUF |
| Salida recomendada | 192 tokens |
| Modelo base | Qwen/Qwen3-4B (Apache-2.0, Qwen Team) |
| Tamano del repo | 7,2 GB |
| Descargas | 361 |
| Fecha de creacion | 2026-09-12 |
| Ultima actualizacion | 2026-12-07 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only de 4B parámetros bajo licencia Apache-2.0, y se ha sometido a un ajuste fino supervisado orientado a una tarea concreta: la corrección de pruebas en chino. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, pero sí indica que el corpus sintético se construyó en torno a cuatro dimensiones (caracteres y palabras, gramática, estilo editorial y contención) y que se reparte a partes iguales entre escritura literaria, no literaria, normativa y de actualidad. No se menciona el uso de RLHF o DPO.

La innovación técnica destacada es el tratamiento de la "restricción" como comportamiento aprendido de la distribución de entrenamiento y no como instrucción de sistema: el modelo aprende a devolver la frase sin cambios cuando no hay error. Para ello, el conjunto de evaluación propio, AIWriter CheckBench, introduce frases sin errores mezcladas en cada celda de género en una proporción fija del 30%, y trata la tasa de falsa edición como métrica de primer nivel junto a la puntuación principal. La evaluación se divide en once subcategorías dentro de las cuatro dimensiones citadas. El informe técnico completo, la receta de entrenamiento y las ablaciones se anuncian como publicaciones futuras.

## Capacidades

- Corrección de erratas y errores de caracteres a nivel de palabra en chino simplificado.
- Detección de uso incorrecto de palabras y de construcciones gramaticales defectuosas (orden de palabras, constituyentes ausentes, conectores, uso de 的/地/得).
- Aplicación de convenciones editoriales: puntuación emparejada, números y fechas, unidades y estilos mixtos.
- Contención: devuelve sin modificar las frases que no contienen errores, comportamiento entrenado explícitamente.
- Generación de texto conversacional (pipeline text-generation, tag conversational), aunque su uso previsto es la corrección.
- No realiza reescritura estilística ni pulido: solo corrige errores objetivos.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, visión ni audio.
- Monolingüe: únicamente chino simplificado.

## Casos de uso

- Corrección de pruebas de manuscritos largos en aplicaciones de escritorio: la app segmenta el documento en frases, envía cada una al modelo con su contexto de 4.096 tokens y reensambla el resultado; el modelo devuelve sin tocar las frases correctas, lo que reduce el trabajo de revisión manual.
- Edición editorial profesional: un editor usa el modelo como primera pasada sobre prosa formal china para detectar erratas y errores de puntuación antes de la revisión humana, con la ventaja de que la baja tasa de falsa edición evita introducir cambios no deseados en el texto del autor.
- Verificación de estilo editorial en publicaciones: el modelo aplica convenciones de puntuación emparejada, formatos de números, fechas y unidades, útil en flujos de maquetación y control de calidad previos a imprenta.
- Escritura local con privacidad: autores que trabajan con material confidencial pueden ejecutar el modelo Q8_0 (4,28 GB) en un portátil corriente sin conexión, ya que el manuscrito no sale de la máquina.
- Integración en herramientas de escritura de terceros: al ser GGUF y compatible con endpoints, puede servirse desde llama.cpp u otro runtime compatible y conectarse a editores o procesadores de texto vía API local.
- Corrección de documentación técnica y normativa en chino: el corpus de entrenamiento incluye escritura normativa y de actualidad, lo que lo hace adecuado para revisar textos administrativos y documentos formales.
- Filtrado de calidad en pipelines de datos: puede usarse para marcar frases con errores objetivos en corpus chinos antes de su uso en otros entrenamientos, siempre que se respete la licencia.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre AIWriter CheckBench · V1 Preview (conjunto de desarrollo público). `Target` mide si las ediciones son correctas; `False-edit` mide si las frases sin errores se dejaron intactas:

| Modelo | Parametros | Target | False-edit (menor es mejor) |
|---|---:|---:|---:|
| AIWriter-V1-4B-Check-Preview | 4B | 50,53 | 19,92% |

El autor indica que un conjunto de test reservado se usará para la evaluación cerrada de la release estable. No se han publicado resultados comparativos con otros modelos de corrección en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,3 GB para Q8_0 y 2,9 GB para Q5_K_M, más overhead del runtime.
- Cabe en GPU de consumo: una RTX 3060 de 12 GB, RTX 4060 Ti o superior ejecutan Q8_0 sin problema; Q5_K_M cabe en GPUs de 4 GB o incluso en inferencia por CPU.
- El autor afirma que funciona en un portátil corriente, en modo local y sin conexión.
- Despliegue recomendado: motor 42model con la app AIWriter, que descubre el modelo automáticamente. Al ser GGUF, también es compatible con llama.cpp y runtimes que carguen este formato; el tag `endpoints_compatible` sugiere compatibilidad con APIs de endpoints.
- No se publican cifras de latencia ni throughput. La salida recomendada es de 192 tokens, coherente con la corrección frase a frase.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| AIWriter-V1-4B-Check-Preview | 4B | 4.096 | Corrección de pruebas en chino con baja falsa edición | AIWriter Model License 1.0 (comercial requiere licencia) | GGUF en Hugging Face y ModelScope |
| Qwen3-4B (base) | 4B | no disponible en la informacion | Modelo generalista multilingüe | Apache-2.0 | Pesos abiertos en Hugging Face |
| Modelos de corrección chinos de propósito general | no disponible | no disponible | Corrección y pulido estilístico | no disponible | no disponible |

La información proporcionada no incluye resultados de benchmarks de alternativas comparables, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Es un corrector a nivel de frase: los documentos largos deben segmentarse y reensamblarse desde la aplicación; no procesa documentos completos de una vez.
- Solo corrige errores objetivos; no reescribe ni pule el estilo, por lo que no sirve como herramienta de mejora literaria.
- Entrenado predominantemente con prosa formal en chino simplificado: no se han evaluado sistemáticamente jerga de internet, dialectos ni chino clásico.
- Tasa de falsa edición del 19,92% sobre frases sin errores: aproximadamente una de cada cinco frases correctas puede sufrir una modificación no deseada, algo crítico en flujos editoriales sin revisión humana posterior.
- Los resultados publicados corresponden al conjunto de desarrollo público; el test reservado aún no se ha divulgado, por lo que las cifras pueden no reflejar el rendimiento final.
- Licencia restrictiva para producción: el uso comercial requiere licencia específica de 42ailab; el uso académico y personal es gratuito.
- Versión preview no finalizada: será reemplazada por la release estable y el repositorio quedará marcado como superado.
- Monolingüe: no soporta otros idiomas.
- Riesgo de alucinación inherente a los modelos generativos, mitigado en parte por el entrenamiento de contención pero no eliminado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/42ailab/AIWriter-V1-4B-Check-Preview
- Modelo en ModelScope: https://modelscope.cn/models/42ailab/AIWriter-V1-4B-Check-Preview
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Web de 42ailab: https://42ailab.com
- Motor de inferencia 42model: https://42model.com
- Aplicación AIWriter: https://aiwriter.cn
- Licencia (archivo LICENSE en el repositorio): https://huggingface.co/42ailab/AIWriter-V1-4B-Check-Preview/blob/main/LICENSE

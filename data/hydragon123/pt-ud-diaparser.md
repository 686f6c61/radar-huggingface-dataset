# Hydragon123/pt-ud-diaparser

## Resumen

pt-ud-diaparser es un modelo de análisis sintáctico de dependencias (dependency parsing) para portugués, desarrollado por el usuario Hydragon123. Se trata de un parser biafín entrenado con la librería diaparser sobre los treebanks Portuguese-Bosque y Portuguese-GSD del proyecto Universal Dependencies, ambos bajo licencia CC BY-SA 4.0. El modelo utiliza BERTimbau (neuralmind/bert-base-portuguese-cased) como codificador, lo que le permite aprovechar representaciones contextuales del portugués para asignar estructuras de dependencias a nivel de palabra.

El modelo resuelve la tarea de predecir, para cada token de una oración, su cabeza sintáctica y la relación de dependencia correspondiente, operando sobre palabras escritas. Es relevante para pipelines de procesamiento de lenguaje natural en portugués que necesiten análisis gramatical, extracción de relaciones o preprocesamiento lingüístico. El repositorio ocupa 1.0 GB y se distribuye con pesos en formato pickle (carga con `Parser.load`) y exportación opcional a ONNX.

Se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, orientado a investigación y herramientas lingüísticas más que a despliegue generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parser biafín sobre codificador transformer BERT (BERTimbau base) |
| Parametros totales | no disponible (el codificador base BERTimbau base ronda los 110 M, dato no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinámica (exportación ONNX); fp32 en ONNX |
| Idiomas soportados | portugués (pt) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | pickle (diaparser) y ONNX exportable |

## Arquitectura y entrenamiento

El modelo es un dependency parser de tipo biafín implementado con diaparser, que combina un codificador BERTimbau (BERT base en portugués, en minúsculas y mayúsculas, con tokenización propia) con una capa de scoring biafín para puntuar arcos y etiquetas de dependencia. El entrenamiento se realizó sobre los treebanks Universal Dependencies Portuguese-Bosque y Portuguese-GSD, ambos con licencia CC BY-SA 4.0, durante 30 épocas en una GPU Colab T4.

Un detalle técnico destacable es el tratamiento de palabras escritas: cada contracción (por ejemplo, "do" = "de" + "o") se considera una única palabra cuya cabeza y relación corresponden a la parte que se adjunta fuera de ella, y las palabras cortadas por guion u otra puntuación (por ejemplo, "quarta-feira") enlazan sus piezas con la última mediante la relación `wp`. El script de entrenamiento (`train_dependency.py`, con `--lang pt`) está incluido en el repositorio y también en el proyecto Natural-Syntax-LSP. No se especifican en la información disponible datos sobre volumen de tokens, composición del dataset más allá de los dos treebanks, ni uso de RLHF o DPO.

## Capacidades

- Análisis de dependencias sintácticas a nivel de palabra para portugués: asignación de cabeza y relación de dependencia a cada token.
- Manejo de contracciones y palabras compuestas con guion según las convenciones descritas (relación `wp` para piezas cortadas).
- Procesamiento de oraciones del treebank UD Portuguese-GSD (evaluado sobre las 1200 oraciones de test).
- Exportación a ONNX para despliegue optimizado, con soporte de cuantización int8 dinámica.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo más allá del portugués.

## Casos de uso

- Preprocesamiento lingüístico en pipelines de NLP en portugués: el parser etiqueta cada palabra con su cabeza y relación, lo que permite construir árboles de dependencias para tareas posteriores como extracción de relaciones o análisis de sentimiento a nivel de cláusula.
- Extracción de relaciones y eventos: a partir de los arcos de dependencia se pueden identificar sujetos, objetos y modificadores en textos portugueses, útil en sistemas de información y monitorización de medios.
- Análisis gramatical asistido para herramientas educativas: el modelo puede señalar la estructura sintáctica de una oración portuguesa, sirviendo de base para correctores o tutores de lengua.
- Construcción de treebanks y anotación semiautomática: dado que se entrenó sobre UD Portuguese-Bosque y GSD, puede usarse para preanotar corpus nuevos en portugués y acelerar la revisión humana.
- Integración en entornos con recursos limitados mediante ONNX int8: la versión cuantizada dinámica permite desplegar el parser con menor huella de memoria, adecuada para servicios en CPU.
- Investigación en sintaxis computacional del portugués: el modelo y su script de entrenamiento permiten reproducir experimentos y comparar variantes de codificador o treebank.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre UD Portuguese-GSD test (1200 oraciones, palabras escritas, puntuación excluida):

| Metrica | ONNX fp32 | ONNX int8 dinámica |
|---|---|---|
| UAS | 92.6 | 92.1 |
| LAS | 89.0 | 87.8 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1.0 GB, compatible con GPUs de gama media.
- GPU recomendadas: el entrenamiento se realizó en una Colab T4, por lo que una T4 o superior es suficiente para inferencia; no se especifican requisitos adicionales.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio y el codificador BERT base, aunque no se confirma en la model card.
- Opciones de despliegue: diaparser (`Parser.load("pt_ud.bertimbau")`, con pickle de confianza y `weights_only=False`) y exportación a ONNX mediante `export_model.py --mode dependency`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, existirían otros parsers de dependencias para portugués basados en BERTimbau o en modelos de Universal Dependencies, pero no se aportan datos de parámetros, contexto, rendimiento ni licencia que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | UAS/LAS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pt-ud-diaparser | no disponible | no disponible | 92.6 / 89.0 (GSD test) | CC BY-SA 4.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado exclusivamente en análisis de dependencias en portugués; no es un modelo generativo ni conversacional.
- Entrenado únicamente sobre Portuguese-Bosque y Portuguese-GSD, por lo que su cobertura puede degradarse en dominios o registros alejados de esos treebanks.
- La carga con pickle requiere confianza en el origen del archivo (`weights_only=False`), lo que implica un riesgo de seguridad si el repositorio no es de confianza.
- La licencia CC BY-SA 4.0 impone compartir bajo la misma licencia las obras derivadas y exige atribución; conviene revisar las implicaciones para uso comercial.
- No se documentan sesgos específicos ni tasas de alucinación (no aplica al ser una tarea discriminativa), pero la calidad depende de la tokenización y del tratamiento de contracciones y palabras con guion.
- No se especifican límites de longitud de contexto ni comportamiento con oraciones muy largas.
- El modelo tiene cero descargas y cero likes, sin señales de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hydragon123/pt-ud-diaparser
- Repositorio diaparser: https://github.com/Unipisa/diaparser
- Proyecto Natural-Syntax-LSP: https://github.com/WilliamMorales1/Natural-Syntax-LSP
- Modelo base BERTimbau: https://huggingface.co/neuralmind/bert-base-portuguese-cased
- Universal Dependencies: https://universal-dependencies.org/

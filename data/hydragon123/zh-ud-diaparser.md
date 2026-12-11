# Hydragon123/zh-ud-diaparser

## Resumen

zh-ud-diaparser es un analizador de dependencias a nivel de carácter para chino (simplificado y tradicional), desarrollado por el usuario Hydragon123 y publicado en Hugging Face. Se trata de un ajuste fino de hfl/chinese-roberta-wwm-ext mediante la librería diaparser, que implementa un parser biafino sobre representaciones contextuales de RoBERTa. El modelo no es un generador de texto: es un componente especializado de análisis sintáctico que predice cabezas y relaciones de dependencia entre unidades léxicas, aprendiendo además las fronteras de palabra de forma conjunta.

La relevancia del modelo reside en su enfoque a nivel de carácter: en lugar de depender de un segmentador de palabras externo (problemático en chino), las unidades dentro de una misma palabra apuntan a la última unidad de esa palabra con la relación `wp`, de modo que la segmentación emerge del propio proceso de parsing. Se entrenó sobre los árboles de Universal Dependencies Chinese-GSD y Chinese-GSDSimp, y reporta UAS 86,9 y LAS 83,3 en el conjunto de test completo de GSD (500 frases) en formato ONNX fp32.

El repositorio ocupa 0,9 GB y tiene un uso muy limitado (0 descargas, 0 likes en el momento de la consulta). Es una herramienta de nicho para pipelines de procesamiento de lenguaje natural en chino, análisis sintáctico y tareas downstream que requieran estructura gramatical, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa) con capa de parsing biafino (diaparser) |
| Parametros totales | no disponible (modelo base: chinese-roberta-wwm-ext; tamano del repo 0,9 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (ONNX) e int8 parcial (encoder excepto capas feed-forward de los bloques 6-8; 247 MB) |
| Idiomas soportados | chino (simplificado y tradicional) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | pickle (carga con `Parser.load("zh_ud.mbert")`, `weights_only=False`), exportable a ONNX |

## Arquitectura y entrenamiento

El modelo combina un encoder transformer tipo RoBERTa (hfl/chinese-roberta-wwm-ext, preentrenado con enmascaramiento de palabras completas en chino) con una capa de parsing biafino supervisada, tal como la implementa diaparser. La entrada se procesa a nivel de carácter, y el modelo aprende simultáneamente las dependencias sintácticas y las fronteras de palabra: las unidades internas de una palabra apuntan a la última unidad de esa palabra mediante la relación `wp`. Esta decisión de diseño evita depender de un segmentador externo y hace que la segmentación sea una salida derivada del parsing.

El entrenamiento se realizó sobre los treebanks Chinese-GSD y Chinese-GSDSimp de Universal Dependencies, con el script `train_zh_dependency.py` incluido en el repositorio, que descarga los datos UD, los convierte a caracteres y ejecuta diaparser. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO, algo esperable dado que no es un modelo generativo. La innovación destacable es el esquema conjunto de segmentación y parsing a nivel de carácter, junto con la posibilidad de exportación a ONNX y cuantización parcial int8.

## Capacidades

- Análisis de dependencias sintácticas (predicción de cabeza y relación para cada unidad) en chino simplificado y tradicional.
- Segmentación de palabras aprendida de forma conjunta mediante la relación `wp`, sin segmentador externo.
- Procesamiento a nivel de carácter, robusto ante variaciones de segmentación.
- Exportación a ONNX para despliegue en entornos de inferencia optimizados.
- Cuantización parcial int8 (encoder excepto capas feed-forward de los bloques 6-8) para reducir el tamaño a 247 MB.
- No soporta generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-step: es un componente discriminativo de parsing.
- Capacidad multilingüe limitada al chino; no disponible para otras lenguas.

## Casos de uso

- Análisis sintáctico en pipelines de NLP en chino: el modelo produce árboles de dependencia con etiquetas UD que pueden alimentar tareas downstream como extracción de relaciones o análisis de sentimiento basado en estructura.
- Segmentación de palabras en chino: al aprender las fronteras de palabra con la relación `wp`, puede usarse como segmentador derivado del parsing en textos sin espacios.
- Preprocesamiento para sistemas de traducción automática: los árboles de dependencia y la segmentación pueden mejorar la calidad de sistemas neuronales que explotan estructura sintáctica.
- Análisis gramatical educativo: generación de árboles de dependencia para herramientas de aprendizaje de chino, mostrando relaciones sujeto-verbo-objeto y modificadores.
- Extracción de información estructurada: identificar sujetos, objetos y modificadores en documentos chinos para construir tripletas o bases de conocimiento.
- Despliegue en entornos con recursos limitados: la versión ONNX int8 parcial (247 MB) permite ejecutar el parser en CPU o GPUs de gama baja para procesamiento por lotes.
- Investigación en lingüística computacional: evaluación de modelos de parsing a nivel de carácter frente a enfoques basados en palabras en chino.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Metrica | Resultado |
|---|---|---|
| GSD, primeras 300 frases (spans de palabra deben coincidir con gold) | UAS | 85,6 |
| GSD, primeras 300 frases | LAS | 82,3 |
| GSDSimp, primeras 300 frases | UAS | 85,5 |
| GSDSimp, primeras 300 frases | LAS | 82,2 |
| GSD test completo (500 frases), ONNX fp32 | UAS | 86,9 |
| GSD test completo (500 frases), ONNX fp32 | LAS | 83,3 |
| GSD test completo, int8 parcial (247 MB) | UAS | 85,9 |
| GSD test completo, int8 parcial (247 MB) | LAS | 81,9 |

No se han publicado resultados comparativos con otros parsers en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo ocupa 0,9 GB en disco; en fp32 requiere aproximadamente 1-2 GB de VRAM, y la versión int8 parcial unos 247 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090, A100 o H100 son más que suficientes. El modelo es pequeño y no requiere GPUs de datacenter.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para procesamiento por lotes.
- Opciones de despliegue: diaparser con PyTorch (`Parser.load`), ONNX Runtime para la versión exportada, y el script `export_model.py --mode dependency` para generar el grafo ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un encoder de tamaño base, se espera un throughput alto en GPU y moderado en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zh-ud-diaparser | Parser de dependencias a nivel de carácter (RoBERTa + biafino) | Chino | no disponible | cc-by-sa-4.0 | Hugging Face |
| Stanza (Stanford) | Parser de dependencias y pipeline UD | Multilingüe (incluye chino) | no aplica | Apache 2.0 | GitHub, pip |
| spaCy (modelos zh) | Pipeline NLP con parser de dependencias | Chino | no aplica | MIT | pip, GitHub |
| UDPipe | Parser de dependencias UD | Multilingüe | no aplica | MPL 2.0 | GitHub, web |

No se dispone de datos de rendimiento comparativos entre estos sistemas en la información proporcionada; la comparación se limita a tipo, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse solo con UD Chinese-GSD y GSDSimp, puede reflejar los sesgos de dominio y registro de esos treebanks (mayoritariamente texto periodístico y de dominio general).
- Riesgo de alucinación: no aplica en el sentido generativo, pero el parser puede producir árboles sintácticamente inválidos o incorrectos en dominios alejados del entrenamiento (texto coloquial, redes sociales, lenguaje técnico).
- Limitaciones de contexto o idioma: solo chino; no se especifica la longitud máxima de entrada soportada.
- Restricciones de licencia: cc-by-sa-4.0 exige atribución y compartir bajo la misma licencia las obras derivadas; es importante para uso comercial, ya que puede obligar a licenciar el producto derivado bajo cc-by-sa-4.0.
- Carga con pickle: `Parser.load("zh_ud.mbert")` requiere `weights_only=False`, lo que implica confiar en el archivo; se recomienda verificar la integridad y usar la exportación ONNX en producción.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria ni mantenimiento demostrado.
- La cuantización int8 parcial reduce el rendimiento (LAS de 83,3 a 81,9), un compromiso a considerar según el caso de uso.
- No es un modelo generativo: no debe emplearse para tareas de generación, diálogo o razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hydragon123/zh-ud-diaparser
- Modelo base: https://huggingface.co/hfl/chinese-roberta-wwm-ext
- Repositorio diaparser: https://github.com/Unipisa/diaparser
- Proyecto Natural-Syntax-LSP: https://github.com/WilliamMorales1/Natural-Syntax-LSP
- Universal Dependencies: https://universaldependencies.org/

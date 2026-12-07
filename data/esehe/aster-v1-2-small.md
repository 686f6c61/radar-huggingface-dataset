# esehe/Aster-v1.2-small

## Resumen

Aster-v1.2-small es un modelo de lenguaje compacto en formato ONNX, publicado por el usuario esehe en Hugging Face, especializado en japones y distribuido bajo licencia CC-BY-SA-4.0. El repositorio contiene unicamente dos variantes de pesos (int8 de unos 29 MB y fp32 de unos 107 MB) junto con el vocabulario en formato hexadecimal TSV, lo que situa el modelo en la categoria de los modelos muy pequenos, aptos para inferencia en CPU y entornos con recursos limitados.

El modelo se presenta como un derivado de destilacion: parte de un preentrenamiento propio sobre shion-v4.2-small (no publicado) y utiliza como profesor parcial a zenz-v3.2-small, un modelo japones de la familia zenz de Miwa-Keita, cuyas salidas de conversion se emplean como parte del objetivo de aprendizaje. El corpus de entrenamiento combina FineWeb-2 en japones, Wikipedia y proyectos hermanos, Aozora Bunko, Tatoeba, libros blancos del gobierno japones y una pequena proporcion (alrededor del 1%) de texto sintetico generado con LLM bajo licencia Apache-2.0.

La relevancia de este modelo reside en su enfoque de despliegue: al entregarse exclusivamente en ONNX con manifiesto y vocabulario separados, esta pensado para integrarse en pipelines de inferencia ligeros, sin dependencia de frameworks de pesos propietarios. No obstante, la informacion publica es muy escasa: no se declaran parametros, contexto, benchmarks ni pipeline de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de lenguaje, segun el formato de pesos; no confirmado por el autor) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 y fp32 (variantes publicadas) |
| Idiomas soportados | japones (ja) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX (con manifiesto JSON y vocabulario en TSV hexadecimal) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna en la model card. Por el formato de entrega (ONNX con manifiesto y vocabulario separado) y el tamano de los artefactos (29 MB en int8, 107 MB en fp32), se trata de un modelo de lenguaje de escala muy reducida, probablemente en el rango de decenas de millones de parametros, aunque el autor no confirma la cifra. El pipeline de Hugging Face no esta declarado, lo que impide clasificarlo automaticamente como causal LM o masked LM.

El entrenamiento combina dos fuentes de senal: por un lado, un preentrenamiento propio sobre shion-v4.2-small (modelo no publicado) como inicializacion; por otro, destilacion parcial desde zenz-v3.2-small, cuyas salidas de conversion se usan como parte del objetivo. El corpus incluye FineWeb-2 japones (ODC-BY 1.0), Wikipedia, Wikibooks, Wiktionary y Wikinews en japones, Aozora Bunko, Tatoeba, libros blancos gubernamentales y aproximadamente un 1% de texto sintetico generado con LLM Apache-2.0 via DeepInfra. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en japones: el unico idioma declarado es ja, por lo que el uso fuera de ese idioma no esta soportado ni validado.
- Correccion y conversion de texto japones: la referencia a zenz-v3.2-small como profesor de destilacion sugiere que el modelo puede haberse orientado a tareas de conversion de kana a kanji o normalizacion ortografica, aunque el autor no lo confirma explicitamente.
- Inferencia ligera en CPU: el formato ONNX y el tamano reducido permiten ejecucion sin GPU.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; solo japones.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Normalizacion ortografica de texto japones en pipelines de preprocesamiento: el modelo, por su herencia de destilacion desde zenz-v3.2-small, puede emplearse para convertir o corregir texto kana-kanji antes de alimentar un modelo mayor, reduciendo coste frente a usar un LLM grande para esa tarea.
- Correccion de subtitulos o transcripciones en japones: dado su tamano, puede ejecutarse en el mismo servidor que el sistema de ASR para limpiar la salida sin anadir latencia significativa.
- Preprocesamiento en buscadores y sistemas de recuperacion en japones: normalizar consultas y documentos antes de la indexacion, aprovechando la inferencia en CPU y el bajo consumo de memoria.
- Filtrado y etiquetado de corpus japoneses: clasificar o limpiar grandes volumenes de texto (por ejemplo, FineWeb-2 japones) en entornos sin GPU, donde un modelo de 29 MB int8 permite procesar millones de documentos.
- Prototipado y educacion: servir como modelo de referencia para experimentar con inferencia ONNX en japones sin necesidad de infraestructura dedicada.
- Componente en aplicaciones embebidas o de borde: integracion en dispositivos con recursos limitados donde no cabe un modelo de varios GB, siempre que la tarea sea de alcance acotado y en japones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en la variante int8 (29 MB de pesos) y alrededor de 0,2 GB en fp32 (107 MB), sin contar overhead del runtime.
- GPU recomendadas: no se requiere GPU; cualquier GPU consumer (incluso integradas) puede ejecutarlo, pero el modelo esta disenado para CPU.
- Cabe en GPU consumer: si, en cualquier GPU con al menos unos cientos de MB libres, y en CPU sin problemas.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), con soporte para carga del manifiesto y vocabulario incluidos; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; al tratarse de un modelo de decenas de MB, se espera latencia muy baja en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Aster-v1.2-small | no disponible | no disponible | ja | CC-BY-SA-4.0 | ONNX (int8/fp32) | Hugging Face, 60 descargas |
| zenz-v3.2-small (profesor de destilacion) | no disponible en esta ficha | no disponible | ja | CC-BY-SA-4.0 | GGUF | Hugging Face (Miwa-Keita) |
| shion-v4.2-small (inicializacion) | no disponible | no disponible | ja | no disponible (privado) | no disponible | No publicado |

La comparacion cuantitativa no es posible con los datos disponibles; la unica referencia solida es que Aster-v1.2-small se destila parcialmente de zenz-v3.2-small y se inicializa desde shion-v4.2-small.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre corpus web y wikis japonesas, es probable que herede sesgos presentes en esas fuentes.
- Riesgo de alucinacion: no evaluado; en un modelo de este tamano el riesgo de generar contenido incorrecto con apariencia de veracidad es alto, especialmente fuera de tareas de normalizacion.
- Limitaciones de contexto e idioma: solo japones declarado; la longitud de contexto no se especifica, lo que impide garantizar el manejo de entradas largas.
- Restricciones de licencia: CC-BY-SA-4.0 exige atribucion y compartir bajo la misma licencia las obras derivadas; es necesario revisar las implicaciones para uso comercial y para la combinacion con otros componentes.
- Caveats para produccion: no hay pipeline declarado, ni benchmarks, ni documentacion de arquitectura; el modelo tiene 0 likes y 60 descargas, lo que indica escasa validacion por la comunidad. Ademas, parte del entrenamiento usa salidas de otro modelo (zenz-v3.2-small) y texto sintetico, lo que puede introducir artefactos de destilacion. La fecha de creacion del repositorio (2026) y la falta de versionado de la model card limitan la trazabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/esehe/Aster-v1.2-small
- Profesor de destilacion (zenz-v3.2-small, GGUF): https://huggingface.co/Miwa-Keita/zenz-v3.2-small-gguf
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Aozora Bunko: https://www.aozora.gr.jp/
- Tatoeba: https://tatoeba.org/

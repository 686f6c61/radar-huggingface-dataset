# mradermacher/Qwen3.5-9B-RP-Uncensored-GGUF

## Resumen

Qwen3.5-9B-RP-Uncensored-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo base master-is-six/Qwen3.5-9B-RP-Uncensored, un modelo de 9.197.093.888 parametros (aproximadamente 9,2 mil millones) afinado para roleplay, escritura creativa e interaccion conversacional sin rechazos. El trabajo de cuantizacion lo firma mradermacher, un publicador habitual de versiones GGUF de modelos open source, mientras que el modelo original procede del usuario master-is-six. La relevancia de esta publicacion radica en que pone a disposicion de equipos con hardware modesto un modelo de 9B con capacidades multimodales (vision y lenguaje) y un comportamiento sin filtros, listo para ejecutarse con llama.cpp y derivados.

El modelo se distribuye bajo licencia Apache 2.0 y esta etiquetado con los idiomas ingles y chino. Incluye archivos mmproj separados para el procesamiento de imagenes, lo que confirma su naturaleza de modelo vision-lenguaje (VLM). La ficha tecnica del autor lo describe como "abliterated" y "zero-refusal", terminos que indican que se han eliminado o atenuado los mecanismos de rechazo del modelo original mediante tecnicas de abliteracion, y que incorpora un modo dual de comportamiento sin censura.

Esta ficha cubre exclusivamente la version cuantizada en GGUF publicada por mradermacher. Los detalles sobre el entrenamiento original, la composicion del dataset y los resultados de evaluacion no estan disponibles en la informacion proporcionada, por lo que se indican como no disponibles en las secciones correspondientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la de Qwen3.5; detalles no disponibles) |
| Parametros totales | 9.197.093.888 (aproximadamente 9,2 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base se distribuye en formato transformers |
| Tamano del repositorio | 85,6 GB (incluye todas las cuantizaciones y los archivos mmproj) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su vinculacion con la familia Qwen3.5 y su naturaleza multimodal (VLM), confirmada por la presencia de archivos mmproj para el codificador de vision. El modelo base master-is-six/Qwen3.5-9B-RP-Uncensored se describe como "post-trained", "abliterated" y "dual-mode-uncensored", lo que sugiere un proceso de ajuste posterior sobre un modelo Qwen3.5 de 9B en el que se han aplicado tecnicas de abliteracion para reducir los rechazos y se ha incorporado un modo dual de comportamiento. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal.

El trabajo de mradermacher consiste en la cuantizacion estatica del modelo base a formato GGUF. La model card indica que las cuantizaciones con imatrix (ponderadas) estan disponibles en un repositorio separado (Qwen3.5-9B-RP-Uncensored-i1-GGUF), y que las cuantizaciones de este repositorio son estaticas. Se incluyen archivos mmproj en Q8_0 y f16 para preservar las capacidades multimodales en el formato GGUF.

## Capacidades

- Generacion de texto conversacional y creativo, con enfasis en roleplay y escritura creativa.
- Procesamiento multimodal de imagenes y texto (VLM), gracias a los archivos mmproj incluidos.
- Comportamiento sin rechazos ("zero-refusal") y modo dual sin censura ("dual-mode-uncensored"), orientado a interacciones sin filtros.
- Soporte de conversaciones multi-turno, adecuado para interfaces tipo SillyTavern.
- Capacidades multilingues limitadas a ingles y chino.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Roleplay conversacional: el modelo esta afinado especificamente para interpretar personajes y mantener conversaciones multi-turno coherentes, por lo que encaja en plataformas como SillyTavern con contexto conversacional persistente.
- Escritura creativa asistida: adecuado para generar narrativa, dialogos y descripciones sin las restricciones habituales de los modelos alineados, lo que resulta util en ficcion adulta o generos que suelen activar rechazos.
- Prototipado de asistentes sin filtros: equipos que investigan el comportamiento de modelos sin alineacion pueden desplegarlo en local para estudiar respuestas y sesgos en entornos controlados.
- Analisis de imagenes con descripcion libre: gracias a los archivos mmproj, puede procesar imagenes y generar descripciones o narrativas a partir de ellas sin restricciones de contenido.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_S y Q4_K_M (5,6 y 5,9 GB) permiten ejecutar el modelo en GPU consumer de 8 GB o en CPU con llama.cpp, lo que facilita pruebas locales sin infraestructura dedicada.
- Generacion de contenido en ingles y chino: util para aplicaciones bilingues de escritura creativa o atencion conversacional en esos dos idiomas.
- Investigacion sobre abliteracion: sirve como referencia para comparar el comportamiento de un modelo abliterado frente a su version original en tareas de rechazo y seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K aproximadamente 4,1 GB; Q3_K_S 4,5 GB; Q3_K_M 4,9 GB; Q3_K_L 5,3 GB; IQ4_XS 5,5 GB; Q4_K_S 5,6 GB; Q4_K_M 5,9 GB; Q5_K_S 6,6 GB; Q5_K_M 6,8 GB; Q6_K 7,7 GB; Q8_0 9,9 GB; f16 18,5 GB. Los archivos mmproj anaden 0,7 GB (Q8_0) o 1,0 GB (f16).
- GPU recomendadas: para cuantizaciones Q4 y Q5, GPU consumer como RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4070; para Q8_0, RTX 4080/4090 o GPU de 16 GB o mas; para f16, A100, H100 o RTX 4090 con 24 GB.
- Cabe en GPU consumer: si, las cuantizaciones Q2 a Q5 caben en GPU de 6 a 8 GB; Q4_K_M es la opcion recomendada por el autor para velocidad y calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, se puede comparar con el modelo base del que deriva:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-RP-Uncensored-GGUF (este) | 9,2B | no disponible | Apache 2.0 | GGUF | Cuantizado por mradermacher, multimodal, sin filtros |
| master-is-six/Qwen3.5-9B-RP-Uncensored | 9,2B | no disponible | Apache 2.0 | transformers | Modelo base sin cuantizar |
| Qwen3.5-9B (original) | 9,2B | no disponible | no disponible | no disponible | Modelo de referencia de la familia; detalles no disponibles |

## Limitaciones y advertencias

- Modelo abliterado y "zero-refusal": no aplica los filtros de seguridad habituales, por lo que puede generar contenido ofensivo, explicito o danino; no es adecuado para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion: al ser un modelo de 9B afinado para creatividad, la precision factual puede ser limitada; no se recomienda para tareas que exijan exactitud verificable sin supervision.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Longitud de contexto no disponible; conviene verificar el limite real antes de disenar aplicaciones con contextos largos.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales o las politicas de la plataforma de despliegue; la responsabilidad recae en el integrador.
- La model card no documenta sesgos conocidos, datos de entrenamiento ni evaluaciones de seguridad; la ausencia de esta informacion es en si misma un caveat para produccion.
- El repositorio ocupa 85,6 GB por incluir todas las cuantizaciones; conviene descargar solo el archivo necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.5-9B-RP-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Qwen3.5-9B-RP-Uncensored-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Qwen3.5-9B-RP-Uncensored-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests

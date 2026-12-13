# mradermacher/Huihui-Qwen4-35B-A3B-abliterated-i1-GGUF

## Resumen

Huihui-Qwen4-35B-A3B-abliterated-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo huihui-ai/Huihui-Qwen4-35B-A3B-abliterated. Se trata de una variante "abliterated" (con las capas de rechazo atenuadas mediante la tecnica de abliteration, que elimina la direccion de activacion asociada a respuestas negativas) del modelo Qwen4-35B-A3B, un transformer de tipo mixture of experts (MoE) con 56.376.690.560 parametros totales segun los pesos safetensors del modelo base. La nomenclatura "35B-A3B" indica 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, aunque los safetensors del repositorio base declaran 56,4 mil millones totales.

El modelo resuelve el problema de disponer de un LLM conversacional sin las restricciones de rechazo tipicas de los modelos alineados, empaquetado en formato GGUF para su ejecucion local con llama.cpp y derivados. La relevancia actual reside en que ofrece cuantizaciones con calibracion imatrix (i1) sobre un modelo MoE grande, lo que permite desplegarlo en hardware de consumo con perdida de calidad controlada, y en que el repositorio acumula 14.730 descargas, lo que indica interes real en la comunidad.

El autor de las cuantizaciones es mradermacher, no el desarrollador original del modelo. El modelo base procede de huihui-ai, que a su vez deriva de la familia Qwen4 de Alibaba. La licencia declarada es Apache 2.0. La model card solo declara el idioma ingles y no incluye informacion sobre arquitectura interna, contexto, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer tipo mixture of experts (MoE), segun la nomenclatura A3B del modelo base |
| Parametros totales | 56.376.690.560 (safetensors del modelo base) |
| Parametros activos | aproximadamente 3 mil millones por token (inferido de la nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_M, i1-Q3_K_S, i1-IQ3_S, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

La model card del repositorio de cuantizaciones no describe la arquitectura interna del modelo. Por la nomenclatura del modelo base (Qwen4-35B-A3B) se deduce un transformer de tipo mixture of experts con aproximadamente 35 mil millones de parametros y unos 3 mil millones activos por token, aunque los safetensors declaran 56,4 mil millones totales, discrepancia que la informacion disponible no permite resolver. El modelo base es una version abliterated: se han modificado los pesos para eliminar la direccion de activacion responsable de los rechazos, de modo que el modelo deja de negarse a responder ante determinadas peticiones.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas concretas del modelo base. Las cuantizaciones de este repositorio emplean calibracion imatrix (importancia por matriz) para las variantes i1, lo que mejora la calidad respecto a cuantizaciones estaticas del mismo tamano. El autor indica que las cuantizaciones estaticas estan en un repositorio separado y que, al tratarse de un modelo con vision, los ficheros mmproj, si existen, residen en ese repositorio estatico.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta "conversational" del repositorio.
- Modo sin censura: al estar abliterated, no aplica los rechazos tipicos de los modelos alineados.
- Capacidad de vision: la model card indica explicitamente que es un modelo de vision, con ficheros mmproj en el repositorio estatico.
- Razonamiento y codigo: no confirmado en la informacion disponible; la model card no lo detalla.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: la model card solo declara ingles; el resto de idiomas no esta confirmado.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local de un LLM conversacional grande: con la cuantizacion i1-Q4_K_M (37,0 GB) o i1-Q4_K_S (35,3 GB) se puede ejecutar un MoE de decenas de miles de millones de parametros en estaciones de trabajo con suficiente RAM o VRAM, usando llama.cpp.
- Investigacion sobre alineacion y seguridad: la variante abliterated permite estudiar el comportamiento del modelo sin capas de rechazo, comparandolo con el modelo original para analizar que direcciones de activacion codifican la negativa a responder.
- Generacion de contenido creativo sin restricciones: util para escritura de ficcion, guiones o narrativa que requiera tematicas que los modelos alineados suelen declinar.
- Prototipado de asistentes conversacionales en ingles: el modelo declara soporte de ingles y etiqueta conversacional, adecuado para bots de chat multi-turno en ese idioma.
- Procesamiento de imagenes con descripcion textual: al ser un modelo de vision, puede emplearse para tareas de imagen a texto si se descargan los ficheros mmproj del repositorio estatico y se usa un runtime compatible.
- Experimentacion con cuantizaciones de baja precision: las variantes IQ1 e IQ2 (20,8 a 25,0 GB) permiten probar el modelo en equipos con menos memoria, aceptando la perdida de calidad que el propio autor advierte.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio ofrece 23 variantes i1 mas el fichero imatrix, lo que facilita estudios de la relacion tamano-calidad en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: i1-IQ1_S 20,8 GB; i1-IQ2_M 25,0 GB; i1-IQ3_M 28,2 GB; i1-IQ4_XS 32,0 GB; i1-Q4_K_S 35,3 GB; i1-Q4_K_M 37,0 GB; i1-Q5_K_M 41,9 GB; i1-Q6_K 52,0 GB.
- GPU recomendadas: no especificadas por el autor. Por tamano, las cuantizaciones Q4 requieren del orden de 35-37 GB, lo que encaja en una A100 40 GB o una H100; las variantes IQ2 e IQ3 caben en GPUs de 24 GB solo si se combinan con offload a RAM del sistema.
- GPU de consumo: ninguna GPU consumer individual (16-24 GB) aloja las cuantizaciones completas; es necesario repartir capas entre VRAM y RAM del sistema o usar las variantes IQ1/IQ2 con offload parcial.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, llama-cpp-python) por el formato GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si se dispone de hardware suficiente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated-i1-GGUF (este) | 56,4 mil millones (safetensors) | ~3 mil millones | no disponible | apache-2.0 | GGUF i1 | 23 cuantizaciones, vision, abliterated |
| Huihui-Qwen4-35B-A3B-abliterated (base) | 56,4 mil millones | ~3 mil millones | no disponible | apache-2.0 | safetensors | modelo original sin cuantizar |
| Huihui-Qwen4-35B-A3B-abliterated-GGUF (estatico) | 56,4 mil millones | ~3 mil millones | no disponible | apache-2.0 | GGUF estatico | cuantizaciones sin imatrix, incluye mmproj |
| Qwen4-35B-A3B (original, no abliterated) | no disponible | ~3 mil millones | no disponible | no disponible | no disponible | modelo alineado del que deriva la cadena |

## Limitaciones y advertencias

- La abliteration elimina las capas de rechazo, por lo que el modelo puede generar contenido danino, ilegal o eticamente problematico sin filtros; no es apto para aplicaciones de cara al publico sin moderacion externa.
- Riesgo de alucinacion: no hay datos de evaluacion que cuantifiquen la fiabilidad factual del modelo; las cuantizaciones de baja precision (IQ1, IQ2) agravan este riesgo.
- La model card solo declara ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- No se dispone de la longitud de contexto, lo que impide planificar casos de uso con ventanas largas.
- Discrepancia de parametros: la nomenclatura indica 35B pero los safetensors declaran 56,4 mil millones; conviene verificar el modelo base antes de dimensionar hardware.
- Las cuantizaciones por debajo de Q4 pierden calidad de forma notable; el propio autor califica las IQ1 como "for the desperate" y las Q2_K_S como "very low quality".
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y su cadena de derivacion deben verificarse por si imponen condiciones adicionales.
- El repositorio ocupa 697,8 GB; descargar una sola cuantizacion requiere seleccionar el fichero concreto, no el repositorio completo.
- La fecha de creacion del repositorio (2026-12-10) y la denominacion Qwen4 deben tratarse con cautela: no hay verificacion independiente en la informacion disponible.

## Enlaces

- Repositorio de cuantizaciones i1: https://huggingface.co/mradermacher/Huihui-Qwen4-35B-A3B-abliterated-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Pagina de descargas del autor: https://hf.tst.eu/model#Huihui-Qwen4-35B-A3B-abliterated-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF

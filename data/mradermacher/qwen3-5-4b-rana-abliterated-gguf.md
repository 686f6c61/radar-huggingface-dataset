# mradermacher/Qwen3.5-4B-RANA-abliterated-GGUF

## Resumen

Qwen3.5-4B-RANA-abliterated-GGUF es la version cuantizada en formato GGUF de un modelo derivado de la familia Qwen3.5 de 4.000 millones de parametros, generada por el usuario mradermacher a partir del checkpoint abliterado publicado por el proyecto abliterant. El modelo combina dos rasgos: por un lado, es un modelo vision-lenguaje de la familia Qwen3.5 con modo de razonamiento (etiquetas think); por otro, ha sido sometido a abliteracion, una tecnica de edicion de pesos que elimina la direccion de rechazo del modelo para reducir sus negativas a responder peticiones.

El paquete proporciona cuantizaciones estaticas GGUF en un rango amplio (desde Q2_K de 2,1 GB hasta f16 de 8,8 GB) mas dos ficheros mmproj para el proyector multimodal, lo que permite ejecutar el modelo en CPU con llama.cpp o en GPU consumer con un consumo de VRAM muy contenido. Esta pensado para I+D local, pruebas de seguridad y despliegues de bajo recurso, no para entornos de produccion que exijan filtrado de contenido robusto.

Su relevancia ahora es doble: demuestra la madurez de la cadena de cuantizacion GGUF (incluido soporte multimodal y thinking) para un modelo de 4.326 millones de parametros, y sirve como caso de estudio sobre el efecto de la abliteracion en modelos pequenos con capacidad de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo de tipo Qwen3.5 (vision-lenguaje segun etiquetas de la model card); detalles internos no disponibles |
| Parametros totales | 4.326.350.848 (~4,33 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; proyector multimodal mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles); la model card solo declara "en" |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (quantizacion estatica, convert_type: hf) |

## Arquitectura y entrenamiento

La model card de esta repositorio no contiene informacion detallada sobre la arquitectura interna: se limita a identificar el modelo como derivado de Qwen3.5, con etiquetas "vision-language" y "thinking", y a confirmar que los pesos empaquetados tienen 4.326.350.848 parametros. La arquitectura exacta (numero de capas, dimension de atencion, mecanismo de vision, tipo de posicional encoding) no esta documentada en la informacion disponible, aunque por la nomenclatura Qwen3.5 se trata de un transformer decoder-only con cabecera multimodal y modo de razonamiento explicito.

Respecto al entrenamiento, identifica al modelo base como abliterant/Qwen3.5-4B-RANA-abliterated. La abliteracion es un procedimiento de edicion de pesos que identifica la direccion de caracteristica asociada al rechazo (tipicamente mediante derivacion de embeddings armonizados o calculo de la diferencia entre activaciones) y la proyecta fuera de los pesos de las capas, de forma que el modelo pierde la tendencia a negarse a responder. No se detallan en la model card los datos de entrenamiento originales del Qwen3.5 base, el numero de tokens vistos, la composicion del dataset ni si hubo RLHF o DPO. Tampoco se documenta el procedimiento exacto de abliteracion empleado (dataset de refusals utilizado, capas editadas, coeficiente de proyeccion).

En cuanto al tratamiento posterior, las cuantizaciones se han generado con el pipeline de cuantizacion del autor (quantize_version 2, output_tensor_quantised 1) sobre el checkout en safetensors del modelo base, produciendo ficheros GGUF independientes por tipo de cuantizacion y dos ficheros mmproj separados para el proyector multimodal. Existe ademas un repositorio complementario con cuantizaciones imatrix/weighted (i1-GGUF) para quien prefiera mayor calidad a igual tamano.

## Capacidades

- Generacion de texto conversacional multilingue en ingles como idioma declarado.
- Modo de razonamiento/thinking: la model card etiqueta el modelo con "thinking", lo que implica soporte para cadenas de razonamiento explicitas mediante etiquetas think internas.
- Capacidad vision-lenguaje: la etiqueta "vision-language" y la presencia de ficheros mmproj indican que el modelo puede procesar imagenes junto a texto en el mismo prompt.
- Conversacion multi-turno (etiqueta "conversational" y pipeline "endpoints_compatible").
- Compatibilidad con servidores de inferencia tipo OpenAI endpoints (etiqueta "endpoints_compatible").
- Al menos por la naturaleza Qwen3.5 del modelo base, es razonable esperar soporte de codigo y matemeticas basicas, aunque no se documenta explicitamente en la informacion disponible.
- Modelo abliterado: en la practica, menor probabilidad de producir negativas ante peticiones sensibles, lo que se puede explotar en investigacion de seguridad, red-team y generacion de contenido sin filtrado.

## Casos de uso

- Investigacion de seguridad en IA y red-team: la abliteracion permite usar el modelo como sujeto de pruebas para analizar como varian las tasas de refusal respecto al modelo original y evaluar sesgos residuales tras la edicion de pesos.
- Analisis de imagenes en local: con los ficheros mmproj Q8_0 o f16 se puede ejecutar un flujo de descripcion de imagenes, moderacion de contenido visual o extraccion de informacion de capturas y documentos escaneados en un portatil con GPU consumer.
- Prototipado de asistentes conversacionales privados: la cuantizacion Q4_K_M (2,9 GB) permite ejecutar el modelo en llama.cpp u Ollama en maquinas sin conexion, lo que resulta util para demos confidenciales donde no se quiere enviar datos a la nube.
- Evaluacion de cuantizacion y benchmarking comparativo por tamano: la variedad de quants (desde Q2_K hasta f16, con IQ4_XS intermedio) permite estudiar el compromiso calidad/latencia sobre un mismo modelo para publicar tablas de comparacion reproducibles.
- Generacion de datos sinteticos sin restricciones de negativa para I+D: util en pipelines de destilacion o aumento de datos donde se necesita explorar un espacio de respuestas mas amplio, siempre con un filtro posterior.
- Experimentos academicos de razonamiento multimodal: el modo thinking junto con la entrada visual permite estudiar la calidad del razonamiento en modelos pequenos (4,3 mil millones de parametros) sobre problemas de vinetas graficas o diagramas.
- Despliegue en dispositivos de borde: la cuantizacion Q3_K_S (2,2 GB) facilita la ejecucion en placas con VRAM compartida o mini-PC con 8 GB de RAM, aunque con menor calidad que Q4_K_M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K, MMMU ni de tareas de vision-lenguaje; el unico dato de rendimiento objetivo que aparece es la grafica de perplejidad de quantizaciones enlazada por el autor (https://www.nethype.de/huggingface_embed/quantpplgraph.png), que no contiene valores numericos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia (el calculo incluye pesos mas KV cache de contexto corto; el KV cache escala con la longitud de contexto, que no esta documentada):
  - Q2_K (2,1 GB): aproximadamente 3-4 GB de VRAM.
  - Q4_K_M (2,9 GB): aproximadamente 4-5 GB.
  - Q8_0 (4,7 GB): aproximadamente 6-7 GB.
  - f16 (8,8 GB): aproximadamente 10-11 GB.
  - Sumar 0,5 GB (mmproj Q8_0) o 0,8 GB (mmproj f16) si se usa entrada visual.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB (RTX 3060, RTX 4060, RTX 2070) es suficiente para Q4_K_M; para f16 se recomienda RTX 3080 12 GB o superior. En gama professional, A100 y H100 soportan f16 sin problemas, aunque para un modelo de 4,3 mil millones no se justifica el sobredimensionado salvo por concurrencia alta.
- Cabe en GPU consumer: si, en practicamente toda GPU discreta con 6 GB o mas. Tambien es viable en modo CPU con RAM 8-16 GB.
- Opciones de despliegue: llama.cpp (formato nativo GGUF, incluidas vision y thinking), Ollama (importando el GGUF), llama-cpp-python, KoboldCpp, LM Studio, text-generation-webui, y servidores compatibles con endpoints OpenAI thanks a los tags "endpoints_compatible". Para vLLM y TGI, el formato GGUF no es el ideal; conviene usar el repositorio safetensors del modelo base.
- Latencia y throughput estimados: no disponibles; dependen del tipo de cuantizacion, del hardware y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mradermacher/Qwen3.5-4B-RANA-abliterated-GGUF | 4,33 mil millones | no disponible | Si (mmproj) | Apache 2.0 | GGUF + i1-GGUF |
| abliterant/Qwen3.5-4B-RANA-abliterated | 4,33 mil millones | no disponible | Si | Apache 2.0 | safetensors (base del GGUF) |
| Qwen3.5 4B original (familia) | ~4 mil millones | no disponible | no disponible | no disponible (no verificada en la informacion) | repositorios oficiales de Qwen |
| Otros GGUF de 4B en el ecosistema llama.cpp (p. ej. Llama 3.2 3B, sin nombre de checkpoint en la informacion) | ~3-4 mil millones | no disponible | parcial | variable | GGUF |

Nota: la comparativa se limita a lo que se deduce de la informacion proporcionada; no hay datos de benchmark que permitan comparar calidad relativa. Los dos modelos claramente comparables son el safetensors base (mismo modelo, distinto formato) y el Qwen3.5 original (sin abliteracion, no documentado en esta ficha).

## Limitaciones y advertencias

- La abliteracion reduce la probabilidad de negativas pero no garantiza la eliminacion completa de los modos de rechazo: pueden aparecer respuestas parcialmente censuradas o incoherentes en modelos pequenos.
- Sesgos residuales del Qwen3.5 base no corregidos: el proceso de abliteracion solo elimina la direccion de refusal, no ajusta sesgos sociales, culturales o linguisticos.
- Riesgo de alucinacion tipico de un modelo de 4,3 mil millones de parametros, agravado por cuantizaciones agresivas (Q2_K, Q3_K_S) que degradan mas la calidad.
- Idiomas: la model card solo declara ingles ("en"); el comportamiento en castellano no esta documentado ni garantizado.
- Longitud de contexto no documentada: no se puede asumir un tamano concreto sin consultar la documentacion del modelo base.
- El pipeline no esta declarado ("no disponible"), por lo que no se sabe si la model card oficial enmarca el modelo como text-generation o image-text-to-text; conviene verificar el formato de prompt y el manejo de etiquetas think antes de integrarlo.
- Licencia Apache 2.0: permisiva y compatible con uso comercial, pero no ofrece garantias sobre la seguridad del contenido generado; el despliegue en producto final debe acompanarse de filtrado propio.
- Al ser un derivado abliterado, el modelo puede generar contenido sensible o inapropiado; no recomendado para atencion al cliente directa ni entornos donde no haya moderacion posterior.
- El checkpoint base del que dependen los quants puede cambiar; los ficheros GGUF tienen fecha de creacion 2026-12-25 y podrian quedar desactualizados respecto a nuevas revisiones del modelo de origen.
- Los quants pequeños (Q2_K, Q3_K_S) estan marcados por el autor como de menor calidad; para produccion se recomienda Q4_K_M o superior.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/mradermacher/Qwen3.5-4B-RANA-abliterated-GGUF
- Modelo base safetensors: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated
- Cuantizaciones imatrix/i1 del autor: https://huggingface.co/mradermacher/Qwen3.5-4B-RANA-abliterated-i1-GGUF
- Pagina de conveniencia de descargas del autor: https://hf.tst.eu/model#Qwen3.5-4B-RANA-abliterated-GGUF
- Grafica de perplejidad por tipo de quant (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Articulo de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Guia general sobre GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Repositorio de peticiones de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Soporte del autor (nethype GmbH): https://www.nethype.de/

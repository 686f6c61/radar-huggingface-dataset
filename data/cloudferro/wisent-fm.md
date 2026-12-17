# CloudFerro/Wisent-FM

## Resumen

Wisent-FM es un modelo de la familia de modelos fundacionales para observacion de la Tierra (Earth Observation) desarrollado por CloudFerro, orientado a generar embeddings sobre imagenes multiespectrales del satelite Sentinel-2. Su ambito geografico declarado es Polonia y su enfoque es "pixel-based", es decir, opera a nivel de pixel sobre las bandas del sensor en lugar de sobre parches o imagenes completas. La licencia es Apache 2.0.

El repositorio se encuentra en estado de marcador de posicion (placeholder): el autor indica explicitamente que los pesos, la documentacion y los ejemplos de uso se publicaran proximamente. En el momento de la consulta no hay pipeline declarado, no hay idiomas listados y el contador de descargas es cero, lo que confirma que el modelo aun no esta operativo para uso real.

A pesar de su estado inmaduro, la ficha es relevante porque documenta una iniciativa de embeddings geoespaciales para Sentinel-2 centrada en una region concreta (Polonia), un nicho donde la mayoria de los modelos fundacionales de teledeteccion (como los entrenados sobre mosaicos globales) no ofrecen especializacion regional ni licencias permisivas claras. Conviene tratarlo como un anuncio tecnico y no como un artefacto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo "pixel-based" para imagenes multiespectrales Sentinel-2; no se detalla el backbone) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no linguistico; opera sobre datos de teledeteccion) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (pesos aun no publicados) |

## Arquitectura y entrenamiento

La model card no proporciona detalles de arquitectura: no especifica si se trata de un transformer, una CNN, un modelo híbrido o un esquema de autoencoder, ni el numero de capas, dimensiones de embedding o tamaño de los parches de entrada. Lo unico declarado es el enfoque "pixel-based", lo que sugiere que la unidad de procesamiento es el pixel individual (con su vector de bandas espectrales) y no una imagen o un tile completo. Tampoco se indica si el modelo produce embeddings por pixel, por region o agregados.

No hay informacion sobre el corpus de entrenamiento: ni numero de tokens, ni numero de imagenes o pixeles, ni composicion del dataset, ni si se emplearon tecnicas de aprendizaje autosupervisado (enmascaramiento de bandas, contrastivo, reconstruccion) o ajuste fino supervisado. Tampoco se documenta si hubo etapas de alineacion o refinamiento. Todos estos datos deberian aparecer en la version completa de la model card cuando el autor publique los pesos.

## Capacidades

- Generacion de embeddings a partir de imagenes multiespectrales Sentinel-2 (declarado en los tags: `embeddings`, `sentinel-2`).
- Procesamiento a nivel de pixel ("pixel-based"), segun la descripcion del autor.
- Ambito geografico restringido a Polonia.
- No se declaran capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision general.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- No se declara capacidad multilingue (el modelo no es linguistico).
- No se declaran modos especiales (thinking, audio, video).

## Casos de uso

- Clasificacion de cobertura del suelo en Polonia: los embeddings por pixel permitirian entrenar clasificadores ligeros (regresion logistica, random forest, MLP) sobre las representaciones extraidas para distinguir cultivos, bosque, agua, suelo urbano y praderas a partir de las bandas de Sentinel-2.
- Deteccion de cambios temporales: comparando embeddings de la misma parcela en dos fechas distintas se podrian identificar cambios de uso del suelo, tala, urbanizacion o variaciones fenologicas, aprovechando que el modelo opera sobre datos multiespectrales.
- Segmentacion de cultivos agricolas: al ser un modelo regional, podria capturar patrones espectrales especificos de la agricultura polaca, sirviendo como extractor de caracteristicas previo a un modelo de segmentacion supervisado.
- Monitorizacion de masas de agua y humedales: los embeddings de pixeles de agua podrian alimentar indices de turbidez, presencia de algas o variaciones de superficie en lagos y rios polacos.
- Analisis de sequia y estres hidrico: la representacion por pixel de las bandas del rojo e infrarrojo cercano permitiria derivar indices de vegetacion de forma mas robusta que con indices manuales, si el modelo ha aprendido relaciones espectrales utiles.
- Generacion de features para modelos agronomicos: integracion de los embeddings como variables de entrada en modelos de prediccion de rendimiento de cultivos a escala de parcela.
- Recuperacion de imagenes por similitud (image retrieval): indexar embeddings de pixeles o regiones y buscar zonas con firmas espectrales similares dentro de Polonia.

Advertencia: estos casos son hipoteticos, dado que los pesos no estan publicados y no se ha validado ninguna de estas capacidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se conocen parametros ni formato de pesos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; al no ser un modelo linguistico, las herramientas habituales de servido de LLM probablemente no apliquen, pero no se documenta ninguna alternativa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de parametros, contexto ni rendimiento de Wisent-FM, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa de la categoria (modelos fundacionales para teledeteccion Sentinel-2), podrian citarse iniciativas como Prithvi (IBM/NASA) o Clay (Development Seed), pero no se han proporcionado datos de esos modelos en la informacion disponible y cualquier comparacion numerica seria inventada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wisent-FM | no disponible | no disponible | no disponible | Apache 2.0 | placeholder, sin pesos |
| Alternativas de la categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio es un placeholder: no hay pesos, ni documentacion tecnica, ni ejemplos de uso. No es utilizable en produccion.
- Ambito geografico limitado a Polonia: no hay evidencia de generalizacion a otras regiones.
- Enfoque "pixel-based": no se sabe si el modelo captura contexto espacial (vecindad entre pixeles) o solo el vector espectral del pixel aislado, lo que afectaria a tareas que requieren contexto espacial.
- Ausencia total de datos de entrenamiento: no se puede evaluar sesgo, cobertura temporal, estaciones del ano cubiertas ni calidad de las etiquetas.
- No se documentan sesgos conocidos, pero al estar entrenado sobre una region concreta es esperable un sesgo hacia las condiciones espectrales y climaticas de Polonia.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero si en el sentido de que un modelo no validado puede producir embeddings poco informativos o colapsados; no hay forma de comprobarlo sin pesos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion, pero al no haber pesos publicados la licencia es, por ahora, solo declarativa.
- No hay informacion sobre versionado, fecha de publicacion de pesos ni hoja de ruta.

## Enlaces

- Hugging Face: https://huggingface.co/CloudFerro/Wisent-FM
- No se han encontrado en la informacion proporcionada otros enlaces (paper, blog, repositorio de codigo o demo).

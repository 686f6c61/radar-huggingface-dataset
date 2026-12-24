# CRG-MIT/ICICLE

## Resumen

ICICLE es un modelo publicado por la organizacion CRG-MIT en Hugging Face orientado a quimica analitica y, de forma mas concreta, a la prediccion de espectros de masas con ionizacion por impacto electronico (EI-MS) y su uso en cromatografia de gases acoplada a espectrometria de masas (GC-MS). Los tags de la model card lo identifican como un modelo de prediccion de espectros, una tarea que en la practica consiste en estimar el patron de fragmentacion de una molecula a partir de su estructura quimica.

El modelo se distribuye bajo licencia MIT, pero con acceso restringido (gated): es necesario aceptar las condiciones de uso en la pagina de Hugging Face antes de poder descargar los pesos. El repositorio ocupa 5,6 GB, lo que sugiere un modelo de tamano considerable, aunque la informacion disponible no detalla el numero exacto de parametros ni la arquitectura.

Es relevante ahora porque la prediccion de espectros EI-MS permite reducir la dependencia de bibliotecas experimentales de referencia en flujos de identificacion de compuestos, un cuello de botella habitual en laboratorios de metabolomica, analisis ambiental y control de calidad quimico. El modelo se creo el 17 de noviembre de 2026 y se actualizo el 18 de diciembre de 2026; no consta pipeline declarado ni descargas registradas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a representaciones quimicas, no a texto natural) |
| Licencia | MIT (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | no disponible |
| Tamano del repositorio | 5,6 GB |
| Dominio | Quimica analitica: EI-MS, GC-MS, prediccion de espectros |
| Pipeline declarado | no disponible |

## Arquitectura y entrenamiento

La informacion proporcionada no incluye detalles sobre la arquitectura interna del modelo, el numero de parametros, la composicion del dataset de entrenamiento ni el proceso de ajuste (supervisado, RLHF, DPO u otros). Los tags indican que el modelo trabaja sobre espectrometria de masas con impacto electronico y cromatografia de gases, y el tamano del repositorio (5,6 GB) es coherente con un modelo de pesos en precision completa o media precision, pero no permite inferir la arquitectura con rigor.

Tampoco se documenta en la informacion disponible si el modelo consume estructuras moleculares como SMILES, grafos moleculares u otra representacion, ni como se codifica la energia de ionizacion o las condiciones experimentales. Cualquier afirmacion sobre innovaciones tecnicas concretas (atencion lineal, decodificacion especulativa, mezcla de expertos) seria especulativa y no se incluye.

## Capacidades

- Prediccion de espectros de masas con ionizacion por impacto electronico (EI-MS).
- Soporte declarado para el contexto de cromatografia de gases acoplada a espectrometria de masas (GC-MS).
- Tarea de prediccion de espectros (`spectrum-prediction`) segun los tags del repositorio.
- Aplicabilidad a dominios quimicos etiquetados como `chemistry` y `mass-spectrometry`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el modelo no se presenta como modelo de lenguaje natural.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponible.

## Casos de uso

- Identificacion de compuestos desconocidos en GC-MS: dado un espectro experimental, el modelo puede generar espectros de referencia candidatos para moleculas propuestas y facilitar la comparacion frente a bibliotecas experimentales, reduciendo la dependencia de librerias comerciales.
- Elucidacion estructural en metabolomica: para un compuesto con espectro medido pero estructura incierta, se pueden predecir espectros de varios candidatos y priorizar el que mejor coincide con las intensidades observadas por fragmento.
- Analisis ambiental de contaminantes: en estudios de residuos de pesticidas o contaminantes organicos persistentes, el modelo permite generar patrones de fragmentacion de sustancias sin espectro experimental publico.
- Control de calidad en industria quimica: verificacion de que un lote produce el espectro esperado comparando la prediccion del modelo con la medida del instrumento, como filtro previo a la revision manual.
- Anotacion de bibliotecas internas: generacion de espectros teoricos para ampliar bibliotecas de laboratorio con compuestos nuevos o poco representados antes de adquirir estandares analiticos.
- Formacion y docencia en espectrometria: uso de espectros predichos para ilustrar patrones de fragmentacion de familias de compuestos en practicas de quimica analitica.
- Integracion en pipelines de analisis de datos: el modelo puede actuar como paso intermedio en un flujo automatizado que recibe candidatos estructurales de un motor de busqueda y devuelve espectros para puntuacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No consta ninguna metrica de exactitud, similitud coseno media, cobertura de picos ni comparaciones con modelos de referencia para prediccion de espectros EI-MS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 5,6 GB, por lo que los pesos completos requieren al menos ese espacio en disco y, previsiblemente, una cantidad de VRAM del mismo orden en precision nativa; la cifra exacta no se puede confirmar sin conocer el formato y la arquitectura.
- GPU recomendadas: no disponible. No hay documentacion que indique GPU de referencia para inferencia.
- Cabe en GPU de consumo: no confirmado. Con 5,6 GB de pesos, una GPU de consumo con 8-16 GB de VRAM seria suficiente si el modelo se carga en precision reducida, pero no hay datos oficiales.
- Opciones de despliegue: no disponible. No se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni frameworks de inferencia especificos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Dominio | Tamano / repo | Contexto | Licencia | Acceso |
|---|---|---|---|---|---|
| ICICLE (CRG-MIT) | Prediccion EI-MS / GC-MS | 5,6 GB en repo | no disponible | MIT | Restringido (gated) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos sobre modelos comparables de prediccion de espectros de masas para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Acceso restringido: la descarga de los pesos requiere aceptar condiciones en Hugging Face, lo que condiciona el uso automatizado en entornos de produccion y CI.
- Ausencia de documentacion tecnica: no se detallan arquitectura, parametros, dataset de entrenamiento ni proceso de validacion, lo que dificulta evaluar la fiabilidad del modelo.
- Riesgo de alucinacion quimica: en modelos de prediccion de espectros, la generacion de picos o fragmentos plausibles pero inexistentes es un riesgo real; cualquier resultado deberia validarse contra estandares o bibliotecas experimentales.
- Sesgo de dominio: el entrenamiento puede estar sesgado hacia las clases de compuestos presentes en el dataset, y la precision puede degradarse en moleculas atipicas, isomeria compleja o compuestos con heteroatomos poco representados.
- Condiciones experimentales: no se documenta como trata el modelo variaciones de energia de ionizacion o condiciones del instrumento, lo que puede afectar la comparabilidad con espectros reales.
- Licencia MIT: permite uso comercial y modificacion, pero deben respetarse los terminos adicionales establecidos en el acceso restringido del repositorio.
- Sin benchmarks publicados: no es posible cuantificar su rendimiento frente a metodos existentes antes de adoptarlo.
- Idiomas no aplicables: el modelo no esta orientado a texto natural, por lo que no deben esperarse capacidades linguisticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CRG-MIT/ICICLE
- Organizacion CRG-MIT: https://huggingface.co/CRG-MIT
- Paper: no disponible
- Blog o demo: no disponible
- Repositorio de codigo: no disponible

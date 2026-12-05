# Counfield/Pieridae-1.5-180B-Recurvise-CSQ-2bit

## Resumen

Pieridae-1.5-180B-Recurvise-CSQ-2bit es un modelo de lenguaje publicado por el desarrollador Counfield en Hugging Face bajo licencia MIT. Segun la nomenclatura del identificador, se trata de un modelo de aproximadamente 180.000 millones de parametros, correspondiente a la version 1.5 de la familia Pieridae, con una variante denominada "Recurvise" y una cuantizacion de 2 bits etiquetada como "CSQ".

La model card publicada no incluye informacion tecnica sustantiva: no documenta arquitectura, datos de entrenamiento, longitud de contexto, idiomas soportados ni resultados de evaluacion. El repositorio no registra descargas ni interacciones en el momento de la consulta, y el pipeline no esta declarado.

Por tanto, esta ficha se limita a reflejar los datos verificables del identificador y del repositorio. Cualquier dato no confirmado se marca explicitamente como no disponible. La relevancia practica del modelo no puede evaluarse sin documentacion adicional del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 180B (segun el identificador del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits (variante CSQ, segun el identificador) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura en la model card. El identificador sugiere una variante cuantizada a 2 bits mediante un esquema denominado "CSQ", pero el repositorio no detalla el metodo de cuantizacion, el esquema de pesos ni el proceso de calibracion.

Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El sufijo "Recurvise" no viene definido en la documentacion disponible.

## Capacidades

- No se documentan capacidades especificas en la model card.
- No hay confirmacion de soporte de tool calling ni de function calling.
- No hay confirmacion de capacidades de agente o razonamiento multi-paso.
- No hay confirmacion de capacidades multilingues.
- No hay confirmacion de modo de razonamiento extendido, vision ni audio.
- La unica capacidad inferible del identificador es la generacion de texto propia de un modelo de lenguaje de gran escala, sin garantia documental.

## Casos de uso

No es posible proponer casos de uso concretos y realistas sin documentacion tecnica que confirme capacidades, contexto e idiomas. Los siguientes escenarios son genericos y quedan condicionados a validacion previa:

- Experimentacion en investigacion: evaluar el comportamiento de una cuantizacion a 2 bits sobre un modelo de 180B en tareas controladas, midiendo la degradacion frente a precisiones superiores.
- Estudio de tecnicas de compresion: analizar el esquema CSQ comparandolo con otras estrategias de cuantizacion extrema en terminos de perplejidad y calidad de generacion.
- Pruebas de despliegue en hardware limitado: comprobar si la variante de 2 bits permite servir un modelo de gran tamano en infraestructura con memoria reducida.
- Benchmarking interno: incorporar el modelo a una bateria de evaluacion propia antes de considerar su uso en produccion.
- Analisis de robustez: medir la tasa de alucinacion y la coherencia en conversaciones multi-turno con contexto corto.
- Docencia y divulgacion: ilustrar el impacto de la cuantizacion agresiva en modelos de gran escala dentro de un entorno formativo.

En todos los casos es imprescindible una evaluacion propia antes de cualquier uso real, dado que no existe documentacion de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision. Como referencia teorica, 180.000 millones de parametros a 2 bits suponen aproximadamente 45 GB solo en pesos, sin contar overhead de activaciones, cache KV ni metadatos de cuantizacion; la cifra real puede ser superior y depende del esquema CSQ.
- GPU recomendadas: no disponibles. Por el volumen de pesos, un despliegue realista requeriria GPUs de centro de datos con memoria agregada elevada (por ejemplo, varias A100 o H100), aunque no hay confirmacion del autor.
- Compatibilidad con GPU de consumo: no confirmada. Una unica GPU de consumo con 24 GB no puede alojar los pesos indicados por el identificador; serian necesarias varias GPUs o tecnicas de offloading.
- Opciones de despliegue: no documentadas. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI, ni el formato de pesos necesario para cada uno.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La ausencia de especificaciones verificables (arquitectura, contexto, rendimiento) impide establecer una comparacion rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de model card tecnica: no hay informacion sobre arquitectura, datos, contexto ni evaluacion.
- La cuantizacion a 2 bits implica, en general, una degradacion notable de la calidad frente a precisiones de 8 o 16 bits; no se ha cuantificado en este caso.
- Riesgo de alucinacion desconocido y no medido.
- Sesgos desconocidos, al no documentarse el corpus de entrenamiento.
- Idiomas soportados no confirmados; no se puede asumir un buen rendimiento en castellano.
- Licencia MIT declarada, lo que en principio permite uso comercial, pero sin garantias del autor sobre el origen de los datos ni sobre el cumplimiento normativo.
- Cero descargas y cero interacciones en el repositorio: no existe validacion por parte de la comunidad.
- El sufijo "Recurvise" y el esquema "CSQ" no estan definidos; conviene tratarlos como terminos no verificados.
- No apto para produccion sin una evaluacion independiente exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/Counfield/Pieridae-1.5-180B-Recurvise-CSQ-2bit
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados al modelo.

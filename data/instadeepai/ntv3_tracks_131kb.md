# InstaDeepAI/NTv3_tracks_131kb

## Resumen

NTv3_tracks_131kb es un modelo de la familia Nucleotide Transformer v3 (NTv3) desarrollado por InstaDeepAI, disenado para extraccion de caracteristicas sobre secuencias genomicas de ADN. No es un modelo generativo de texto: es un encoder especializado en genomica que produce representaciones o predicciones de "tracks" funcionales a partir de ventanas de hasta 131 kb (131.000 pares de bases), lo que lo sitúa en el regimen de largo alcance dentro del analisis de genomas.

El modelo se distribuye en formato `safetensors` para la libreria `transformers` con codigo personalizado (`custom_code`), y sus metadatos del Hub indican 711.309.399 parametros en los pesos completos, con un repositorio de 8,6 GB (lo que sugiere precision alta o multiples archivos de pesos). Su pipeline declarado es `feature-extraction`.

Su relevancia actual radica en la tendencia de aplicar arquitecturas transformer a senales genomicas de muy larga longitud, donde los modelos clasicos de ventana corta (unos pocos kb) no capturan interacciones entre elementos regulatorios distantes. El acceso esta restringido (gated) y sujeto a la licencia propia de InstaDeep (instadeep-open-model-licence), por lo que su uso en produccion exige revisar los terminos antes de integrarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con codigo personalizado (familia NTv3, tags `ntv3_tracks`, `long-range`) |
| Parametros totales | 711.309.399 (segun metadatos de pesos completos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | 131 kb de ventana de ADN (segun el nombre del checkpoint) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (genomica); el Hub no declara idiomas |
| Licencia | instadeep-open-model-licence (`license:other`) |
| Formato de pesos | safetensors (con `custom_code` en `transformers`) |

## Arquitectura y entrenamiento

Los tags del repositorio indican `ntv3_tracks`, `long-range` y `functional-genomics`, asi que el checkpoint pertenece a la rama de NTv3 orientada a predecir o representar tracks funcionales (senales experimentales de genomica funcional) a partir de secuencias de ADN. La arquitectura es un transformer con implementacion personalizada (requiere `trust_remote_code` en `transformers`) y una ventana de 131 kb, coherente con el enfoque de contexto largo de NTv3.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO (poco habitual en encoders de genomica) ni innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. Tampoco se detalla si el modelo se entrena con objetivos enmascarados, contrastivos o de regresion multitrack. Todo ello debe verificarse en la model card del repositorio, no incluida en los metadatos facilitados.

## Capacidades

- Extraccion de caracteristicas y representaciones sobre secuencias de ADN de hasta 131 kb.
- Prediccion/representacion de tracks de genomica funcional (la rama `tracks` de NTv3).
- Modelado de dependencias de largo alcance entre regiones genomicas distantes, gracias a la ventana de 131 kb.
- Integracion con el ecosistema `transformers` mediante codigo personalizado.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No se declara soporte de tool calling, agentes, vision ni audio.
- Capacidades multilingues: no aplica (entrada de nucleotidos, no texto).

## Casos de uso

- Anotacion de elementos regulatorios: usar el modelo como encoder para obtener embeddings de ventanas de 131 kb alrededor de promotores y enhancers, y entrenar clasificadores ligeros de actividad regulatoria sobre esas representaciones.
- Prediccion de senales de genomica funcional: aplicar la rama `tracks` para estimar perfiles de senales experimentales (accesibilidad, uniones, marcas) a lo largo de regiones extensas, comparando con datos de ATAC-seq o ChIP-seq.
- Priorizacion de variantes no codificantes: puntuar variantes dentro de ventanas largas usando el modelo para detectar cambios en las representaciones o predicciones entre la secuencia de referencia y la alternativa.
- Modelado de interacciones enhancer-promotor: aprovechar los 131 kb de contexto para estudiar efectos de elementos distantes sin truncar la ventana, algo imposible con modelos de ventana corta.
- Preentrenamiento de modelos descendentes: servir de backbone congelado o ajustado finamente para tareas de clasificacion de secuencias (por ejemplo, regiones con relevancia clinica) reduciendo la cantidad de datos etiquetados necesarios.
- Investigacion comparativa de arquitecturas genomica de largo alcance: usar el checkpoint como referencia en estudios que comparen modelos de ventana corta frente a ventana de 131 kb en tareas de prediccion funcional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Parametros: 711,3 millones; en fp16/bf16 el peso ronda 1,4 GB, pero el repositorio ocupa 8,6 GB, lo que apunta a pesos de mayor precision o a multiples artefactos; hay que comprobar el formato real al descargar.
- VRAM estimada: no disponible de forma oficial; como referencia, con ~711 M de parametros en bf16 y ventanas de 131 kb, la memoria la dominara la atencion y las activaciones, no los pesos, por lo que conviene planificar con margen amplio y probar el checkpoint.
- GPU recomendadas: no disponible; por tamano, una RTX 4090 (24 GB) o A100 40/80 GB son candidatas razonables para inferencia, dependiendo de la longitud efectiva procesada y del lote.
- Cabe en GPU de consumo: probablemente en RTX 3090/4090 si se procesa en lotes pequenos, aunque no hay cifras oficiales.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requisito por `custom_code`); no se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo autoregresivo de texto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NTv3_tracks_131kb (InstaDeepAI) | ~711 M | 131 kb de ADN | Feature extraction / tracks genomicos | instadeep-open-model-licence (gated) | Hugging Face, acceso restringido |
| Otros checkpoints NTv3 | No disponible | Hasta 131 kb (segun nombre) | Representacion genomica | instadeep-open-model-licence (previsible) | Hugging Face, acceso restringido |
| Modelos genomicos de ventana corta de la misma familia | No disponible | Unos pocos kb | Representacion genomica | Licencias propias de InstaDeep | No disponible |

No se dispone en la informacion proporcionada de cifras de rendimiento para comparar con alternativas concretas (por ejemplo, modelos de ADN de ventana corta o encoders genomicos de otras organizaciones). Cualquier comparacion cuantitativa requiere consultar la model card y los resultados publicados por InstaDeep.

## Limitaciones y advertencias

- El acceso esta restringido (gated): requiere aceptar la licencia en Hugging Face antes de descargar.
- La licencia `instadeep-open-model-licence` puede imponer condiciones al uso comercial, redistribucion o despliegue; no se detallan en la informacion disponible y deben revisarse antes de produccion.
- Uso restringido a genomica: no es apto para tareas de lenguaje natural ni generativas.
- Requiere `custom_code`, por lo que hay que confiar en la implementacion remota del repositorio y fijar una revision concreta para reproducibilidad.
- Sin resultados de benchmarks publicados en la informacion disponible, no hay evidencia cuantitativa del rendimiento frente a alternativas.
- Sesgos, riesgo de alucinacion (en el sentido de predicciones erroneas de señales) y limitaciones por idioma no son aplicables o no estan documentados aqui; en contexto genomico el riesgo principal es extrapolar predicciones a organismos o contextos fuera de la distribucion de entrenamiento.
- El tamano del repositorio (8,6 GB) frente a los ~711 M de parametros puede implicar requisitos de disco y de carga mayores de lo esperado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InstaDeepAI/NTv3_tracks_131kb
- Organizacion InstaDeepAI en Hugging Face: https://huggingface.co/InstaDeepAI
- Licencia InstaDeep Open Model Licence: no disponible como URL en la informacion proporcionada
- Paper, blog, repositorio o demo asociados: no disponibles en la informacion proporcionada

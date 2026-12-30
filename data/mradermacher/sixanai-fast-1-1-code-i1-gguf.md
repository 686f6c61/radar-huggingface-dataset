# mradermacher/SixanAI-Fast-1.1-CODE-i1-GGUF

## Resumen

SixanAI-Fast-1.1-CODE-i1-GGUF es la version cuantizada en formato GGUF, generada mediante el metodo imatrix, del modelo SixanAI-Fast-1.1-CODE, un modelo orientado a generacion de codigo y conversacion multilingue. La cuantizacion la publica mradermacher, mientras que el modelo base pertenece a SixanAI. El repositorio se publico el 30 de diciembre de 2026 y unicamente contiene ficheros GGUF derivados del modelo original en formato transformers.

El modelo esta asociado en sus etiquetas a Gemma 4 y fue entrenado o ajustado con PEFT y TRL, lo que indica que se trata de un modelo derivado (ajuste fino) sobre una arquitectura base de tipo transformer. La licencia declarada es Apache 2.0 y el autor lo etiqueta como multilingue, orientado a tareas de programacion y con soporte conversacional. La model card indica tambien que se trata de un modelo con capacidad de vision, con ficheros mmproj disponibles en el repositorio estatico.

La relevancia practica de esta publicacion reside en que permite ejecutar el modelo en local con llama.cpp o entornos compatibles con GGUF, incluyendo cuantizaciones de baja precision (hasta IQ1_S/IQ2). Sin embargo, la informacion publicada es muy escasa: no se indican parametros totales, longitud de contexto, benchmarks ni detalle de los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta gemma4; ajuste fino PEFT/TRL sobre modelo base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF imatrix: Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | multilingue (sin listado detallado) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio estatico con mmproj para vision) |

## Arquitectura y entrenamiento

La model card identifica el modelo base como SixanAI/SixanAI-Fast-1.1-CODE y lo etiqueta con "gemma4", lo que sugiere una arquitectura transformer derivada de la familia Gemma 4. Las etiquetas "peft" y "trl" indican que el modelo original se obtuvo mediante ajuste fino con Parameter-Efficient Fine-Tuning dentro del ecosistema TRL de Hugging Face. No se detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

Esta variante concreta es una recuantizacion de mradermacher mediante el metodo imatrix (importancia ponderada), que asigna precision de forma no uniforme a los tensores segun su importancia, mejorando la calidad frente a cuantizaciones estaticas de igual tamano. La model card menciona ademas que el modelo base es de vision y que los ficheros mmproj correspondientes residen en el repositorio de cuantizaciones estaticas. No se publican datos sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de codigo: el modelo esta etiquetado como "coding" y "code-generation", orientado a asistencia de programacion.
- Conversacion multi-turno: etiqueta "conversational", apto para dialogos con historial.
- Soporte multilingue: etiquetado como "multilingual", aunque sin listado de idiomas.
- Capacidad de vision: la model card declara que es un modelo de vision, con ficheros mmproj en el repositorio estatico.
- Compatibilidad de despliegue: etiquetas "text-generation-inference" y "endpoints_compatible", ademas de formato GGUF para llama.cpp/Ollama.
- Tool calling y function calling: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Soporte de audio: no disponible.

## Casos de uso

- Asistencia de autocompletado de codigo en editor: con una cuantizacion Q4_K_M o Q5_K_M se puede servir en local como backend de extensiones tipo Continue o similar, aprovechando la naturaleza GGUF y la orientacion a codigo.
- Generacion de tests unitarios a partir de fragmentos de codigo: el modelo recibe una funcion y produce casos de prueba; el bajo tamano de las cuantizaciones IQ permite ejecutarlo en equipos sin GPU dedicada.
- Refactorizacion y explicacion de codigo existente: en conversaciones multi-turno, el modelo puede describir el comportamiento de un modulo y proponer alternativas, utilizando la capacidad conversacional etiquetada.
- Documentacion tecnica multilingue: al estar etiquetado como multilingue, puede generar comentarios y docstrings en varios idiomas a partir del codigo.
- Prototipado en entornos sin conectividad: el formato GGUF con cuantizacion IQ2/IQ3 permite ejecutar el modelo en portatiles modestos para asistencia de codigo offline.
- Integracion en pipelines de inferencia compatibles con TGI/endpoints: gracias a la etiqueta endpoints_compatible, puede desplegarse detras de un endpoint de inferencia para tareas de generacion de codigo en lote.
- Analisis visual de capturas de interfaz o diagramas si se dispone del fichero mmproj: la model card indica que el modelo tiene capacidad de vision, aunque no se detallan tareas concretas evaluadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision porque no se han publicado los parametros totales. El repositorio completo ocupa 73,6 GB, cifra que engloba todas las cuantizaciones y no equivale al tamano de una sola.
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no se puede confirmar sin conocer el tamano de parametros; las cuantizaciones IQ1/IQ2/Q2_K son las candidatas para GPUs de menor VRAM.
- Opciones de despliegue: llama.cpp, Ollama y entornos compatibles con GGUF; tambien text-generation-inference (etiqueta text-generation-inference) si se convierte o se sirve el modelo base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han facilitado modelos comparables en la informacion disponible. La unica referencia directa es el modelo base sin cuantizar SixanAI/SixanAI-Fast-1.1-CODE, con la misma licencia Apache 2.0 y en formato transformers; la variante GGUF imatrix anade cuantizaciones de baja precision orientadas a ejecucion local. Comparativas detalladas con modelos de codigo de tamano equivalente: no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se ha documentado la composicion del corpus de entrenamiento.
- Riesgo de alucinacion: no evaluado; no hay benchmarks publicados que cuantifiquen su fiabilidad en codigo.
- Longitud de contexto: no disponible, lo que impide garantizar el manejo de ficheros fuente extensos.
- Idiomas: etiqueta "multilingual" sin listado de idiomas; no se puede confirmar la calidad en castellano.
- Licencia: Apache 2.0, permisiva para uso comercial, pero debe revisarse la licencia del modelo base Gemma 4 subyacente, que puede imponer condiciones adicionales no reflejadas en la etiqueta.
- Cuantizaciones de muy baja precision (IQ1, IQ2): pueden degradar sustancialmente la calidad de generacion de codigo; la model card advierte que las IQ suelen ser preferibles a cuantizaciones no IQ de tamano similar, pero recomienda consultar las graficas de perplexidad.
- Vision: requiere descargar el fichero mmproj del repositorio estatico; sin el, la capacidad visual no esta operativa.
- Produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la ficha; no existe validacion comunitaria publica.

## Enlaces

- Repositorio GGUF (esta ficha): https://huggingface.co/mradermacher/SixanAI-Fast-1.1-CODE-i1-GGUF
- Modelo base: https://huggingface.co/SixanAI/SixanAI-Fast-1.1-CODE
- Cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/SixanAI-Fast-1.1-CODE-GGUF
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#SixanAI-Fast-1.1-CODE-i1-GGUF
- Guia de uso de GGUF (README de ejemplo): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de comparacion de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- Web del cuantizador: https://www.nethype.de/

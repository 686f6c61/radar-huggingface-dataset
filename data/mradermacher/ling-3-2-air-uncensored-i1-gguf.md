# mradermacher/Ling-3.2-air-Uncensored-i1-GGUF

## Resumen

Ling-3.2-air-Uncensored-i1-GGUF es una cuantizacion en formato GGUF del modelo Ling-3.2-air-Uncensored, una variante "abliterated" (sin censura) del modelo base Ling-3.2-air. La cuantizacion la realiza mradermacher, un conocido autor de cuantizaciones GGUF en el ecosistema Hugging Face, a partir del modelo publicado por hletrd. El modelo original es un transformer de tipo Mixture-of-Experts (MoE) con aproximadamente 127.500 millones de parametros totales, segun los metadatos del Hub.

La relevancia de esta ficha radica en que ofrece versiones cuantizadas con tecnicas de imatrix (importancia matricial) en un rango muy amplio de precisiones, desde IQ1_S (25,9 GB) hasta Q6_K (104,9 GB en tres partes), lo que permite ejecutar un modelo de gran tamano en hardware de consumo mediante llama.cpp u otros motores compatibles con GGUF. El modelo esta etiquetado como "uncensored" y "abliterated", lo que implica que se ha modificado para eliminar mecanismos de rechazo, algo relevante para casos de uso que requieren respuestas sin filtros editoriales, pero con implicaciones legales y eticas importantes.

La licencia es MIT y el idioma declarado es ingles. El modelo soporta inferencia con vLLM y SGLang en su formato original, y con llama.cpp en las versiones GGUF. La model card indica que es un modelo de vision, con archivos mmproj disponibles en el repositorio estatico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parametros totales | 127.486.405.600 (~127,5 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (imatrix) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (imatrix); modelo base en safetensors/transformers |
| Tamano del repositorio | 1342,1 GB |
| Modelo base | hletrd/Ling-3.2-air-Uncensored |
| Descargas | 86.960 |

## Arquitectura y entrenamiento

El modelo base Ling-3.2-air es un transformer de tipo Mixture-of-Experts con 127.486.405.600 parametros totales, segun los metadatos del Hub. La model card de la cuantizacion no proporciona detalles sobre el numero de parametros activos por token, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF, DPO o similar. Tampoco se documenta la longitud de contexto nativa ni innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.).

La variante "Uncensored" indica que el modelo ha sido sometido a un proceso de "abliteration", una tecnica que modifica los pesos para eliminar direcciones de activacion asociadas con el rechazo de peticiones, dando como resultado un modelo que responde a un rango mas amplio de solicitudes sin filtros de seguridad integrados. Esta cuantizacion concreta aplica cuantizacion con imatrix (importancia matricial), un metodo que pondera la precision de cada peso segun su impacto en la perplejidad, permitiendo obtener versiones de menor tamano con perdidas de calidad mas controladas que la cuantizacion uniforme. El autor indica que las cuantizaciones IQ suelen ser preferibles a las no-IQ de tamano similar.

## Capacidades

- Generacion de texto en ingles con un modelo MoE de gran escala.
- Razonamiento y generacion de codigo (capacidades inferidas por el tipo de modelo, no documentadas explicitamente en la model card).
- Capacidades de vision: la model card indica que es un modelo de vision y que los archivos mmproj, si existen, estan en el repositorio estatico.
- Modo conversacional: la etiqueta "conversational" aparece en los tags del Hub.
- Respuestas sin filtros editoriales gracias a la variante "uncensored"/"abliterated".
- Compatibilidad con endpoints y motores de inferencia (vLLM, SGLang, llama.cpp).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de modelos "abliterated" frente a sus contrapartes alineadas, comparando tasas de rechazo y calidad de respuesta en conjuntos de prompts controlados.
- Generacion de texto creativo sin restricciones editoriales: escritura de ficcion, guiones o contenido narrativo que requiera explorar temas sensibles sin los filtros habituales de los modelos comerciales.
- Evaluacion comparativa de cuantizaciones: con 25 variantes GGUF desde IQ1_S hasta Q6_K, el repositorio permite medir el impacto de la cuantizacion en perplejidad y calidad de generacion sobre un mismo modelo base.
- Despliegue en hardware de consumo: las versiones Q4_K_M (77,1 GB) o IQ3_M (55,8 GB) permiten ejecutar un MoE de ~127,5 B en estaciones de trabajo con 64-96 GB de RAM o VRAM, usando llama.cpp.
- Experimentacion con modelos de vision en local: si se descargan los archivos mmproj del repositorio estatico, el modelo puede procesar imagenes junto con texto en entornos sin conexion.
- Prototipado de pipelines con vLLM o SGLang: el modelo base en formato transformers permite servir el modelo con motores de alto rendimiento para pruebas de concepto en entornos de investigacion.
- Analisis de sesgos y contenido generado: util para auditar que tipo de contenido produce un modelo sin censura y disenar contramedidas o politicas de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (segun el tamano del archivo GGUF): desde ~26 GB para IQ1_S hasta ~105 GB para Q6_K. La version recomendada Q4_K_M ocupa 77,1 GB.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano, se requiere hardware de gama alta (multi-GPU o estaciones de trabajo con gran cantidad de VRAM/RAM).
- Cabe en GPU de consumo: las versiones de menor cuantizacion (IQ1_S a IQ3_M, entre 25,9 y 55,8 GB) pueden caber en configuraciones con 48-64 GB de VRAM o en sistemas con RAM suficiente para inferencia CPU+GPU. Las versiones Q4_K_M en adelante requieren 80 GB o mas.
- Opciones de despliegue: llama.cpp (formato GGUF), vLLM y SGLang (modelo base en transformers), Ollama si se importa el GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones detalladas de modelos comparables de la misma categoria (MoE de ~127 B) que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El modelo es una variante "uncensored"/"abliterated": ha eliminado mecanismos de rechazo, por lo que puede generar contenido danino, ilegal o eticamente cuestionable sin advertencia. No es apto para produccion sin capas de moderacion externas.
- Sesgos conocidos: no documentados en la model card, pero al ser un modelo entrenado principalmente en ingles, es probable que presente sesgos culturales y linguisticos propios de los datos de entrenamiento.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo LLM, puede generar informacion falsa con apariencia de veracidad.
- Limitaciones de contexto e idioma: el idioma declarado es solo ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: la licencia MIT permite uso comercial, pero el caracter "uncensored" puede entrar en conflicto con politicas de proveedores, plataformas o legislaciones locales sobre contenido generado.
- Caveat para produccion: las cuantizaciones de muy baja precision (IQ1_S, IQ1_M, IQ2_XXS) degradan notablemente la calidad; el autor las etiqueta como "for the desperate" o "mostly desperate". Para uso real se recomienda Q4_K_M o superior.
- El modelo es de vision, pero los archivos mmproj no estan en este repositorio, sino en el repositorio estatico; sin ellos no funcionan las capacidades visuales.
- El repositorio ocupa 1342,1 GB en total; descargar todas las variantes es inviable en la mayoria de entornos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Ling-3.2-air-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/hletrd/Ling-3.2-air-Uncensored
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Ling-3.2-air-Uncensored-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Ling-3.2-air-Uncensored-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png

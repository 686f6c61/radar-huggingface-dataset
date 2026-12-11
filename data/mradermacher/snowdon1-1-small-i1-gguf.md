# mradermacher/Snowdon1.1-Small-i1-GGUF

## Resumen

Snowdon1.1-Small-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base tri-fair-lab/Snowdon1.1-Small, un modelo de lenguaje de aproximadamente 35.500 millones de parametros orientado a la alineacion de valores (value-alignment) y a la constitucion publica de IA (public-ai-constitution). El modelo base se distribuye bajo licencia Apache 2.0 y esta etiquetado como modelo de vision, con soporte declarado unicamente para ingles.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de 35B en hardware de consumo mediante cuantizaciones GGUF de tipo IQ (importancia ponderada con fichero imatrix), reduciendo el peso desde los aproximadamente 70 GB en precision completa hasta rangos manejables segun el nivel de cuantizacion. El repositorio incluye unicamente el fichero imatrix de 0,5 GB; los pesos cuantizados en si se publican en el repositorio estatico enlazado por el autor.

No se dispone de informacion sobre la arquitectura interna, los datos de entrenamiento ni los resultados de benchmarks del modelo base en la informacion proporcionada. Esta ficha describe lo que se puede verificar a partir de los metadatos del repositorio, la model card y el recuento real de parametros en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer, detalles no publicados) |
| Parametros totales | 35.505.251.456 (aprox. 35,5B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q4_0, Q4_1, Q4_K_S, Q4_K_M, IQ4_XS, IQ4_NL (small), Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base tri-fair-lab/Snowdon1.1-Small en los datos proporcionados. El recuento real de parametros en safetensors es de 35.505.251.456, lo que situa al modelo en la categoria de 35B. Las etiquetas del repositorio (value-alignment, public-ai-constitution, model-steering) sugieren que el entrenamiento incorpora tecnicas de alineacion de valores y direccionamiento del modelo (steering), probablemente mediante ajuste fino sobre una constitucion publica de IA, aunque no se especifican los detalles del dataset, el numero de tokens ni si se emplearon RLHF o DPO.

La model card del cuantizador indica que se trata de un modelo de vision, por lo que cabe esperar componentes multimodales, si bien los ficheros mmproj (proyector multimodal) no aparecen en este repositorio y se remiten al repositorio estatico. Las cuantizaciones i1 emplean un fichero imatrix de 0,5 GB generado a partir de datos de calibracion, lo que mejora la calidad respecto a cuantizaciones estaticas del mismo tamano, especialmente en los niveles IQ bajos.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta conversational en el repositorio).
- Alineacion de valores y direccionamiento del modelo (value-alignment, model-steering) segun las etiquetas del autor.
- Capacidades de vision declaradas por el cuantizador, con proyector multimodal en el repositorio estatico.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local de un modelo de 35B en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M o IQ4_XS permiten ejecutar el modelo en GPUs con 24 GB de VRAM, algo inviable con los pesos en precision completa.
- Experimentacion con alineacion de valores: investigadores que estudien tecnicas de model-steering pueden comparar el comportamiento del modelo cuantizado frente al original para evaluar como afecta la cuantizacion a las propiedades de alineacion.
- Prototipado de asistentes conversacionales en ingles: el modelo puede integrarse en aplicaciones de chat multi-turno mediante llama.cpp u Ollama, con la ventaja de una licencia Apache 2.0 permisiva para uso comercial.
- Evaluacion de pipelines multimodales: si se incorpora el proyector mmproj del repositorio estatico, el modelo puede emplearse en tareas de descripcion de imagenes o respuesta visual a preguntas, aunque no se dispone de datos de rendimiento.
- Investigacion sobre cuantizacion: el repositorio ofrece una matriz completa de niveles de cuantizacion (desde IQ1_M hasta Q6_K) que permite estudiar la degradacion de calidad en funcion del tamano, util para trabajos sobre compresion de modelos.
- Fine-tuning y destilacion: al estar bajo Apache 2.0, el modelo puede servir como base para ajuste fino o como profesor en procesos de destilacion hacia modelos mas pequenos, siempre que se disponga de hardware adecuado.
- Generacion de codigo en produccion: no se puede confirmar esta capacidad con la informacion disponible, por lo que no se recomienda su uso en este escenario sin validacion previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20-22 GB para Q4_K_M, 24-26 GB para Q5_K_M, 28-30 GB para Q6_K y 14-16 GB para cuantizaciones de 3 bits. Las cuantizaciones IQ1/IQ2 quedan por debajo de 12 GB pero con degradacion de calidad notable.
- GPU recomendadas: A100 40/80 GB o H100 para precision completa y cuantizaciones altas; RTX 4090 (24 GB) para Q4_K_M e IQ4_XS; RTX 3090 (24 GB) en el mismo rango.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y RTX 4080 Super (16 GB) solo con cuantizaciones de 3 bits o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el repositorio incluye ficheros multi-parte que requieren concatenacion previa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Snowdon1.1-Small-i1-GGUF | 35,5B | no disponible | Apache 2.0 | GGUF (i1) | Vision declarada, solo ingles |
| Snowdon1.1-Small-GGUF (estatico) | 35,5B | no disponible | Apache 2.0 | GGUF | Mismo modelo, cuantizaciones estaticas y mmproj |
| tri-fair-lab/Snowdon1.1-Small (base) | 35,5B | no disponible | Apache 2.0 | safetensors | Pesos originales sin cuantizar |

No se dispone de informacion sobre modelos alternativos de la misma categoria (value-alignment) ni de datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo alineado con una constitucion publica, los sesgos dependeran de dicha constitucion y de los datos de entrenamiento, no documentados.
- Riesgo de alucinacion: no cuantificado; como en cualquier modelo de lenguaje, existe riesgo de generar contenido plausible pero falso, especialmente en cuantizaciones de baja precision.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles; no se especifica la longitud de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; conviene conservar los avisos de licencia del modelo base.
- Caveat para produccion: las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad; para uso en produccion se recomienda Q4_K_M o superior. Ademas, el repositorio i1 solo contiene el fichero imatrix, por lo que los pesos deben descargarse del repositorio estatico enlazado.
- El modelo se declara como modelo de vision, pero el proyector multimodal no esta en este repositorio; sin el, las capacidades visuales no estan disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Snowdon1.1-Small-i1-GGUF
- Repositorio estatico de cuantizaciones: https://huggingface.co/mradermacher/Snowdon1.1-Small-GGUF
- Modelo base: https://huggingface.co/tri-fair-lab/Snowdon1.1-Small
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Snowdon1.1-Small-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

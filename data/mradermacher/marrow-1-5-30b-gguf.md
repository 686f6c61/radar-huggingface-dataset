# mradermacher/Marrow-1.5-30B-GGUF

## Resumen

Marrow-1.5-30B-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo Marrow-1.5-30B, desarrollado por meepen y cuantizado por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 27.850 millones de parametros orientado a generacion creativa, escritura de prosa y roleplay, segun las etiquetas declaradas por el autor (roleplay, creative-writing, prose, muse-glimmer, marrow). La ficha corresponde a la variante cuantizada, no al modelo original en pesos completos.

El modelo base pesa 27.854.794.240 parametros y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. La coleccion GGUF incluye cuantizaciones desde Q2_K (10,8 GB) hasta Q8_0 (29,7 GB), ademas de dos ficheros mmproj (Q8_0 y f16) que indican soporte multimodal en el modelo base, aunque la model card no detalla que modalidades cubre.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de casi 28.000 millones de parametros en hardware de consumo mediante cuantizacion de 4 bits (Q4_K_M, 17,0 GB), manteniendo un equilibrio entre calidad y requisitos de memoria. El modelo esta etiquetado unicamente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer; detalles no publicados en la informacion disponible) |
| Parametros totales | 27.854.794.240 (aproximadamente 27,85 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); modelo base en formato transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base meepen/Marrow-1.5-30B mas alla de que se distribuye mediante la libreria transformers y que el recuento de parametros (27,85 mil millones) corresponde a un modelo denso de gran tamano. La presencia de ficheros mmproj (Q8_0 de 2,2 GB y f16 de 3,9 GB) en la coleccion GGUF sugiere que el modelo base incorpora un componente multimodal, probablemente vision, aunque la model card no especifica que modalidades soporta ni como se integra el proyector.

No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Las etiquetas del modelo (roleplay, creative-writing, prose, muse-glimmer, marrow) indican un enfoque de ajuste hacia tareas creativas y conversacionales, pero no se documenta el proceso de entrenamiento. La cuantizacion se realizo con quantize_version 2 y output_tensor_quantised 1, segun los metadatos del repositorio.

## Capacidades

- Generacion de texto en ingles orientada a prosa creativa, narrativa y escritura de ficcion, segun las etiquetas declaradas.
- Roleplay conversacional y mantenimiento de personajes, indicado por la etiqueta roleplay.
- Conversacion multi-turno (etiqueta conversational en los metadatos del Hub).
- Soporte multimodal: la presencia de ficheros mmproj indica algun tipo de capacidad multimodal en el modelo base, aunque no se detalla cual.
- Capacidades de razonamiento, codigo, matematicas o tool calling: no documentadas en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun el campo language.

## Casos de uso

- Escritura creativa y generacion de prosa: el modelo esta etiquetado especificamente para creative-writing y prose, por lo que es adecuado para generar relatos, capitulos de ficcion o continuaciones narrativas con coherencia estilistica.
- Roleplay y chatbots de personaje: la etiqueta roleplay y la naturaleza conversacional del modelo lo hacen apto para aplicaciones de entretenimiento con personajes persistentes, ejecutables en local con cuantizaciones Q4_K_M (17,0 GB).
- Asistentes de escritura en local: al distribuirse en GGUF, puede integrarse en herramientas de escritorio (por ejemplo, mediante llama.cpp u Ollama) para asistir en redaccion sin depender de servicios en la nube ni enviar datos a terceros.
- Prototipado de aplicaciones conversacionales en ingles: con licencia Apache 2.0, se puede desplegar en entornos de desarrollo y produccion sin restricciones comerciales, usando cuantizaciones Q5_K_M o Q6_K para mayor calidad.
- Investigacion sobre cuantizacion: la coleccion ofrece 11 niveles de cuantizacion estandar mas dos ficheros mmproj, lo que permite estudiar el impacto de la cuantizacion en calidad y rendimiento sobre un modelo de 27,85 mil millones de parametros.
- Despliegue en hardware de consumo: la variante Q4_K_M (17,0 GB) permite ejecutar el modelo en GPUs de consumo con 24 GB de VRAM (como RTX 4090) o en configuraciones con memoria unificada, habilitando experimentacion local con un modelo de gran tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K aproximadamente 10,8 GB; Q3_K_M 13,8 GB; IQ4_XS 15,4 GB; Q4_K_S 16,2 GB; Q4_K_M 17,0 GB; Q5_K_M 19,9 GB; Q6_K 23,0 GB; Q8_0 29,7 GB. A estos valores hay que anadir la memoria para el contexto KV cache, no cuantificada en los datos disponibles.
- Ficheros multimodales adicionales: mmproj-Q8_0 (2,2 GB) o mmproj-f16 (3,9 GB) si se utiliza la capacidad multimodal.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano de cuantizacion, Q4_K_M (17,0 GB) encaja en GPUs de 24 GB como RTX 4090; Q8_0 (29,7 GB) requiere GPUs de 32 GB o superiores (A100 40 GB, H100).
- Cabe en GPU de consumo: si, en cuantizaciones Q2_K a Q5_K_M con GPUs de 16-24 GB; Q6_K y Q8_0 requieren 24-32 GB o mas.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) por el formato GGUF; la model card remite a los README de TheBloke para el uso de ficheros GGUF y la concatenacion de ficheros multiparte. vLLM y TGI no estan confirmados para GGUF en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. La unica referencia directa es el modelo base meepen/Marrow-1.5-30B (pesos completos en transformers, misma licencia Apache 2.0), del que esta coleccion es la version cuantizada. No se indican alternativas de la misma categoria en la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo entrenado principalmente en ingles, es previsible sesgo hacia contenido angloparlante.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como modelo generativo orientado a ficcion, la verificacion factual no es su objetivo principal.
- Limitaciones de idioma: el modelo esta etiquetado unicamente para ingles (en); el rendimiento en castellano no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: no hay datos publicados de contexto maximo, benchmarks, latencia ni evaluaciones de seguridad; la ausencia de documentacion sobre el entrenamiento impide evaluar riesgos de contenido. La capacidad multimodal inferida por los ficheros mmproj no esta documentada en detalle.
- La cuantizacion introduce perdida de calidad respecto al modelo base; la model card recomienda Q4_K_M como opcion rapida y Q8_0 como mejor calidad, y senala que las cuantizaciones IQ suelen ser preferibles a las no-IQ de tamano similar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Marrow-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meepen/Marrow-1.5-30B
- Cuantizaciones weighted/imatrix: https://huggingface.co/mradermacher/Marrow-1.5-30B-i1-GGUF
- Pagina de descarga del modelo: https://hf.tst.eu/model#Marrow-1.5-30B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests

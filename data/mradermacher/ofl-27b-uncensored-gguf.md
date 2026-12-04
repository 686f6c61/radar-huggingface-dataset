# mradermacher/OFL-27B-Uncensored-GGUF

## Resumen
OFL-27B-Uncensored-GGUF es la version cuantizada en formato GGUF del modelo OpenferenceLabs/OFL-27B-Uncensored, un modelo de lenguaje de 27.320.697.856 parametros (aproximadamente 27,3 mil millones) derivado de la familia Qwen3. Lo publica mradermacher, un conocido creador de cuantizaciones para el ecosistema llama.cpp, y su proposito es ofrecer los pesos del modelo original en formatos ligeros que puedan ejecutarse en hardware de consumo mediante herramientas como llama.cpp u Ollama.

El modelo base esta etiquetado como "uncensored" y "abliterated", lo que indica que se ha aplicado una tecnica de ablacion de direcciones de rechazo para eliminar los comportamientos de negativa del modelo original. Tambien incorpora la etiqueta "custom-identity" y "roleplay", orientandolo a usos conversacionales y de personificacion sin las restricciones tipicas de los modelos alineados. Esta disponible unicamente en ingles y su licencia se hereda de Qwen3.

La relevancia de esta ficha radica en que permite desplegar un modelo de 27B en GPU de consumo mediante cuantizaciones de 11 a 29 GB, con soporte multimodal a traves de los ficheros mmproj. No obstante, la informacion publicada por el autor es minima y no incluye detalles de arquitectura, entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen3) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | qwen3 (other, enlazada a la licencia de Qwen) |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en transformers |

## Arquitectura y entrenamiento
No se dispone de informacion publicada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Por la nomenclatura y las etiquetas (qwen3, base_model OpenferenceLabs/OFL-27B-Uncensored) se infiere que deriva de la familia Qwen3, aunque no se confirma si emplea atencion estandar, atencion lineal o una variante hibrida, ni si es un transformer denso o un modelo de mezcla de expertos. El recuento de parametros (27,3 mil millones) es el unico dato estructural confirmado.

Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineacion (RLHF, DPO) ni la tecnica concreta de ablacion aplicada. La model card del cuantizador unicamente indica que se trata de cuantizaciones estaticas del modelo OpenferenceLabs/OFL-27B-Uncensored, sin versiones ponderadas con imatrix disponibles en el momento de la publicacion. Los ficheros mmproj sugieren que el modelo base incorpora capacidad multimodal de vision, aunque no se detalla el codificador visual.

## Capacidades
- Generacion de texto conversacional en ingles, orientada a roleplay y personificacion.
- Comportamiento "uncensored" y "abliterated": se han eliminado las direcciones de rechazo, por lo que el modelo no aplica las negativas habituales de los modelos alineados.
- Identidad personalizada ("custom-identity"): el modelo base permite configurar una identidad concreta para el asistente.
- Capacidad multimodal de vision, segun la presencia de ficheros mmproj en el repositorio, aunque no se detalla su alcance.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.

## Casos de uso
- Roleplay y narrativa interactiva: el modelo esta etiquetado explicitamente para roleplay y dispone de identidad personalizable, lo que permite construir personajes coherentes en conversaciones multi-turno sin las negativas de los modelos alineados.
- Generacion creativa sin restricciones: util para escritura de ficcion, guiones o contenido adulto donde los modelos censurados rechazan la tarea, gracias a la ablacion aplicada.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (17,1 GB) y Q5_K_M (19,7 GB) permiten ejecutar el modelo en GPU de consumo con 24 GB de VRAM mediante llama.cpp u Ollama.
- Prototipado de asistentes con identidad fija: la etiqueta custom-identity facilita definir un personaje o asistente con personalidad estable para demos y pruebas de producto.
- Investigacion sobre alineacion y seguridad: el modelo sirve como referencia para estudiar el efecto de la ablacion sobre el comportamiento de rechazo y la calidad general.
- Procesamiento de imagenes junto a texto: los ficheros mmproj permiten experimentar con entradas multimodales en llama.cpp, si bien el alcance real de la vision no esta documentado.
- Experimentacion con cuantizaciones: el repositorio ofrece un espectro de Q2_K a Q8_0, util para medir el impacto de la cuantizacion en la calidad de un modelo de 27B.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia segun cuantizacion: Q2_K unos 11,3 GB; Q3_K_S 12,4 GB; Q3_K_M 13,8 GB; Q3_K_L 15,0 GB; Q4_K_S 15,9 GB; Q4_K_M 17,1 GB; Q5_K_S 19,1 GB; Q5_K_M 19,7 GB; Q6_K 22,5 GB; Q8_0 29,1 GB. Los ficheros mmproj anaden 0,7 GB (Q8_0) o 1,0 GB (f16) si se usa la parte multimodal.
- GPU recomendadas: para Q8_0 o Q6_K se recomienda una A100 40 GB, H100 o RTX 4090 de 24 GB (Q6_K encaja justo). Para Q4_K_M y Q5_K_M basta una RTX 4090 o RTX 3090 de 24 GB.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB con cuantizaciones Q3_K_S o Q3_K_M, y en tarjetas de 24 GB con Q4_K_M, Q5_K_M o Q6_K.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El modelo base admite transformers. No se confirma compatibilidad con vLLM o TGI para los ficheros GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OFL-27B-Uncensored-GGUF | 27,3B | no disponible | qwen3 (other) | GGUF, transformers |
| OpenferenceLabs/OFL-27B-Uncensored | 27,3B | no disponible | qwen3 (other) | transformers |
| Qwen3 (familia base) | variable | no disponible | qwen3 | transformers, GGUF |

No se dispone de datos de rendimiento para comparar con alternativas de la misma categoria. La comparativa se limita a parametros, licencia y formato de distribucion.

## Limitaciones y advertencias
- Modelo "uncensored" y "abliterated": no aplica negativas de seguridad, por lo que puede generar contenido danino, ofensivo o ilegal sin filtro. Requiere moderacion externa en cualquier despliegue publico.
- Solo soporta ingles; el uso en castellano u otros idiomas producira resultados degradados.
- No hay informacion sobre la longitud de contexto real, lo que impide planificar casos de uso con documentos largos.
- La ablacion puede degradar capacidades generales (razonamiento, codigo, matematicas) respecto al modelo original; no hay benchmarks que lo cuantifiquen.
- Riesgo elevado de alucinacion al no contar con datos de evaluacion publicados.
- Licencia "qwen3" (other): es necesario revisar los terminos de la licencia de Qwen para uso comercial; no se garantiza permiso de uso comercial sin consulta.
- La informacion del autor es minima: sin arquitectura, entrenamiento ni evaluacion documentados.
- El repositorio ocupa 192,3 GB, lo que exige planificar el almacenamiento y la descarga por partes.
- No hay cuantizaciones ponderadas con imatrix, que suelen ofrecer mejor calidad a igual tamano.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mradermacher/OFL-27B-Uncensored-GGUF
- Modelo base: https://huggingface.co/OpenferenceLabs/OFL-27B-Uncensored
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#OFL-27B-Uncensored-GGUF
- Licencia Qwen3: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests

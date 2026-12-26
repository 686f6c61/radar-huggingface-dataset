# mradermacher/SixanAI-Fast-1-CODE-i1-GGUF

## Resumen

SixanAI-Fast-1-CODE-i1-GGUF es la coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo SixanAI-Fast-1-CODE de SixanAI. El modelo base esta orientado a generacion de codigo, con etiquetas que lo vinculan a la familia Gemma 4 y a un pipeline de ajuste mediante PEFT y TRL, y se distribuye como modelo conversational multimodal, dado que la model card indica que se trata de un modelo de vision.

El repositorio ofrece cuantizaciones con metodo imatrix (prefijo i1) en un rango muy amplio de precisiones, desde IQ1_S de 2,4 GB hasta Q6_K de 3,9 GB, lo que permite desplegar el modelo en hardware muy diverso, desde equipos de consumo hasta servidores. El repositorio completo ocupa 73,3 GB e incluye tambien el fichero imatrix para generar cuantizaciones propias.

Es relevante ahora porque el modelo base esta etiquetado como deprecated y su licencia es Apache 2.0, lo que facilita el uso comercial y la integracion en flujos de trabajo de generacion de codigo autoalojados con llama.cpp, Ollama o text-generation-inference. El modelo acumula 10.811 descargas, aunque solo 1 like, lo que sugiere un uso practico elevado con poca validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetado como gemma4; probablemente transformer, sin confirmar) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica si es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL; K-quants Q2_K_S, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K; legado Q4_0, Q4_1; fichero imatrix |
| Idiomas soportados | Multilingue (lista de idiomas concreta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio estatico adicional en GGUF con mmproj para vision) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base en la documentacion proporcionada. Las etiquetas del repositorio apuntan a la familia Gemma 4 y a un entrenamiento o ajuste realizado con TRL y PEFT (LoRA o similar), ademas de estar orientado a tareas de generacion de codigo. No se confirma si emplea atencion lineal, decodificacion especulativa ni si es un transformer denso o MoE.

Tampoco se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Esta cuantizacion concreta no ha sido reentrenada: mradermacher aplica cuantizacion GGUF con imatrix sobre los pesos del modelo base SixanAI/SixanAI-Fast-1-CODE. El propio repositorio incluye el fichero imatrix y recomienda las cuantizaciones IQ sobre las K de tamano similar.

## Capacidades

- Generacion de codigo y complecion de codigo (etiquetas coding y code-generation).
- Generacion de texto conversational (etiqueta conversational).
- Capacidades multilingues (etiqueta multilingual, sin lista de idiomas).
- Capacidades de vision: la model card indica que el modelo utiliza ficheros mmproj, que se encuentran en el repositorio estatico de cuantizaciones.
- Compatible con text-generation-inference y con el ecosistema transformers.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Autocompletado de codigo en el IDE: las cuantizaciones Q4_K_M (3,5 GB) permiten ejecutar el modelo en local con llama.cpp u Ollama y ofrecer sugerencias de codigo sin enviar el codigo del proyecto a la nube.
- Generacion de codigo en pipelines de CI/CD: el modelo puede recibir fragmentos de codigo y generar tests o parches, y su licencia Apache 2.0 permite integrarlo en herramientas internas.
- Asistente de documentacion tecnica: generar docstrings, comentarios y descripciones de API a partir del codigo fuente, con despliegue en un servidor virtual con GPU de gama media.
- Revision de codigo asistida: analizar diffs y sugerir mejoras en un flujo automatizado de pull requests, usando las cuantizaciones Q5_K_M o Q6_K si la precision es prioritaria.
- Prototipado en portatil con GPU de consumo: las cuantizaciones IQ1 a IQ3 (entre 2,4 y 3,4 GB) caben en GPUs con 4-6 GB de VRAM, utiles para demos y pruebas rapidas.
- Procesamiento de capturas o diagramas de arquitectura: al disponer de soporte de vision via los ficheros mmproj del repositorio estatico, puede describir diagramas de clases o interfaces y sugerir codigo asociado.
- Despliegue en produccion con text-generation-inference: el repositorio incluye la etiqueta endpoints_compatible, lo que permite servirlo como endpoint HTTP compatible con el protocolo de TGI.
- Generacion de cuantizaciones personalizadas: el fichero imatrix de 0,1 GB permite crear cuantizaciones propias con llama.cpp calibradas sobre el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: segun la cuantizacion, entre aproximadamente 2,4 GB (IQ1_S) y 3,9 GB (Q6_K) de pesos; debe sumarse el overhead de contexto y, si se usa vision, el mmproj adicional del repositorio estatico.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones IQ1-IQ2; 6-8 GB para Q4_K_M y Q5; 8-12 GB para Q6_K con contexto amplio.
- Cabe en GPU de consumo: si, por ejemplo RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con memoria compartida para las cuantizaciones mas bajas.
- Opciones de despliegue: llama.cpp, Ollama (a partir de GGUF), text-generation-inference (etiqueta endpoints_compatible), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SixanAI-Fast-1-CODE-i1-GGUF | No disponible | No disponible | No publicados | Apache 2.0 | GGUF en HF |
| SixanAI-Fast-1-CODE-GGUF (mradermacher) | No disponible | No disponible | No publicados | Apache 2.0 | GGUF estatico en HF |
| Modelos de codigo GGUF de la familia Qwen o DeepSeek-Coder | No disponible en esta ficha | No disponible | No disponible | Variada | HF |
| Modelos Gemma GGUF | No disponible en esta ficha | No disponible | No disponible | Variada | HF |

No se dispone de datos de benchmarks ni de especificaciones del modelo base para realizar una comparativa cuantitativa fiable con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo base esta marcado como deprecated en las etiquetas del repositorio, lo que sugiere que puede dejar de recibir soporte o actualizaciones.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinacion en generacion de codigo no evaluado: no se han publicado benchmarks que lo cuantifiquen.
- La lista de idiomas soportados no esta detallada; solo se indica multilingue.
- Las cuantizaciones IQ1 e IQ2 tienen calidad muy reducida segun las notas del propio cuantizador y no se recomiendan para produccion.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las obligaciones de atribucion y las condiciones del modelo base SixanAI-Fast-1-CODE.
- El modelo tiene capacidades de vision mediante mmproj, pero esos ficheros estan en el repositorio estatico, no en este repositorio i1; hay que descargarlos por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/SixanAI-Fast-1-CODE-i1-GGUF
- Modelo base: https://huggingface.co/SixanAI/SixanAI-Fast-1-CODE
- Repositorio de cuantizaciones estaticas (incluye mmproj para vision): https://huggingface.co/mradermacher/SixanAI-Fast-1-CODE-GGUF
- Listado de cuantizaciones y descargas: https://hf.tst.eu/model#SixanAI-Fast-1-CODE-i1-GGUF
- Solicitudes de cuantizacion y FAQ: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de Artefact2 sobre cuantizaciones GGUF: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF

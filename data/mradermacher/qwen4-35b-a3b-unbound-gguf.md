# mradermacher/Qwen4-35B-A3B-Unbound-GGUF

## Resumen

Qwen4-35B-A3B-Unbound es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado por nokeep Labs (nokeepai) a partir de la familia Qwen4. La variante "Unbound" se presenta como una version "uncensored" orientada a roleplay y escritura creativa, sin los filtros de alineamiento habituales. El modelo original ha sido cuantizado a formato GGUF por mradermacher para facilitar su ejecucion en hardware de consumo mediante llama.cpp y herramientas compatibles.

El repositorio cuantizado ofrece un conjunto completo de cuantizaciones estaticas (desde Q2_K hasta Q8_0, ademas de IQ4_XS) y suplementos multimodales (mmproj), lo que indica que el modelo base incorpora capacidad de vision. Con 56.376 millones de parametros totales segun los safetensors y una designacion de 35B-A3B, se trata de un MoE con aproximadamente 3.000 millones de parametros activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano.

La relevancia de esta ficha radica en que permite desplegar localmente un modelo tipo Qwen4 sin censura, con capacidades multimodales y modo de razonamiento (thinking), bajo licencia Apache 2.0. No obstante, la ausencia de benchmarks publicados y de documentacion detallada sobre el entrenamiento limita la evaluacion rigurosa de su calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, basada en Qwen4 |
| Parametros totales | 56.376.690.560 (56,38 mil millones) |
| Parametros activos | aproximadamente 3 mil millones (designacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj Q8_0 y f16 |
| Idiomas soportados | en, zh, multilingual (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts dentro de la familia Qwen4, con 56,38 mil millones de parametros totales y aproximadamente 3 mil millones activos por token (designacion A3B). Esta configuracion permite que, pese al tamano total, el coste de computo por token sea comparable al de un modelo denso mucho menor, lo que facilita su ejecucion en GPUs de consumo cuando se usan cuantizaciones bajas. La presencia de ficheros mmproj en el repositorio confirma que el modelo base incorpora un codificador multimodal para entrada de imagenes.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. La variante "Unbound" sugiere que se han eliminado o reducido las capas de rechazo y moderacion respecto al modelo original, si bien no hay documentacion tecnica que detalle este proceso. Tampoco se especifican innovaciones como decodificacion especulativa o atencion lineal. La model card del cuantizador solo documenta el proceso de conversion a GGUF (convert_type: hf, quantize_version: 2) y no aporta detalles del entrenamiento original.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a roleplay y escritura creativa.
- Modo de razonamiento (thinking) segun las etiquetas de la model card.
- Capacidad multimodal de vision, evidenciada por los ficheros mmproj Q8_0 y f16 incluidos en el repositorio.
- Soporte multilingue declarado para ingles, chino y otros idiomas.
- Comportamiento "uncensored": menor probabilidad de rechazar peticiones por politicas de contenido.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que sugiere integracion con APIs de inferencia.
- No se documenta soporte explicito de tool calling o function calling en la informacion disponible.
- No se documenta soporte explicito de agentes o razonamiento multi-paso mas alla del modo thinking.

## Casos de uso

- Escritura creativa y narrativa: el modelo, al estar orientado a creative-writing y sin filtros de alineamiento, es adecuado para generar relatos, dialogos y ficcion sin las restricciones tipicas de modelos censurados; su naturaleza MoE mantiene el coste de inferencia bajo incluso con contextos largos.
- Roleplay y personajes conversacionales: la variante Unbound permite mantener personajes con personalidad consistente y sin rechazos, algo util en plataformas de entretenimiento conversacional y juegos de rol por texto.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (36,7 GB) y Q4_K_S (35,3 GB) permiten ejecutar el modelo en una sola GPU de 48 GB o en configuraciones multi-GPU de consumo, usando llama.cpp u Ollama.
- Analisis de imagenes con descripcion libre: gracias a los ficheros mmproj, se puede usar el modelo para tareas de vision-lenguaje (descripcion de imagenes, extraccion de informacion visual) sin las restricciones de contenido de modelos alineados.
- Generacion de contenido en chino e ingles: el soporte declarado de ambos idiomas lo hace util para aplicaciones bilingues de generacion de texto y traduccion creativa.
- Prototipado de investigacion sobre alineamiento: al ser una version sin censura con licencia Apache 2.0, sirve como base para estudiar diferencias de comportamiento frente a modelos alineados en tareas de red teaming y evaluacion de sesgos.
- Experimentacion con cuantizaciones: el repositorio ofrece un rango completo de cuantizaciones (de Q2_K a Q8_0) que permite medir el impacto de la compresion en calidad y velocidad, util para ingenieria de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~25,7 GB; Q3_K_M ~29,6 GB; IQ4_XS ~31,8 GB; Q4_K_M ~36,7 GB; Q5_K_M ~41,6 GB; Q6_K ~51,8 GB; Q8_0 ~60,4 GB. A estas cifras hay que sumar el suplemento multimodal (0,7-1,0 GB) si se usa vision y el espacio para el contexto KV.
- GPU recomendadas: para Q4_K_M, una A100 40 GB o 80 GB, o una RTX 6000 Ada (48 GB). Para Q6_K y Q8_0, A100 80 GB o H100 80 GB. Las cuantizaciones Q2_K y Q3_K pueden caber en una RTX 4090 (24 GB) solo con offloading parcial a RAM, no de forma integra.
- En GPU de consumo: el modelo completo no cabe en una RTX 4090 de 24 GB ni en una RTX 3090; requiere al menos 32-48 GB de VRAM para las cuantizaciones mas bajas. Es viable en configuraciones multi-GPU o con offloading a RAM del sistema.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. El tag endpoints_compatible sugiere tambien soporte en plataformas de inferencia gestionada.
- Latencia y throughput: no disponibles. Al ser un MoE con ~3B parametros activos, se espera un throughput notablemente superior al de un modelo denso de 56B, pero no hay mediciones publicadas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound (este) | 56,38B | ~3B | no disponible | Apache 2.0 | GGUF | Variante uncensored, vision via mmproj |
| Qwen4-35B-A3B (original, nokeepai) | 56,38B | ~3B | no disponible | Apache 2.0 | safetensors | Modelo base alineado; referencia directa |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos de la misma categoria; los datos de rendimiento de las alternativas no estan disponibles.

## Limitaciones y advertencias

- Al ser una variante "uncensored", el modelo puede generar contenido ofensivo, explicito o danino sin rechazo; no es adecuado para aplicaciones de cara al publico sin moderacion externa.
- Riesgo elevado de alucinacion, especialmente en tareas factuales, al no haberse documentado fases de alineamiento o evaluacion de veracidad.
- No hay benchmarks publicados que permitan validar su calidad frente al modelo base o a alternativas; el rendimiento real es desconocido.
- La longitud de contexto no esta documentada, lo que impide planificar su uso en tareas de contexto largo con garantias.
- Los idiomas soportados se declaran de forma generica (en, zh, multilingual); el soporte real de castellano no esta verificado.
- Aunque la licencia es Apache 2.0, el modelo base deriva de Qwen4 y podria estar sujeto a condiciones adicionales de la familia original; conviene revisar la licencia del modelo base antes de uso comercial.
- El repositorio tiene muy pocas descargas y likes (4042 descargas, 1 like), lo que sugiere escasa validacion por parte de la comunidad.
- El proceso de cuantizacion puede degradar la calidad, especialmente en Q2_K y Q3_K; las cuantizaciones IQ y Q4_K_M son las recomendadas para equilibrio calidad/tamano.
- No se documenta soporte de tool calling ni de agentes, por lo que no deberia asumirse su disponibilidad en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Unbound-GGUF
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Cuantizaciones weighted/imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Unbound-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Qwen4-35B-A3B-Unbound-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests

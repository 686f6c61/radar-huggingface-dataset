# mradermacher/Qwen4-35B-A3B-heretic-i1-GGUF

## Resumen

Qwen4-35B-A3B-heretic-i1-GGUF es una cuantizacion GGUF con imatrix del modelo edougawa/Qwen4-35B-A3B-heretic, publicada por mradermacher. Se trata de una variante "abliterated" o "decensored" de un modelo de la familia Qwen4 con arquitectura Mixture of Experts (MoE), segun los tags del repositorio, con aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token (de ahi la nomenclatura A3B). El autor del modelo base no es el equipo oficial de Qwen sino un tercero (edougawa), que aplico tecnicas de abliteration para eliminar los mecanismos de rechazo del modelo original.

El modelo base declara capacidades multimodales (vision) y etiquetas de conversacion, MoE y soporte de agentes. Esta publicacion concreta es una coleccion de cuantizaciones de baja y media precision generadas con imatrix, pensadas para ejecucion local en llama.cpp y derivados. El repositorio ocupa 697,8 GB en total por la acumulacion de todos los niveles de cuantizacion, aunque cada fichero individual va desde 20,8 GB (IQ1_S) hasta 52,0 GB (Q6_K).

La relevancia de esta ficha es doble: por un lado, documenta un caso tipico de la cadena de distribucion comunitaria (modelo base de terceros, abliteration, cuantizacion con imatrix); por otro, advierte de las inconsistencias de metadatos que acompanan a este tipo de publicaciones, como la discrepancia entre los 35B nominales y los 56.376 millones de parametros reportados en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) segun tags; transformer multimodal declarado por el autor |
| Parametros totales | 56.376.690.560 segun safetensors del repo; 35B segun nomenclatura del modelo (A3B) |
| Parametros activos | 3.000 millones (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_M, Q3_K_S, IQ3_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, mas fichero imatrix |
| Idiomas soportados | en (segun model card); resto no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); repo base en transformers |
| Tamano del repo | 697,8 GB |
| Descargas | 8.869 |
| Fecha de creacion | 2026-12-08 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de los tags: MoE, multimodal y conversacional. El nombre del modelo base (Qwen4-35B-A3B) sugiere una arquitectura de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos, patron habitual en la familia Qwen. Sin embargo, el dato de safetensors del repositorio cuantizado reporta 56.376 millones de parametros, lo que introduce una discrepancia no resuelta: podria deberse a que el conteo incluye el proyector multimodal, a un error de metadatos o a que el modelo base no corresponde exactamente a la nomenclatura. No hay informacion sobre numero de tokens de entrenamiento, composicion del dataset, ni sobre si se aplico RLHF, DPO u otras tecnicas de alineacion.

La innovacion tecnica destacable de esta publicacion no esta en el entrenamiento sino en el postprocesado: el modelo base ha sido sometido a abliteration (eliminacion de direcciones de rechazo en el espacio de activaciones) y esta version aplica cuantizacion i1 con imatrix, que usa una matriz de importancia calculada sobre un corpus de calibracion para asignar mas bits a los pesos mas sensibles. El autor indica que las cuantizaciones IQ suelen ser preferibles a cuantizaciones no-IQ de tamano similar, y que las i1 estan pensadas para superar a las estaticas equivalentes.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag "conversational".
- Capacidades multimodales declaradas (vision): el autor indica que es un modelo de vision y que los ficheros mmproj, si existen, estan en el repositorio estatico.
- Razonamiento y codigo: no confirmado en la informacion disponible; la familia Qwen suele incluir estas capacidades, pero no hay datos especificos para este modelo.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: la model card solo declara ingles (en); no hay datos sobre otros idiomas.
- Modo "uncensored"/"decensored": el modelo ha sido modificado para reducir rechazos, lo que cambia el comportamiento en dominios sensibles.
- Etiquetas think: no se mencionan en la informacion disponible.

## Casos de uso

- Investigacion sobre abliteration y seguridad: el modelo permite estudiar como la eliminacion de direcciones de rechazo afecta a la calidad general, la coherencia y la tasa de respuestas daninas, comparando con el modelo base sin modificar.
- Evaluacion de cuantizaciones i1 con imatrix: los distintos niveles (de IQ1_S a Q6_K) permiten medir la degradacion de perplejidad y calidad por tamano, util para decidir el punto optimo de despliegue en hardware limitado.
- Despliegue local en estaciones de trabajo con GPU consumer: las variantes Q4_K_M (37,0 GB) y Q4_K_S (35,3 GB) caben en configuraciones de 48 GB de VRAM o en CPU con RAM suficiente, lo que facilita prototipado sin infraestructura cloud.
- Procesamiento de documentos con componente visual: si se usa junto con el mmproj del repositorio estatico, el modelo puede abordar tareas de descripcion de imagenes o extraccion de informacion de capturas, aunque sin benchmarks publicados que lo confirmen.
- Generacion creativa sin filtros: escritura de ficcion, guiones o contenido que el modelo original rechazaria por sus mecanismos de seguridad; requiere revision humana por el riesgo de contenido inapropiado.
- Experimentacion con MoE en llama.cpp: permite medir el rendimiento real de un MoE de ~3B activos en CPU y GPU, comparando throughput con modelos densos de tamano similar.
- Base para fine-tuning posterior: al estar en GGUF no es directamente entrenable, pero sirve como referencia de calidad para comparar adaptaciones LoRA aplicadas al modelo base en transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (tamano de fichero, sin overhead de contexto): IQ1_S 20,8 GB; IQ2_M 25,0 GB; IQ3_M 28,2 GB; IQ4_XS 32,0 GB; Q4_K_M 37,0 GB; Q5_K_M 41,9 GB; Q6_K 52,0 GB.
- GPU recomendadas: para Q4_K_M o superiores, A100 80 GB, H100 80 GB o RTX 6000 Ada; para Q4_K_S en adelante, 2x RTX 4090 (48 GB combinados) o una RTX 4090 con offload parcial a CPU.
- GPU consumer: las variantes IQ2 e IQ3 (22-30 GB) caben en RTX 3090/4090 de 24 GB solo con offload parcial; las Q4 requieren 48 GB o mas. En una unica RTX 4090 de 24 GB solo entran las variantes IQ1 e IQ2 con contexto muy reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el repo base en transformers requiere vLLM o TGI, pero esta publicacion concreta es solo GGUF.
- Latencia y throughput: no disponibles. Al ser MoE con ~3B activos, se espera un throughput superior al de un denso de 56B, pero no hay mediciones publicadas en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-heretic-i1-GGUF (este) | 35B nominales / 56,4B safetensors, 3B activos | no disponible | apache-2.0 | GGUF | Abliterated, multimodal declarado, cuantizaciones i1 con imatrix |
| Qwen4-35B-A3B-heretic-GGUF (estatico) | mismos | no disponible | apache-2.0 | GGUF | Mismo modelo base, cuantizaciones estaticas; incluye mmproj |
| edougawa/Qwen4-35B-A3B-heretic (base) | mismos | no disponible | apache-2.0 | safetensors | Modelo original sin cuantizar, en transformers |
| Modelo Qwen4 oficial (no identificado en la informacion) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos del modelo oficial para comparar |

La comparativa con alternativas de la misma categoria (otros MoE abliterated de ~30-50B) no puede completarse con la informacion disponible.

## Limitaciones y advertencias

- Discrepancia de parametros: la nomenclatura indica 35B pero safetensors reporta 56,4B; conviene verificar el modelo base antes de dimensionar hardware.
- Modelo abliterated: la eliminacion de rechazos puede degradar la coherencia, aumentar la tasa de respuestas ofensivas o inseguras y afectar a tareas que requieren juicio etico.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad; en un modelo modificado por terceros el riesgo es mayor que en el original.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta documentado.
- Contexto: no disponible; no se puede planificar su uso en tareas de contexto largo sin verificar el valor real.
- Licencia apache-2.0: permite uso comercial, pero el modelo base es de un tercero y no hay garantia sobre la procedencia de los datos de entrenamiento ni sobre reclamaciones de terceros.
- Contenido: al ser "uncensored", no es apto para despliegues orientados al publico sin filtros adicionales.
- Repositorio de 697,8 GB: la descarga completa es inviable en la mayoria de entornos; conviene descargar solo el fichero GGUF necesario.
- Sin likes ni pipeline declarado: indicio de poca validacion comunitaria; usar con cautela en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-heretic-i1-GGUF
- Modelo base: https://huggingface.co/edougawa/Qwen4-35B-A3B-heretic
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen4-35B-A3B-heretic-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-heretic-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests

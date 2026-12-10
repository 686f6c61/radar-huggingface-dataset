# mradermacher/Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1-GGUF

## Resumen

Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1-GGUF es una cuantizacion estatica en formato GGUF del modelo applesauce33/Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1, un fine-tune de la familia Qwen3.8 (etiquetas qwen3_5 y qwen3_8) orientado a roleplay, escritura creativa y contenido sin censura. El modelo base parte de 27.320.697.856 parametros (unos 27,3 mil millones) en bfloat16 y ha sido sometido a un proceso de "abliteration" o heretic (eliminacion de rechazos) y a la fusion de un LoRA, segun las etiquetas de la model card. Esta version la publica mradermacher, un cuantizador conocido por distribuir versiones GGUF de modelos abiertos para su uso en llama.cpp y entornos de escritorio.

El modelo esta pensado para su uso en frontends conversacionales como SillyTavern, con soporte declarado de roleplay, creative writing y NSFW. La model card indica que incluye un suplemento multimodal (mmproj) en variantes Q8_0 y f16, lo que sugiere capacidad de vision, aunque no se detalla su alcance. El repositorio ocupa 192,6 GB e incluye 13 ficheros GGUF con cuantizaciones desde Q2_K hasta Q8_0.

La relevancia de esta ficha es acotada: se trata de una cuantizacion derivada, no de un modelo original, y la informacion tecnica disponible en la model card es minima (no hay datos de entrenamiento, contexto, benchmarks ni detalles de arquitectura mas alla de la etiqueta de familia). Su interes practico esta en quienes quieran ejecutar localmente un modelo de 27B sin censura en hardware de consumo, aceptando las limitaciones y los riesgos asociados al contenido NSFW.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8, segun etiquetas qwen3_5/qwen3_8; detalles no disponibles) |
| Parametros totales | 27.320.697.856 (27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (mmproj), Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (modelo base original en bfloat16/safetensors) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base mas alla de su pertenencia a la familia Qwen3.8 y de que se distribuye en bfloat16. El nombre y las etiquetas indican que es un fine-tune con LoRA fusionado (lora-merged) sobre el que se ha aplicado un proceso de "heretic" o abliteration, tecnica que modifica los pesos para reducir la tendencia del modelo a rechazar peticiones. No hay datos publicados sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

La cuantizacion la realiza mradermacher con su pipeline habitual (quantize_version 2, output_tensor_quantised 1, convert_type hf), generando cuantizaciones estaticas K-quant e IQ. La model card indica que tambien existen cuantizaciones con imatrix en el repositorio i1-GGUF. Se incluye un suplemento multimodal (mmproj) en Q8_0 y f16, lo que apunta a que el modelo base incorpora alguna capacidad de vision, aunque no se especifica el codificador ni la resolucion soportada.

## Capacidades

- Generacion de texto conversacional en ingles con enfasis en roleplay y escritura creativa.
- Contenido sin censura (uncensored) tras el proceso heretic/abliteration.
- Soporte declarado de NSFW y tematicas adultas (etiqueta not-for-all-audiences).
- Integracion con SillyTavern (etiqueta sillytavern).
- Capacidad multimodal probable gracias a los ficheros mmproj (vision), alcance no detallado.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Roleplay conversacional en local: el modelo puede gestionar dialogos multi-turno de personajes en SillyTavern, aprovechando su tamano de 27B para mantener coherencia narrativa en sesiones largas, aunque la longitud de contexto no esta documentada.
- Escritura creativa de ficcion adulta: adecuado para generar relatos y escenas sin las restricciones de rechazo de los modelos alineados, gracias al proceso heretic.
- Prototipado de narrativa interactiva: util para desarrolladores que quieran probar mecanicas de ficcion ramificada en local sin depender de APIs externas.
- Investigacion sobre alineacion y abliteration: permite estudiar empiricamente como afecta la eliminacion de rechazos al comportamiento del modelo en dominios sensibles.
- Experimentacion con cuantizaciones: los 13 ficheros GGUF permiten comparar calidad y velocidad entre Q2_K y Q8_0 en el mismo hardware, util para evaluar el compromiso calidad/tamano.
- Despliegue en estaciones de trabajo con GPU de consumo: la variante Q4_K_M (17,1 GB) permite ejecutar el modelo en GPUs de 24 GB, lo que facilita pruebas offline sin infraestructura de servidor.
- Generacion de contenido multimodal basica: los ficheros mmproj permiten adjuntar imagenes en el pipeline de llama.cpp, si bien el alcance real no esta documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun el tamano del fichero GGUF mas overhead de contexto): Q2_K ~11,4 GB; Q3_K_M ~13,8 GB; Q4_K_S ~16,0 GB; Q4_K_M ~17,1 GB; Q5_K_M ~19,8 GB; Q6_K ~22,6 GB; Q8_0 ~29,2 GB; F16 ~54,6 GB (estimado a partir de 27,3 B parametros).
- GPU recomendadas: RTX 3090/4090 (24 GB) para Q4_K_M y Q5_K_M; A100 40 GB o H100 para Q8_0 y F16; RTX 3060 12 GB solo alcanza Q2_K con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizaciones Q4 y Q5; en GPUs de 12-16 GB solo con Q2_K o Q3 y contexto limitado.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, KoboldCpp y SillyTavern como frontend; el modelo base en bfloat16 puede servirse con transformers, vLLM o TGI.
- Latencia y throughput: no disponibles; dependen de la cuantizacion, la GPU y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1-GGUF (este) | 27,3 B | no disponible | apache-2.0 | GGUF en HF | Fine-tune sin censura, solo ingles, NSFW |
| Modelo base Qwen3.8-27B (original) | 27,3 B | no disponible | no disponible | safetensors | Alineado, sin fine-tune heretic |
| Otras cuantizaciones del mismo base (i1-GGUF de mradermacher) | 27,3 B | no disponible | apache-2.0 | GGUF con imatrix | Misma familia, cuantizacion ponderada |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria; la comparativa se limita a aspectos de disponibilidad y licencia.

## Limitaciones y advertencias

- Modelo explicitamente marcado como not-for-all-audiences: genera contenido NSFW y potencialmente perturbador; no apto para usuarios menores ni para entornos corporativos sin filtrado.
- El proceso heretic/abliteration reduce los rechazos, lo que aumenta el riesgo de generar contenido danino, ilegal o eticamente problematico sin salvaguardas.
- Sesgos conocidos: no documentados, pero heredados del modelo base y del dataset de fine-tune, no publicado.
- Riesgo de alucinacion: alto en un modelo de roleplay sin datos de evaluacion; no hay benchmarks que cuantifiquen su fiabilidad.
- Limitacion idiomatica: solo ingles declarado; el rendimiento en castellano no esta garantizado.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo sin pruebas previas.
- Licencia apache-2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales sobre material adulto o difamacion; la responsabilidad recae en el desplegador.
- La model card no documenta el proceso de entrenamiento ni la procedencia de los datos, lo que dificulta auditar sesgos y riesgos.
- El repositorio ocupa 192,6 GB; descargar todas las cuantizaciones no es practico, conviene seleccionar una sola variante.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/mradermacher/Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1-GGUF
- Modelo base: https://huggingface.co/applesauce33/Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/

# mradermacher/Halcyon-35B-A3B-GGUF

## Resumen

Halcyon-35B-A3B es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado por PresenceAI, distribuido en formato GGUF por mradermacher. El modelo combina una nomenclatura de 35B de parametros totales con 3B de parametros activos por token, lo que lo situa en la categoria de modelos MoE eficientes en inferencia. Segun los metadatos del repositorio, el checkpoint completo contiene 56.376.690.560 parametros, una cifra que no coincide con la denominacion comercial del modelo y que conviene tener en cuenta al planificar el despliegue.

El modelo esta orientado a conversacion, compania (companion), roleplay y tool calling, y ha sido ajustado mediante DPO y on-policy DPO. Los tags indican que deriva de la familia Qwen4 MoE, lo que sugiere una base arquitectonica tipo transformer con mezcla de expertos. Su licencia Apache 2.0 facilita el uso comercial, y el repositorio GGUF ofrece un abanico amplio de cuantizaciones (desde Q2_K hasta Q8_0) para adaptarse a distintos presupuestos de memoria.

La relevancia actual del modelo radica en su combinacion de licencia permisiva, soporte de tool calling y un rango de cuantizaciones que permite ejecutarlo desde estaciones de trabajo con GPU de consumo hasta servidores con multiples aceleradores. No obstante, la informacion publica disponible es limitada: no se detallan la longitud de contexto, los datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4 MoE, segun tags) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); denominacion comercial 35B |
| Parametros activos | 3B (segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio de cuantizacion); safetensors en el modelo base |

## Arquitectura y entrenamiento

La arquitectura es de tipo Mixture of Experts (MoE) sobre una base transformer, segun los tags `qwen4`, `qwen4_moe` y `moe`. El modelo declara 35B de parametros totales con 3B activos por token en su denominacion, aunque los metadatos del Hub registran 56.376.690.560 parametros en el checkpoint. Esta discrepancia debe verificarse antes de dimensionar infraestructura. No se dispone de informacion sobre el numero de expertos, la estrategia de enrutamiento ni la longitud de contexto nativa.

En cuanto al entrenamiento, la model card indica ajuste mediante DPO y on-policy DPO, lo que sugiere una fase de alineacion sobre un modelo base preentrenado. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de RLHF o SFT. Los tags `conversational`, `companion`, `roleplay` y `tool-calling` indican que el ajuste se ha orientado a interaccion conversacional y uso de herramientas. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento multi-turno orientado a companion y roleplay.
- Tool calling / function calling, segun los tags del repositorio.
- Capacidades multimodales: el repositorio incluye ficheros `mmproj` (Q8_0 y f16), lo que indica soporte de entrada multimodal (vision) en el modelo base.
- Ajuste mediante DPO y on-policy DPO para alineacion conversacional.
- No se documenta modo de razonamiento explicito ni etiquetas think.
- No se documenta soporte de audio.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en ingles y chino gracias a su ajuste conversacional con DPO; la longitud de contexto no esta documentada, por lo que habria que validarla antes de desplegarlo en produccion.
- Asistentes de compania y roleplay: el ajuste especifico con tags `companion` y `roleplay` lo hace adecuado para aplicaciones de entretenimiento conversacional y personajes persistentes.
- Agentes con tool calling: la capacidad de function calling permite integrarlo en pipelines donde el modelo invoque APIs externas, consultas a bases de datos o acciones sobre sistemas.
- Procesamiento multimodal: los ficheros `mmproj` habilitan el uso de imagenes como entrada en tareas de descripcion, extraccion de informacion o analisis visual asistido.
- Despliegue en estaciones de trabajo: las cuantizaciones Q4_K_M (36,7 GB) y Q4_K_S (35,3 GB) permiten ejecutar el modelo en GPUs de consumo de gama alta o en configuraciones multi-GPU, con buen equilibrio calidad/rendimiento segun la model card.
- Servidores de bajo presupuesto de memoria: las cuantizaciones Q2_K (25,7 GB) y Q3_K_S (27,9 GB) reducen el requisito de VRAM para entornos con recursos limitados, a costa de calidad.
- Integracion en entornos de desarrollo: al estar en formato GGUF, puede cargarse en llama.cpp, Ollama y otros runtimes compatibles, facilitando prototipado rapido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~25,7 GB; Q3_K_S ~27,9 GB; Q3_K_M ~29,6 GB; Q3_K_L ~31,0 GB; IQ4_XS ~31,8 GB; Q4_K_S ~35,3 GB; Q4_K_M ~36,7 GB; Q5_K_S ~40,8 GB; Q5_K_M ~41,6 GB; Q6_K ~51,8 GB; Q8_0 ~60,4 GB. A estas cifras hay que sumar el overhead de contexto KV y, en su caso, el fichero mmproj (0,7-1,0 GB).
- GPU recomendadas: no se especifican en la informacion disponible. Por volumen de memoria, Q4_K_M encaja en configuraciones de 48 GB (por ejemplo, A6000 o dos GPU de 24 GB); Q8_0 requiere 80 GB o reparto entre varias GPU.
- Cabe en GPU de consumo: las cuantizaciones Q2_K a Q4_K_M pueden ejecutarse en GPU de 24-48 GB; Q4_K_S y Q4_K_M son las recomendadas por el autor para velocidad.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el repositorio tambien declara `endpoints_compatible` y libreria `transformers` para el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La comparacion se limita a caracteristicas objetivas del repositorio:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Halcyon-35B-A3B (este) | 35B totales / 3B activos (56,4B en metadatos) | no disponible | apache-2.0 | GGUF y safetensors |
| Alternativas MoE de la familia Qwen4 | no disponible | no disponible | no disponible | no disponible |
| Otros modelos MoE de ~30-40B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; no se documenta soporte de castellano, por lo que el rendimiento en espanol no esta garantizado.
- La longitud de contexto no esta documentada, lo que impide planificar cargas de trabajo con contexto largo.
- Discrepancia entre la denominacion comercial (35B) y los parametros registrados en el Hub (56.376.690.560): verificar el tamano real antes de dimensionar hardware.
- No hay resultados de benchmarks publicados, por lo que no es posible evaluar su calidad frente a alternativas sin pruebas propias.
- El ajuste orientado a roleplay y companion puede incrementar el riesgo de respuestas no alineadas con politicas de contenido en produccion; requiere filtros y evaluacion.
- Riesgo de alucinacion no cuantificado; al ser un modelo conversacional ajustado con DPO, conviene validar factualidad en tareas criticas.
- Las cuantizaciones Q2_K y Q3_K reducen notablemente la calidad segun la propia model card; para produccion se recomienda Q4_K_M o superior.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base PresenceAI/Halcyon-35B-A3B por si anaden restricciones adicionales.
- El repositorio GGUF ocupa 413,0 GB, lo que implica un coste de almacenamiento y descarga considerable si se quieren todas las cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Halcyon-35B-A3B-GGUF
- Modelo base: https://huggingface.co/PresenceAI/Halcyon-35B-A3B
- Cuantizaciones weighted/imatrix: https://huggingface.co/mradermacher/Halcyon-35B-A3B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Halcyon-35B-A3B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests

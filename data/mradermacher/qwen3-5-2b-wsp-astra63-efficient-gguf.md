# mradermacher/Qwen3.5-2B-WSP-Astra63-Efficient-GGUF

## Resumen

Qwen3.5-2B-WSP-Astra63-Efficient-GGUF es la version cuantizada en formato GGUF del modelo jpacifico/Qwen3.5-2B-WSP-Astra63-Efficient, una variante de Qwen3.5 de 2.000 millones de parametros (1.942.653.248 pesos segun metadatos del Hub) obtenida mediante tecnicas de weight-space programming (WSP), un enfoque de edicion de pesos que busca mejorar la eficiencia de razonamiento y de inferencia sin reentrenar el modelo desde cero. La cuantizacion la firma mradermacher, un autor conocido por publicar versiones GGUF listas para usar con llama.cpp y Ollama.

El modelo esta orientado a razonamiento eficiente en modelos pequenos, con etiquetas que mencionan reasoning-efficiency, inference-efficiency y small-language-model. Su relevancia practica esta en que permite ejecutar un modelo de ~2B con capacidades de razonamiento en hardware de consumo, algo atractivo para despliegues locales, prototipado y entornos con recursos limitados. La licencia Apache 2.0 y el soporte de idiomas en y fr (segun la model card) lo hacen utilizable en produccion sin restricciones comerciales.

La informacion publicada por el autor es escasa: la model card del repositorio GGUF se limita a listar las cuantizaciones disponibles y remitir al modelo base. No hay datos de arquitectura detallada, contexto, benchmarks ni proceso de entrenamiento en la informacion proporcionada, por lo que muchos campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5, transformer; detalles no publicados en la informacion disponible) |
| Parametros totales | 1.942.653.248 (~2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en, fr (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones) y safetensors en el modelo base |

Otros datos del repositorio: tamano total del repo 19,7 GB, 3.322 descargas, 2 likes, creado el 2026-12-18, actualizado el 2026-12-19. Biblioteca declarada: transformers. Pipeline: no disponible.

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la informacion proporcionada. El modelo deriva de Qwen3.5-2B, un transformer de aproximadamente 2.000 millones de parametros, y ha sido modificado mediante weight-space programming (WSP), una tecnica de edicion de pesos en espacio de pesos que, segun las etiquetas del repositorio, apunta a mejorar la eficiencia del razonamiento y de la inferencia. El autor del modelo base es jpacifico y el sufijo "Astra63-Efficient" sugiere una variante optimizada para eficiencia, aunque no se publican detalles del proceso.

No hay informacion sobre el numero de tokens de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o post-entrenamiento adicional. Tampoco se documentan innovaciones tecnicas concretas mas alla de la mencionada edicion de pesos. La presencia de ficheros mmproj (mmproj-Q8_0 y mmproj-f16) indica soporte multimodal (vision) en el modelo base o en el pipeline de cuantizacion, aunque la model card no lo detalla.

## Capacidades

- Generacion de texto conversacional (tag "conversational" en el repositorio).
- Razonamiento, segun las etiquetas reasoning y reasoning-efficiency.
- Edicion de pesos en espacio de pesos (weight-space programming), caracteristica del modelo base.
- Eficiencia de inferencia, orientada a modelos pequenos (small-language-model).
- Soporte multimodal probable gracias a los ficheros mmproj incluidos en el repositorio GGUF (vision), aunque no se detalla en la model card.
- Idiomas: ingles y frances segun la model card.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documenta soporte explicito de tool calling, function calling, agentes o modo thinking en la informacion disponible.

## Casos de uso

- Prototipado local de asistentes conversacionales: con ~2B parametros y cuantizaciones Q4_K_M de 1,4 GB, el modelo se puede cargar en un portatil con GPU de consumo o incluso en CPU, ideal para iterar rapidamente sobre prompts y flujos conversacionales antes de escalar a modelos mayores.
- Razonamiento en dispositivos con recursos limitados: las etiquetas de reasoning-efficiency sugieren que el modelo esta disenado para mantener capacidades de razonamiento con un coste de inferencia bajo, util en entornos edge o en aplicaciones donde el presupuesto de VRAM es inferior a 4 GB.
- Integracion en pipelines de llama.cpp u Ollama: al estar en GGUF con multiples cuantizaciones (desde Q2_K de 1,1 GB hasta Q8_0 de 2,2 GB), se puede desplegar con llama.cpp, Ollama o servidores compatibles sin necesidad de GPU dedicada.
- Aplicaciones multilingues en ingles y frances: la model card declara soporte para en y fr, lo que permite usarlo en asistentes o tareas de generacion de texto en esos dos idiomas.
- Investigacion sobre edicion de pesos y eficiencia: el modelo sirve como caso de estudio para evaluar el impacto de weight-space programming en modelos pequenos, comparando su comportamiento frente al Qwen3.5-2B original.
- Clasificacion y extraccion de informacion en texto: modelos de ~2B cuantizados en Q4/Q5 son adecuados para tareas de extraccion estructurada y clasificacion en lotes donde la latencia y el coste importan mas que la calidad maxima.
- Experimentos multimodales ligeros: la presencia de ficheros mmproj permite probar pipelines de vision-lenguaje con un modelo pequeno, aunque la model card no documenta las capacidades visuales concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,1 GB (Q2_K) y 2,2 GB (Q8_0) para los pesos; con overhead de contexto y KV cache, se recomienda al menos 2-3 GB para Q4_K_M y 3-4 GB para Q8_0.
- GPU recomendadas: cualquier GPU de consumo con 4 GB o mas de VRAM es suficiente (RTX 3050, RTX 4060, RTX 4090, etc.); tambien funciona en CPU con llama.cpp.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; en cuantizaciones Q2_K/Q3_K puede ejecutarse incluso en GPUs integradas o en CPU.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF; el repositorio declara compatibilidad con endpoints (endpoints_compatible). Para el modelo base en safetensors, transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota: los ficheros mmproj (0,5-0,8 GB) anaden requisitos si se usa la parte multimodal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-WSP-Astra63-Efficient-GGUF | ~2B | no disponible | Apache 2.0 | GGUF | Variante con weight-space programming, cuantizada por mradermacher |
| Qwen3.5-2B (base) | ~2B | no disponible | no disponible | safetensors | Modelo original sin edicion de pesos |
| jpacifico/Qwen3.5-2B-WSP-Astra63-Efficient | ~2B | no disponible | Apache 2.0 | safetensors | Modelo base del que deriva esta cuantizacion |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- La model card del repositorio GGUF es minima y no documenta sesgos, alucinacion ni limitaciones conocidas; se recomienda consultar la model card del modelo base (jpacifico/Qwen3.5-2B-WSP-Astra63-Efficient) para mas detalle.
- Al ser un modelo de ~2B parametros, es esperable una tasa de alucinacion mayor y menor capacidad de razonamiento que modelos de mayor tamano; no hay benchmarks publicados que lo confirmen.
- Idiomas declarados: en y fr; no se garantiza un buen rendimiento en castellano ni en otros idiomas.
- La longitud de contexto no esta documentada, lo que impide planificar casos de uso con ventanas largas.
- Las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; la propia model card marca Q3_K_M como "lower quality" y recomienda Q4_K_S/Q4_K_M como "fast, recommended".
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los datos de entrenamiento originales, no documentados aqui.
- El soporte multimodal (mmproj) no esta documentado en la model card; su uso en produccion requeriria validacion adicional.
- El modelo ha sido modificado mediante weight-space programming, una tecnica poco estandar; no hay evaluaciones publicadas de su robustez ni de posibles artefactos introducidos por la edicion de pesos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.5-2B-WSP-Astra63-Efficient-GGUF
- Modelo base: https://huggingface.co/jpacifico/Qwen3.5-2B-WSP-Astra63-Efficient
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Qwen3.5-2B-WSP-Astra63-Efficient-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Qwen3.5-2B-WSP-Astra63-Efficient-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

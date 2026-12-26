# mradermacher/Breshna-ABI-12B-i1-GGUF

## Resumen

Breshna-ABI-12B-i1-GGUF es la distribucion cuantizada en formato GGUF del modelo Breshna-ABI-12B, un modelo bilingue pashto-ingles derivado del modelo base de nassimjp y adaptado mediante LoRA y SFT (etiquetas del repositorio: gemma4, unsloth, lora, sft). La cuantizacion la realiza mradermacher, que genera variantes con calibracion imatrix (prefijo i1) para reducir el impacto en calidad frente a cuantizaciones estaticas.

El modelo esta pensado para inferencia local y despliegue con llama.cpp y derivados (Ollama, servidores compatibles con la API de OpenAI), y cubre tareas conversacionales en pashto e ingles, una combinacion con muy poca oferta de modelos abiertos. La model card indica que se trata de un modelo con capacidad de vision, con archivos mmproj disponibles en el repositorio de cuantizaciones estaticas.

La relevancia actual radica en que ofrece una via practica de ejecutar un modelo de ~12.000 millones de parametros en hardware de consumo gracias a las cuantizaciones de 2 a 8 bits, aunque el rendimiento concreto, la calidad y los datos de entrenamiento no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetas del repo apuntan a familia gemma4 y adaptacion LoRA; no se detalla la arquitectura interna) |
| Parametros totales | No disponible (el nombre del modelo indica 12B, pero el recuento de parametros no esta verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-IQ3_M, i1-Q4_K_S (en este repo); la model card lista ademas Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S en el repo de cuantizaciones estaticas |
| Idiomas soportados | Pashto (ps) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones imatrix i1) y archivo imatrix para generar cuantizaciones propias |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo parte de nassimjp/Breshna-ABI-12B y que se ha obtenido mediante ajuste fino LoRA y SFT (supervised fine-tuning), con herramientas de Unsloth. Las etiquetas mencionan gemma4, lo que sugiere que la arquitectura subyacente pertenece a esa familia, pero la model card del repositorio cuantizado no describe la arquitectura interna, el numero de capas, el mecanismo de atencion ni la longitud de contexto.

No se documentan el volumen de tokens de entrenamiento, la composicion del dataset, la existencia de etapas de RLHF o DPO, ni innovaciones tecnicas adicionales. La cuantizacion se ha realizado con calibracion imatrix (archivo Breshna-ABI-12B.imatrix.gguf de 0,1 GB), una tecnica que ajusta los parametros de cuantizacion por capa para minimizar la perdida de calidad en cuantizaciones de baja precision.

## Capacidades

- Generacion de texto conversacional en pashto e ingles.
- Capacidad de vision declarada en la model card ("This is a vision model"); los archivos mmproj se encuentran en el repositorio de cuantizaciones estaticas.
- Soporte bilingue pashto-ingles (etiquetas bilingual y conversational).
- Inferencia local mediante GGUF y llama.cpp y sus derivados.
- Compatibilidad con endpoints de API (`endpoints_compatible` en las etiquetas).
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento o thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en pashto: el modelo permite conversaciones multi-turno en pashto con respuestas tambien en ingles, lo que resulta util para servicios dirigidos a comunidades afganas en el extranjero. La ventana de contexto no esta documentada, asi que habria que validar el limite real en produccion.
- Traduccion y asistencia bilingue pashto-ingles: como modelo bilingue entrenado especificamente para estos dos idiomas, puede emplearse en tareas de traduccion asistida, redaccion bilingue y revision de contenidos.
- Despliegue en hardware de consumo: al estar disponoble en cuantizaciones i1-Q4_K_S de 7,1 GB, el modelo cabe en GPU de gama alta con 8-12 GB de VRAM y en CPU con suficiente RAM, lo que simplifica prototipos locales.
- Integracion en aplicaciones compatibles con la API de OpenAI: los archivos GGUF pueden servirse con herramientas tipo llama-server o Ollama y consumirse desde clientes que hablan la API de OpenAI, facilitando la sustitucion de modelos en aplicaciones existentes.
- Procesamiento de imagenes en contexto pashto: si los archivos mmproj del repositorio estatico estan completos, el modelo podria usarse para descripcion de imagenes o VQA en pashto; habria que verificarlo experimentalmente.
- Investigacion sobre modelos de baja cobertura linguistica: como el pashto tiene pocos modelos abiertos, este adaptador puede servir de base para experimentos de fine-tuning adicionales, evaluacion de calidad linguistica o comparacion con modelos multilingues genericos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamanos de cuantizacion presentes en este repositorio: i1-Q2_K (4,9 GB), i1-IQ3_M (5,8 GB) e i1-Q4_K_S (7,1 GB, descrito en la model card como optimo en relacion tamano/velocidad/calidad). El repo de cuantizaciones estaticas incluye variantes adicionales descritas en la model card, pero sin tamanos publicados en la informacion disponible.
- Con la cuantizacion i1-Q4_K_S de 7,1 GB, la inferencia cabe previsiblemente en GPU de consumo con 8-12 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) y en CPU con ~10-12 GB de RAM libre; las cuantizaciones de 2-3 bits (~5 GB) amplian el margen para equipos con menos VRAM. No se proporcionan cifras oficiales de VRAM.
- Para uso vision seria necesario considerar los archivos mmproj (visibles en el repositorio estatico), cuyo tamano no se detalla en la informacion disponible.
- APIs de despliegue compatibles: llama.cpp, Ollama, y servidores GGUF con API compatible con OpenAI. No se menciona soporte directo de vLLM o TGI para esta variante cuantizada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables especificamente bilingues pashto-ingles con cuantizaciones GGUF en la informacion disponible. Como referencia, la variante original sin cuantizar (nassimjp/Breshna-ABI-12B) ofrece los mismos pesos base en precision completa y con licencia Apache 2.0, pero requiere mas VRAM y no incluye las cuantizaciones imatrix. Modelos genericos multilingues de tamano similar no se han documentado en la informacion proporcionada, quindi la comparativa queda como no disponible.

## Limitaciones y advertencias

- La model card version correspondiente no documenta datos de entrenamiento ni evaluacion, por lo que la calidad del modelo no esta verificada con benchmarks.
- El recuento de parametros no esta verificado; el nombre indica 12B, pero no debe asumirse sin comprobacion.
- Cuantizaciones de baja precision (Q2_K, IQ2/IQ1 en el repo estatico) degradan la calidad; la propia model card sugiere IQ3_XXS como alternativa a Q2_K.
- La cobertura de pashto puede variar segun el dialecto y la normalizacion ortografica; no se detalla el dataset de instruccion.
- Riesgo de alucinacion esperable en un modelo SFT de ~12B sin etapa documentada de alineamiento RLHF/DPO.
- Licencia Apache 2.0: permite uso comercial y modificaciones con cumplimiento de las condiciones de la licencia (atribucion y aviso de cambios). Se recomienda revisar tambien la licencia del modelo base original.
- Para produccion se recomienda validar la longitud de contexto real, la exactitud en pashto y el funcionamiento del modulo de vision con los archivos mmproj antes del despliegue.

## Enlaces

- Repositorio GGUF imatrix: https://huggingface.co/mradermacher/Breshna-ABI-12B-i1-GGUF
- Repositorio de cuantizaciones estaticas y mmproj: https://huggingface.co/mradermacher/Breshna-ABI-12B-GGUF
- Modelo base: https://huggingface.co/nassimjp/Breshna-ABI-12B
- Pagina de conveniencia de mradermacher: https://hf.tst.eu/model#Breshna-ABI-12B-i1-GGUF
- Guia de uso general para GGUF (referenciada en la model card): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Consideraciones sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

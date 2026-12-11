# mradermacher/L3-BubbleTea8B-RP-V1-GGUF

## Resumen

L3-BubbleTea8B-RP-V1-GGUF es la version cuantizada en formato GGUF del modelo L3-BubbleTea8B-RP-V1, desarrollado originalmente por KatyTheCutie y publicado en formato GGUF por mradermacher. Se trata de un modelo de lenguaje de 8.030 millones de parametros (aproximadamente 8B) construido sobre la arquitectura Llama 3, orientado a generacion de texto conversacional y roleplay (RP). El modelo original se creo mediante mergekit, una herramienta de fusion de modelos, lo que indica que combina pesos de varios modelos base para obtener un comportamiento especializado en conversacion.

La relevancia de esta publicacion radica en que mradermacher ofrece una bateria completa de cuantizaciones GGUF (desde Q2_K hasta f16) que permiten ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El repositorio ocupa 71,8 GB en total y acumula 278 descargas, lo que refleja un interes moderado dentro de la comunidad de modelos de roleplay.

El modelo esta etiquetado unicamente para ingles y su licencia no esta especificada en la informacion disponible, lo que supone una limitacion importante para uso comercial. No se dispone de informacion sobre la composicion exacta del merge ni sobre el proceso de entrenamiento del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Llama 3 (merge via mergekit) |
| Parametros totales | 8.030.261.248 (~8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base L3-BubbleTea8B-RP-V1 emplea una arquitectura transformer derivada de Llama 3, con aproximadamente 8.030 millones de parametros. Segun las etiquetas del repositorio, el modelo se genero mediante mergekit, lo que implica que sus pesos resultan de la fusion de dos o mas modelos, probablemente con tecnicas como SLERP, TIES o DARE. No se dispone de informacion sobre los modelos fuente del merge, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La publicacion de mradermacher no altera la arquitectura: unicamente convierte los pesos originales a formato GGUF mediante cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf). Ademas, el autor indica que existen cuantizaciones con imatrix (IQ) en un repositorio separado, lo que suele mejorar la calidad en tamanos pequenos. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis en roleplay y dialogo multi-turno.
- Razonamiento basico y continuacion de texto coherente a corto y medio plazo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Roleplay y ficcion interactiva: el modelo esta afinado para RP, por lo que puede mantener personajes y estilo narrativo en conversaciones multi-turno, siempre en ingles y con contexto limitado por la ventana no documentada.
- Prototipado de chatbots conversacionales: sirve para validar flujos de dialogo en local con llama.cpp antes de invertir en modelos mayores, gracias a sus cuantizaciones Q4_K_M de 5,0 GB.
- Generacion de dialogos para videojuegos o narrativa ramificada: su especializacion en RP permite producir respuestas de personaje con tono consistente en fases de diseno.
- Experimentacion con tecnicas de merge: util como caso de estudio para investigadores que quieran analizar el comportamiento de modelos fusionados con mergekit frente a sus componentes originales.
- Despliegue en hardware de consumo: las cuantizaciones Q3_K_S (3,8 GB) y Q4_K_S (4,8 GB) permiten ejecucion en GPUs con 6-8 GB de VRAM o incluso en CPU, util para demos offline.
- Educacion y pruebas de concepto sobre cuantizacion: permite comparar la degradacion de calidad entre Q2_K y Q8_0 en una tarea concreta como el roleplay, usando la tabla de tamanos proporcionada por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~3,3 GB; Q3_K_S ~3,8 GB; Q4_K_S ~4,8 GB; Q4_K_M ~5,0 GB; Q5_K_M ~5,8 GB; Q6_K ~6,7 GB; Q8_0 ~8,6 GB; f16 ~16,2 GB (mas overhead de contexto).
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para cuantizaciones Q5-Q8; RTX 4090 para f16 con contexto amplio; A100/H100 no son necesarias para un modelo de 8B.
- Cabe en GPU de consumo: si, desde GPUs de 6 GB (Q3_K_S) hasta 16 GB (Q8_0 o f16 con contexto reducido).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; el repositorio incluye la etiqueta endpoints_compatible.
- Latencia y throughput estimados: no disponibles; dependen del hardware y la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| L3-BubbleTea8B-RP-V1-GGUF | ~8B | no disponible | no disponible | GGUF | Merge orientado a RP, solo ingles |
| Llama 3 8B Instruct | ~8B | 8.192 tokens | Llama 3 Community License | safetensors, GGUF | Base generalista con instrucciones |
| Mistral 7B Instruct | ~7,2B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Alternativa con licencia permisiva |
| Nous Hermes 2 Mistral 7B | ~7,2B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Afinado para dialogo y RP |

La comparativa se basa en conocimiento general de modelos de la misma categoria; no se dispone de datos de rendimiento del modelo evaluado para contrastar.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un merge orientado a RP, puede reproducir estereotipos presentes en los datos de los modelos fuente.
- Riesgo de alucinacion: alto en un modelo de 8B sin datos de evaluacion publicados; no debe usarse como fuente de hechos sin verificacion.
- Limitaciones de contexto e idioma: solo se declara ingles y no se especifica la longitud de contexto, lo que impide garantizar conversaciones largas.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede asumir uso comercial; es necesario contactar con el autor original antes de cualquier despliegue productivo.
- Caveat para produccion: el modelo es un merge sin model card detallada del autor original en la informacion disponible, sin benchmarks y con muy pocas descargas; no es adecuado para sistemas criticos sin evaluacion previa.
- La cuantizacion a Q2_K y Q3_K puede degradar notablemente la coherencia en tareas de roleplay; se recomienda Q4_K_M o superior.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/L3-BubbleTea8B-RP-V1-GGUF
- Modelo base: https://huggingface.co/KatyTheCutie/L3-BubbleTea8B-RP-V1
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/L3-BubbleTea8B-RP-V1-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#L3-BubbleTea8B-RP-V1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

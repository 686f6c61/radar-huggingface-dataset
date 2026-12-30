# mradermacher/Gemma-4-12B-SCA-Base-Spellbreaker-LoRA-i1-GGUF

## Resumen

Gemma-4-12B-SCA-Base-Spellbreaker-LoRA-i1-GGUF es un repositorio de cuantizaciones GGUF generadas por mradermacher a partir del modelo 12B-Suite/Gemma-4-12B-SCA-Base-Spellbreaker-LoRA. El modelo original pertenece a la familia Gemma 4 de Google, en su variante de 12.000 millones de parametros, y ha sido adaptado mediante LoRA por el usuario 12B-Suite con el sufijo "SCA-Base-Spellbreaker". Este repositorio no contiene pesos originales, sino versiones comprimidas en formato GGUF con cuantizacion de tipo imatrix/weighted, pensadas para ejecucion local en llama.cpp y entornos compatibles.

La relevancia de este lanzamiento es practica: permite desplegar un modelo de 12B en hardware de consumo con tamanos que van desde 4,9 GB (i1-Q2_K, i1-IQ3_XXS) hasta 7,1 GB (i1-Q4_K_S), lo que reduce drasticamente los requisitos de VRAM frente a los pesos en precision completa. El autor clasifica el modelo como vision model, lo que implica que los ficheros mmproj (proyector multimodal) residen en el repositorio estatico hermano. La model card no documenta arquitectura interna, contexto, licencia ni resultados de evaluacion del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Gemma 4, transformer segun nomenclatura; no confirmado en la informacion) |
| Parametros totales | no disponible (el identificador sugiere 12B; el recuento no esta verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF imatrix/weighted: i1-Q2_K, i1-IQ3_XXS, i1-IQ3_M, i1-Q4_K_S (listados en el repo); la model card enumera ademas Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (con fichero imatrix adicional de 0,1 GB para generar cuantizaciones propias) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o similares. El identificador "Gemma-4-12B" apunta a la familia Gemma 4 de Google en su variante de 12.000 millones de parametros, y el sufijo "LoRA" indica que el modelo original incorpora una adaptacion de bajo rango entrenada por 12B-Suite, pero ni la model card del repositorio cuantizado ni los metadatos de Hugging Face detallan el proceso.

La unica informacion tecnica concreta del proceso de cuantizacion es que mradermacher ha generado cuantizaciones ponderadas con imatrix (etiquetadas como "i1"), un metodo que calibra la cuantizacion por capas usando un fichero imatrix para minimizar la perdida de calidad en tipos de baja precision como IQ2 o IQ3. La model card etiqueta el modelo como vision model, lo que sugiere soporte de entrada de imagenes a traves de un fichero mmproj separado que reside en el repositorio estatico hermano.

## Capacidades

- Generacion de texto conversacional en ingles (tag `conversational` en Hugging Face).
- Capacidad multimodal de vision declarada en la model card ("This is a vision model"), aunque el fichero mmproj no esta incluido en este repositorio i1.
- Compatible con endpoints (`endpoints_compatible`) y con servicios de inferencia tipo Hugging Face Inference Endpoints.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking ni idiomas distintos del ingles.
- La etiqueta `transformers` en los metadatos indica compatibilidad con la libreria Transformers, aunque el formato entregado es GGUF.

## Casos de uso

- Ejecucion local en estaciones de trabajo con GPU de consumo: las cuantizaciones i1-Q2_K e i1-IQ3_XXS ocupan 4,9 GB, lo que permite cargar el modelo en GPUs con 6-8 GB de VRAM mediante llama.cpp u Ollama, algo imposible con pesos en precision alta.
- Prototipado de aplicaciones conversacionales en ingles: la cuantizacion i1-Q4_K_S (7,1 GB) esta marcada por el autor como "optimal size/speed/quality", lo que la convierte en la opcion recomendada para pruebas de chat y generacion de texto local.
- Despliegue en servidores sin GPU: los GGUF de baja precision son adecuados para inferencia en CPU con llama.cpp, pensados para cargas ligeras y no interactivas.
- Experimentacion con el modelo adaptado con LoRA: investigadores que quieran evaluar la variante "SCA-Base-Spellbreaker" sin necesidad de descargar los pesos originales completos pueden partir de las cuantizaciones publicadas.
- Uso multimodal limitado: al tratar el autor el modelo como vision model, las cuantizaciones pueden combinarse con los mmproj del repositorio estatico para tareas de descripcion de imagenes o preguntas sobre imagenes, siempre que se verifique la disponibilidad del proyector.
- Generacion de cuantizaciones personalizadas: el fichero imatrix de 0,1 GB permite a otros usuarios reproducir y ajustar cuantizaciones IQ propias con sus propios parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia, segun los tamanos publicados: 4,9 GB para i1-Q2_K e i1-IQ3_XXS; 5,8 GB para i1-IQ3_M; 7,1 GB para i1-Q4_K_S. A estos valores hay que anadir el espacio para la ventana de contexto (KV cache) y, si se usa vision, el proyector mmproj del repositorio estatico.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano de pesos, las cuantizaciones i1-Q2_K e i1-IQ3_XXS caben en GPUs de 8 GB (por ejemplo, RTX 3060 Ti o RTX 4060), y i1-Q4_K_S cabe en GPUs de 10-12 GB (RTX 3080, RTX 4070). Para GPUs de datacenter (A100, H100) no hay requisitos documentados.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF. Hugging Face marca el modelo como `endpoints_compatible`. No se documenta soporte para vLLM ni TGI con formato GGUF en esta informacion.
- Latencia y throughput estimados: no disponibles.
- El repositorio completo ocupa 87,1 GB, por lo que no es necesario descargarlo entero: cada cuantizacion es un fichero independiente de entre 4,9 y 7,1 GB en los tipos listados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-12B-SCA-Base-Spellbreaker-LoRA-i1-GGUF (este) | no verificado (12B en el nombre) | no disponible | GGUF i1-Q2_K, i1-IQ3_XXS, i1-IQ3_M, i1-Q4_K_S | no disponible | Hugging Face |
| Gemma-4-12B-SCA-Base-Spellbreaker-LoRA-GGUF (static quants del mismo autor) | no verificado | no disponible | GGUF estatico, incluye mmproj | no disponible | Hugging Face |
| 12B-Suite/Gemma-4-12B-SCA-Base-Spellbreaker-LoRA (modelo base) | no verificado | no disponible | pesos originales (formato no documentado) | no disponible | Hugging Face |

No se dispone de datos de rendimiento, contexto ni licencia para comparar con alternativas de la misma categoria. Los unicos modelos comparables identificables en la informacion son el repositorio estatico de mradermacher y el modelo base original de 12B-Suite.

## Limitaciones y advertencias

- La licencia no esta especificada en los metadatos ni en la model card del repositorio; conviene consultar la licencia del modelo base 12B-Suite/Gemma-4-12B-SCA-Base-Spellbreaker-LoRA y la de la familia Gemma 4 antes de cualquier uso comercial.
- El modelo esta declarado solo en ingles (`language: en`), por lo que no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- No hay datos publicados de benchmarks, arquitectura, contexto ni calidad del ajuste LoRA, de modo que el rendimiento debe validarse empiricamente antes de usarlo en produccion.
- El recuento de parametros no esta verificado: el ID del modelo indica 12B, pero la propia informacion advierte de que no se infiera el tamano de los pesos a partir de el. Las estimaciones de VRAM son aproximadas segun el tamano de los ficheros.
- La model card indica que el modelo es vision, pero los ficheros mmproj no estan en este repositorio: estan en el repositorio estatico hermano, por lo que las cuantizaciones i1 por si solas no ofrecen capacidad multimodal.
- Las cuantizaciones de muy baja precision (i1-Q2_K, i1-IQ3_XXS) degradan la calidad de forma notable; el autor mismo recomienda IQ3_XXS frente a Q2_K y senala IQ3_XXS como "lower quality".
- No se documentan sesgos, riesgos de alucinacion ni limitaciones especificas del ajuste LoRA. Antes de usar el modelo en produccion conviene auditar el comportamiento y revisar la licencia del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/Gemma-4-12B-SCA-Base-Spellbreaker-LoRA-i1-GGUF
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Gemma-4-12B-SCA-Base-Spellbreaker-LoRA-GGUF
- Modelo base: https://huggingface.co/12B-Suite/Gemma-4-12B-SCA-Base-Spellbreaker-LoRA
- Pagina de ayuda para descargas del modelo: https://hf.tst.eu/model#Gemma-4-12B-SCA-Base-Spellbreaker-LoRA-i1-GGUF
- Guia de uso de GGUF de TheBloke (referenciada en la model card): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes y FAQ de mradermacher: https://huggingface.co/mradermacher/model_requests

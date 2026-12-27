# mradermacher/Cyberdonia-24B-v16-i1-GGUF

## Resumen

Cyberdonia-24B-v16-i1-GGUF es la version cuantizada en formato GGUF del modelo base 24B-Suite/Cyberdonia-24B-v16, publicada por mradermacher el 24 de diciembre de 2026. Se trata de un modelo de 23.572.403.200 parametros totales (aproximadamente 23,6B) orientado a conversacion y etiquetado para uso en ingles, con licencia y pipeline no disponibles en los metadatos del repositorio.

La relevancia de esta publicacion radica en que ofrece cuantizaciones imatrix (metodo i1) de un modelo de casi 24B parametros en un rango extremadamente amplio de tamanos: desde 5,4 GB en IQ1_S hasta 19,4 GB en Q6_K. Esto permite desplegar el modelo en hardware muy variado, desde GPUs de consumo con 8-12 GB de VRAM mediante cuantizaciones agresivas hasta estaciones de trabajo o servidores con cuantizaciones cercanas a la precision original.

El repositorio ocupa 253,6 GB en total y acumula 5.283 descargas y 1 like. No se dispone de informacion sobre la arquitectura interna, la longitud de contexto, los datos de entrenamiento ni resultados de benchmarks, ya que la model card se limita a documentar el proceso de cuantizacion y los ficheros proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 23.572.403.200 (~23,6B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (imatrix/weighted); cuantizaciones estaticas en repositorio separado |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la documentacion disponible. Los metadatos del Hub indican 23.572.403.200 parametros totales, pero no se especifica si se trata de un transformer denso, un modelo MoE, una arquitectura hibrida o cualquier otra variante. Tampoco consta el numero de parametros activos ni la longitud de contexto nativa.

Respecto al entrenamiento, no hay datos sobre el numero de tokens, la composicion del dataset, ni sobre si se emplearon tecnicas de alineacion como RLHF o DPO. La unica innovacion documentada en esta publicacion es el propio proceso de cuantizacion: mradermacher genera cuantizaciones ponderadas mediante imatrix (identificador i1), que usan una matriz de importancia para asignar la precision de forma mas eficiente entre capas, mejorando la calidad frente a cuantizaciones estaticas del mismo tamano. El autor indica que las cuantizaciones IQ suelen ser preferibles a las no-IQ de tamano similar y recomienda i1-Q4_K_M como opcion rapida y recomendada (14,4 GB) y i1-Q4_K_S como equilibrio optimo entre tamano, velocidad y calidad (13,6 GB).

## Capacidades

- Generacion de texto conversacional en ingles, segun el etiquetado `conversational` del repositorio.
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- No se documentan capacidades especificas de razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes.
- No se documenta soporte multilingue; solo se indica ingles.
- No se documenta ningun modo especial (thinking mode, decodificacion especulativa, etc.).

## Casos de uso

- Procesamiento local de texto en ingles en equipos sin GPU dedicada: con la cuantizacion i1-Q4_K_S (13,6 GB) o inferior, el modelo puede ejecutarse en CPU con llama.cpp para tareas de generacion y resumen sobre documentos confidenciales sin salida a la nube.
- Despliegue en GPU de consumo para chat interactivo: las variantes i1-IQ3_S (10,5 GB) o i1-IQ3_M (10,8 GB) encajan en tarjetas con 12-16 GB de VRAM, permitiendo inferencia conversacional en tiempo casi real con calidad aceptable.
- Integracion en pipelines de inferencia con vLLM o llama.cpp server: al ser un GGUF compatible con endpoints, puede exponerse como API compatible con OpenAI para aplicaciones de generacion de texto.
- Experimentacion con cuantizaciones extremas para investigacion: las variantes IQ1_S (5,4 GB) e IQ2_XXS (6,6 GB) permiten estudiar el impacto de la compresion agresiva en la calidad generativa en entornos con menos de 8 GB de VRAM.
- Servir como base para cuantizaciones personalizadas: el fichero imatrix (0,1 GB) incluido permite generar cuantizaciones propias con mejores tasas de calidad.
- Evaluacion comparativa de tecnicas de cuantizacion imatrix frente a cuantizaciones estaticas (disponibles en el repositorio hermano Cyberdonia-24B-v16-GGUF), usando el mismo modelo base en ambos casos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: aproximadamente el tamano del fichero GGUF mas un margen para contexto y KV cache. Rango de 5,4 GB (i1-IQ1_S) a 19,4 GB (i1-Q6_K).
- GPU recomendadas: no disponibles de forma especifica; por tamano, las cuantizaciones Q4_K_M (14,4 GB) encajan en RTX 4090 (24 GB), A100 (40/80 GB) o H100 (80 GB); las cuantizaciones IQ2/IQ3 (6,6-10,8 GB) pueden ejecutarse en RTX 3060 12 GB, RTX 4070 o superiores.
- Cabe en GPU de consumo: si, en tarjetas con 12-16 GB o mas usando cuantizaciones IQ3 o IQ4; en tarjetas de 8 GB solo con cuantizaciones IQ2 o inferiores, con perdida notable de calidad.
- Opciones de despliegue: llama.cpp, Ollama (a partir de GGUF), servidores compatibles con GGUF; el repositorio indica compatibilidad con endpoints. No consta soporte verificado de vLLM o TGI para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Cyberdonia-24B-v16-i1-GGUF | ~23,6B | no disponible | no disponible | GGUF | Hugging Face |
| Cyberdonia-24B-v16-GGUF (static quants) | ~23,6B | no disponible | no disponible | GGUF | Hugging Face |
| 24B-Suite/Cyberdonia-24B-v16 (base) | ~23,6B | no disponible | no disponible | safetensors | Hugging Face |

No se dispone de informacion sobre modelos comparables de otros autores con la misma arquitectura o tarea, por lo que la comparativa se limita a las variantes derivadas del mismo modelo base.

## Limitaciones y advertencias

- La licencia no esta indicada en los metadatos ni en la model card; no se puede confirmar si se permite uso comercial sin consultar al autor del modelo base (24B-Suite).
- Solo se declara soporte de ingles; el rendimiento en otros idiomas no esta documentado.
- No se conocen la arquitectura, la longitud de contexto ni los datos de entrenamiento, lo que impide evaluar riesgos de sesgo, alucinacion o degradacion con contextos largos.
- Las cuantizaciones de muy baja precision (IQ1, IQ2 y Q2_K) tienen calidad reducida segun el propio autor; la IQ1_S se etiqueta como "for the desperate" y la Q2_K_S como "very low quality".
- El proceso de cuantizacion puede introducir perdida de calidad adicional respecto al modelo base en safetensors.
- No hay resultados de benchmarks publicados que permitan validar el rendimiento en produccion.
- El repositorio ocupa 253,6 GB, por lo que descargar todas las variantes es inviable en muchos entornos; conviene seleccionar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Cyberdonia-24B-v16-i1-GGUF
- Modelo base: https://huggingface.co/24B-Suite/Cyberdonia-24B-v16
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Cyberdonia-24B-v16-GGUF
- Pagina de overview del autor: https://hf.tst.eu/model#Cyberdonia-24B-v16-i1-GGUF
- README de referencia de TheBloke sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/

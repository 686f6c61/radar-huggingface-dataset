# mradermacher/Lunati-V1-30B-i1-GGUF

## Resumen

Lunati-V1-30B-i1-GGUF es la coleccion de cuantizaciones GGUF con calibracion imatrix (formato i1) del modelo deshihito/Lunati-V1-30B, un modelo de unos 27.850 millones de parametros orientado a agentes, tool use, codigo y contexto largo segun las etiquetas del repositorio. La publica mradermacher, que distribuye versiones cuantizadas del modelo base bajo licencia Apache 2.0.

El paquete cubre desde cuantizaciones extremadamente agresivas de 6,6 GB (i1-IQ1_S) hasta i1-Q6_K de 23,0 GB, pasando por las recomendadas i1-Q4_K_M (17,0 GB) e i1-Q4_K_S (16,2 GB). Incluye tambien el fichero imatrix empleado en la calibracion, lo que permite generar cuantizaciones propias con los pesos estadisticos de importancia del modelo.

Su relevancia practica reside en hacer desplegable un modelo de casi 28.000 millones de parametros en hardware de consumo mediante llama.cpp, con licencia permisiva y etiquetado por el autor como modelo de vision (los ficheros mmproj, si existen, se alojan en el repositorio de cuantizaciones estaticas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (`muse_glimmer`); detalles internos no disponibles |
| Parametros totales | 27.854.794.240 (aproximadamente 27,85 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (etiquetado como `long-context` sin cifra publicada) |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (21 cuantizaciones mas fichero imatrix) |
| Idiomas soportados | Ingles (en) y japones (ja) segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (origen en formato Hugging Face/transformers) |

## Arquitectura y entrenamiento

La informacion disponible identifica el modelo con el identificador `muse_glimmer` y etiquetas de pipeline `reinforcement-learning`, pero no detalla el numero de capas, dimensiones ocultas, mecanismos de atencion ni si existe componente MoE. Los parametros totales (27.854.794.240) proceden de los metadatos del Hub y no se acompanan de una especificacion de parametros activos, por lo que no hay evidencia de arquitectura dispersa.

Tampoco se publican el volumen de tokens de entrenamiento, la composicion del dataset ni detalles del proceso de RLHF o DPO. Las etiquetas `mugen` y `engramer` aparecen en los metadatos del repositorio sin explicacion en el README. Los unicos datos tecnicos propios de esta publicacion corresponden al proceso de cuantizacion: `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, con calibracion mediante imatrix generada sobre el modelo base.

## Capacidades

- Generacion de texto conversacional con etiquetado `imatrix` y `endpoints_compatible`.
- Agentes y razonamiento multi-paso: el repositorio incluye las etiquetas `agent` y `reinforcement-learning`.
- Uso de herramientas: etiqueta `tool-use`, con soporte inferido de function calling y estructuracion de llamadas en conversaciones.
- Generacion de codigo: etiqueta `code`.
- Contexto largo: etiqueta `long-context` (sin longitud maxima publicada).
- Multilingue limitado a ingles y japones.
- Capacidad de vision declarada por el autor de las cuantizaciones ("This is a vision model"), con ficheros mmproj en el repositorio estatico si existen.
- No se mencionan modo de razonamiento explicito, audio ni otras modalidades.

## Casos de uso

- Agente de automatizacion de tareas de desarrollo: el modelo puede invocar herramientas y mantener estado a lo largo de varios pasos gracias a las etiquetas `agent` y `tool-use`, integrado en un entorno como LangGraph o similar.
- Asistente de codigo en local: con la cuantizacion i1-Q4_K_M (17,0 GB) se puede desplegar en una workstation con GPU de 24 GB y atender completados y refactorizaciones sin enviar codigo a terceros.
- Atencion al cliente en ingles y japones: modelo bilingue en (en, ja) adecuado para operaciones con mercados de Asia Oriental, con despliegue en servidores propios.
- Analisis de documentos extensos: la etiqueta `long-context` permite procesar contratos o informes largos, aunque la longitud maxima efectiva debe validarse porque no se publica la cifra.
- Pipelines de agentes con herramientas externas: llamadas a APIs, consultas a bases de datos y ejecucion de scripts dentro de un bucle de razonamiento multi-paso.
- Prototipado en entornos con GPU de consumo: cuantizaciones IQ3_S (12,6 GB) o IQ4_XS (15,3 GB) permiten ejecutar el modelo en GPUs de 16 a 24 GB con llama.cpp.
- Inferencia en CPU o entornos mixtos: las variantes de 6,6 a 12 GB permiten servidores sin GPU dedicada, asumiendo perdida de calidad en las cuantizaciones IQ1 e IQ2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de perplexidad; los unicos datos cuantitativos son tamanos de fichero por cuantizacion.

## Requisitos de hardware

- VRAM estimada en funcion del fichero: aproximadamente el tamano del GGUF mas el cache KV y overhead del runtime.
  - i1-IQ1_S (6,6 GB) e i1-IQ2_XXS (8,1 GB): GPUs de 8 a 12 GB, calidad muy degradada.
  - i1-IQ3_S o i1-Q3_K_M (12,6 a 13,8 GB): GPUs de 16 GB como RTX 4080 o 5070 Ti.
  - i1-IQ4_XS (15,3 GB) e i1-Q4_K_S (16,2 GB): GPUs de 24 GB como RTX 4090 o RTX 3090.
  - i1-Q5_K_M (19,9 GB) e i1-Q6_K (23,0 GB): RTX 4090/5090 de 24 GB con margen escaso para contexto largo.
  - Modelo sin cuantizar (~55 GB en fp16): A100 80 GB, H100 o dos GPUs de 40-48 GB.
- Cabe en GPU de consumo: si, desde RTX 4060 Ti 16 GB (cuantizaciones IQ3) hasta RTX 4090/5090 24 GB (Q5/Q6).
- Opciones de despliegue: llama.cpp, llama-server, Ollama y LM Studio (formato GGUF); el modelo base deshihito/Lunati-V1-30B si puede servirse con transformers y, presumiblemente, vLLM o TGI, pero no hay confirmacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Lunati-V1-30B-i1-GGUF | 27,85 B | no disponible (`long-context`) | Apache 2.0 | GGUF | Cuantizaciones imatrix, en y ja, vision declarada |
| deshihito/Lunati-V1-30B | 27,85 B | no disponible | Apache 2.0 | Hugging Face (fp16/bf16) | Modelo base sin cuantizar, punto de partida de esta publicacion |
| mradermacher/Lunati-V1-30B-GGUF | 27,85 B | no disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas, sin calibracion imatrix |
| Alternativas generales de 30 B | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos de otros modelos comparables |

## Limitaciones y advertencias

- Modelo secundario derivado: los detalles de arquitectura, entrenamiento y evaluacion dependen del autor original (deshihito), cuya informacion no se ha publicado en esta ficha.
- Sesgos desconocidos: no hay documentacion sobre sesgos, filtrado de contenido ni alineacion.
- Riesgo de alucinacion: no existen evaluaciones publicadas que cuantifiquen la fiabilidad del modelo; las etiquetas de agente y tool use no implican exactitud verificada en llamadas.
- Limites de idioma: solo ingles y japones declarados; el rendimiento en castellano no esta documentado.
- Cuantizaciones IQ1 e IQ2: el propio autor las descalifica como "for the desperate" y "very low quality", por lo que no son aptas para produccion.
- La capacidad de vision esta declarada de forma generica; los ficheros mmproj solo estan disponibles, si existen, en el repositorio estatico, no en esta publicacion.
- Licencia Apache 2.0 permisiva, sin restricciones de uso comercial conocidas, pero la responsabilidad de cumplimiento de los datos de entrenamiento del modelo base recae en el usuario.
- No se documenta la longitud de contexto real; usarlo en supuestos de contexto muy largo sin validacion puede degradar la calidad.
- Verificar integridad de ficheros y version de llama.cpp: las cuantizaciones imatrix i1 requieren versiones recientes del runtime para funcionar correctamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Lunati-V1-30B-i1-GGUF
- Modelo base: https://huggingface.co/deshihito/Lunati-V1-30B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Lunati-V1-30B-GGUF
- Listado de ficheros y descargas: https://hf.tst.eu/model#Lunati-V1-30B-i1-GGUF
- Peticiones de modelos y FAQ: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF

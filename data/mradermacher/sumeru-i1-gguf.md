# mradermacher/Sumeru-i1-GGUF

## Resumen

Sumeru-i1-GGUF es la version cuantizada en formato GGUF del modelo Sumeru, desarrollado por AI4SGI (base_model: AI4SGI/Sumeru) y cuantizada por mradermacher. Se trata de un modelo orientado a razonamiento cientifico, razonamiento matematico y programacion cientifica, segun las etiquetas de la model card. El paquete incluye cuantizaciones con imatrix (metodo i1) que van desde 1,6 GB hasta 3,7 GB por fichero, lo que facilita su despliegue en hardware de consumo.

El modelo tiene 4.326.350.848 parametros segun los metadatos del Hub, lo que lo situa en la categoria de modelos de ~4B, y la model card indica que es un modelo de vision (vision model), por lo que requiere ficheros mmproj para el procesamiento de imagenes, disponibles en el repositorio estatico. La arquitectura subyacente esta asociada a Qwen3.5 (tag qwen3_5) y el modelo base esta vinculado al paper arXiv:2612.22238. La licencia es Apache 2.0.

Su relevancia practica radica en que ofrece una version cuantizada y ligera de un modelo especializado en dominios cientificos y matematicos, con soporte de conversacion y compatibilidad con endpoints, lo que permite ejecutarlo en GPUs de consumo o en CPU mediante llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (asociada a Qwen3.5, tag qwen3_5); modelo de vision segun la model card |
| Parametros totales | 4.326.350.848 (~4,3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, Q4_0, IQ4_XS, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix; modelo base en transformers) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base AI4SGI/Sumeru esta asociado a la familia Qwen3.5 (tag qwen3_5) y cuenta con 4.326.350.848 parametros. La model card lo describe como un modelo de vision, lo que implica una torre de vision acoplada al modelo de lenguaje; los ficheros mmproj necesarios para procesar imagenes se distribuyen en el repositorio estatico mradermacher/Sumeru-GGUF, no en este repositorio de cuantizaciones i1. No se dispone de informacion detallada sobre la composicion del dataset de entrenamiento, el numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO.

La model card referencia el paper arXiv:2612.22238, lo que sugiere que el modelo se basa en una contribucion cientifica publicada, pero no se incluyen detalles tecnicos de dicha contribucion en la informacion disponible. Las cuantizaciones de este repositorio son cuantizaciones ponderadas con imatrix (metodo i1), generadas con un fichero imatrix proporcionado (Sumeru.imatrix.gguf, 0,1 GB), lo que mejora la calidad respecto a cuantizaciones estaticas del mismo tamano. El repositorio tambien enlaza cuantizaciones estaticas en mradermacher/Sumeru-GGUF.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag conversational).
- Razonamiento cientifico (scientific-reasoning).
- Razonamiento matematico (mathematical-reasoning).
- Programacion cientifica (scientific-coding).
- Procesamiento de vision: la model card indica que es un modelo de vision, aunque los ficheros mmproj estan en el repositorio estatico.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles (en) segun la model card.
- Modo de razonamiento tipo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Resolucion de problemas matematicos: el modelo esta etiquetado como mathematical-reasoning, por lo que se puede usar para resolver ejercicios y demostraciones paso a paso en entornos educativos o de investigacion, ejecutandolo en local con cuantizaciones Q4_K_M (2,9 GB) en una GPU de consumo.
- Asistencia en programacion cientifica: con la etiqueta scientific-coding, puede ayudar a escribir y depurar codigo de analisis de datos, simulaciones o calculo numerico, integrándose en flujos de trabajo de notebooks o scripts.
- Analisis de figuras y graficos cientificos: al ser un modelo de vision (con los ficheros mmproj del repositorio estatico), puede extraer informacion de imagenes como graficas, diagramas o tablas escaneadas en articulos cientificos.
- Prototipado de asistentes de investigacion: su licencia Apache 2.0 permite integrarlo en herramientas internas de revision de literatura o explicacion de conceptos cientificos sin restricciones comerciales.
- Despliegue en entornos con recursos limitados: las cuantizaciones i1-IQ2_XXS (1,8 GB) o i1-Q4_K_S (2,7 GB) permiten ejecutar el modelo en portatiles o GPUs con poca VRAM mediante llama.cpp u Ollama, para pruebas y desarrollo local.
- Generacion de explicaciones tecnicas en ingles: dado que solo soporta ingles, es adecuado para documentacion tecnica, resumenes de papers o respuestas a preguntas cientificas en ese idioma.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye un rango amplio de cuantizaciones (de IQ1_S a Q6_K) y un fichero imatrix, lo que permite a investigadores medir el impacto de la cuantizacion en tareas de razonamiento matematico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~1,6 GB (i1-IQ1_S) y ~3,7 GB (i1-Q6_K) solo para los pesos; hay que sumar el overhead de contexto y, si se usa vision, los ficheros mmproj.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para cuantizaciones Q4_K_M o superiores; para Q6_K se recomienda al menos 6-8 GB. No se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 (8 GB) o superiores, usando cuantizaciones Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers y endpoints (tag endpoints_compatible).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sumeru-i1-GGUF (este) | ~4,3B | no disponible | apache-2.0 | GGUF (i1 imatrix) | Especializado en razonamiento cientifico y matematico; modelo de vision |
| Sumeru-GGUF (estatico) | ~4,3B | no disponible | apache-2.0 | GGUF (estatico) | Mismo modelo base, cuantizaciones estaticas y ficheros mmproj |
| AI4SGI/Sumeru (base) | ~4,3B | no disponible | apache-2.0 | transformers | Modelo original sin cuantizar |

No se dispone de datos de rendimiento comparativo ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se han publicado evaluaciones; como modelo de ~4B especializado, cabe esperar riesgo de alucinacion en dominios fuera de su entrenamiento, aunque no hay datos que lo confirmen.
- Limitaciones de contexto o idioma: solo soporta ingles (en); la longitud de contexto no esta disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar los terminos del modelo base AI4SGI/Sumeru.
- Caveats para produccion: las cuantizaciones de baja precision (IQ1, IQ2, Q2_K) tienen calidad reducida segun las notas de la model card; para produccion se recomienda Q4_K_M o superior. Para vision es necesario descargar los ficheros mmproj desde el repositorio estatico mradermacher/Sumeru-GGUF. El repositorio tiene 0 likes y 6158 descargas, lo que indica una adopcion limitada y poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Sumeru-i1-GGUF
- Modelo base: https://huggingface.co/AI4SGI/Sumeru
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Sumeru-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Sumeru-i1-GGUF
- Paper referenciado: arXiv:2612.22238
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF

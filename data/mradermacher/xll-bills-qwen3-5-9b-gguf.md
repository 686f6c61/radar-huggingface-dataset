# mradermacher/xll-bills-qwen3.5-9b-GGUF

## Resumen

xll-bills-qwen3.5-9b-GGUF es la version cuantizada en formato GGUF de xll-bills-qwen3.5-9b, un modelo de lenguaje de 8.953.803.264 parametros (aproximadamente 9 mil millones) afinado por completo sobre el dataset thurstonpowers/xll-bills-structure-indexed, orientado a facturas y legislacion en ingles (etiquetas bills, legislation y legal-structure). El modelo base es xll-bills-qwen3.5-9b, a su vez derivado de la familia Qwen 3.5, y esta adaptacion corre a cargo de mradermacher, que publica cuantizaciones estaticas en GGUF del modelo original.

La relevancia practica de esta publicacion radica en que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y formatos GGUF de entre 3,9 GB (Q2_K) y 18,0 GB (f16), lo que facilita el despliegue local de tareas de analisis de estructura legislativa sin infraestructura de servidor dedicada. La licencia Apache 2.0 del modelo base es permisiva para uso comercial.

El repositorio no incluye detalles de arquitectura interna, contexto ni datos de entrenamiento del modelo original en la informacion disponible, por lo que varios campos de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformers; familia Qwen 3.5 segun el identificador) |
| Parametros totales | 8.953.803.264 (metadatos Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en transformers |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada; los metadatos de Hub indican unicamente el pipeline transformers y el identificador Qwen 3.5. El modelo original thurstonpowers/xll-bills-qwen3.5-9b ha sido sometido a un ajuste fino completo (tag full-fine-tune) sobre el dataset thurstonpowers/xll-bills-structure-indexed, orientado a estructura de facturas y legislacion en ingles.

La aportacion del repositorio analizado es la conversion y cuantizacion a GGUF mediante el proceso de mradermacher (convert_type hf, output_tensor_quantised 1). Se han publicado cuantizaciones estaticas enumeradas en la tabla anterior; las cuantizaciones con imatrix o ponderadas no estan disponibles a fecha de la informacion, segun la propia model card.

## Capacidades

- Generacion de texto en ingles orientada a contenido legislativo y estructura de facturas o proyectos de ley.
- Analisis y estructura de documentos legales (tag legal-structure).
- Conversacion multi-turno (tag conversational).
- Compatible con endpoints de inferencia (tag endpoints_compatible).
- Capacidades de razonamiento, codigo, matematicas, tool calling, funciones y agentes: no disponibles como capacidades verificadas en la informacion.
- Capacidades multilingues: no disponibles; el modelo declara solo ingles.

## Casos de uso

- Analisis de proyectos de ley: el modelo puede estructurar el contenido de una factura o proyecto legislativo en secciones, articulos y disposiciones, aprovechando el ajuste fino sobre el dataset xll-bills-structure-indexed.
- Indexacion y generacion de metadatos de documentos legales: util para pipelines que extraen estructura jerarquica de textos legislativos antes de almacenarlos en bases documentales.
- Asistencia en revision de borradores legislativos: verificacion de que un texto presenta la estructura esperada (titulo, preambulo, articulado, disposiciones finales) antes de su tramitacion.
- Clasificacion y resumen de facturas en ingles: procesamiento local de documentos legislativos para generar resumenes y etiquetas sin envio a servicios externos.
- Prototipos de investigacion sobre NLP juridico: modelo ligero (menos de 9.000 millones de parametros) ejecutable en GGUF para experimentos academicos sobre estructura legislativa.
- Despliegue local en entornos con requisitos de privacidad: al ser Apache 2.0 y ejecutable en llama.cpp, permite tratar documentos legales sensibles sin salida a la nube.
- Integracion en herramientas de escritorio o servidores modestos: las cuantizaciones Q4_K_S y Q4_K_M (5,5 y 5,7 GB) permiten correr el modelo en una GPU de consumo de 8 GB de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,9 GB (Q2_K) y 18,0 GB (f16) solo en pesos; sumar aproximadamente 1-2 GB para la cache KV y el overhead del runtime segun longitud de contexto.
- Cabe en GPU de consumo: si con cuantizaciones Q2_K a Q5_K_M (3,9 a 6,6 GB) en GPUs de 8 GB de VRAM; Q6_K (7,5 GB) y Q8_0 (9,6 GB) requieren 12 GB o mas; f16 (18,0 GB) requiere 24 GB.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q5/Q6; RTX 4090 (24 GB) para Q8_0 y f16; A100 o H100 para despliegue de servicio concurrente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runtimes compatibles con GGUF; el modelo base en transformers permite vLLM y TGI con pesos sin cuantizar.
- Latencia y throughput estimados: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| xll-bills-qwen3.5-9b-GGUF | 8.953.803.264 | no disponible | apache-2.0 | GGUF | Ajustado a estructura legislativa en ingles |
| thurstonpowers/xll-bills-qwen3.5-9b | no disponible | no disponible | apache-2.0 (segune tag) | transformers | Modelo base sin cuantizar |
| Modelos Qwen 3.5 originales | no disponible | no disponible | no disponible | no disponible | Familia base; sin datos benchmark comparables en la informacion |

No se dispone de modelos alternativos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles (language: en); no se garantiza calidad en castellano ni en otros idiomas.
- Sesgos conocidos: no disponibles en la informacion.
- Riesgo de alucinacion: no cuantificado; como modelo de 9 mil millones afinado, conviene validar las salidas en contextos legales de alta responsabilidad.
- Limitaciones de contexto: la longitud de contexto no esta documentada en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base original y del dataset de entrenamiento.
- Cuantizaciones de baja calidad: Q2_K, Q3_K_S y Q3_K_M degradan notablemente la perplejidad segun las notas del autor; se recomiendan Q4_K_M o superiores.
- No se han publicado cuantizaciones con imatrix o ponderadas por parte de mradermacher; pueden solicitarse mediante una discusion de comunidad.
- El repositorio consume 81,4 GB por almacenar todas las cuantizaciones; auditar el tamano antes de descargas completas.

## Enlaces

- Hugging Face: https://huggingface.co/mradermacher/xll-bills-qwen3.5-9b-GGUF
- Modelo base: https://huggingface.co/thurstonpowers/xll-bills-qwen3.5-9b
- Dataset: https://huggingface.co/datasets/thurstonpowers/xll-bills-structure-indexed
- Pagina de vista general: https://hf.tst.eu/model#xll-bills-qwen3.5-9b-GGUF
- Referencia de uso GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelado: https://huggingface.co/mradermacher/model_requests

# mradermacher/lector-4b-v1-GGUF

## Resumen

Lector-4b-v1 es un modelo de vision-lenguaje de 4.205.751.296 parametros disenado especificamente para OCR y transcripcion diplomatica de documentos historicos en latin. Lo desarrolla julioalonzom, y esta ficha corresponde a la version cuantizada en GGUF publicada por mradermacher, que facilita su despliegue en entornos de inferencia local mediante llama.cpp y herramientas compatibles.

El modelo resuelve un problema muy concreto: la lectura automatica de manuscritos y documentos historicos con escritura diplomatica, una tarea en la que los OCR genericos rinden mal por la variabilidad de tipografias, abreviaturas y estados de conservacion. Al estar especializado en latin y en transcripcion diplomatica, se posiciona como una alternativa ligera (4B parametros) frente a modelos vision-lenguaje generalistas de mayor tamano.

La relevancia actual radica en su licencia Apache 2.0, su disponibilidad en multiples cuantizaciones GGUF (desde Q2_K de 2,0 GB hasta f16 de 8,5 GB) y su compatibilidad con endpoints, lo que permite ejecutarlo en hardware modesto para proyectos de digitalizacion de archivos historicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (no se detalla la arquitectura interna en la informacion disponible) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ademas mmproj-Q8_0 y mmproj-f16 para el componente multimodal |
| Idiomas soportados | latin (etiqueta `la` en la model card); no se detallan otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base esta en formato transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (julioalonzom/lector-4b-v1). Se trata de un modelo de vision-lenguaje, segun las etiquetas de la model card (`vision-language`), con un componente multimodal adicional empaquetado como archivo `mmproj` en las cuantizaciones GGUF. El modelo base esta publicado en la libreria transformers y cuenta con 4.205.751.296 parametros.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card referencia el dataset `julioalonzom/lector-bench`, que presumiblemente se empleo para evaluacion o entrenamiento, pero no se especifica su contenido ni su tamano. Tampoco se documentan innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre documentos historicos.
- Transcripcion diplomatica de manuscritos, es decir, reproduccion fiel del texto tal como aparece en el documento original.
- Procesamiento de imagenes de documentos en latin.
- Capacidad multimodal vision-lenguaje (requiere el archivo `mmproj` correspondiente en las versiones GGUF).
- Generacion de texto conversacional (etiqueta `conversational`).
- Compatibilidad con endpoints de inferencia.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, matematicas ni codigo.

## Casos de uso

- Digitalizacion de archivos historicos: el modelo puede transcribir paginas de manuscritos en latin a texto plano, manteniendo la fidelidad diplomatica necesaria para investigadores que trabajan con fuentes primarias.
- Proyectos de humanidades digitales: integracion en pipelines de procesamiento por lotes para convertir colecciones de imagenes de documentos en corpus textuales consultables, aprovechando su licencia Apache 2.0 y su ligereza (4B parametros).
- Edicion critica de textos: la transcripcion diplomatica permite a filologos obtener una base textual fiel sobre la que aplicar despues normalizaciones y anotaciones.
- Despliegue en entornos con recursos limitados: con cuantizaciones Q4_K_S o Q4_K_M de 2,7-2,8 GB, puede ejecutarse en equipos de investigacion sin GPU de gama alta para procesar documentos de forma local y privada.
- Preservacion y acceso a patrimonio documental: bibliotecas y archivos pueden ofrecer busqueda full-text sobre fondos manuscritos previamente inaccesibles por falta de transcripcion.
- Investigacion linguistica sobre latin: generacion de corpus anotados para estudios de variacion ortografica y paleografica a partir de documentos historicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el dataset `julioalonzom/lector-bench`, pero no incluye metricas ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano de archivo como referencia): Q2_K 2,0 GB; Q3_K_S 2,2 GB; Q3_K_M 2,4 GB; Q3_K_L 2,5 GB; IQ4_XS 2,6 GB; Q4_K_S 2,7 GB; Q4_K_M 2,8 GB; Q5_K_S 3,1 GB; Q5_K_M 3,2 GB; Q6_K 3,6 GB; Q8_0 4,6 GB; f16 8,5 GB. A estos valores hay que sumar el archivo multimodal mmproj (0,5 GB en Q8_0 o 0,8 GB en f16) y el overhead de contexto.
- Cabe en GPU de consumo: con cuantizaciones Q4_K_S o Q4_K_M (2,7-2,8 GB) mas mmproj Q8_0 (0,5 GB) el total ronda los 3,3 GB, por lo que es viable en tarjetas con 6-8 GB de VRAM o superiores.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cualquier GPU con al menos 6 GB de VRAM es suficiente para cuantizaciones bajas, y 8-10 GB para Q6_K/Q8_0.
- Opciones de despliegue: llama.cpp y derivados compatibles con GGUF (Ollama, LM Studio, entre otros); la model card remite a las guias de uso de GGUF de TheBloke. El modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de Lector-4b-v1 ni de modelos comparables especificos de OCR diplomatico en latin en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Lector-4b-v1 (esta ficha) | 4.205.751.296 | no disponible | Apache 2.0 | GGUF, transformers |
| Alternativas OCR vision-lenguaje | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al estar especializado en latin y documentos historicos, su comportamiento fuera de ese dominio no esta caracterizado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad de transcripcion; en tareas OCR, los modelos vision-lenguaje pueden inventar caracteres o palabras en zonas degradadas de la imagen.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible; el unico idioma declarado es latin (`la`), por lo que no hay garantia de rendimiento en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; conviene revisar las obligaciones de la licencia en productos derivados.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K_M se marcan en la model card como de menor calidad; para transcripcion fiel se recomienda Q4_K_M o superior. Los archivos `mmproj` son necesarios para el funcionamiento multimodal y deben descargarse por separado. No hay cuantizaciones ponderadas/imatrix disponibles segun el autor de la cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/lector-4b-v1-GGUF
- Modelo base: https://huggingface.co/julioalonzom/lector-4b-v1
- Dataset de evaluacion: https://huggingface.co/datasets/julioalonzom/lector-bench
- Pagina de descargas del autor de cuantizaciones: https://hf.tst.eu/model#lector-4b-v1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

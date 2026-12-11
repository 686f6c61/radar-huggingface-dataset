# IteraCompute/granite-docling-v2-2b-MXFP4

## Resumen

IteraCompute/granite-docling-v2-2b-MXFP4 es una version cuantizada en formato OCP MXFP4 del modelo multimodal ibm-granite/granite-docling-v2-2b de IBM, publicada por IteraCompute. El modelo base es un sistema de conversion de documentos a DocLang: recibe una imagen de pagina y genera una representacion estructurada del contenido (texto, tablas en formato OTSL, formulas en LaTeX y cajas delimitadoras de 512x512). Esta version reduce el peso de los pesos de 5,00 GiB en BF16 a 3,35 GiB, un 33,1 % menos, manteniendo intactas en BF16 las partes criticas de vision, atencion y cabezas de decodificacion especulativa.

La cuantizacion se aplica exclusivamente a las 72 matrices FFN del backbone de texto (24 capas, proyecciones gate, up y down), usando bloques de 32 elementos con escala E8M0 buscada por error cuadratico medio (SQNR medio de 19,029 dB, minimo de 18,85 dB). El resto de componentes, incluidos el codificador visual de 27 capas (892,9 MiB), los conectores DeepStack, los 24 bloques de self-attention (480,0 MiB), las 3 cabezas MTP (396,1 MiB) y los embeddings y lm_head, permanecen en BF16 nativo.

Es relevante porque permite ejecutar un modelo de parsing de documentos de 2.683.522.544 parametros en GPUs de consumo con 4-8 GB de VRAM (RTX 3060, 4060, 4090, 5070, 5090), en servidores Ampere/Hopper mediante Marlin W4A16 en vLLM (A100, L40S, H100) y en AMD Instinct con ROCm. La licencia Apache 2.0 y el soporte de 12 idiomas lo hacen apto para pipelines de digitalizacion documental en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision encoder + backbone de texto) con cabezas MTP de decodificacion especulativa; cuantizacion MXFP4 en FFN |
| Parametros totales | 2.683.522.544 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 W4A16 (compressed-tensors), bloques de 32 elementos con escala E8M0; resto en BF16 |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), 1 shard, 793 tensores |

## Arquitectura y entrenamiento

El modelo base combina un codificador visual de 27 capas con un backbone de texto tipo Granite de 24 capas. La salida del codificador se inyecta en el backbone mediante conectores DeepStack, y el modelo incorpora tres cabezas MTP (multi-token prediction) para decodificacion especulativa de 3 tokens. La tarea es image-text-to-text: dada una imagen de documento, genera DocLang, un lenguaje intermedio que codifica texto, tablas OTSL, formulas LaTeX y coordenadas de cajas delimitadoras de 512x512.

Esta version de IteraCompute parte del commit fijado 1188de9c73d1944d15bbd03ea8691fffe9d1ac09 del modelo original de IBM y aplica cuantizacion MXFP4 solo a las matrices FFN del backbone de texto. Para cada bloque de 32 elementos se evaluan tres candidatos de exponente E8M0 (floor(log2(amax/6)) con desplazamientos -1, 0 y +1) y se elige el que minimiza el error cuadratico de reconstruccion. El resultado es un SQNR medio de 19,029 dB. No se dispone de informacion sobre los datos de entrenamiento del modelo base en la documentacion proporcionada.

## Capacidades

- Conversion de imagenes de documentos a DocLang estructurado, con texto, tablas y formulas.
- Reconocimiento optico de caracteres (OCR) integrado en el pipeline de parsing.
- Extraccion de tablas en formato OTSL.
- Transcripcion de formulas matematicas en LaTeX.
- Deteccion de layout con cajas delimitadoras normalizadas a 512x512.
- Procesamiento multimodal image-text-to-text (entrada de imagen, salida de texto estructurado).
- Soporte multilingue en 12 idiomas: ingles, chino, japones, coreano, arabe, aleman, espanol, frances, italiano, neerlandes, polaco y portugues.
- Decodificacion especulativa con 3 cabezas MTP para acelerar la generacion.
- Conversacional (tag conversational en el repositorio).

## Casos de uso

- Digitalizacion masiva de archivos PDF escaneados: el modelo convierte cada pagina en DocLang con tablas y formulas preservadas, lo que permite indexar el contenido en buscadores o bases de datos documentales sin perder estructura. Es adecuado por su soporte de tablas OTSL y layout.
- Extraccion de tablas financieras: en informes anuales o estados de resultados, el modelo genera tablas OTSL que se pueden parsear a CSV o DataFrame directamente, evitando post-procesado heuristico.
- Conversion de papers cientificos a Markdown/LaTeX: las formulas se transcriben en LaTeX y el texto se estructura por secciones, lo que facilita la reutilizacion en gestores de referencias o repositorios.
- Procesamiento de facturas y albaranes en entornos con GPUs de consumo: al ocupar 3,35 GiB, se puede desplegar en una RTX 4060 o 3060 dentro de una oficina o en el borde, sin depender de la nube.
- Pipeline de ingestion documental en vLLM: el modelo se sirve con vLLM y Marlin W4A16 en A100, L40S o H100, y se integra en un servicio de extraccion por lotes con throughput alto.
- Analisis de documentos multilingues: con soporte para 12 idiomas, se puede usar en entornos corporativos con documentacion en espanol, frances, aleman, portugues, etc., sin cambiar de modelo.
- Digitalizacion de documentacion tecnica con diagramas y formulas: la deteccion de layout y la transcripcion LaTeX permiten reconstruir manuales y patentes.
- Despliegue en AMD Instinct con ROCm: para organizaciones con infraestructura AMD, esta build es una de las pocas opciones de parsing documental cuantizado compatible con ROCm.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Content 1-NED (modelo base, 20.502 paginas) | 95,8 % |
| SQNR medio FFN (esta build MXFP4) | 19,029 dB |
| SQNR minimo FFN (esta build MXFP4) | 18,85 dB |
| SQNR medio FFN (build NVFP4 hermana) | 20,466 dB |
| Reduccion de VRAM vs BF16 | 33,1 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos de 1-NED corresponden al modelo base segun la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: 3,35 GiB de pesos en MXFP4; con overhead de activaciones y cache KV, se recomienda un minimo de 4-6 GB para lotes pequenos y 8 GB o mas para concurrencia alta.
- GPU de consumo compatibles: RTX 3060, 4060, 4090, 5070 y 5090 (Blackwell, RTX 30/40 con Marlin W4A16).
- GPU de servidor: A100, L40S y H100 mediante vLLM con Marlin W4A16; tambien AMD Instinct con ROCm.
- Cabe en GPU de consumo: si, en RTX 3060/4060 con 8 GB o mas, y en RTX 4090/5090 con margen amplio.
- Opciones de despliegue: vLLM (libreria declarada, con compressed-tensors y Marlin), y Transformers segun la model card; no se mencionan llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion especulativa con 3 cabezas MTP deberia reducir la latencia de generacion respecto a decodificacion autoregresiva estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Peso en disco | Contexto | Licencia | Plataformas |
|---|---|---|---|---|---|
| IteraCompute/granite-docling-v2-2b-MXFP4 | 2.683.522.544 | 3,35 GiB | no disponible | Apache 2.0 | Blackwell, RTX 30/40, Hopper Marlin, ROCm |
| IteraCompute/granite-docling-v2-2b-NVFP4 | 2.683.522.544 | 3,38 GiB | no disponible | Apache 2.0 | Solo NVIDIA Blackwell |
| ibm-granite/granite-docling-v2-2b (BF16) | 2.683.522.544 | 5,00 GiB | no disponible | Apache 2.0 | 8-16 GB+ |

No se dispone de informacion sobre otros modelos de parsing documental comparables (por ejemplo, variantes de OCR o document understanding de otros autores) en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion MXFP4 introduce error de reconstruccion en las FFN del backbone de texto (SQNR medio 19,029 dB), lo que puede degradar ligeramente la fidelidad del DocLang generado frente al modelo BF16, especialmente en tablas densas o formulas complejas.
- El modelo esta especializado en parsing documental; no es un modelo de proposito general y no debe usarse para generacion libre, razonamiento o codigo.
- Riesgo de alucinacion en la transcripcion de texto manuscrito, tablas irregulares o documentos de baja calidad; conviene validar la salida en produccion.
- No se dispone de datos sobre sesgos conocidos del modelo base ni sobre su comportamiento en dominios especificos (medico, legal, financiero).
- La longitud de contexto no esta documentada en la informacion disponible; para documentos de muchas paginas habra que trocear la entrada.
- Aunque la licencia es Apache 2.0, se recomienda revisar los terminos del modelo base de IBM y las dependencias de vLLM/compressed-tensors antes de un despliegue comercial.
- La build esta pensada para vLLM; otros runtimes (llama.cpp, Ollama) no estan documentados y pueden no soportar el formato MXFP4 con escalas E8M0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/granite-docling-v2-2b-MXFP4
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Build hermana NVFP4: https://huggingface.co/IteraCompute/granite-docling-v2-2b-NVFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Toolkit de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Sitio del autor: https://iteracompute.com

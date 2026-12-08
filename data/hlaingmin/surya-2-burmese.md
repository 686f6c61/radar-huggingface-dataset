# hlaingmin/surya-2-burmese

## Resumen

Surya 2 Burmese es un ajuste fino del modelo de OCR Surya OCR 2 de Datalab, especializado en la lectura de texto birmano en libros, escaneos y fotografias de paginas. Lo desarrolla el usuario independiente hlaingmin y se distribuye exclusivamente en formato GGUF de 8 bits (625 MB) para su uso con llama.cpp. No es un lanzamiento oficial de Datalab y la propia model card aclara que Datalab no lo respalda.

El modelo parte de la arquitectura multimodal image-text-to-text de Surya 2 (585.561.408 parametros) y conserva intactos el tokenizer, el prompt, el formato de respuesta y el proyector de vision (mmproj) del modelo original. Solo se han reentrenado los pesos mediante LoRA, incluida la capa de prediccion multi-token (MTP) que permite decodificacion especulativa. El objetivo es reducir los errores de reconocimiento de caracteres en birmano, un idioma con tipografias complejas y multiples variantes de impresion.

Su relevancia es practica: sobre 106 paginas no vistas durante el entrenamiento, reduce los errores de letra un 61 % frente a Surya 2 original (4.456 frente a 11.316 errores acumulados en cinco copias de cada pagina), con mejoras de entre el 51 % y el 67 % segun el tipo de digitalizacion. Ademas, cabe en GPUs de consumo con 6 GB de VRAM y ofrece tiempos de lectura sensiblemente menores gracias a la decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal image-text-to-text basada en Surya OCR 2 (transformer con proyector de vision y capa de prediccion multi-token) |
| Parametros totales | 585.561.408 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF de 8 bits (unico archivo publicado) |
| Idiomas soportados | Birmano (my), ingles (en) |
| Licencia | AI Pubs Open RAIL-M License (Modified) |
| Formato de pesos | GGUF (`surya-2-burmese-1.gguf`, 625 MB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Surya OCR 2 de Datalab: un modelo multimodal que procesa imagenes de paginas mediante un proyector de vision y genera texto estructurado segun el prompt y el formato de respuesta originales. En este ajuste solo cambian los pesos, incluida la capa de prediccion multi-token, que se reentreno para el modelo afinado. El proyector de vision es el de Datalab, sin modificaciones, y debe usarse el archivo `surya-2-mmproj.gguf` del modelo original.

El entrenamiento se realizo con LoRA. La mayor parte de las paginas de entrenamiento se generaron a partir de texto y se compusieron con multiples tipografias birmanas, en versiones limpias, en color, fotografiadas y escaneadas en 1 bit, con el texto escrito exactamente como aparece en cada pagina. El resto son paginas de libros impresos y escaneos corregidos a mano. Una pequena proporcion de paginas en ingles, leidas por el propio Surya 2, preserva la capacidad de lectura en ingles del modelo base. La innovacion tecnica destacable es el uso de la capa MTP para decodificacion especulativa en llama.cpp (`--spec-type draft-mtp`), que reduce el tiempo de lectura de una pagina aproximadamente un tercio en GPUs NVIDIA.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de paginas de libros, escaneos y fotografias.
- Lectura de texto birmano con mayor precision que el modelo base en tipografias multiples y digitalizaciones degradadas.
- Lectura de texto en ingles preservada del modelo original.
- Generacion de texto estructurado segun el formato de respuesta de Surya 2 (tokenizer y prompt sin cambios).
- Procesamiento de paginas completas como entrada image-text-to-text.
- Decodificacion especulativa mediante capa MTP en builds CUDA de llama.cpp.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y uso conversacional.
- No se documentan capacidades de tool calling, agentes, vision general, audio ni modo de razonamiento extendido.

## Casos de uso

- Digitalizacion de libros birmanos: el modelo lee paginas completas de libros impresos y convierte el contenido en texto editable, con una reduccion del 61 % de errores de letra frente a Surya 2 en paginas no vistas.
- Procesamiento de textos Pali en escritura birmana: la evaluacion incluye 70 paginas de textos Pali, un caso frecuente en bibliotecas monasticas y colecciones academicas del sudeste asiatico.
- Archivo de prensa historica escaneada: funciona sobre escaneos en 1 bit y en escala de grises, habituales en hemerotecas digitalizadas, donde reduce errores un 51 % y un 67 % respectivamente.
- Digitalizacion de documentos fotografiados con movil: soporta paginas fotografiadas con una reduccion de errores del 63 %, util para captura en campo sin escaner.
- Construccion de corpus para NLP en birmano: la salida de texto sirve como base para entrenar modelos de lenguaje o sistemas de traduccion en un idioma con pocos recursos.
- Despliegue en hardware modesto: con 6 GB de VRAM y llama.cpp puede ejecutarse en estaciones de trabajo sin GPU dedicada de gama alta; en una RTX 3050 lee 32 paginas en 446 s con drafting.
- Preservacion digital de colecciones bibliotecarias: integrable en pipelines de digitalizacion masiva por su bajo coste de inferencia y su licencia de uso para investigacion.

## Benchmarks y rendimiento

Errores de letra sobre 106 paginas no vistas (36 de libros, 70 de textos Pali), cada pagina leida como cinco copias; no se cuentan espacios ni saltos de linea.

| Copia | Surya 2 | Este modelo | Menos errores |
|---|---:|---:|---:|
| Limpia | 1.838 | 606 | 67 % |
| En color | 1.802 | 603 | 67 % |
| Fotografiada | 1.905 | 713 | 63 % |
| Escaneada en 1 bit | 3.899 | 1.918 | 51 % |
| Escaneada en grises | 1.872 | 616 | 67 % |
| Total | 11.316 | 4.456 | 61 % |

Otros datos publicados:

| Metrica | Surya 2 | Este modelo |
|---|---:|---:|
| Copias no leidas o en bucle (de 106) | 16 | 4 |
| Aciertos en recuento ciego sobre paginas reales discrepantes | 31 | 118 |
| Tiempo de lectura de 32 paginas en RTX 3050, CUDA con drafting | 921 s | 446 s |
| Tiempo de lectura de 32 paginas en RTX 3050, Vulkan | 946 s | 793 s |

La cuantizacion a 8 bits queda dentro del 2 % de errores de letra respecto a los pesos de 16 bits en las paginas de validacion (5 % en cualquier tipo de copia).

## Requisitos de hardware

- VRAM estimada: aproximadamente 6 GB o menos para el GGUF de 8 bits (625 MB de pesos mas el proyector de vision y el contexto).
- GPU recomendadas: NVIDIA RTX 3050 (6 GB) validada por el autor; cualquier GPU NVIDIA con soporte CUDA para aprovechar `--spec-type draft-mtp`.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp b12633 o superior con `llama-server -m surya-2-burmese-1.gguf --mmproj surya-2-mmproj.gguf --jinja`; builds CUDA y Vulkan probados.
- Latencia y throughput: 446 s para 32 paginas en RTX 3050 con drafting CUDA (unos 14 s por pagina); 793 s con Vulkan (unos 25 s por pagina). En builds no CUDA el drafting no aporta mejora.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Surya 2 Burmese (este modelo) | 585 M | no disponible | my, en | AI Pubs Open RAIL-M (Modified) | GGUF 8 bits | Ajuste comunitario centrado en birmano |
| Surya OCR 2 (Datalab) | 585 M | no disponible | en y otros | AI Pubs Open RAIL-M (Modified) | safetensors y otros | Modelo base; 61 % mas errores en birmano segun el autor |
| Tesseract OCR | no disponible | no disponible | mas de 100 | Apache 2.0 | motor propio | OCR clasico, sin capacidades multimodales; precision inferior en tipografias birmanas complejas segun la evaluacion del autor |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de otros ajustes finos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- No es un lanzamiento oficial de Datalab y Datalab no lo respalda.
- Solo se publica en GGUF de 8 bits; no hay pesos en safetensors ni otras cuantizaciones.
- La licencia AI Pubs Open RAIL-M (Modified) restringe el uso comercial: no pueden usarlo, salvo para uso personal o investigacion, organizaciones con mas de 5 millones de USD de ingresos brutos o financiacion en el ano anterior, ni quienes ofrezcan un producto o servicio que compita con Datalab. Las restricciones de uso (Attachment A) se aplican tambien a la salida del modelo.
- El modelo solo cubre birmano e ingles; no se documenta soporte para otros idiomas.
- La longitud de contexto no esta especificada en la informacion disponible.
- Riesgo de alucinacion y de omision de texto: en la evaluacion, Surya 2 dejo 16 copias sin leer o en bucle y este modelo 4, lo que indica que el fallo persiste aunque en menor medida.
- El rendimiento depende del tipo de digitalizacion: la mejora es menor en escaneos en 1 bit (51 %) que en copias limpias o en color (67 %).
- Requiere llama.cpp b12633 o superior por la capa de prediccion multi-token.
- El drafting solo aporta mejoras en builds CUDA de NVIDIA; en otros builds no reduce el tiempo.
- No se documentan sesgos especificos ni evaluaciones de robustez mas alla de las paginas de validacion descritas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hlaingmin/surya-2-burmese
- Modelo base Surya OCR 2: https://huggingface.co/datalab-to/surya-ocr-2
- Datalab: https://www.datalab.to/
- Licencia del modelo: https://huggingface.co/hlaingmin/surya-2-burmese/blob/main/LICENSE

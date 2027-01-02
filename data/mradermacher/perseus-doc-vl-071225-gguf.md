# mradermacher/Perseus-Doc-vl-071225-GGUF

## Resumen

Perseus-Doc-vl-071225-GGUF es la distribucion en formato GGUF, generada por mradermacher, del modelo vision-lenguaje Perseus-Doc-VL-0712 de prithivMLmods. El modelo base esta especializado en comprension de documentos: reconocimiento optico de caracteres (OCR), reconocimiento inteligente de caracteres (ICR), generacion de descripciones de imagenes y razonamiento visual sobre documentos. Con 7.615.616.512 parametros de pesos completos (aproximadamente 7,6 miles de millones), se situa en la categoria de VLMs de escala 7B-8B ejecutables en hardware de consumo.

La relevancia de esta publicacion radica en que permite ejecutar localmente un modelo especializado en documentos mediante llama.cpp y derivados, sin necesidad de GPU de gran formato, gracias al rango de cuantizaciones disponibles desde Q2_K (3,1 GB) hasta f16 (15,3 GB), ademas de archivos mmproj separados para el codificador visual. El modelo base fue entrenado con datasets propios de prithivMLmods orientados a PDF, OCR y analisis documental, y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial.

El repositorio tiene un tamano de 70,4 GB porque agrupa todas las variantes de cuantizacion en un unico espacio, y ha acumulado 5464 descargas desde su creacion el 13 de julio de 2025. Los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (VLM) basada en transformer, con codificador visual y modelo de lenguaje; arquitectura interna concreta no disponible |
| Parametros totales | 7.615.616.512 (aproximadamente 7,6B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16; versiones i1 (imatrix) en repositorio separado |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (multiparte con mmproj separado para el componente multimodal) |

## Arquitectura y entrenamiento

El modelo es un VLM de tipo image-to-text: combina un codificador visual con un modelo de lenguaje para procesar imagenes de documentos y generar texto. La informacion disponible no detalla la arquitectura interna exacta (tipo de vision encoder, atencion, posicionamiento), por lo que este dato se marca como no disponible. El pipeline declarado en Hugging Face es image-to-text y las etiquetas incluyen image-captioning, optical-character-recognition, intelligent-character-recognition, visual-understanding y vlm.

Los datasets de entrenamiento declarados por el autor del modelo base son prithivMLmods/OpenDoc-Pdf-Preview, prithivMLmods/Corvus-OCR-Caption-Mix, prithivMLmods/Openpdf-Analysis-Recognition y prithivMLmods/Opendoc2-Analysis-Recognition, todos orientados a documentos PDF, OCR y captioning. No se dispone de datos sobre numero de tokens de entrenamiento, composicion exacta, ni sobre si se aplicaron tecnicas de RLHF o DPO. La etiqueta trl sugiere entrenamiento con la libreria TRL, pero no se detalla la metodologia.

Esta distribucion concreta no aporta entrenamiento propio: es una conversion a GGUF del modelo prithivMLmods/Perseus-Doc-VL-0712 realizada por mradermacher con quantize_version 2 y salida en tensor quantised. Ademas del repositorio con cuantizaciones estaticas, existe un repositorio i1 con cuantizaciones ponderadas/imatrix de mayor calidad.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos.
- Reconocimiento inteligente de caracteres (ICR), orientado a texto manuscrito o no estandar.
- Generacion de descripciones (captioning) de imagenes y documentos.
- Comprension visual de documentos (visual understanding): analisis de contenido visual y textual combinado.
- Generacion de texto conversacional a partir de entrada imagen-texto (etiqueta conversational).
- Soporte en ingles y chino.
- Integracion con pipelines de transformers y text-generation-inference.
- Capacidades de tool calling, agentes, modo thinking o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Digitalizacion de archivos PDF y escaneos: el modelo convierte imagenes de paginas en texto estructurado mediante OCR, util para digitalizar expedientes y facturas en flujos locales sin enviar datos a la nube.
- Extraccion de datos de documentos en remoto o entornos con privacidad estricta: al ejecutarse en GGUF con llama.cpp sobre hardware modesto (a partir de 4-6 GB de VRAM con cuantizaciones Q4), puede desplegarse en equipos sin conexion.
- Procesamiento de manuscritos mediante ICR: util en formularios cumplimentados a mano, actas o notas donde el OCR clasico falla.
- Generacion de descripciones para catalogos y bibliotecas digitales: el modo captioning permite indexar imagenes y portadas de documentos de forma automatica.
- Analisis de documentos financieros y administrativos: el modelo fue entrenado con datasets de analisis de PDF y documentos (Openpdf-Analysis-Recognition, Opendoc2-Analysis-Recognition), adecuado para extraer resumenes y campos clave.
- Asistente conversacional bilingue ingles-chino sobre documentos: la etiqueta conversational y el soporte de ambos idiomas permiten dialogos multi-turno sobre el contenido de un documento en esos idiomas.
- Integracion en pipelines de extraccion documental con transformers o TGI: la libreria declarada y la compatibilidad con text-generation-inference facilitan su inclusion en servicios backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (sumando el mmproj, que ocupa 1,0 GB en Q8_0 o 1,5 GB en f16):
  - Q2_K: 3,1 GB de pesos + mmproj; cabe en GPU con 6 GB.
  - Q3_K_S / Q3_K_M / Q3_K_L: 3,6-4,2 GB; cabe en 8 GB.
  - IQ4_XS / Q4_K_S / Q4_K_M: 4,4-4,8 GB; recomendadas para 8-12 GB de VRAM.
  - Q5_K_S / Q5_K_M: 5,4-5,5 GB; requiere 10-12 GB.
  - Q6_K: 6,4 GB; requiere 12 GB.
  - Q8_0: 8,2 GB; requiere 12-16 GB.
  - f16: 15,3 GB; requiere 24 GB o mas (A100 40 GB, H100, RTX 4090 24 GB).
- GPUs recomendadas: RTX 3060 12 GB o RTX 4090 para cuantizaciones Q4-Q8; A100/H100 para f16 o inferencia de alta concurrencia.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060 Ti 16 GB, RTX 4080, RTX 4090 y similares, segun la cuantizacion elegida (Q4_K_M es la opcion "fast, recommended" segun la model card).
- Opciones de despliegue: llama.cpp y derivados compatibles con GGUF; Ollama, LM Studio y servidores basados en llama.cpp; el modelo base tambien es compatible con transformers y text-generation-inference.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa se marca como no disponible. Como referencia estructural, se puede contrastar con otros VLM de escala 7B en formato GGUF publicados por el mismo cuantizador, pero sin cifras de rendimiento verificables.

| Aspecto | Perseus-Doc-VL-0712 (GGUF) | Alternativas VLM 7B en GGUF |
|---|---|---|
| Parametros | 7,6B | No disponible |
| Contexto | No disponible | No disponible |
| Idiomas | en, zh | No disponible |
| Licencia | Apache 2.0 | No disponible |
| Formato | GGUF + mmproj | GGUF + mmproj (habitual) |
| Rendimiento | No disponible | No disponible |

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino: no hay soporte declarado para castellano ni otros idiomas, lo que puede degradar el OCR y la generacion en documentos en espanol.
- Riesgo de alucinacion en OCR y captioning: al tratarse de un modelo generativo, puede producir texto inexistente en el documento; conviene validar en tareas criticas.
- La informacion sobre contexto maximo, arquitectura interna y datos de entrenamiento no esta disponible, lo que dificulta estimar su comportamiento en documentos de muchas paginas.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar significativamente la precision en OCR; la propia model card advierte de "lower quality" en Q3_K_M.
- Los archivos mmproj son imprescindibles para el componente visual; usar solo el GGUF del lenguaje desactivara las capacidades de imagen.
- La version f16 (15,3 GB) se etiqueta como "overkill"; Q8_0 se indica como "fast, best quality".
- Licencia Apache 2.0: permisiva para uso comercial, sin restricciones declaradas adicionales, pero el autor no ofrece garantias sobre exactitud.
- El modelo base proviene de un autor individual (prithivMLmods) sin documentacion extensa sobre evaluacion; falta de benchmarks publicados.
- El repositorio ocupa 70,4 GB por incluir todas las variantes; descargar selectivamente el archivo deseado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Perseus-Doc-vl-071225-GGUF
- Repositorio i1 (imatrix): https://huggingface.co/mradermacher/Perseus-Doc-vl-071225-i1-GGUF
- Modelo base: https://huggingface.co/prithivMLmods/Perseus-Doc-VL-0712
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Perseus-Doc-vl-071225-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Datasets: https://huggingface.co/datasets/prithivMLmods/OpenDoc-Pdf-Preview, https://huggingface.co/datasets/prithivMLmods/Corvus-OCR-Caption-Mix, https://huggingface.co/datasets/prithivMLmods/Openpdf-Analysis-Recognition, https://huggingface.co/datasets/prithivMLmods/Opendoc2-Analysis-Recognition
- Guia de uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

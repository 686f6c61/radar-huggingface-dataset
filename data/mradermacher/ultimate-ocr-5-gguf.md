# mradermacher/Ultimate-OCR-5-GGUF

## Resumen

Ultimate-OCR-5-GGUF es la distribucion en formato GGUF del modelo Ultimate-OCR-5, un modelo especializado en reconocimiento optico de caracteres (OCR) y lectura de escritura manuscrita. La cuantizacion la realiza mradermacher, un conocido publicador de versiones GGUF de modelos open source, a partir de los pesos originales de Lucasgitguy-co/Ultimate-OCR-5. El modelo esta etiquetado como basado en la familia Qwen3.5, lo que sugiere que emplea una arquitectura transformer multimodal con un proyector visual (mmproj) para procesar imagenes.

El modelo resuelve el problema de extraer texto de imagenes, documentos escaneados y manuscritos, una tarea con alta demanda en digitalizacion de archivos, automatizacion de procesos documentales y accesibilidad. Con 752 millones de parametros totales, es un modelo compacto que puede ejecutarse en hardware de consumo, lo que lo hace atractivo para despliegues en local o en el borde.

La relevancia de esta ficha radica en que ofrece una via practica para usar el modelo mediante llama.cpp y derivados (Ollama, LM Studio), con cuantizaciones que van desde Q2_K (0,5 GB) hasta f16 (1,6 GB), facilitando su integracion en pipelines de OCR sin depender de servicios en la nube. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (etiquetado como qwen3.5) con proyector visual (mmproj) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Ultimate-OCR-5 se etiqueta con la familia qwen3.5, lo que indica una arquitectura transformer con atencion estandar y un modulo de proyeccion visual (mmproj) que conecta un codificador de imagenes con el modelo de lenguaje. Esta estructura es tipica de los modelos vision-language (VLM) orientados a tareas de lectura de documentos. El repositorio GGUF incluye archivos mmproj separados (Q8_0 y f16) que son necesarios para procesar las imagenes de entrada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card del repositorio GGUF es una plantilla generica de mradermacher y no incluye detalles del entrenamiento del modelo original. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes y documentos escaneados.
- Lectura de escritura manuscrita (tag handwriting).
- Procesamiento multimodal: acepta imagenes junto con instrucciones de texto.
- Conversacion multi-turno (tag conversational), lo que permite refinar la extraccion mediante dialogos.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su integracion en APIs.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los tags del modelo.
- Modo thinking, vision adicional o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de archivos historicos: el modelo puede procesar imagenes de documentos manuscritos y extraer el texto para su indexacion y busqueda, aprovechando su capacidad especifica de handwriting.
- Automatizacion de facturas y recibos: se puede integrar en un pipeline que reciba imagenes de documentos financieros y devuelva el texto estructurado, reduciendo la entrada manual de datos.
- Accesibilidad para personas con discapacidad visual: el modelo puede describir o leer en voz alta el contenido de imagenes y documentos capturados con la camara de un movil.
- Procesamiento de formularios escaneados: extraccion de campos de texto de formularios en papel para su volcado a sistemas de gestion documental.
- Digitalizacion de apuntes y notas manuscritas: conversion de cuadernos y notas a texto editable para estudiantes e investigadores.
- Moderacion de contenido basado en imagen: deteccion de texto en imagenes subidas por usuarios para aplicar filtros o clasificacion automatica.
- Despliegue en el borde: gracias a su tamano compacto (0,5-1,6 GB en GGUF), puede ejecutarse en dispositivos con recursos limitados o en entornos sin conexion, como sucursales bancarias o puntos de atencion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB con Q2_K, 0,6 GB con Q4_K_M, 0,9 GB con Q8_0 y 1,6 GB con f16, mas el proyector visual (0,2-0,3 GB adicionales).
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM (GTX 1050 Ti, RTX 3050, RTX 4060, etc.). Para mayor throughput, una RTX 4090 o A100 no aportan ventajas significativas dado el tamano del modelo.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF que soporte mmproj para entrada multimodal. vLLM y TGI no soportan GGUF de forma nativa para este caso.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ultimate-OCR-5-GGUF | 752 M | no disponible | Apache 2.0 | GGUF | OCR y handwriting, solo ingles |
| Modelos OCR especializados (p. ej. TrOCR) | variable (300-600 M) | no disponible | variable | safetensors/ONNX | Enfocados en OCR, sin capacidad conversacional |
| VLMs generalistas pequenos (p. ej. Qwen2-VL-2B) | ~2 B | 32k (segun version) | Apache 2.0 | safetensors/GGUF | Mas grandes, multilingues, no especializados en OCR |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse presumiblemente con datos en ingles, puede tener peor rendimiento con otros idiomas o alfabetos.
- Riesgo de alucinacion: como todo modelo generativo, puede producir texto que no aparece en la imagen, especialmente en documentos con baja calidad o ruido.
- Limitaciones de contexto o idioma: el modelo esta etiquetado unicamente para ingles; el contexto maximo no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base original.
- Caveats para produccion: las cuantizaciones Q2_K y Q3 pueden degradar la precision del OCR; se recomienda Q4_K_M o superior para tareas criticas. Es necesario incluir el archivo mmproj para el procesamiento de imagenes. El modelo tiene 0 descargas y 1 like en el momento de la ficha, por lo que su validacion comunitaria es practicamente nula.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Ultimate-OCR-5-GGUF
- Modelo base: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-5
- Pagina de descargas del autor: https://hf.tst.eu/model#Ultimate-OCR-5-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

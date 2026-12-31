# mradermacher/Hexa-1-VL-3B-Arabic-GGUF

## Resumen
Hexa-1-VL-3B-Arabic-GGUF es la version cuantizada en formato GGUF del modelo multimodal Hexa-1-VL-3B-Arabic, desarrollado originalmente por HexaAiCompany y adaptado para inferencia eficiente por mradermacher. Se trata de un modelo de vision-lenguaje (VL) de aproximadamente 3.000 millones de parametros, especializado en arabe y orientado a tareas de OCR y comprension de documentos en ese idioma. La cuantizacion GGUF permite ejecutarlo en hardware de consumo mediante llama.cpp y herramientas compatibles, algo inviable con los pesos originales en precision completa.

El modelo se construye sobre un backbone de la familia Qwen (la licencia declarada es qwen-research), afinado con tecnicas LoRA sobre conjuntos de datos arabes como toloka/JEEM y gagan3012/NewArOCRDatasetv3. Su relevancia actual radica en cubrir un nicho poco atendido: OCR y comprension visual en arabe con un modelo pequeno, desplegable localmente y con cuantizaciones desde 1,4 GB (Q2_K) hasta 6,3 GB (f16), lo que facilita su uso en entornos con recursos limitados o requisitos de privacidad.

La ficha describe la version GGUF publicada por mradermacher; los detalles de arquitectura interna, datos de entrenamiento y benchmarks del modelo base no estan disponibles en la informacion proporcionada y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (VL) basada en transformer; backbone de la familia Qwen segun la licencia declarada (qwen-research); detalles internos no disponibles |
| Parametros totales | Aproximadamente 3B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; proyector multimodal mmproj en Q8_0 y f16 |
| Idiomas soportados | Arabe (ar) |
| Licencia | qwen-research (declarada como "other" con enlace a LICENSE) |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento
El modelo base Hexa-1-VL-3B-Arabic es un modelo de vision-lenguaje de aproximadamente 3.000 millones de parametros, construido sobre un backbone de la familia Qwen (la licencia declarada, qwen-research, asi lo indica). La adaptacion al arabe y a tareas de OCR se realizo mediante LoRA, segun las etiquetas de la model card, sobre los conjuntos de datos toloka/JEEM y gagan3012/NewArOCRDatasetv3. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

La version publicada por mradermacher es una cuantizacion estatica del modelo base en formato GGUF, con un proyector multimodal (mmproj) separado necesario para el procesamiento de imagenes. Las cuantizaciones ponderadas o con imatrix no estaban disponibles en el momento de la publicacion segun la model card. El repositorio ocupa 30,1 GB en total, aunque cada archivo individual es mucho menor (desde 1,4 GB para Q2_K hasta 6,3 GB para f16).

## Capacidades
- Comprension de imagenes y documentos en arabe (vision-lenguaje).
- OCR en arabe: extraccion de texto a partir de imagenes de documentos, segun los datasets de entrenamiento (JEEM, NewArOCRDatasetv3) y las etiquetas del modelo.
- Generacion de texto conversacional en arabe (etiqueta "conversational").
- Procesamiento multimodal mediante el proyector mmproj incluido en el repositorio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al arabe segun la model card.
- Capacidades especiales (modo thinking, audio, etc.): no disponible en la informacion proporcionada.

## Casos de uso
- Digitalizacion de documentos arabes: el modelo puede extraer texto de imagenes de documentos en arabe gracias a su entrenamiento en OCR, lo que permite construir pipelines de digitalizacion de archivos historicos o administrativos en ese idioma.
- Procesamiento de formularios y facturas en arabe: al combinar vision y generacion de texto, puede leer campos de formularios escaneados y devolver la informacion estructurada en texto, reduciendo el trabajo manual en entornos administrativos.
- Atencion al cliente en arabe con soporte visual: un asistente puede recibir capturas o fotos enviadas por el usuario (por ejemplo, de un recibo o un documento) y responder en arabe, aprovechando la etiqueta conversacional del modelo.
- Extraccion de informacion de imagenes para busqueda o indexacion: el modelo puede generar descripciones o transcripciones de imagenes en arabe que luego se indexan en un motor de busqueda, habilitando busqueda sobre contenido visual.
- Despliegue local con privacidad de datos: gracias a las cuantizaciones GGUF (desde 1,4 GB), el modelo puede ejecutarse en equipos sin GPU dedicada o con GPU de consumo, lo que resulta adecuado para organizaciones que no pueden enviar documentos sensibles a servicios en la nube.
- Prototipado rapido de aplicaciones de vision en arabe: investigadores y desarrolladores pueden evaluar el modelo en llama.cpp u Ollama con un coste de hardware minimo antes de comprometerse con infraestructura mayor.
- Educacion y accesibilidad: puede emplearse para transcribir material visual en arabe (apuntes, pizarras, libros escaneados) y facilitar su acceso a estudiantes o personas con discapacidad visual.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (segun el tamano de los archivos GGUF publicados): aproximadamente 1,4 GB para Q2_K, 1,9-2,0 GB para Q4_K_S/Q4_K_M, 2,6 GB para Q6_K, 3,4 GB para Q8_0 y 6,3 GB para f16, a lo que hay que sumar el proyector multimodal (0,9 GB en Q8_0 o 1,4 GB en f16) y la memoria adicional para el contexto y las imagenes.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM puede ejecutar las cuantizaciones Q4_K_M o Q5_K_M; para f16 se recomienda una GPU con 8 GB o mas. No se dispone de datos especificos sobre A100, H100 o RTX 4090 en la informacion proporcionada.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores con las cuantizaciones Q4_K_M o Q5_K_M; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama y otras herramientas compatibles con GGUF; la etiqueta "endpoints_compatible" sugiere compatibilidad con endpoints tipo OpenAI, aunque no se detalla en la informacion disponible. vLLM y TGI no estan confirmados para esta version GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada que permitan una comparativa rigurosa. Como referencia estructural, el modelo comparte familia (Qwen) con otros modelos de vision-lenguaje de tamano similar, pero no se han encontrado cifras verificables para comparar parametros, contexto, rendimiento o licencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hexa-1-VL-3B-Arabic-GGUF | ~3B | No disponible | No disponible | qwen-research | GGUF en Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no se han documentado sesgos especificos en la informacion disponible; al estar entrenado principalmente con datos en arabe, su comportamiento fuera de ese idioma es incierto.
- Riesgo de alucinacion: como todo modelo generativo, puede producir texto plausible pero incorrecto, especialmente en OCR de imagenes de baja calidad o documentos con tipografias poco comunes; se recomienda validacion humana en aplicaciones criticas.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el soporte multilingue se limita al arabe segun la model card, por lo que no debe esperarse un rendimiento fiable en otros idiomas.
- Restricciones de licencia: la licencia declarada es qwen-research, que tipicamente restringe el uso comercial; es imprescindible revisar el archivo LICENSE del modelo base antes de cualquier despliegue en produccion.
- Caveats para produccion: las cuantizaciones de baja precision (Q2_K, Q3_K) pueden degradar notablemente la calidad del OCR y la comprension visual; se recomienda Q4_K_M o superior para tareas sensibles. El recuento de parametros no esta verificado y el modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria. La ausencia de benchmarks publicados impide garantizar su rendimiento frente a alternativas.

## Enlaces
- Repositorio GGUF: https://huggingface.co/mradermacher/Hexa-1-VL-3B-Arabic-GGUF
- Modelo base: https://huggingface.co/HexaAiCompany/Hexa-1-VL-3B-Arabic
- Pagina de descargas y vision general: https://hf.tst.eu/model#Hexa-1-VL-3B-Arabic-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Dataset toloka/JEEM: https://huggingface.co/datasets/toloka/JEEM
- Dataset gagan3012/NewArOCRDatasetv3: https://huggingface.co/datasets/gagan3012/NewArOCRDatasetv3

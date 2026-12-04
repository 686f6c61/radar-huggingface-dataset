# mradermacher/gemma-4-12b-it-Doktor-QAT-GGUF

## Resumen

Gemma-4-12b-it-Doktor-QAT-GGUF es una distribucion en formato GGUF del modelo kayrab/gemma-4-12b-it-Doktor-QAT, un ajuste fino de la familia Gemma 4 orientado a dominio medico y en turco. El modelo original parte de una base Gemma 4 de 12B parametros (11.907.350.576 parametros segun los safetensors del repo) afinada por el autor kayrab sobre el dataset kayrab/patient-doctor-qa-tr-297929, un conjunto de pares pregunta-respuesta paciente-medico en turco. La variante QAT del nombre indica que el ajuste se realizo con quantisation-aware training, lo que suele preservar mejor la calidad tras la cuantizacion.

Esta publicacion concreta la firma mradermacher, un conocido cuantizador de la comunidad de Hugging Face que distribuye versiones estaticas en GGUF para su uso con llama.cpp y derivados. El repo incluye cuantizaciones desde Q2_K (4,9 GB) hasta Q4_K_M (7,5 GB), ademas de dos ficheros mmproj (f16 y Q8_0) que actuan como suplemento multimodal, lo que sugiere que el modelo base conserva cierta capacidad de vision heredada de Gemma.

La relevancia de esta ficha es doble: por un lado documenta un modelo de dominio especifico (medicina, turco) que no suele aparecer en los catalogos generalistas; por otro, ilustra el flujo habitual de la comunidad open source: un ajuste fino publicado en safetensors y una redistribucion cuantizada en GGUF para inferencia local. La licencia MIT facilita su uso comercial, aunque las limitaciones de dominio y de idioma son notables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4), no se detalla la configuracion exacta |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M; mmproj en f16 y Q8_0 |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de la familia Gemma 4 con 12B parametros, segun se deduce del nombre y del recuento de parametros real (11.907.350.576). No se dispone de la configuracion detallada de capas, dimensiones ocultas, numero de cabezas de atencion ni longitud de contexto en la informacion proporcionada. La nomenclatura "it" indica que parte de una version instruction-tuned de Gemma, y "QAT" que el ajuste fino se realizo con quantisation-aware training, una tecnica que simula la cuantizacion durante el entrenamiento para reducir la perdida de calidad al convertir a formatos de baja precision.

El entrenamiento especifico se realizo sobre el dataset kayrab/patient-doctor-qa-tr-297929, un conjunto de pares pregunta-respuesta en turco del ambito paciente-medico. No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO adicionales. La etiqueta "unsloth" en el repo sugiere que el ajuste fino se hizo con la libreria Unsloth, habitual para entrenamiento eficiente de modelos abiertos. La presencia de ficheros mmproj en la distribucion GGUF indica que el modelo conserva un proyector multimodal, probablemente heredado de la base Gemma, aunque no se detalla su funcionamiento ni el rango de modalidades soportadas.

## Capacidades

- Generacion de texto y respuesta a preguntas en turco, con enfasis en el dominio medico y en el formato paciente-medico.
- Conversacion multi-turno (el tag "conversational" aparece en los metadatos del repo).
- Question answering sobre consultas de salud, sintomas, tratamientos y terminologia medica en turco.
- Posible capacidad multimodal heredada de Gemma, evidenciada por los ficheros mmproj incluidos, aunque no se documenta que modalidades ni con que calidad.
- No se documenta soporte explicito de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidad multilingue limitada al turco segun los metadatos; no se garantiza un rendimiento aceptable en otros idiomas.
- No se documenta modo de razonamiento extendido (thinking mode) ni etiquetas think.

## Casos de uso

- Triaje conversacional en turco: el modelo puede gestionar dialogos multi-turno con pacientes que describen sintomas, gracias a su ajuste sobre pares paciente-medico, y derivar a un profesional cuando la consulta lo requiera.
- Educacion sanitaria para pacientes turcoparlantes: responder dudas frecuentes sobre enfermedades cronicas, medicacion o preparacion de pruebas, con un tono adaptado al paciente.
- Asistencia a profesionales sanitarios en turco: resumir o reformular explicaciones medicas en lenguaje comprensible para el paciente, como apoyo a la comunicacion clinica.
- Despliegue local en entornos con requisitos de privacidad: al distribuirse en GGUF y caber en GPUs de consumo con cuantizaciones Q4, permite ejecutar el modelo en equipos de clinicas o consultas sin enviar datos a la nube.
- Prototipado rapido de asistentes medicos en turco: la licencia MIT y la disponibilidad de cuantizaciones ligeras facilitan integrar el modelo en demos y pruebas de concepto con llama.cpp u Ollama.
- Investigacion en NLP medico turco: sirve como baseline ajustado para experimentos de question answering clinico y para comparar tecnicas de QAT frente a cuantizacion post-entrenamiento.
- Generacion de material divulgativo sanitario en turco: borradores de FAQ, articulos o guiones para campañas de salud publica, siempre con revision profesional posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con Q2_K, 6-7 GB con Q3_K_M, 7-8 GB con Q4_K_S y Q4_K_M (los tamanos de fichero son 4,9 GB, 6,2 GB, 7,1 GB y 7,5 GB respectivamente, mas overhead de contexto y KV cache).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090 para cuantizaciones Q4; A100 o H100 no son necesarias para este tamano, pero permiten mayor throughput y contextos mas largos.
- Cabe en GPU de consumo: si, en la mayoria de GPUs con 8 GB o mas usando Q4_K_S o Q4_K_M; con Q2_K o Q3_K_S cabe en GPUs de 6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; los ficheros mmproj requieren runtimes que soporten el proyector multimodal (por ejemplo, llama.cpp con soporte multimodal).
- Latencia y throughput estimados: no disponible; dependen en gran medida del hardware, la cuantizacion y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| gemma-4-12b-it-Doktor-QAT-GGUF (este) | 11,9B | no disponible | turco | MIT | GGUF | Ajuste medico en turco con QAT |
| kayrab/gemma-4-12b-it-Doktor-QAT | 11,9B | no disponible | turco | MIT | safetensors | Modelo base del que deriva esta distribucion |
| Gemma 4 12B IT (base) | ~12B | no disponible | multilingue | terminos Gemma | safetensors, GGUF | Modelo generalista sin ajuste medico |
| Modelos medicos en turco de la comunidad | no disponible | no disponible | turco | variable | variable | No se dispone de comparativas publicadas en la informacion proporcionada |

La comparativa se limita a los modelos directamente relacionados porque no se han identificado en la informacion disponible alternativas medicas en turco con datos publicos comparables.

## Limitaciones y advertencias

- El modelo esta ajustado exclusivamente en turco; su rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Es un modelo de dominio medico: puede generar informacion clinica incorrecta o desactualizada y no debe usarse como sustituto del criterio de un profesional sanitario.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en preguntas medicas especificas, dosis o diagnosticos.
- No se documentan evaluaciones de sesgo, toxicidad ni seguridad clinica; se desconoce el comportamiento en poblaciones o condiciones no representadas en el dataset de ajuste.
- El dataset de entrenamiento (kayrab/patient-doctor-qa-tr-297929) no esta descrito en detalle en la informacion disponible, por lo que se desconoce su procedencia, calidad y posibles sesgos.
- La licencia MIT permite uso comercial, pero el modelo base Gemma puede estar sujeto a los terminos de uso de Google; conviene verificar la compatibilidad antes de un despliegue en produccion.
- La longitud de contexto no esta documentada; no se debe asumir un contexto largo sin verificarlo en el modelo base.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion por parte de la comunidad.
- Las cuantizaciones Q2_K y Q3_K_M pueden degradar notablemente la calidad; para uso real se recomienda Q4_K_S o Q4_K_M.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/gemma-4-12b-it-Doktor-QAT-GGUF
- Modelo base: https://huggingface.co/kayrab/gemma-4-12b-it-Doktor-QAT
- Dataset de ajuste: https://huggingface.co/datasets/kayrab/patient-doctor-qa-tr-297929
- Pagina de conveniencia del cuantizador: https://hf.tst.eu/model#gemma-4-12b-it-Doktor-QAT-GGUF
- README de referencia para GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Web de nethype GmbH: https://www.nethype.de/

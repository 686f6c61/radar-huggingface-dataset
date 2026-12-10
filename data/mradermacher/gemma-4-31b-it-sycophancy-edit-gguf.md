# mradermacher/gemma-4-31B-it-sycophancy-edit-GGUF

## Resumen

El modelo `mradermacher/gemma-4-31B-it-sycophancy-edit-GGUF` es una distribucion de pesos en formato GGUF del modelo base `DennisDD/gemma-4-31B-it-sycophancy-edit`, un ajuste del modelo Gemma 4 de 31 mil millones de parametros (30.697.345.596 parametros reales segun safetensors) desarrollado por Google DeepMind y modificado por el usuario DennisDD. La modificacion aplica tecnicas de edicion de pesos orientadas a reducir la sicofancia (sycophancy), es decir, la tendencia del modelo a adular al usuario o a cambiar de opinion para complacerle en lugar de mantener una respuesta correcta. Las etiquetas del repositorio incluyen "abliteration", "heretic" y "weight-editing", lo que indica que se han aplicado metodos de edicion directa sobre los pesos en lugar de un reentrenamiento completo.

El trabajo de cuantizacion lo ha realizado mradermacher, un conocido distribuidor de cuantizaciones GGUF para llama.cpp y ecosistemas compatibles. El repositorio ofrece multiples niveles de cuantizacion (desde Q2_K hasta Q8_0, ademas de IQ4_XS) y suplementos multimodales (mmproj) en f16 y Q8_0, lo que sugiere que el modelo base conserva capacidades de vision. El tamano total del repositorio es de 64,3 GB, coherente con la suma de todas las variantes de cuantizacion.

La relevancia de este modelo radica en su enfoque: en lugar de ofrecer un modelo generico, propone una version "corregida" de Gemma 4 orientada a reducir sesgos de adulacion, un problema bien documentado en modelos alineados con RLHF. La licencia declarada es Apache 2.0, aunque la model card enlaza a la licencia especifica de Gemma 4 de Google, lo que introduce cierta ambiguedad juridica que conviene revisar antes de un uso comercial. El modelo esta etiquetado unicamente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la de Gemma 4; detalles especificos no disponibles) |
| Parametros totales | 30.697.345.596 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS; mmproj en f16 y Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 de 31B en su variante instruct (`-it`), sobre el que se ha aplicado una edicion de pesos para reducir la sicofancia. Las etiquetas del repositorio indican el uso de "abliteration" (una tecnica de edicion de pesos que proyecta fuera del espacio de activaciones las direcciones asociadas a un comportamiento no deseado) y "heretic", una herramienta de edicion de pesos que optimiza las modificaciones minimizando la perdida de capacidades generales. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO adicionales tras la edicion.

La cuantizacion la ha realizado mradermacher con su pipeline habitual (quantize_version 2, output_tensor_quantised 1, convert_type hf). La model card indica que las cuantizaciones ponderadas o con imatrix no estan disponibles por el momento, solo las estaticas. Se incluyen suplementos multimodales (mmproj) en f16 y Q8_0, lo que confirma que el modelo base conserva la torre de vision de Gemma 4, aunque no se detalla su arquitectura interna.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Gemma 4 instruct.
- Razonamiento y respuesta a instrucciones, con el sesgo de sicofancia reducido mediante edicion de pesos.
- Capacidades multimodales (vision) segun la presencia de los ficheros mmproj en el repositorio.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible (Gemma 4 lo soporta de forma nativa, pero no se verifica en esta edicion).
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta `language: en`.
- Capacidad especial: reduccion de sicofancia como objetivo principal de la edicion.

## Casos de uso

- Evaluacion de robustez frente a la adulacion: el modelo sirve para estudiar como la edicion de pesos afecta a la tendencia a cambiar de opinion bajo presion del usuario, comparando respuestas con el Gemma 4 original en tareas de debate o correccion de errores.
- Despliegue en local con llama.cpp u Ollama: las cuantizaciones Q4_K_S (17,9 GB) y Q2_K (12,0 GB) permiten ejecutar un modelo de 31B en hardware de consumo de gama alta, algo inviable con los pesos en f16.
- Asistentes de analisis critico: en escenarios donde el usuario necesita una segunda opinion sin que el modelo ceda ante argumentos persuasivos, como revision de codigo o auditoria de documentos.
- Investigacion sobre alineacion y edicion de pesos: el repositorio documenta tecnicas de abliteration y heretic, util para reproducir o comparar metodologias de modificacion de comportamiento.
- Prototipado de pipelines multimodales: los ficheros mmproj permiten probar tareas de vision-lenguaje sobre el modelo cuantizado, aunque con la advertencia de que la calidad tras la edicion no esta documentada.
- Educacion y tutoria: un modelo menos propenso a la adulacion puede ser preferible en contextos formativos donde el estudiante necesita correcciones honestas en lugar de validacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12,0 GB con Q2_K, 17,9 GB con Q4_K_S, y hasta ~64 GB con f16 (estimacion basada en los tamanos de fichero publicados).
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_S con margen limitado; A100 40/80 GB o H100 para cuantizaciones altas y contexto largo; multiples GPU para f16.
- Cabe en GPU de consumo: si, con Q2_K y Q4_K_S en tarjetas de 16-24 GB; las cuantizaciones Q5-Q8 requieren 24 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python o text-generation-webui). vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-4-31B-it-sycophancy-edit-GGUF (este) | 30,7B | no disponible | apache-2.0 | GGUF | Edicion anti-sicofancia, solo ingles |
| DennisDD/gemma-4-31B-it-sycophancy-edit | 30,7B | no disponible | apache-2.0 | safetensors | Modelo base sin cuantizar |
| Gemma 4 31B IT (original) | ~31B | no disponible | licencia Gemma 4 | safetensors/GGUF | Referencia sin edicion de pesos |
| Otras cuantizaciones GGUF de Gemma 4 31B | ~31B | no disponible | licencia Gemma 4 | GGUF | Sin edicion anti-sicofancia |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion de pesos puede degradar capacidades generales (razonamiento, codigo, matematicas) de forma no cuantificada; no hay benchmarks que lo verifiquen.
- La reduccion de sicofancia no garantiza la eliminacion del sesgo; puede manifestarse en otras formas o idiomas.
- Riesgo de alucinacion inherente a los modelos de lenguaje, sin datos especificos sobre esta edicion.
- Soporte unicamente en ingles segun la etiqueta del repositorio; el rendimiento en castellano no esta documentado.
- Ambiguedad de licencia: se declara apache-2.0 pero se enlaza a la licencia de Gemma 4, que impone restricciones de uso comercial y de redistribucion; conviene verificar los terminos aplicables antes de produccion.
- Las cuantizaciones de baja precision (Q2_K) degradan la calidad de forma notable; se recomienda Q4_K_S o superior para uso real.
- No hay cuantizaciones con imatrix disponibles, lo que limita la calidad de las variantes pequenas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria de su comportamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/gemma-4-31B-it-sycophancy-edit-GGUF
- Modelo base: https://huggingface.co/DennisDD/gemma-4-31B-it-sycophancy-edit
- Pagina de descargas del autor: https://hf.tst.eu/model#gemma-4-31B-it-sycophancy-edit-GGUF
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/

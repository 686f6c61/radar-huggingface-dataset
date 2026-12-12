# mradermacher/Ling-3.2-air-Uncensored-GGUF

## Resumen

Ling-3.2-air-Uncensored-GGUF es una cuantizacion estatica en formato GGUF del modelo hletrd/Ling-3.2-air-Uncensored, publicada por el usuario mradermacher. Se trata de una variante "abliterated" y "uncensored" de un modelo de arquitectura MoE (mixture of experts) con aproximadamente 127.500 millones de parametros totales, segun los datos de safetensors del repositorio. El trabajo de mradermacher consiste en convertir los pesos originales a formato GGUF y generar distintas cuantizaciones para facilitar la inferencia local con llama.cpp y herramientas compatibles.

El modelo base pertenece a la familia Ling, orientada a tareas conversacionales y de generacion de texto en ingles. La version "uncensored"/"abliterated" implica que se han eliminado o atenuado los mecanismos de rechazo y alineacion del modelo original, lo que permite respuestas sin las restricciones habituales de seguridad. Esto lo hace relevante para investigadores que estudian el comportamiento de modelos sin alineacion, pero tambien conlleva riesgos importantes para uso en produccion.

La licencia declarada es MIT, lo que facilita el uso comercial segun los terminos del repositorio, aunque la naturaleza "uncensored" del modelo exige evaluacion cuidadosa antes de cualquier despliegue. El repositorio ocupa 73,9 GB e incluye cuantizaciones que van desde Q2_K hasta Q8_0, ademas de ficheros mmproj para funcionalidad multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer |
| Parametros totales | 127.486.405.600 (~127,5 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones), safetensors (modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE), segun las etiquetas del repositorio. Los datos de safetensors indican 127.486.405.600 parametros totales. No se dispone de informacion sobre el numero de parametros activos por token, el numero de expertos, la longitud de contexto nativa ni la composicion del dataset de entrenamiento en la informacion proporcionada.

La variante es "abliterated", una tecnica que modifica los pesos del modelo para eliminar la direccion de rechazo aprendida durante el alineamiento, y "uncensored", lo que implica la ausencia de filtros de seguridad en las respuestas. No se especifican detalles sobre el proceso de abliteracion, los datos de RLHF/DPO originales ni las innovaciones tecnicas del entrenamiento. El trabajo de mradermacher se limita a la cuantizacion estatica de los pesos, sin reentrenamiento adicional.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y respuesta a instrucciones sin restricciones de contenido (variante uncensored).
- Soporte multimodal segun los ficheros mmproj incluidos (Q8_0 y f16), lo que sugiere capacidad de procesamiento de imagenes, aunque no se detalla en la model card.
- Compatibilidad con vLLM y SGLang segun las etiquetas del repositorio.
- No se confirma soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma.
- No se menciona modo thinking ni otras capacidades especiales.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un MoE sin mecanismos de rechazo, comparando respuestas con la version alineada original para analizar sesgos y riesgos.
- Generacion de texto creativo sin restricciones: util para escritura de ficcion, guiones o contenido donde las politicas de seguridad del modelo base limitarian la salida, siempre con revision humana posterior.
- Evaluacion de cuantizaciones GGUF: sirve como banco de pruebas para medir la degradacion de calidad entre Q2_K y Q8_0 en un modelo de ~127,5 mil millones de parametros con arquitectura MoE.
- Despliegue local con llama.cpp: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en estaciones de trabajo con suficiente VRAM o RAM, sin depender de APIs externas.
- Analisis de robustez de filtros: investigadores pueden usar la variante uncensored para generar casos adversarios y probar clasificadores de seguridad o sistemas de moderacion.
- Experimentacion multimodal: los ficheros mmproj permiten probar entrada de imagenes en pipelines locales, aunque la documentacion sobre esta capacidad es escasa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un modelo de ~127,5 mil millones de parametros en Q4_K_M requiere del orden de 70-80 GB de memoria, y en Q8_0 supera los 130 GB; estas cifras son estimaciones basadas en el tamano del repositorio y no en datos publicados por el autor.
- GPU recomendadas: no disponible. Por tamano, serian necesarias configuraciones multi-GPU (varias A100, H100 o similares) para cuantizaciones altas.
- Cabe en GPU de consumo: las cuantizaciones mas bajas (Q2_K, IQ4_XS) podrian no caber en una sola GPU de consumo de 24 GB; se requeriria offloading a RAM o configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, vLLM y SGLang segun las etiquetas del repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ling-3.2-air-Uncensored-GGUF | ~127,5 mil millones | no disponible | MIT | GGUF | Variante uncensored, cuantizada por mradermacher |
| Qwen3-30B-A3B-abliterated-GGUF | no disponible | no disponible | no disponible | GGUF | Alternativa abliterated de menor tamano, tambien de mradermacher |
| Modelo base hletrd/Ling-3.2-air-Uncensored | ~127,5 mil millones | no disponible | MIT | safetensors | Version sin cuantizar del mismo modelo |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": no aplica filtros de seguridad, por lo que puede generar contenido danino, ilegal o sesgado sin restricciones.
- Riesgo elevado de alucinacion, agravado por la ausencia de alineacion.
- Idiomas limitados al ingles; no se garantiza calidad en castellano u otros idiomas.
- Longitud de contexto no documentada, lo que dificulta planificar casos de uso con contextos largos.
- Ausencia de benchmarks publicados: no hay evidencia cuantitativa de calidad frente al modelo base.
- La licencia MIT se declara en el repositorio, pero la naturaleza del contenido generado puede incumplir normativas locales; se recomienda revision legal antes de uso comercial.
- No apto para produccion sin moderacion externa y evaluacion de riesgos.
- Los ficheros mmproj sugieren capacidad multimodal, pero no hay documentacion que la confirme ni la detalle.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Ling-3.2-air-Uncensored-GGUF
- Modelo base: https://huggingface.co/hletrd/Ling-3.2-air-Uncensored
- Pagina de descargas del autor: https://hf.tst.eu/model#Ling-3.2-air-Uncensored-GGUF
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Perfil GitHub de mradermacher: https://github.com/mradermacher
- README de referencia para GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

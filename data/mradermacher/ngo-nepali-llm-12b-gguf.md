# mradermacher/ngo-nepali-llm-12b-GGUF

## Resumen

ngo-nepali-llm-12b-GGUF es la version cuantizada en formato GGUF del modelo nepalgetonline/ngo-nepali-llm-12b, un modelo de lenguaje de aproximadamente 11.900 millones de parametros especializado en nepalí y en sus variantes escritas (devanagari, nepalí romanizado y "nenglish", mezcla de nepalí e ingles). El trabajo de cuantizacion lo firma mradermacher, un conocido publicador de versiones GGUF de modelos open source, mientras que el modelo base original proviene de nepalgetonline.

El modelo parte de una arquitectura de la familia Gemma (la model card lo etiqueta como "gemma4") y ha sido afinado mediante LoRA sobre el modelo base, incorporando datasets como CohereLabs/aya_dataset y ai4bharat/Aksharantar. Su proposito es cubrir las necesidades de generacion de texto conversacional y de negocio en nepalí, un idioma con escasa representacion en los grandes modelos multilingues genericos, ofreciendo ademas soporte de ingles.

Esta version GGUF es relevante porque permite ejecutar un modelo de casi 12.000 millones de parametros en hardware de consumo mediante llama.cpp y herramientas compatibles (Ollama, LM Studio, etc.), con cuantizaciones que van desde Q2_K hasta Q8_0. La licencia Apache 2.0 facilita su adopcion en entornos comerciales y de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Gemma (etiquetado "gemma4" en la model card) |
| Parametros totales | 11.907.350.576 (11,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, ademas de mmproj-f16 y mmproj-Q8_0 (multi-modal) |
| Idiomas soportados | nepalí (devanagari y romanizado), nenglish, ingles (ne, en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Gemma con 11,9 mil millones de parametros. Segun las etiquetas de la model card, se ha afinado mediante LoRA (adaptadores de bajo rango) sobre el modelo base nepalgetonline/ngo-nepali-llm-12b, lo que sugiere un ajuste fino orientado a dominios especificos del nepalí en lugar de un preentrenamiento desde cero.

Los datos de entrenamiento declarados incluyen CohereLabs/aya_dataset, un corpus multilingue de instrucciones, y ai4bharat/Aksharantar, un gran dataset de transliteracion para lenguas indias. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La presencia de archivos mmproj (multi-modal supplement) indica que el modelo base incorpora capacidad de vision, aunque la model card no detalla la arquitectura del codificador visual.

## Capacidades

- Generacion de texto conversacional en nepalí (devanagari y romanizado) e ingles.
- Manejo de "nenglish", la mezcla code-switching de nepalí e ingles habitual en contextos urbanos y de negocio nepaleses.
- Capacidad multi-modal (vision) segun la presencia de archivos mmproj en el repositorio.
- Soporte de transliteracion y procesamiento de texto en escritura devanagari, gracias al entrenamiento con Aksharantar.
- Orientacion a contextos de negocio ("business-nepali" en las etiquetas).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en nepalí: el modelo puede gestionar conversaciones multi-turno en nepalí y nenglish, adecuado para empresas que operan en Nepal y necesitan atender a usuarios que alternan idiomas. La cuantizacion Q4_K_M permite desplegarlo en servidores modestos.
- Traduccion y transliteracion nepalí-ingles: util para digitalizar documentos en devanagari o convertir nepalí romanizado a devanagari, aprovechando el entrenamiento con Aksharantar.
- Generacion de contenido de negocio en nepalí: redaccion de correos, comunicados y documentacion interna para pymes nepalesas, un nicho poco cubierto por modelos genericos.
- Procesamiento de documentos con OCR asistido: combinando la capacidad multi-modal (mmproj) con la generacion de texto, puede extraer y resumir contenido de imagenes de documentos en nepalí.
- Chatbot educativo o de informacion publica: para ONGs y administraciones que necesitan ofrecer informacion en nepalí a poblaciones con acceso limitado a herramientas en su idioma.
- Investigacion linguistica: analisis y generacion de texto en variantes del nepalí (romanizado, nenglish) para estudios de NLP de bajos recursos.
- Despliegue en local para privacidad: al ejecutarse con llama.cpp u Ollama en hardware de consumo, permite procesar datos sensibles sin enviarlos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano del archivo GGUF):
  - Q2_K: ~4,9 GB
  - Q3_K_S: ~5,6 GB; Q3_K_M: ~6,2 GB; Q3_K_L: ~6,7 GB
  - Q4_K_S: ~7,1 GB; Q4_K_M: ~7,5 GB (recomendado por el autor)
  - Q5_K_S: ~8,4 GB; Q5_K_M: ~8,6 GB
  - Q6_K: ~9,9 GB
  - Q8_0: ~12,8 GB
- GPU recomendadas: para Q4_K_M basta una GPU con 8 GB de VRAM (RTX 3060 Ti, RTX 4060); para Q6_K o Q8_0 se recomienda 12-16 GB (RTX 4070 Ti, RTX 4080, RTX 4090). En entornos de servidor, A100 o H100 permiten mayor throughput y contexto.
- Cabe en GPU de consumo: si, practicamente todas las cuantizaciones Q4 y Q5 caben en GPUs de 8-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF. La model card indica "endpoints_compatible".
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables directos en la informacion proporcionada. Como referencia cualitativa, se trata de un modelo especializado en nepalí de ~12 B parametros, categoria en la que existen pocas alternativas publicas; los modelos multilingues genericos (por ejemplo, de la familia Gemma o Llama) cubren el nepalí de forma limitada pero no estan especializados. No se aportan cifras comparativas.

## Limitaciones y advertencias

- Modelo especializado en un nicho linguistico: su rendimiento en otros idiomas distintos del nepalí e ingles no esta garantizado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual.
- No se documenta la longitud de contexto, lo que dificulta planificar casos de uso con documentos largos.
- Sesgos: no se dispone de informacion sobre sesgos conocidos ni sobre el proceso de alineacion.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original (nepalgetonline/ngo-nepali-llm-12b) y de los datasets empleados (aya_dataset, Aksharantar), que pueden tener sus propias restricciones.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) degradan notablemente la calidad; el autor recomienda Q4_K_M o superiores.
- No hay garantias de soporte ni mantenimiento del repositorio (0 descargas, 1 like en el momento de la consulta).

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ngo-nepali-llm-12b-GGUF
- Modelo base: https://huggingface.co/nepalgetonline/ngo-nepali-llm-12b
- Pagina de descargas del autor: https://hf.tst.eu/model#ngo-nepali-llm-12b-GGUF
- Dataset aya_dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset Aksharantar: https://huggingface.co/datasets/ai4bharat/Aksharantar
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests

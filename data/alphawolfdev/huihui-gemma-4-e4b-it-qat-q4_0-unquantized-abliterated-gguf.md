# alphawolfdev/Huihui-gemma-4-E4B-it-qat-q4_0-unquantized-abliterated-GGUF

## Resumen

Huihui-gemma-4-E4B-it-qat-q4_0-unquantized-abliterated-GGUF es una version "abliterada" (sin filtros de rechazo) del modelo google/gemma-4-E4B-it-qat-q4_0-unquantized, publicada por el usuario alphawolfdev y atribuida en la model card al proyecto huihui-ai. La abliteracion se ha aplicado mediante la tecnica de eliminacion de direcciones de rechazo con transformers (remove-refusals-with-transformers), un enfoque de prueba de concepto que no emplea TransformerLens. El resultado es un modelo conversacional multimodal (pipeline any-to-any) distribuido en formato GGUF, pensado para ejecutarse con llama.cpp u Ollama.

El modelo base pertenece a la familia Gemma 4 en su variante E4B, con cuantizacion consciente de cuantizacion (QAT) a q4_0 y posterior "descuantizacion" declarada en el nombre. Los metadatos del Hub indican 7.463.013.674 parametros totales y un tamano de repositorio de 21,4 GB, coherente con la publicacion de multiples ficheros GGUF y un modelo borrador MTP en bf16. La licencia declarada es Apache 2.0, aunque la model card enlaza a la licencia especifica de Gemma 4 de Google, lo que introduce una discrepancia relevante para uso comercial.

Su relevancia actual radica en que ofrece una alternativa sin filtros de seguridad sobre un modelo Gemma 4 de ultima generacion, con soporte de contexto muy largo (la linea de comandos de ejemplo usa -c 262144) y decodificacion especulativa mediante un modelo draft MTP. Es, sin embargo, un artefacto experimental con cero descargas y cero likes en el momento de la consulta, y sin resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (pipeline any-to-any); detalles internos no disponibles |
| Parametros totales | 7.463.013.674 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 262.144 tokens en el ejemplo de llama.cpp (-c 262144) |
| Tipos de cuantizacion | GGUF (se cita Q4_K en el ejemplo); el nombre indica origen QAT q4_0 y "unquantized" |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (la model card enlaza tambien a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (transformers como libreria declarada) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Gemma 4 E4B en la documentacion proporcionada. Por el nombre y el pipeline declarado (any-to-any), se trata de un modelo multimodal de la familia Gemma 4, con una variante E4B entrenada con cuantizacion consciente (QAT) a q4_0. El artefacto publicado ha sido modificado mediante abliteracion: se identifican y eliminan las direcciones de activacion asociadas al rechazo de peticiones, de modo que el modelo deja de negarse a responder ante determinadas solicitudes. La implementacion citada (remove-refusals-with-transformers) es una prueba de concepto "cruda" que no utiliza TransformerLens.

El repositorio incluye, segun el ejemplo de uso, un modelo borrador MTP en bf16 (mtp-ggml-model-bf16.gguf) para decodificacion especulativa con llama.cpp (--spec-type draft-mtp, --spec-draft-n-max 4). No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO en el modelo base. Tampoco se documenta el procedimiento exacto de abliteracion aplicado (capas, direcciones, hiperparametros).

## Capacidades

- Generacion de texto conversacional multi-turno (tag conversational).
- Capacidad multimodal any-to-any declarada en el pipeline, aunque no se detallan las modalidades concretas soportadas.
- Razonamiento y generacion de codigo: no disponible como capacidad verificada en la informacion.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Contexto largo: el ejemplo de llama.cpp configura 262.144 tokens de ventana.
- Decodificacion especulativa mediante modelo draft MTP incluido en el repositorio.
- Comportamiento sin filtros de rechazo (abliterated/uncensored), lo que amplia el rango de respuestas pero elimina salvaguardas.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar como la abliteracion afecta a la tasa de rechazos, la calidad de las respuestas y la tendencia a generar contenido sensible, comparandolo con el modelo base Gemma 4 E4B en entornos controlados.
- Evaluacion de tecnicas de abliteracion: sirve como caso practico para reproducir y medir el metodo remove-refusals-with-transformers sobre un modelo Gemma 4 con QAT, analizando que capas y direcciones se ven afectadas.
- Procesamiento de documentos largos en local: con una ventana de hasta 262.144 tokens y formato GGUF, puede usarse para resumir o consultar corpus extensos en una maquina con GPU de consumo, siempre que el caso de uso no requiera filtros de seguridad.
- Pruebas de decodificacion especulativa: el repositorio incluye un draft MTP en bf16, lo que lo convierte en un banco de pruebas para medir aceleraciones de llama.cpp con --spec-type draft-mtp frente a decodificacion estandar.
- Desarrollo de prototipos conversacionales sin restricciones editoriales: en entornos de investigacion o creacion de contenido donde se necesita explorar respuestas que un modelo alineado rechazaria, con revision humana obligatoria de las salidas.
- Despliegue local con Ollama o llama.cpp: la model card proporciona comandos directos (ollama run huihui_ai/gemma-4-abliterated:E4B-qat y llama-cli con -ngl 99), lo que facilita integraciones rapidas en estaciones de trabajo.
- Analisis de sesgos y comportamiento en dominios sensibles: util para auditar que tipo de contenido genera un modelo sin filtros antes de decidir si se puede exponer a usuarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 7,46 mil millones de parametros, una cuantizacion Q4_K ronda los 4-5 GB de pesos; el contexto de 262.144 tokens anade una KV cache considerable que puede superar ampliamente el tamano de los pesos si se usa la ventana completa.
- El repositorio ocupa 21,4 GB, lo que sugiere la presencia de multiples cuantizaciones y del modelo draft MTP en bf16.
- GPU recomendadas: no disponible en la informacion; por tamano, cabria en GPU de consumo con 8-12 GB de VRAM para contextos moderados (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPU de datacenter (A100, H100) para contextos muy largos.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas para cuantizaciones Q4 y contextos cortos; no hay datos oficiales confirmados.
- Opciones de despliegue: llama.cpp (compilado con GGML_CUDA), Ollama (huihui_ai/gemma-4-abliterated:E4B-qat) y transformers como libreria declarada. No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponible. El ejemplo usa -ngl 99 (todas las capas en GPU) y decodificacion especulativa con draft MTP de hasta 4 tokens, lo que sugiere intencion de reducir latencia, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Huihui-gemma-4-E4B-it-qat-q4_0-unquantized-abliterated-GGUF | 7,46 B | Hasta 262.144 tokens (ejemplo) | apache-2.0 (con enlace a licencia Gemma 4) | Version abliterada, GGUF, sin benchmarks |
| google/gemma-4-E4B-it-qat-q4_0-unquantized | No disponible | No disponible | Licencia Gemma 4 | Modelo base oficial, con filtros de seguridad |
| huihui_ai/gemma-4-abliterated:E4B-qat (Ollama) | No disponible | No disponible | No disponible | Misma familia abliterada distribuida via Ollama |

No se dispone de datos de rendimiento ni de contexto de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Filtrado de seguridad reducido: la abliteracion elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido sensible, controvertido o inapropiado.
- No apto para todas las audiencias: la model card advierte explicitamente contra su uso en entornos publicos, con menores o en aplicaciones que requieran alta seguridad.
- Responsabilidad legal y etica: el usuario debe asegurarse de cumplir la legislacion local; el autor declina responsabilidad sobre las consecuencias del uso.
- Uso recomendado solo en investigacion, pruebas o entornos controlados, evitando produccion o aplicaciones comerciales de cara al publico.
- Se recomienda monitorizacion en tiempo real y revision manual de las salidas.
- Sin garantias de seguridad por defecto: el modelo no ha pasado optimizacion de seguridad rigurosa.
- Discrepancia de licencia: el Hub declara apache-2.0, pero la model card enlaza a la licencia de Gemma 4 de Google; conviene verificar las condiciones reales antes de cualquier uso comercial.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas soportados no declarados, lo que impide garantizar calidad multilingue.
- Artefacto experimental con 0 descargas y 0 likes en el momento de la consulta; la implementacion de abliteracion se describe como prueba de concepto "cruda".
- El contexto maximo de 262.144 tokens exige memoria KV muy elevada; en GPU de consumo habra que reducirlo drasticamente.
- No hay benchmarks publicados que permitan estimar la degradacion de calidad introducida por la abliteracion.

## Enlaces

- Hugging Face: https://huggingface.co/alphawolfdev/Huihui-gemma-4-E4B-it-qat-q4_0-unquantized-abliterated-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio de abliteracion: https://github.com/Sumandora/remove-refusals-with-transformers
- Ollama: https://github.com/ollama/ollama/releases/
- Modelo en Ollama: https://ollama.com/huihui_ai/gemma-4-abliterated:E4B-qat
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Releases de llama.cpp: https://github.com/ggml-org/llama.cpp/releases/
- Ko-fi del autor: https://ko-fi.com/huihuiai

# mradermacher/Mellum2.1-12B-A2.5B-Thinking-v0.2.0-GGUF

## Resumen

Mellum2.1-12B-A2.5B-Thinking-v0.2.0-GGUF es la distribucion en formato GGUF del modelo satyrn-ai/Mellum2.1-12B-A2.5B-Thinking-v0.2.0, publicada por el cuantizador mradermacher. El nombre indica una arquitectura de mezcla de expertos (MoE) con aproximadamente 12.150 millones de parametros totales y unos 2.500 millones de parametros activos por token, ademas de un modo de razonamiento explicito (thinking). El modelo base lo desarrolla satyrn-ai y se distribuye bajo licencia Apache 2.0.

Esta publicacion concreta no aporta informacion tecnica adicional sobre el modelo original: la model card se limita a describir el proceso de cuantizacion estatica y a listar los ficheros GGUF disponibles. Los datos sobre arquitectura interna, datos de entrenamiento, longitud de contexto, benchmark o capacidades multilingues no estan disponibles en la informacion proporcionada y deben consultarse en el repositorio del modelo base.

Su relevancia practica radica en que permite ejecutar un modelo MoE de 12B con activacion de 2,5B en hardware de consumo mediante llama.cpp u Ollama, con cuantizaciones que van desde 5,1 GB (Q2_K) hasta 13,0 GB (Q8_0). La existencia de un modo thinking y la etiqueta "mellum" sugieren un enfasis en razonamiento y generacion de codigo, aunque esto no se confirma en la documentacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), inferida del nombre; detalles no disponibles |
| Parametros totales | 12.149.923.072 (12,15 B) |
| Parametros activos | aproximadamente 2,5 B (segun el nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); variantes imatrix en repo aparte |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base en safetensors) |

## Arquitectura y entrenamiento

La informacion proporcionada no incluye detalles sobre la arquitectura interna del modelo base mas alla de lo que sugiere su nombre: un transformer con mezcla de expertos de 12,15 B de parametros totales y aproximadamente 2,5 B activos. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal.

Respecto al proceso de cuantizacion, la model card de mradermacher indica que se trata de cuantizaciones estaticas (quantize_version 2, output_tensor_quantised 1, convert_type hf) generadas con herramientas del ecosistema unsloth/llama.cpp. Se ofrece ademas un repositorio separado con cuantizaciones ponderadas por imatrix (sufijo i1-GGUF), que suelen preservar mejor la calidad en tamanos bajos.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" del repositorio.
- Modo de razonamiento explicito (thinking), indicado en el nombre del modelo; la model card no detalla el formato de las etiquetas think.
- Capacidad de codigo presumible por la etiqueta "mellum", no confirmada en la documentacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles ("en").
- Vision, audio u otras modalidades: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado local de asistentes conversacionales: con la cuantizacion Q4_K_M (8,2 GB) el modelo cabe en una GPU de consumo de 12 GB o en 16 GB de RAM unificada, permitiendo iterar sobre prompts y flujos conversacionales sin coste de API.
- Razonamiento asistido en estaciones de trabajo: el modo thinking permite generar cadenas de razonamiento antes de la respuesta final, util para tareas de analisis o depuracion donde interesa inspeccionar el proceso, siempre que se valide el formato de etiquetas think del modelo base.
- Despliegue en entornos con recursos limitados: al activar solo unos 2,5 B de parametros por token, un MoE de este tamano ofrece un coste de inferencia inferior al de un modelo denso de 12 B, lo que lo hace adecuado para servicios con presupuesto de GPU ajustado.
- Evaluacion comparativa de cuantizaciones: la disponibilidad de once variantes (de Q2_K a Q8_0) y de un repo imatrix permite medir el impacto de la cuantizacion en la calidad de salida para una tarea concreta antes de fijar una version en produccion.
- Integracion en pipelines de CI/CD para revision de codigo o generacion de documentacion tecnica en ingles: la licencia Apache 2.0 elimina fricciones legales para uso comercial interno, aunque la calidad en codigo no esta documentada.
- Educacion e investigacion sobre modelos MoE: sirve como banco de pruebas para estudiar el comportamiento de la activacion dispersa y del modo thinking en un modelo de 12 B ejecutable en una sola maquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): 5,1 GB con Q2_K; 6,8 GB con IQ4_XS; 8,2 GB con Q4_K_M; 13,0 GB con Q8_0. Hay que sumar el espacio para la cache KV, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: RTX 3060 de 12 GB o superior para Q4_K_M; RTX 4090 o A100 para Q8_0 con contexto largo; H100 no es necesaria para este tamano.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB con cuantizaciones Q3 o IQ4_XS y en tarjetas de 12 GB con Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el repo declara compatibilidad con text-generation-inference y endpoints_compatible, aunque el formato nativo es GGUF.
- Latencia y throughput estimados: no disponibles. Al ser MoE con aproximadamente 2,5 B activos, el throughput por token deberia ser superior al de un denso de 12 B, pero no hay mediciones publicadas en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones del modelo base que permitan una comparacion rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano no esta documentado y probablemente sea limitado.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad del modelo base.
- Riesgo de alucinacion inherente a los modelos generativos; el modo thinking no garantiza correccion factual.
- La longitud de contexto no esta disponible, lo que impide planificar aplicaciones con ventanas largas.
- Las cuantizaciones Q2_K y Q3_K_M degradan la calidad de forma notable; para produccion se recomienda Q4_K_M o superior, o las variantes imatrix.
- Aunque la licencia es Apache 2.0, conviene verificar la model card del modelo base por si hubiera condiciones adicionales no reflejadas en esta publicacion.
- El repositorio tiene 87,6 GB por la suma de todas las cuantizaciones; descargar solo el fichero necesario.
- El modelo base es una version v0.2.0, lo que sugiere inmadurez y posibles cambios en versiones posteriores.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Mellum2.1-12B-A2.5B-Thinking-v0.2.0-GGUF
- Modelo base: https://huggingface.co/satyrn-ai/Mellum2.1-12B-A2.5B-Thinking-v0.2.0
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Mellum2.1-12B-A2.5B-Thinking-v0.2.0-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Mellum2.1-12B-A2.5B-Thinking-v0.2.0-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests

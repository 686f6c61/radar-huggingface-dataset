# mradermacher/basqui-4b-v1-GGUF

## Resumen

basqui-4b-v1 es un modelo de lenguaje de 4.022.468.096 parametros (aproximadamente 4B) desarrollado originalmente por el usuario benjaminsinzore y publicado en Hugging Face bajo licencia Apache 2.0. La version aqui descrita es una cuantizacion GGUF realizada por mradermacher, un conocido creador de cuantizaciones para el ecosistema llama.cpp. El modelo base esta etiquetado como derivado de la familia Qwen3, segun los tags de la model card, y esta orientado a generacion de texto conversacional en ingles.

La relevancia de esta ficha reside en que se trata de una cuantizacion estatica de un modelo de 4B parametros, lo que lo situa en el rango de modelos ligeros desplegables en hardware de consumo. El repositorio incluye 12 variantes de cuantizacion que abarcan desde Q2_K (1,8 GB) hasta f16 (8,2 GB), lo que permite ajustar el equilibrio entre calidad y requisitos de memoria. El modelo esta pensado para inferencia local mediante llama.cpp y herramientas compatibles.

No se dispone de informacion detallada sobre el entrenamiento, la arquitectura interna ni los datos de preentrenamiento del modelo base, ya que la model card del repositorio cuantizado se limita a describir el proceso de cuantizacion. Toda la informacion tecnica adicional debe consultarse en el repositorio del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3, segun tags de la model card) |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |
| Tamano del repo | 36,4 GB |
| Cuantizador | mradermacher |
| Modelo base | benjaminsinzore/basqui-4b-v1 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de la etiqueta "qwen3" presente en los tags de la model card, lo que sugiere que basqui-4b-v1 deriva de la familia Qwen3 de Alibaba. No se especifican el numero de capas, la dimension del modelo, el tipo de atencion ni si incorpora mecanismos como attention linear o decodificacion especulativa. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado.

Respecto al proceso de cuantizacion, la model card indica que se trata de cuantizaciones estaticas (quantize_version 2, output_tensor_quantised 1, convert_type hf) generadas con llama.cpp. El autor senala que las cuantizaciones ponderadas con imatrix no estaban disponibles en el momento de la publicacion y que podrian no planificarse. No se han publicado detalles sobre el proceso de entrenamiento del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta "conversational" del repositorio.
- Compatibilidad con text-generation-inference y transformers, segun los tags del repositorio.
- Inferencia local mediante llama.cpp y herramientas compatibles con GGUF (Ollama, LM Studio, etc.).
- Soporte de cuantizaciones de 2 a 16 bits por peso, lo que permite desplegar el modelo en distintos rangos de memoria.
- Capacidades de razonamiento, codigo o matematicas: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo se declara ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Prototipado local de asistentes conversacionales: con la cuantizacion Q4_K_M (2,6 GB) el modelo cabe en GPUs de consumo con 4-6 GB de VRAM, lo que permite iterar rapidamente en el desarrollo de chatbots sin depender de servicios en la nube.
- Despliegue en entornos con recursos limitados: la variante Q2_K (1,8 GB) permite ejecutar el modelo en dispositivos con poca memoria, como mini-PCs o portatiles sin GPU dedicada, para tareas de generacion de texto de baja exigencia.
- Generacion de texto en aplicaciones de escritorio: mediante llama.cpp u Ollama, el modelo puede integrarse en herramientas de escritorio que requieran generacion de texto offline sin conexion a internet.
- Experimentacion academica con modelos de 4B: investigadores que necesiten un modelo ligero para estudiar tecnicas de cuantizacion o comparar el impacto de distintas precisiones (Q2 a f16) en la calidad de salida.
- Filtrado y clasificacion de texto en ingles: para tareas de procesamiento por lotes donde el throughput prima sobre la calidad maxima, usando la variante Q8_0 (4,4 GB) con buena calidad.
- Base para fine-tuning posterior: al estar bajo licencia Apache 2.0, el modelo puede servir como punto de partida para ajustes especificos de dominio, aunque para ello seria mas adecuado partir del modelo base en safetensors que de las cuantizaciones GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K aproximadamente 1,8 GB; Q3_K_S aproximadamente 2,0 GB; Q4_K_M aproximadamente 2,6 GB; Q5_K_M aproximadamente 3,0 GB; Q6_K aproximadamente 3,4 GB; Q8_0 aproximadamente 4,4 GB; f16 aproximadamente 8,2 GB. A estas cifras hay que sumar la memoria para el contexto KV cache, que depende de la longitud de contexto configurada.
- GPU recomendadas: para las cuantizaciones Q4 y Q5, una GTX 1660 (6 GB), RTX 3060 (12 GB) o RTX 4060 (8 GB) son suficientes. Para f16 se recomienda una RTX 4070 o superior (12 GB o mas). En entornos de servidor, una A100 o H100 no son necesarias para un modelo de este tamano, aunque permitirian mayor throughput con lotes grandes.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones. Las variantes Q2 a Q5 caben en GPUs con 4-6 GB de VRAM; Q6 y Q8 requieren 6-8 GB; f16 requiere 10-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (segun tags), transformers con soporte GGUF. vLLM no soporta GGUF de forma nativa en todas sus versiones, por lo que se recomienda verificar compatibilidad.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| basqui-4b-v1 (esta ficha) | 4,02B | no disponible | Apache 2.0 | GGUF, safetensors | Hugging Face |
| Qwen2.5-3B | 3,09B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Llama 3.2 3B | 3,21B | 131.072 tokens | Llama 3.2 Community License | safetensors, GGUF | Hugging Face |
| Phi-3.5-mini | 3,82B | 131.072 tokens | MIT | safetensors, GGUF | Hugging Face |

Nota: los datos de los modelos comparativos corresponden a informacion publica de sus respectivas model cards. No se dispone de benchmarks de basqui-4b-v1 para comparar rendimiento de forma objetiva. La comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- No se han publicado benchmarks, por lo que no es posible evaluar la calidad real del modelo frente a alternativas consolidadas.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de esta escala; sin datos de evaluacion no se puede cuantificar.
- Sesgos conocidos: no documentados en la informacion disponible.
- La model card del repositorio cuantizado no describe el entrenamiento ni las capacidades del modelo base; se recomienda consultar el repositorio original de benjaminsinzore/basqui-4b-v1 para obtener informacion completa.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad de salida; el autor recomienda Q4_K_S o Q4_K_M como equilibrio rapido y Q8_0 como mejor calidad.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que impide planificar casos de uso que requieran ventanas largas.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la falta de documentacion sobre el entrenamiento y los datos puede plantear riesgos de cumplimiento en entornos regulados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/basqui-4b-v1-GGUF
- Modelo base: https://huggingface.co/benjaminsinzore/basqui-4b-v1
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#basqui-4b-v1-GGUF
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

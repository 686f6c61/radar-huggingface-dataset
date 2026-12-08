# mradermacher/PhoneAgent-0.8B-GGUF

## Resumen

PhoneAgent-0.8B es un modelo de lenguaje compacto desarrollado por alexc09 y orientado a tareas de agente telefonico y automatizacion de llamadas, con enfasis en tool calling y function calling para ejecucion en dispositivo (on-device). Esta ficha documenta la version cuantizada en formato GGUF publicada por mradermacher, que permite ejecutar el modelo con llama.cpp y herramientas compatibles en hardware modesto. El modelo base cuenta con 752.393.024 parametros reales (etiquetado comercialmente como 0.8B) y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial.

La relevancia de esta publicacion radica en su tamano reducido (por debajo de los 1.000 millones de parametros) combinado con capacidad declarada de tool calling, lo que lo posiciona como candidato para asistentes conversacionales embebidos, automatizacion de atencion telefonica y pipelines de agentes ligeros donde el coste por inferencia y la latencia importan mas que el rendimiento bruto en benchmarks generales. La version GGUF de mradermacher incluye un conjunto amplio de cuantizaciones estaticas (desde Q2_K hasta f16, ademas de IQ4_XS) y ficheros mmproj que sugieren soporte multimodal en el modelo base.

La informacion publica disponible es limitada: la model card del repositorio GGUF es principalmente un README de cuantizacion y no detalla arquitectura interna, datos de entrenamiento ni resultados de evaluacion. Los datos que faltan se indican explicitamente como "no disponible" en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tipo transformer; no confirmado en la informacion) |
| Parametros totales | 752.393.024 (dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (version cuantizada); el modelo base en transformers/safetensors |
| Tamano del repo | 7,8 GB |
| Modelo base | alexc09/PhoneAgent-0.8B |
| Dataset de entrenamiento | alexc09/PhoneAgent-data |
| Libreria | transformers, llama.cpp |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. El recuento real de parametros (752.393.024) es coherente con un transformer de escala sub-1B, pero no se confirma en la model card si emplea atencion estandar, atencion lineal u otra variante. Tampoco se especifican el numero de capas, la dimension oculta ni el numero de cabezas de atencion.

Respecto al entrenamiento, la unica referencia disponible es el dataset alexc09/PhoneAgent-data, sin que se detallen su composicion, numero de tokens, proceso de alineacion (RLHF, DPO u otro) ni tecnicas de optimizacion empleadas. La presencia de ficheros mmproj en el repositorio GGUF sugiere que el modelo base incorpora algun componente multimodal (probablemente vision), aunque no se documenta su naturaleza ni su funcion. Las etiquetas del repositorio (phone, on-device, tool-calling, function-calling) indican que el entrenamiento esta orientado a interacciones telefonicas y a la invocacion estructurada de herramientas.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos de atencion telefonica.
- Tool calling y function calling: el modelo esta etiquetado explicitamente para invocar funciones estructuradas, lo que permite integrarlo en flujos de agente.
- Capacidad multimodal probable: la presencia de ficheros mmproj (multi-modal supplement) en el repositorio GGUF indica soporte de entrada visual en el modelo base, aunque no se detalla su alcance.
- Ejecucion on-device: el tamano sub-1B y las cuantizaciones disponibles permiten inferencia local en hardware de consumo.
- Compatibilidad con llama.cpp y ecosistema GGUF, lo que facilita su integracion en aplicaciones de escritorio y moviles.
- Soporte de agentes multi-paso: implicito por su orientacion a tool calling, aunque no se documenta el mecanismo de razonamiento multi-turno.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.

## Casos de uso

- Atencion telefonica automatizada: el modelo puede gestionar conversaciones de voz transcritas a texto y decidir que funcion invocar (consultar disponibilidad, transferir a un humano, registrar una incidencia) gracias a su soporte de tool calling y su bajo coste de inferencia.
- Asistente de voz embebido en dispositivos moviles: con cuantizaciones Q4_K_M o Q5_K_M (0,6-0,7 GB) puede ejecutarse en un telefono o tablet mediante llama.cpp, sin depender de la nube, lo que reduce latencia y protege la privacidad de la conversacion.
- Enrutamiento de llamadas y clasificacion de intenciones: el modelo puede analizar la transcripcion inicial de una llamada y decidir el departamento o flujo adecuado, invocando la funcion de enrutamiento correspondiente.
- Automatizacion de tareas administrativas por telefono: registro de citas, confirmacion de datos o gestion de reservas mediante llamadas, con el modelo generando respuestas y llamadas a funciones contra un backend.
- Prototipado rapido de agentes conversacionales: su tamano permite iterar en local con Ollama o llama.cpp antes de escalar a modelos mayores, reduciendo el coste de desarrollo.
- Filtrado y preprocesado en pipelines de agentes: como modelo ligero puede actuar como primera etapa (clasificacion, extraccion de entidades, decision de escalado) antes de delegar en un modelo mayor, optimizando costes.
- Demostraciones y educacion: util para ensenar conceptos de tool calling y agentes en entornos con recursos limitados, gracias a su licencia permisiva y su facil despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,7 GB con cuantizaciones Q2_K a Q5_K_M; alrededor de 0,9 GB con Q8_0; 1,6 GB con f16. Los ficheros mmproj anaden 0,2-0,3 GB si se usa la entrada multimodal.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060, RTX 4090 o superiores ofrecen margen sobrado. Tambien es viable en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en iGPU y dispositivos moviles con cuantizaciones Q4 o Q5.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base puede usarse con transformers. No se confirma soporte de vLLM o TGI para esta version GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia baja en hardware de consumo, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo que permitan una comparacion cuantitativa fiable. A continuacion se comparan caracteristicas estructurales con alternativas de escala similar orientadas a tool calling y despliegue local.

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| PhoneAgent-0.8B (esta ficha) | 752 M | no disponible | Apache 2.0 | GGUF, safetensors | Agente telefonico, tool calling, on-device |
| Qwen2.5-0.5B / 1.5B | 0,5-1,5 B | 32 K (segun version) | Apache 2.0 | GGUF, safetensors | Proposito general, multilingue |
| Llama 3.2 1B | 1,2 B | 128 K | Llama 3.2 Community | GGUF, safetensors | Proposito general, multilingue |
| SmolLM2-1.7B | 1,7 B | 8 K | Apache 2.0 | GGUF, safetensors | Proposito general, eficiente |

La comparacion de rendimiento real no esta disponible. La principal ventaja diferencial de PhoneAgent-0.8B es su especializacion declarada en tool calling para telefonia y su soporte multimodal (mmproj), mientras que su limitacion es el soporte exclusivo de ingles y la ausencia de datos publicos de evaluacion.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse presumiblemente con datos telefonicos en ingles, puede reflejar sesgos de ese dominio y de la poblacion representada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; en tareas de agente puede traducirse en invocaciones de funciones incorrectas o parametros inventados, por lo que se recomienda validacion estricta del esquema de tool calling.
- Limitaciones de contexto e idioma: solo se declara soporte de ingles; no se especifica la longitud de contexto, lo que impide garantizar conversaciones largas o documentos extensos.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion, pero conviene conservar los avisos de licencia y atribucion; el modelo base y el dataset pueden tener condiciones adicionales no detalladas.
- Caveats para produccion: la ausencia de benchmarks publicos y de documentacion sobre arquitectura y entrenamiento dificulta la evaluacion de calidad; se recomienda realizar una evaluacion propia en el dominio objetivo antes de desplegar.
- La version GGUF es una cuantizacion; las cuantizaciones Q2_K y Q3 pueden degradar notablemente la calidad, por lo que se recomienda Q4_K_M o superior para uso en produccion.
- El soporte multimodal esta inferido de la presencia de ficheros mmproj, pero no se documenta su comportamiento ni su calidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/PhoneAgent-0.8B-GGUF
- Modelo base: https://huggingface.co/alexc09/PhoneAgent-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/alexc09/PhoneAgent-data
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/PhoneAgent-0.8B-i1-GGUF
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#PhoneAgent-0.8B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests

# mradermacher/Smaug-Mini-GGUF

## Resumen

Smaug-Mini-GGUF es la coleccion de cuantizaciones en formato GGUF de Smaug-Mini, un modelo generado a partir de abacusai/Smaug-Mini y distribuido por mradermacher. El modelo original lo desarrolla Abacus.AI, y la ficha de este repositorio corresponde a una reedicion tecnica cuya unica funcion es ofrecer pesos cuantizados listos para motores de inferencia locales como llama.cpp, Ollama o LM Studio. El repositorio incluye cuantizaciones estaticas (Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 y F16) junto con dos ficheros mmproj (Q8_0 y F16), lo que apunta a un modelo multimodal en la base.

Con 27.320.697.856 parametros (aproximadamente 27,3 mil millones), el modelo se situa en la categoria de modelos densos de ~27B, con una ventana de contexto que no se especifica en la informacion disponible. La etiqueta "agentic" y el soporte de tool calling/agentes sugerido en los tags indican que la base esta orientada a tareas de agente y razonamiento con herramientas, no solo a generacion conversacional.

La relevancia practica de este repositorio es directa: permite ejecutar un modelo de 27B en hardware de consumo con cuantizaciones de entre 11,4 GB (Q2_K) y 17,1 GB (Q4_K_M), lo que lo hace utilizable en GPUs de 16-24 GB de VRAM. La licencia apache-2.0 del modelo base facilita su adopcion comercial, siempre que se respeten las condiciones de la licencia original de abacusai/Smaug-Mini.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se especifica en la model card) |
| Parametros totales | 27.320.697.856 (~27,3B) |
| Parametros activos | no aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; ficheros mmproj Q8_0 y F16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (transformers como libreria declarada; pesos originales de abacusai/Smaug-Mini) |

## Arquitectura y entrenamiento

La model card de este repositorio no proporciona detalles sobre la arquitectura interna, el proceso de entrenamiento, el numero de tokens utilizados, la composicion del dataset ni si hubo fases de RLHF o DPO. Los unicos indicios tecnicos indirectos son: el tamaNo de parametros (27,3B, coherente con un modelo denso de la familia de ~27B), la presencia de ficheros mmproj (que sugiere un componente multimodal en el modelo base), las etiquetas "agentic" y "smaug" (que apuntan a un entrenamiento orientado a uso como agente), y la libreria transformers declarada en los metadatos.

El proceso de cuantizacion lo realiza mradermacher con su pipeline estandar (quantize_version 2, output_tensor_quantised 1, convert_type hf). Se ofrecen cuantizaciones estaticas; el autor indica que las cuantizaciones ponderadas/imatrix estan disponibles en un repositorio separado (Smaug-Mini-i1-GGUF). No se dispone de informacion adicional sobre innovaciones tecnicas del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles (el repositorio esta etiquetado como "conversational").
- Capacidades de agente y razonamiento multi-paso: la etiqueta "agentic" del modelo base sugiere soporte para flujos de agente, aunque la model card no lo detalla explicitamente.
- Soporte de tool calling / function calling: inferido de la etiqueta "agentic", no confirmado en la informacion disponible.
- Multipart modalidad: la presencia de ficheros mmproj (Q8_0 y F16) indica que el modelo base incorpora un componente multimodal (vision), aunque no se especifica el tipo de entrada.
- Soporte multilingue: limitado a ingles segun el campo "language" del repositorio.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere uso con APIs compatibles con OpenAI.

## Casos de uso

- Agente de automatizacion de tareas en local: el modelo, con su etiqueta "agentic", puede integrarse en flujos de agente que ejecutan herramientas (busqueda, calculo, lectura de ficheros) mediante tool calling, siempre que el runtime lo soporte.
- Asistente conversacional autoalojado: el tamano de 27B permite un asistente de chat en ingles con calidad superior a modelos de 7-8B, ejecutable en una RTX 4090 con cuantizacion Q4_K_M (17,1 GB).
- Procesamiento de documentos con vision: los ficheros mmproj habilitan analisis de imagenes en motores multimodales como llama.cpp con soporte de vision, por ejemplo extraccion de informacion de capturas o diagramas.
- Generacion de codigo y tareas de razonamiento con cuantizacion Q6_K o Q8_0: en hardware de 24 GB o superior, la calidad se acerca al modelo en F16, adecuado para asistentes de programacion en entornos sin conexion.
- Prototipado de IA en entornos con privacidad estricta: al ejecutarse en local con GGUF, no requiere enviar datos a la nube, util en sectores regulados.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 niveles de cuantizacion, lo que permite medir el impacto de la compresion en perplejidad y calidad dentro de un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano real de ficheros): Q2_K 11,4 GB; Q3_K_S 12,4 GB; Q3_K_M 13,8 GB; Q3_K_L 15,1 GB; IQ4_XS 15,8 GB; Q4_K_S 16,0 GB; Q4_K_M 17,1 GB; Q5_K_S 19,1 GB; Q5_K_M 19,8 GB; Q6_K 22,6 GB; Q8_0 29,2 GB. A estos valores hay que aNadir el fichero mmproj (0,7-1,0 GB) si se usa el modo multimodal y el overhead de contexto KV cache.
- GPUs recomendadas: A100 80GB, H100 80GB o H200 para F16/Q8_0 con contexto largo; RTX 4090 (24 GB) para Q5_K_M, Q6_K o Q8_0 con contexto moderado; RTX 3090 (24 GB) para Q6_K; GPU de 16 GB (RTX 4080, A10, L4) para Q4_K_M con margen reducido.
- Cabe en GPU de consumo: si, desde tarjetas de 16 GB con Q4_K_M (recomendado), y desde 12 GB con Q2_K/Q3_K_S a costa de calidad. En GPU de 8 GB no cabe.
- Opciones de despliegue: llama.cpp (nativo del formato GGUF), Ollama, LM Studio, y servidores compatibles con endpoints tipo OpenAI; vLLM y TGI no son el objetivo principal de este repositorio (estan orientados a safetensors).
- Latencia y throughput estimados: no disponibles (no se ha publicado informacion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Smaug-Mini-GGUF (este) | 27,3B | no disponible | apache-2.0 | GGUF | Cuantizaciones estaticas de abacusai/Smaug-Mini; multimodal con mmproj; solo ingles |
| abacusai/Smaug-Mini (base) | 27,3B | no disponible | apache-2.0 | transformers | Modelo original sin cuantizar; sirve de referencia de calidad |
| mradermacher/Smaug-Mini-i1-GGUF | 27,3B | no disponible | apache-2.0 | GGUF | Cuantizaciones ponderadas/imatrix, alternativa al repositorio actual |
| Modelos GGUF de ~27B de otros autores | ~27B | no disponible | variable | GGUF | No se dispone de datos comparativos especificos en la informacion proporcionada |

## Limitaciones y advertencias

- Idioma: el repositorio declara unicamente ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Contexto: no se especifica la longitud de contexto, lo que impide planificar tareas de contexto largo con seguridad.
- Arquitectura y entrenamiento: la model card no detalla arquitectura, datos ni tecnicas de alineacion, lo que limita la evaluacion tecnica de sesgos y calidad.
- Cualidades de agente/tool calling: depende de la base original y no esta confirmado que el runtime GGUF exponga tool calling de forma fiable; conviene validar en pruebas propias.
- Vision: los ficheros mmproj existen, pero no se documenta que proyector ni que modalidades soporta exactamente.
- Alucinacion: sin datos de benchmarks ni de entrenamiento, no hay evidencia de control de alucinaciones; aplican los riesgos habituales de modelos de 27B.
- Licencia: apache-2.0 permite uso comercial, pero puede estar sujeta a las condiciones del modelo base abacusai/Smaug-Mini; revisar la licencia y la documentacion del autor original antes de produccion.
- Cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; el propio autor marca Q3_K_M como "lower quality" y Q4_K_S/Q4_K_M como "fast, recommended".
- Repositorio grande (192,6 GB): descargar solo los ficheros necesarios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Smaug-Mini-GGUF
- Modelo base: https://huggingface.co/abacusai/Smaug-Mini
- Cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/Smaug-Mini-i1-GGUF
- Pagina de resumen del modelo (autor): https://hf.tst.eu/model#Smaug-Mini-GGUF
- Peticiones y FAQ del cuantizador: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa patrocinadora del cuantizador: https://www.nethype.de/

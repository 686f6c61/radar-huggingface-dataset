# mradermacher/Argus-12B-GGUF

## Resumen

Argus-12B-GGUF es la version cuantizada en formato GGUF del modelo Argus-12B, desarrollado por rrchat y cuantizado por mradermacher. Se trata de un modelo de lenguaje multimodal de aproximadamente 11.900 millones de parametros, construido sobre la familia Gemma 4 (etiquetado como gemma-4-12b-it), que incorpora capacidades de vision, uso de herramientas (tool calling), function calling y soporte para agentes. El modelo esta disenado para escenarios de baja latencia e inferencia rapida, con enfasis en instrucciones directas y conversacion.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo multimodal de ~12B en hardware de consumo mediante cuantizacion GGUF, con licencia Apache 2.0 que permite uso comercial. El modelo es bilingue (ingles y ruso) y esta orientado a tareas de codigo, matematicas, razonamiento y flujos agente-herramienta.

La informacion disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es limitada; los metadatos del Hub confirman el tamano de pesos (11.907.350.576 parametros) y el origen en rrchat/Argus-12B, pero no se detallan hiperparametros ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4, etiqueta gemma-4-12b-it); detalles internos no disponibles |
| Parametros totales | 11.907.350.576 (aprox. 11,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q6_K, Q8_0, mmproj-f16, mmproj-Q8_0 (proyector multimodal) |
| Idiomas soportados | Ingles (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas generadas con llama.cpp); modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base Argus-12B (rrchat/Argus-12B) se presenta como un modelo multimodal de ~11,9B de parametros basado en la arquitectura Gemma 4, con soporte de vision (VLM) y un proyector multimodal separado (archivos mmproj en GGUF). La model card de la cuantizacion no detalla el numero de capas, dimensiones de atencion, mecanismo de atencion ni si emplea tecnicas como atencion lineal o decodificacion especulativa.

No se dispone de informacion sobre el corpus de entrenamiento (numero de tokens, composicion del dataset) ni sobre tecnicas de alineacion como RLHF, DPO o SFT. Las etiquetas del modelo mencionan "unsloth", lo que sugiere que el ajuste se realizo con herramientas de Unsloth, pero no se confirma el procedimiento exacto. Tampoco se documentan innovaciones tecnicas especificas mas alla de las capacidades declaradas (tool use, MCP, router, low-latency).

## Capacidades

- Generacion de texto y conversacion multi-turno con seguimiento de instrucciones.
- Razonamiento, matematicas y generacion de codigo (etiquetas code y math).
- Capacidades multimodales de vision: el modelo incluye proyector multimodal (mmproj) para entrada de imagenes.
- Soporte de tool calling y function calling.
- Soporte para agentes y razonamiento multi-paso (etiquetas agent, tool-use, mcp).
- Capacidades de enrutamiento (router) y respuesta directa (direct-response).
- Diseno orientado a baja latencia e inferencia rapida.
- Bilinguismo ingles-ruso.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con seguimiento de instrucciones y respuesta directa, adecuado para entornos donde la latencia baja es critica; la ventana de contexto exacta no esta documentada, por lo que habria que validarla en produccion.
- Agentes con uso de herramientas: gracias al soporte de tool calling, function calling y MCP, puede integrarse en flujos agente que consultan APIs externas, bases de datos o servicios internos en varios pasos.
- Generacion de codigo asistida: la etiqueta code y el soporte de function calling permiten integrarlo en asistentes de programacion o pipelines de CI/CD para sugerencias y automatizacion de tareas.
- Analisis de imagenes en aplicaciones de negocio: con el proyector multimodal (mmproj) puede procesar capturas, documentos escaneados o imagenes para extraccion de informacion, siempre que se valide la calidad en el caso concreto.
- Razonamiento matematico y resolucion de problemas: orientado a tareas de matematicas y logica, util en herramientas educativas o de calculo asistido.
- Despliegue en hardware de consumo: al estar cuantizado en GGUF (desde 4,9 GB en Q2_K hasta 12,8 GB en Q8_0), permite ejecutar el modelo en GPUs de consumo o incluso en CPU con llama.cpp/Ollama, algo relevante para prototipado y entornos con presupuesto limitado.
- Aplicaciones bilingues ingles-ruso: adecuado para productos dirigidos a mercados de habla inglesa y rusa con un unico modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion GGUF):
  - Q2_K: ~4,9 GB de pesos; ~6-7 GB de VRAM en total con overhead.
  - Q3_K_S / Q3_K_M / Q3_K_L: ~5,6-6,7 GB de pesos; ~7-8 GB de VRAM.
  - Q4_K_S / Q4_K_M: ~7,1-7,5 GB de pesos; ~8-9 GB de VRAM (recomendado por el autor como rapido).
  - Q5_K_S: ~8,4 GB de pesos; ~9-10 GB de VRAM.
  - Q6_K: ~9,9 GB de pesos; ~11-12 GB de VRAM.
  - Q8_0: ~12,8 GB de pesos; ~14-15 GB de VRAM.
  - Proyector multimodal (mmproj): 0,2-0,3 GB adicionales.
- GPU recomendadas: para cuantizaciones Q4-Q5, GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 24 GB; para Q8_0, se recomienda RTX 4090 o GPUs de datacenter (A100, H100) si se busca mayor margen y throughput.
- Cabe en GPU de consumo: si, en cuantizaciones Q2_K a Q5_K_S en GPUs de 8-12 GB; Q6_K y Q8_0 requieren 12-16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python o servidores que soporten el formato); el modelo base en transformers puede servirse con vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el modelo se etiqueta como low-latency/fast-inference, pero no hay cifras medidas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, se puede comparar con otros modelos de ~12B en GGUF, pero no hay cifras verificables para establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Argus-12B-GGUF | ~11,9B | no disponible | Apache 2.0 | GGUF | Multimodal, tool calling, bilingue en/ru |
| Alternativas de ~12B | no disponible | no disponible | no disponible | no disponible | Sin datos verificables en la informacion |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo bilingue en/ru, el rendimiento en espanol no esta garantizado y probablemente sea inferior.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como cualquier LLM de ~12B, puede generar contenido incorrecto, especialmente en tareas de razonamiento o matematicas.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el soporte se limita a ingles y ruso, sin garantia para otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; conviene revisar las condiciones del modelo base rrchat/Argus-12B por si anaden terminos adicionales.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; el autor recomienda Q4_K_S/Q4_K_M como equilibrio rapido y Q6_K/Q8_0 para mayor calidad. Las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicacion. La ausencia de benchmarks publicados obliga a evaluar el modelo en el caso de uso concreto antes de desplegarlo.

## Enlaces

- Hugging Face (cuantizacion GGUF): https://huggingface.co/mradermacher/Argus-12B-GGUF
- Modelo base: https://huggingface.co/rrchat/Argus-12B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Argus-12B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests

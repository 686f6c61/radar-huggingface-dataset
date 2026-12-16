# mradermacher/Argus-12B-i1-GGUF

## Resumen

Argus-12B-i1-GGUF es la version cuantizada en formato GGUF del modelo Argus-12B, desarrollado por rrchat y distribuida por mradermacher. Se trata de un modelo multimodal de vision y lenguaje (VLM) de 12B parametros, construido sobre la familia Gemma 4 (etiqueta gemma-4-12b-it), orientado a agentes, uso de herramientas y function calling. La ficha del repositorio lo etiqueta como modelo bilingue ingles-ruso con capacidades de codigo, matematicas y conversacion.

Esta variante concreta, i1-GGUF, es una cuantizacion con imatrix (metodo i-quant) pensada para reducir el peso del modelo y facilitar su ejecucion en hardware de consumo mediante llama.cpp y derivados. El repositorio solo contiene el archivo imatrix (0,1 GB), no los pesos cuantizados completos, que deben generarse o descargarse desde los repositorios enlazados. La licencia es Apache 2.0 y los idiomas declarados son ingles y ruso.

Su relevancia actual radica en que permite desplegar localmente un VLM de 12B con soporte de tool calling y vision sobre GPUs de consumo, algo util para agentes locales con baja latencia. No obstante, la informacion publicada es muy escasa: no hay benchmarks, ni detalles de arquitectura, ni card del modelo base en el material disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como familia Gemma 4, transformer multimodal) |
| Parametros totales | 12B (segun nombre del modelo; metadatos del Hub indican 3.719.336 parametros de pesos, dato inconsistente) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (i1); el README lista Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | ingles (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en formato Hugging Face/transformers |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna en el material disponible. Las etiquetas del repositorio apuntan a la familia Gemma 4 (gemma-4-12b-it) y a un modelo multimodal con vision (vlm), por lo que se infiere una arquitectura transformer con componente de vision, pero no se detallan capas, atencion, ni mecanismos concretos. Tampoco se indica si emplea Mixture of Experts.

No hay datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similares. Las etiquetas mencionan "unsloth" (herramienta de fine-tuning eficiente), "rr-gen2" y "rrchat" como identificadores del autor, pero no se describe el proceso de entrenamiento. La cuantizacion i1-GGUF se genero con imatrix (archivo imatrix de 0,1 GB incluido) para mejorar la calidad frente a cuantizaciones estaticas equivalentes.

## Capacidades

- Generacion de texto y conversacion multi-turno (etiquetas: conversational, instruction-following).
- Razonamiento, codigo y matematicas (etiquetas: code, math).
- Vision multimodal: el repositorio se identifica como modelo de vision (vlm); los archivos mmproj, si existen, estarian en el repositorio estatico enlazado.
- Soporte de uso de herramientas y function calling (etiquetas: tool-use, function-calling, mcp).
- Capacidades de agente y enrutamiento (etiquetas: agent, router, multi-step reasoning no confirmado explicitamente).
- Bilingue ingles-ruso (etiquetas: bilingual, russian).
- Orientado a baja latencia e inferencia rapida (etiquetas: low-latency, fast-inference, direct-response).
- No se confirma soporte de audio, thinking mode ni otras capacidades especiales.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en ingles y ruso, con soporte de function calling para consultar sistemas internos; su orientacion a baja latencia lo hace adecuado para respuestas directas.
- Agentes locales con uso de herramientas: al soportar tool-use y MCP, puede integrarse en flujos de agente que invocan APIs o funciones externas ejecutandose en local con GGUF.
- Asistente de codigo en estacion de trabajo: las etiquetas de code y math indican capacidad para generar y explicar codigo; ejecutado con llama.cpp u Ollama permite asistencia offline sin enviar datos a la nube.
- Procesamiento de documentos con vision: al ser un VLM, puede extraer informacion de imagenes o capturas, siempre que se disponga de los archivos mmproj del repositorio estatico.
- Enrutamiento de peticiones (router): la etiqueta router sugiere uso como clasificador o enrutador de consultas dentro de un sistema mayor, aprovechando su baja latencia.
- Despliegue en entornos con requisitos de privacidad: la licencia Apache 2.0 y el formato GGUF permiten ejecucion local en equipos de consumo, util para organizaciones que no pueden usar APIs externas.
- Soporte bilingue para mercados rusohablantes: conversacion y asistencia tecnica en ruso e ingles sin modelos adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 12B en GGUF, las cuantizaciones Q4_K_M suelen rondar 7-8 GB y las Q8 alrededor de 12-13 GB, pero estos valores son estimaciones generales no confirmadas en la ficha.
- GPU recomendadas: no especificadas. Por tamano, cabria en GPUs de consumo con 8-16 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) segun cuantizacion; en GPUs profesionales como A100 o H100 se ejecutaria con holgura.
- Cabe en GPU de consumo: previsiblemente si, en cuantizaciones Q4 o inferiores, aunque no hay datos oficiales.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) por el formato GGUF; el modelo base es compatible con transformers. No se mencionan vLLM ni TGI para esta variante.
- Latencia y throughput estimados: no disponibles. Las etiquetas indican low-latency y fast-inference, pero sin cifras.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de este modelo que permitan una comparativa rigurosa. Como referencia de categoria (VLM de ~12B con licencia permisiva), podrian considerarse modelos como Gemma 3 12B (multimodal, licencia Gemma) o Qwen2.5-VL 7B/12B (licencia Apache 2.0), pero no hay informacion en el material proporcionado para comparar parametros, contexto o benchmarks de Argus-12B frente a ellos. Comparativa: no disponible.

## Limitaciones y advertencias

- Informacion muy escasa: no hay model card del modelo base, ni datos de arquitectura, contexto o entrenamiento; evaluar su calidad en produccion requiere pruebas propias.
- Inconsistencia en metadatos: el nombre indica 12B pero los metadatos del Hub reflejan 3.719.336 parametros de pesos; conviene verificar el modelo base real.
- El repositorio i1-GGUF solo contiene el archivo imatrix (0,1 GB); los pesos cuantizados deben obtenerse del repositorio estatico o generarse, y los archivos mmproj para vision estan en el repositorio estatico.
- Riesgo de alucinacion no cuantificado; sin benchmarks no hay evidencia de robustez en codigo, matematicas o vision.
- Cobertura linguistica limitada a ingles y ruso; no se declara soporte de castellano.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de la familia Gemma conviene revisar las condiciones del modelo base original.
- Sin datos de sesgos, seguridad ni evaluaciones de alineacion.
- Descargas y likes nulos en el momento de la consulta: modelo poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face (esta variante): https://huggingface.co/mradermacher/Argus-12B-i1-GGUF
- Modelo base: https://huggingface.co/rrchat/Argus-12B
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Argus-12B-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Argus-12B-i1-GGUF
- Preguntas frecuentes y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

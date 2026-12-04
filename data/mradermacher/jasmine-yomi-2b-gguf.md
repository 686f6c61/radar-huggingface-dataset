# mradermacher/jasmine-yomi-2b-GGUF

## Resumen

jasmine-yomi-2b es un modelo especializado en la conversion grafema-fonema (g2p) del japones, es decir, en predecir la lectura (yomi) de los kanji y generar furigana. Lo desarrolla pakutoma y esta construido sobre la arquitectura Qwen3.5, con 2.390.384.448 parametros totales (aproximadamente 2,4 mil millones). Resuelve un problema muy concreto del procesado del japones: la ambiguedad de lectura de los kanji, que depende del contexto y que los sistemas TTS, los diccionarios y las herramientas de accesibilidad necesitan resolver con precision.

Esta ficha documenta la version cuantizada en GGUF publicada por mradermacher, que facilita la ejecucion local del modelo en CPU y GPU de consumo mediante llama.cpp y entornos compatibles. El modelo original esta disponible en formato transformers y se distribuye con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual radica en que combina un modelo pequeno (apto para inferencia en hardware modesto) con una tarea linguistica especializada y bien delimitada, lo que lo hace practico para integrarse en pipelines de procesamiento de texto japones donde la latencia y el coste por token importan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun tags del modelo) |
| Parametros totales | 2.390.384.448 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (version cuantizada); el modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5, segun los tags de la model card, y esta especializado en la tarea de lectura de kanji (yomi) y generacion de furigana. Los datos de entrenamiento declarados incluyen el dataset pakutoma/reazonspeech-v2-reading, orientado a lecturas de texto japones, y statmt/cc100, un corpus multilingue de gran escala del que se habra extraido la porcion japonesa. No se especifica en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal no reside en la arquitectura sino en la especializacion: un modelo de ~2,4 mil millones de parametros ajustado para una tarea linguistica concreta, lo que permite obtener lecturas de kanji contextualmente correctas con un coste computacional bajo. No se dispone de detalles sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Prediccion de la lectura (yomi) de kanji en contexto, resolviendo lecturas on'yomi y kun'yomi segun la frase.
- Generacion de furigana para texto japones.
- Conversion grafema-fonema (g2p) del japones, util para sintesis de voz.
- Procesamiento de texto japones a nivel de frase y parrafo (la longitud exacta de contexto no esta documentada).
- No consta soporte de tool calling ni de function calling en la informacion disponible.
- No consta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingues limitadas al japones.
- No consta modo thinking, vision ni audio.

## Casos de uso

- Sintesis de voz en japones (TTS): el modelo proporciona la lectura correcta de los kanji para que el motor TTS pronuncie el texto con la fonetica adecuada, evitando errores tipicos de lecturas ambiguas.
- Generacion de furigana para materiales educativos: permite anadir automaticamente la lectura sobre los kanji en textos dirigidos a estudiantes o lectores noveles.
- Diccionarios y herramientas de aprendizaje de japones: integrado en un pipeline, puede enriquecer entradas lexicas con lecturas contextuales en lugar de listas estaticas de pronunciaciones.
- Accesibilidad: conversion de texto japones a lectura para lectores de pantalla y sistemas de asistencia a personas con discapacidad visual.
- Preprocesado para busqueda y recuperacion: normalizar la lectura de kanji mejora la indexacion fonetica y la coincidencia en buscadores en japones.
- Procesamiento por lotes en servidor: al ser un modelo pequeno, puede ejecutarse en CPU o GPU modesta para anotar grandes volumenes de texto con latencia contenida.
- Integracion en pipelines de NLP: como paso previo a traduccion automatica o analisis morfologico, donde la lectura correcta de kanji mejora la calidad de las etapas posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB con Q2_K, 1,6-1,7 GB con Q4_K_S/Q4_K_M, 2,1 GB con Q6_K y 2,7 GB con Q8_0; la version f16 ocupa unos 4,9 GB.
- GPU recomendadas: cualquier GPU de consumo con al menos 4 GB de VRAM es suficiente para las cuantizaciones Q4-Q8; para f16 basta con 6 GB. En entornos de servidor, A100, H100 o L4 no son necesarias por el tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y entornos compatibles con GGUF; el modelo base puede servirse con transformers y, previsiblemente, con vLLM o TGI si se convierte a safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera una latencia baja en GPU de consumo, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia de categoria, se trata de un modelo especializado de ~2,4 mil millones de parametros para g2p japones, por lo que sus alternativas naturales serian otros modelos especializados en lectura de kanji o herramientas basadas en reglas y diccionarios, pero no se aportan datos de rendimiento comparativo.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| jasmine-yomi-2b (GGUF) | 2,39 B | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en japones; no es un modelo de proposito general y su uso fuera de la tarea g2p/yomi no esta documentado.
- Riesgo de alucinacion en lecturas de kanji poco frecuentes o nombres propios, donde la ambiguedad es alta y los datos de entrenamiento pueden ser escasos.
- No se documenta la longitud de contexto, lo que impide garantizar un rendimiento estable en textos muy largos.
- Los sesgos concretos del modelo no estan documentados en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los datasets de entrenamiento (reazonspeech-v2-reading y cc100) por si imponen restricciones adicionales sobre los datos derivados.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar la precision en lecturas ambiguas; se recomienda Q4_K_M o superior para produccion.
- No consta soporte de tool calling ni de agentes, por lo que no debe emplearse como orquestador en flujos agenticos.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/mradermacher/jasmine-yomi-2b-GGUF
- Modelo base: https://huggingface.co/pakutoma/jasmine-yomi-2b
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#jasmine-yomi-2b-GGUF
- Dataset de lecturas: https://huggingface.co/datasets/pakutoma/reazonspeech-v2-reading
- Dataset CC100: https://huggingface.co/datasets/statmt/cc100
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests

# mradermacher/StreamDuo-4B-GGUF

## Resumen

StreamDuo-4B-GGUF es la version cuantizada en formato GGUF del modelo StreamDuo-4B, desarrollado por VCLab-PolyU. Se trata de un modelo multimodal de 4.022.468.096 parametros orientado a la comprension de video en streaming y a tareas de respuesta a preguntas sobre video (video question answering). La cuantizacion la ha realizado mradermacher, un conocido creador de versiones GGUF para modelos open source.

El modelo esta construido sobre la arquitectura Qwen3-VL (segun las etiquetas de la model card), lo que implica un transformer multimodal con torre de vision y componente de lenguaje. Su interes radica en especializarse en video en tiempo real o en streaming, un nicho donde la mayoria de los modelos multimodales abiertos tienen un rendimiento limitado. Los pesos se distribuyen en 13 variantes GGUF distintas, desde Q2_K (1,8 GB) hasta f16 (8,2 GB), mas dos ficheros mmproj para el proyector multimodal.

El modelo se ha entrenado sobre el dataset VCLab-PolyU/StreamDuo-56K, segun los metadatos. No se ha publicado informacion sobre licencia, idiomas completos, contexto ni benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen3-VL (torre de vision + componente de lenguaje) |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (segun la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base VCLab-PolyU/StreamDuo-4B) |

## Arquitectura y entrenamiento

La model card indica que el modelo base es VCLab-PolyU/StreamDuo-4B y que la arquitectura subyacente es Qwen3-VL, un transformer multimodal que combina un codificador de vision con un modelo de lenguaje. El modelo esta especializado en video en streaming y video question answering, segun las etiquetas. No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

El unico dato de entrenamiento disponible es el dataset empleado: VCLab-PolyU/StreamDuo-56K, que por su nombre sugiere 56.000 muestras o 56K ejemplos, aunque no se confirma en la informacion proporcionada. La cuantizacion GGUF la ha realizado mradermacher con quantize_version 2 y output_tensor_quantised 1, generando cuantizaciones estaticas (sin imatrix/weighted quants, que el autor indica que no estan disponibles por el momento).

## Capacidades

- Comprension de video en streaming y respuesta a preguntas sobre video (video question answering).
- Procesamiento multimodal: entrada de video e imagen junto con texto (segun las etiquetas qwen3-vl y qwen3_vl).
- Generacion de texto conversacional (etiqueta conversational).
- Inferencia en formato GGUF compatible con llama.cpp y ecosistema de cuantizacion.
- Soporte de proyector multimodal separado (mmproj) para integrar la torre de vision.
- Capacidades de tool calling, agentes, razonamiento o matematicas: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles confirmado (language: en).

## Casos de uso

- Analisis de video en directo o streaming: el modelo puede procesar fotogramas de un flujo de video y responder preguntas sobre el contenido en tiempo real, gracias a su especializacion en streaming-video.
- Vigilancia y monitorizacion automatica: integrado en un pipeline que extrae fotogramas de camaras y consulta al modelo sobre eventos concretos (presencia, objetos, acciones) con respuestas en lenguaje natural.
- Moderacion de contenido en plataformas de video: revision de clips cortos para detectar contenido inapropiado mediante preguntas guiadas al modelo.
- Asistentes de accesibilidad: descripcion de video para personas con discapacidad visual, generando narraciones a partir de fotogramas en streaming.
- Video question answering en investigacion: evaluacion de modelos sobre datasets de QA de video, aprovechando la cuantizacion Q4_K_M o Q8_0 para experimentos con recursos limitados.
- Prototipado en consumer GPU: despliegue local con llama.cpp usando Q4_K_S (2,5 GB) o Q4_K_M (2,6 GB) en GPUs de gama media para pruebas de concepto de analisis de video.
- Indexacion y busqueda semantica sobre archivos de video: generacion de descripciones y etiquetas que luego se indexan en un motor de busqueda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con Q4_K_S/Q4_K_M (mas el mmproj de 0,6-0,9 GB), 4,4 GB con Q8_0 (mas mmproj), 8,2 GB con f16 (mas mmproj).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para mayor throughput; el modelo cabe en GPUs consumer de gama media con cuantizaciones Q4.
- Cabe en consumer GPU: si, con cuantizaciones Q2_K a Q8_0 en GPUs de 6-12 GB; f16 requiere al menos 10-12 GB considerando el mmproj y el contexto.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, y cualquier runtime compatible con GGUF; el modelo base VCLab-PolyU/StreamDuo-4B usa transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el modelo comparte arquitectura con la familia Qwen3-VL, pero no se han facilitado parametros de contexto, licencia ni rendimiento de esos modelos en esta ficha.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base VCLab-PolyU/StreamDuo-4B antes de usarlo en produccion.
- Idiomas: solo ingles confirmado; el rendimiento en castellano u otros idiomas no esta verificado.
- Longitud de contexto no disponible: no se puede garantizar el manejo de videos largos o conversaciones multi-turno extensas.
- Riesgo de alucinacion: como todo modelo multimodal de 4B, puede generar descripciones inexactas de contenido visual; se recomienda validacion humana en aplicaciones criticas.
- Cuantizaciones agresivas (Q2_K, Q3_K_S) degradan la calidad; el autor recomienda Q4_K_S, Q4_K_M o Q8_0 para un equilibrio calidad/tamano.
- No hay cuantizaciones con imatrix/weighted disponibles en el momento de la publicacion, segun el autor.
- El modelo esta especializado en video en streaming; su rendimiento en tareas generales de texto o vision estatica no esta documentado.
- Sesgos conocidos: no disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/StreamDuo-4B-GGUF
- Modelo base: https://huggingface.co/VCLab-PolyU/StreamDuo-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/VCLab-PolyU/StreamDuo-56K
- Pagina de descargas del autor: https://hf.tst.eu/model#StreamDuo-4B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/

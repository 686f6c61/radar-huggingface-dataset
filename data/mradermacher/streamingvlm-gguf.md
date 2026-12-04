# mradermacher/StreamingVLM-GGUF

## Resumen

StreamingVLM es un modelo de vision-lenguaje (VLM) desarrollado por el MIT HAN Lab, orientado a la comprension de video en tiempo real o streaming. La version aqui descrita es una cuantizacion GGUF realizada por mradermacher a partir del modelo original `mit-han-lab/StreamingVLM`, lo que permite su despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles.

El modelo base cuenta con aproximadamente 7.600 millones de parametros (7.615.616.512 segun los pesos en safetensors) y esta disenado para procesar flujos de video continuos, una tarea que los VLM tradicionales abordan de forma offline sobre clips cerrados. Su relevancia actual radica en que habilita casos de uso como vigilancia, asistencia en directo o analisis de retransmisiones, donde la latencia y la gestion del contexto temporal son criticos.

Esta ficha se centra en la distribucion GGUF, que incluye cuantizaciones desde Q2_K (3,1 GB) hasta f16 (15,3 GB), ademas de los ficheros mmproj necesarios para el procesamiento multimodal. La licencia Apache 2.0 facilita su uso comercial, aunque la informacion publica disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de vision-lenguaje; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | 7.615.616.512 (~7,6 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones) y safetensors (modelo base) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base mas alla de su naturaleza como VLM (modelo que combina un codificador visual con un modelo de lenguaje). El modelo esta pensado para el procesamiento de video en streaming, lo que implica mecanismos de gestion de contexto temporal que no se especifican en la documentacion disponible. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La version GGUF ha sido generada por mradermacher mediante cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf). No se han publicado cuantizaciones ponderadas/imatrix para este modelo. Los ficheros mmproj (Q8_0 y f16) son el suplemento multimodal necesario para que el modelo procese imagenes o video en llama.cpp.

## Capacidades

- Comprension de video en streaming: el modelo esta disenado para procesar flujos de video continuos, no solo clips cerrados.
- Comprension de imagenes: a traves del fichero mmproj, el modelo puede procesar entradas visuales estaticas.
- Generacion de texto conversacional: etiquetado como `conversational` y compatible con endpoints.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de retransmisiones en directo: el modelo puede procesar un flujo de video continuo y generar descripciones o alertas en tiempo real, aprovechando su diseno especifico para streaming.
- Vigilancia y monitorizacion automatizada: integrado en un pipeline con llama.cpp, permite detectar eventos en camaras de seguridad y emitir resumenes textuales sin necesidad de GPU de datacenter.
- Asistencia para personas con discapacidad visual: descripcion de escenas en directo a partir de la camara de un dispositivo movil, con cuantizaciones Q4 que caben en hardware de consumo.
- Moderacion de contenido audiovisual: analisis de video en emision para identificar contenido inapropiado, con la ventaja de procesar el flujo sin almacenar clips completos.
- Transcripcion y descripcion de reuniones o clases: generacion de resumenes visuales de presentaciones o demostraciones practicas en tiempo real.
- Prototipado en investigacion de VLM: al estar disponible en GGUF, permite experimentar con modelos de video en estaciones de trabajo sin GPU de gran memoria, usando cuantizaciones Q4 o Q5.
- Analisis de deportes o eventos: seguimiento de acciones en directo y generacion de comentarios textuales automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos del modelo de lenguaje): Q2_K ~3,1 GB; Q4_K_M ~4,8 GB; Q8_0 ~8,2 GB; f16 ~15,3 GB. Hay que sumar el fichero mmproj (1,0-1,5 GB) para el procesamiento visual.
- GPU recomendadas: RTX 3060 12 GB o superior para cuantizaciones Q4/Q5 con mmproj; RTX 4090 24 GB para Q8_0 o f16; A100/H100 para despliegues de alta concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para Q4_K_M con mmproj; Q2_K puede caber en 6 GB.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (previa importacion), y servidores compatibles con endpoints (el modelo esta etiquetado como `endpoints_compatible`). vLLM y TGI no soportan GGUF de forma nativa en todos los casos.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (VLM de video en streaming) con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en otros idiomas no esta garantizado.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones de robustez, lo que dificulta una evaluacion de riesgos.
- Riesgo de alucinacion inherente a los VLM: las descripciones de video pueden inventar detalles no presentes en la imagen.
- La longitud de contexto no esta documentada, lo que complica planificar la duracion maxima de video procesable en streaming.
- Las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus dependencias deben verificarse por separado.
- El repositorio GGUF tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del funcionamiento de estas cuantizaciones.
- No se han publicado cuantizaciones ponderadas/imatrix, que suelen ofrecer mejor calidad por tamano.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/StreamingVLM-GGUF
- Modelo base: https://huggingface.co/mit-han-lab/StreamingVLM
- Pagina de descargas del autor: https://hf.tst.eu/model#StreamingVLM-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/

# mradermacher/drifter-GGUF

## Resumen

`mradermacher/drifter-GGUF` es la coleccion de cuantizaciones en formato GGUF del modelo base `superbird-labs/drifter`, publicada por el usuario mradermacher. No se trata de un modelo entrenado desde cero, sino de una conversion y cuantizacion del checkpoint original en transformers a ficheros GGUF listos para su uso con llama.cpp y derivados (Ollama, LM Studio, entre otros). El modelo base cuenta con 772.845.888 parametros (aproximadamente 773 millones), lo que lo situa en la categoria de modelos pequenos orientados a inferencia en hardware modesto.

La relevancia de esta publicacion radica en que facilita el despliegue local del modelo en GPU de consumo y CPU mediante una bateria amplia de cuantizaciones (desde Q2_K hasta f16, incluyendo variantes IQ), ademas de ficheros `mmproj` que indican soporte multimodal en el modelo base. El repositorio ocupa 8,0 GB en total y acumula 1.586 descargas. La informacion disponible sobre el modelo base es limitada: no se detallan arquitectura interna, datos de entrenamiento ni benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 772.845.888 (aproximadamente 773 M) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones del checkpoint original en transformers/safetensors) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base `superbird-labs/drifter` en la documentacion proporcionada. Los metadatos del Hub indican que el checkpoint original se distribuye con la libreria `transformers`, que el pipeline es conversacional y que existe soporte multimodal evidenciado por la presencia de ficheros `mmproj` (multi-modal projector) en el repositorio de cuantizaciones. El numero de parametros (773 M) sugiere un transformer de escala pequena, pero no se confirma el tipo exacto de arquitectura ni si emplea tecnicas como atencion lineal, SSM o mezcla de expertos.

Tampoco se detallan el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO. La model card del repositorio de cuantizacion es una plantilla estandar de mradermacher centrada en el proceso de cuantizacion (version de cuantizacion 2, conversion desde formato HF con `output_tensor_quantised: 1`), sin informacion tecnica adicional sobre el entrenamiento del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles, segun el pipeline declarado (`conversational`) y la etiqueta `endpoints_compatible`.
- Capacidad multimodal probable: el repositorio incluye ficheros `mmproj` (proyector multimodal) en cuantizaciones Q8_0 y f16, lo que indica que el modelo base puede procesar entradas visuales junto con texto. No se especifica el tipo exacto de modalidad (imagen, video, etc.).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta modo de razonamiento explicito ni etiquetas think.
- Capacidades multilingues limitadas al ingles segun la etiqueta `language: en`.
- No se documenta soporte de agentes ni de audio.

## Casos de uso

- Inferencia local en equipos de consumo: con cuantizaciones Q4_K_M o Q5_K_M de aproximadamente 0,6-0,7 GB, el modelo puede ejecutarse en CPU o en GPU integradas y dedicadas de gama baja mediante llama.cpp u Ollama, lo que lo hace adecuado para prototipos y pruebas sin infraestructura en la nube.
- Asistentes conversacionales ligeros en ingles: el pipeline conversacional y el tamano reducido permiten desplegar un chatbot basico en entornos con recursos limitados, como aplicaciones de escritorio o dispositivos edge.
- Procesamiento multimodal en local: los ficheros `mmproj` habilitan el uso de entradas visuales en llama.cpp, util para tareas de descripcion de imagenes o preguntas sobre imagenes en entornos sin conexion.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes de cuantizacion mas dos proyectores multimodales, lo que permite medir el impacto de la cuantizacion en calidad y velocidad sobre un mismo modelo base.
- Integracion en pipelines de CI para pruebas de regresion: al ser un modelo pequeno y con endpoints compatibles, puede usarse como modelo de prueba en tests automatizados de aplicaciones de IA generativa.
- Educacion e investigacion: su tamano (773 M) y la disponibilidad de cuantizaciones f16 y Q8_0 lo convierten en un sujeto manejable para estudiar el efecto de la cuantizacion en modelos conversacionales y multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 GB (Q2_K) y 0,9 GB (Q8_0) para los pesos cuantizados; aproximadamente 1,7 GB para f16. A esto se suma el overhead de contexto KV cache, no cuantificado en la documentacion.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM puede ejecutar las cuantizaciones mas pequenas; RTX 3060, RTX 4060 o superiores ofrecen margen amplio. En gama profesional, A100 o H100 son innecesarias para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU dedicada moderna (incluso integradas con memoria compartida) y en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, y servidores compatibles con la API de llama.cpp. Para el checkpoint original en transformers, vLLM o TGI serian opciones, aunque no se documenta su soporte para este modelo concreto.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de especificaciones detalladas (contexto, arquitectura, licencia) que permitan una comparativa rigurosa. A continuacion se ofrece una comparativa estructural basada unicamente en el tamano y la disponibilidad en GGUF:

| Modelo | Parametros | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| mradermacher/drifter-GGUF | 773 M | no disponible | no disponible | Si |
| Qwen2.5-0.5B (cuantizado) | 494 M | 32.768 tokens | Apache 2.0 | Si |
| Llama 3.2 1B (cuantizado) | 1.240 M | 128.000 tokens | Llama 3.2 Community | Si |
| SmolLM2-1.7B (cuantizado) | 1.700 M | 8.192 tokens | Apache 2.0 | Si |

La comparativa de rendimiento no esta disponible; los datos de contexto y licencia de los modelos alternativos son orientativos y no provienen de la informacion proporcionada en esta ficha.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Es imprescindible consultar la licencia del modelo base `superbird-labs/drifter` antes de cualquier despliegue en produccion.
- Solo ingles: el modelo no esta entrenado ni evaluado para castellano u otros idiomas, segun la etiqueta `language: en`.
- Riesgo de alulcinacion: al no haber benchmarks ni documentacion sobre el entrenamiento, no se puede evaluar la fiabilidad factual del modelo; en un modelo de 773 M el riesgo de alucinacion es estructuralmente alto.
- Contexto desconocido: no se especifica la longitud de contexto, lo que impide planificar aplicaciones que requieran ventanas largas.
- Cuantizaciones de baja calidad: las variantes Q2_K y Q3_K pueden degradar notablemente la calidad; la propia model card recomienda Q4_K_S, Q4_K_M y Q8_0 como opciones equilibradas o de mayor calidad.
- Sin garantias de soporte: el repositorio es una cuantizacion de terceros (mradermacher) y no cuenta con soporte oficial del autor del modelo base.
- Ausencia de datos de entrenamiento: no se conocen la composicion del dataset ni posibles sesgos heredados, lo que dificulta evaluar riesgos de contenido.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/drifter-GGUF
- Modelo base: https://huggingface.co/superbird-labs/drifter
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/drifter-i1-GGUF
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#drifter-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa del autor de las cuantizaciones: https://www.nethype.de/

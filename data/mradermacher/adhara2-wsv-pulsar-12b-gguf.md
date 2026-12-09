# mradermacher/Adhara2-WSV-Pulsar-12B-GGUF

## Resumen

Adhara2-WSV-Pulsar-12B-GGUF es la distribucion en formato GGUF del modelo Adhara2-WSV-Pulsar-12B, desarrollado originalmente por hoilai-ltd y cuantizado por mradermacher. Se trata de un modelo multimodal de 11.907.350.576 parametros (aproximadamente 11,9 mil millones) orientado a tareas de robotica, modelado del mundo (world model), generacion estructurada y comprension de escenas visuales mediante grafos de escena. La arquitectura declarada en las etiquetas es `gemma4_unified`, lo que sugiere una base derivada de la familia Gemma con adaptaciones para vision y video-texto-a-texto.

El modelo resuelve el problema de dotar a sistemas roboticos y pipelines de percepcion con un modelo capaz de procesar entradas multimodales (imagen, video y texto) y producir salidas estructuradas y discriminativas, en lugar de limitarse a generacion libre de texto. Es relevante para desarrolladores que necesitan integrar percepcion visual y razonamiento sobre escenas dentro de flujos de robotica o agentes, y que prefieren pesos en GGUF para despliegue local con llama.cpp u Ollama.

La licencia es Apache 2.0, lo que facilita el uso comercial. Los idiomas declarados son ingles y chino. El repositorio ocupa 83,7 GB e incluye 12 cuantizaciones estaticas mas dos ficheros mmproj para el componente multimodal. No se han publicado resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4_unified (transformer multimodal, segun etiquetas del autor) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16 (mmproj), Q8_0 (mmproj), Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta `gemma4_unified`, que apunta a una base de la familia Gemma adaptada para unificar modalidades. El modelo se presenta como multimodal con soporte de vision, video-text-to-text y generacion de grafos de escena, ademas de salidas estructuradas y discriminativas. El pipeline declarado es `robotics`, lo que indica que el entrenamiento o el ajuste esta orientado a tareas de percepcion y control en entornos roboticos.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. La cuantizacion fue realizada por mradermacher con `quantize_version: 2` y `output_tensor_quantised: 1`, y no se han generado cuantizaciones ponderadas por imatrix en el momento de la publicacion.

## Capacidades

- Generacion de texto y razonamiento general sobre entradas de texto.
- Comprension visual: procesamiento de imagenes y generacion de grafos de escena.
- Video-text-to-text: interpretacion de secuencias de video junto con instrucciones textuales.
- Salidas estructuradas: el modelo esta etiquetado como `structured-output`, lo que sugiere capacidad de producir JSON u otros formatos estructurados.
- Comportamiento discriminativo: orientado a clasificacion o seleccion entre opciones, no solo a generacion libre.
- Modelado del mundo (`world-model`): representacion de estados y relaciones para razonamiento sobre entornos.
- Soporte multilingue limitado a ingles y chino.
- Capacidad multimodal mediante los ficheros mmproj (proyector vision-lenguaje).
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Percepcion en robotica de manipulacion: el modelo puede procesar imagenes de la escena y generar un grafo de escena que describa objetos, relaciones espaciales y estados, sirviendo como entrada a un planificador de movimientos.
- Navegacion asistida por video: con soporte video-text-to-text, se puede alimentar con secuencias de camara y consultas textuales para identificar obstaculos o rutas, integrandose en el bucle de control de un robot movil.
- Anotacion automatica de datasets roboticos: generar grafos de escena y descripciones estructuradas a partir de video para etiquetar grandes volumenes de datos de entrenamiento.
- Extraccion de informacion estructurada desde imagenes: usar la salida estructurada para convertir capturas de paneles, formularios o escenas en JSON consumible por otros sistemas.
- Clasificacion y filtrado discriminativo: al estar etiquetado como discriminativo, puede emplearse para seleccionar entre candidatos (por ejemplo, elegir la descripcion correcta de una escena entre varias) en pipelines de validacion.
- Prototipado local en estaciones de trabajo: gracias a las cuantizaciones Q4_K_S y Q4_K_M (7,1 y 7,5 GB), se puede desplegar en una GPU de consumo para pruebas de percepcion sin depender de la nube.
- Investigacion en modelado del mundo: usar el modelo como componente de prediccion de estados en entornos simulados para experimentos de aprendizaje por refuerzo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5 GB con Q2_K, 7-8 GB con Q4_K_S/Q4_K_M, 10 GB con Q6_K y 13 GB con Q8_0. Los ficheros mmproj anaden 0,2-0,3 GB para el componente multimodal.
- GPU recomendadas: A100 o H100 para despliegue de alta concurrencia con Q8_0; RTX 4090 (24 GB) para Q6_K o Q8_0 con holgura; RTX 3090/4080 (16-24 GB) para Q5_K_M o Q6_K.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando Q4_K_S o Q4_K_M; en tarjetas de 6 GB con Q3_K_M o IQ4_XS.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si se dispone de la version no cuantizada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (robotica multimodal con salidas estructuradas) ni datos de rendimiento que permitan una comparacion fundamentada.

## Limitaciones y advertencias

- Solo se declaran idiomas ingles y chino; el rendimiento en castellano no esta garantizado.
- No se han publicado benchmarks, por lo que no hay evidencia publica de calidad frente a alternativas.
- El modelo esta etiquetado como discriminativo y de salida estructurada; puede no comportarse como un chatbot generalista.
- Riesgo de alucinacion en descripciones de escenas y grafos de escena, especialmente con cuantizaciones bajas (Q2_K, Q3_K_S).
- Las cuantizaciones Q2_K y Q3_K_S pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para produccion.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base hoilai-ltd/Adhara2-WSV-Pulsar-12B antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por la comunidad.
- No se especifica la longitud de contexto, lo que impide planificar cargas de contexto largo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Adhara2-WSV-Pulsar-12B-GGUF
- Modelo base: https://huggingface.co/hoilai-ltd/Adhara2-WSV-Pulsar-12B
- Pagina de overview de cuantizaciones: https://hf.tst.eu/model#Adhara2-WSV-Pulsar-12B-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad por cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/

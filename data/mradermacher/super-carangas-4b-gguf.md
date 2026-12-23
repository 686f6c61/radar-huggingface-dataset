# mradermacher/Super-Carangas-4B-GGUF

## Resumen

Super-Carangas-4B-GGUF es la version cuantizada en formato GGUF del modelo Super-Carangas-4B, desarrollado originalmente por Carangueijo-Labs y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 4.200 millones de parametros, orientado principalmente al portugues de Brasil (pt-br) y con soporte secundario de ingles, disenado para tareas conversacionales.

El modelo base emplea tecnicas de weight-space programming y destilacion, segun las etiquetas de la model card, lo que sugiere un proceso de ajuste o fusion de pesos sobre un modelo previo en lugar de un entrenamiento desde cero. Su relevancia practica radica en que la version GGUF permite ejecutar un modelo de 4B en hardware de consumo mediante llama.cpp y derivados (Ollama, LM Studio, etc.), con cuantizaciones que van desde 2,1 GB (Q2_K) hasta 8,5 GB (f16).

La ficha se centra en la version cuantizada distribuida por mradermacher, ya que la informacion disponible proviene de su repositorio en Hugging Face. No se dispone de datos detallados sobre arquitectura interna, datos de entrenamiento ni benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de 4B segun metadatos; detalles internos no disponibles) |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | portugues (pt, pt-br), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (version cuantizada); el modelo base en formato transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Los metadatos indican que se trata de un modelo de 4.205.751.296 parametros con pipeline de transformers y que el modelo base es Carangueijo-Labs/Super-Carangas-4B. Las etiquetas de la model card mencionan "weight-space-programming" y "distillation", lo que apunta a que el modelo se obtuvo mediante tecnicas de programacion en el espacio de pesos (posiblemente fusion o ajuste de pesos) y destilacion, en lugar de un entrenamiento completo desde cero.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La cuantizacion GGUF fue realizada por mradermacher con quantize_version 2 y conversion de tipo hf, generando cuantizaciones estaticas (no se indican cuantizaciones ponderadas o imatrix disponibles en el momento de la publicacion).

## Capacidades

- Generacion de texto conversacional en portugues de Brasil e ingles.
- Capacidad de dialogo multi-turno (etiqueta "conversational" en los metadatos).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a portugues e ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Razonamiento, codigo y matematicas: no se documentan capacidades especificas en la informacion disponible.

## Casos de uso

- Asistentes conversacionales en portugues de Brasil: el modelo esta orientado a pt-br y puede emplearse en chatbots de atencion al cliente o asistentes virtuales para usuarios brasileños, aprovechando su licencia Apache 2.0 para despliegue comercial.
- Ejecucion local en hardware de consumo: gracias a las cuantizaciones GGUF (desde 2,1 GB en Q2_K hasta 4,6 GB en Q8_0), puede desplegarse en portatiles o equipos de sobremesa con GPU modesta mediante llama.cpp u Ollama, sin necesidad de infraestructura en la nube.
- Prototipado rapido de aplicaciones de NLP en portugues: investigadores y desarrolladores pueden integrar el modelo en pipelines de transformers o llama.cpp para experimentar con generacion de texto en pt-br antes de escalar a modelos mayores.
- Traduccion y generacion bilingue portugues-ingles: al soportar ambos idiomas, puede usarse en tareas de generacion de contenido o resumenes que requieran alternar entre pt y en.
- Educacion y formacion: el modelo puede servir como base para demostraciones de cuantizacion GGUF y despliegue local en cursos de IA, dado su tamano manejable y su licencia permisiva.
- Experimentacion con tecnicas de weight-space programming: al estar etiquetado como resultado de destilacion y programacion de pesos, puede interesar a investigadores que estudien estas tecnicas comparando el modelo con su base.
- Despliegue en entornos con recursos limitados: la cuantizacion Q4_K_M (2,8 GB) ofrece un equilibrio entre calidad y tamano adecuado para servidores modestos o dispositivos edge con GPU integrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,1 GB (Q2_K) y 8,5 GB (f16) solo para los pesos; hay que sumar el espacio para el contexto KV cache, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: no se especifican en la informacion; por tamano, el modelo cabe en GPUs consumer como RTX 3060 (12 GB), RTX 4070 (12 GB) o RTX 4090 (24 GB) en cuantizaciones Q4 a Q8. En GPUs de datacenter como A100 o H100 el modelo ocupa una fraccion minima de memoria.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM usando cuantizaciones Q4_K_S o Q4_K_M (2,7-2,8 GB); en Q8_0 requiere unos 5 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; el modelo base puede usarse con transformers.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo comparte categoria (4B, licencia Apache 2.0, enfocado en portugues) con otros modelos pequenos multilingues, pero no hay datos suficientes para una comparativa cuantitativa rigurosa.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Super-Carangas-4B-GGUF | ~4,2B | no disponible | pt, en | Apache 2.0 | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al estar orientado a portugues de Brasil, puede presentar sesgos culturales y linguisticos propios de ese dominio.
- Riesgo de alucinacion: no se han publicado evaluaciones; como modelo de 4B, cabe esperar una tasa de alucinacion mayor que en modelos de mayor tamano, aunque no hay datos que lo confirmen.
- Limitaciones de contexto o idioma: el soporte linguistico se limita a portugues e ingles; la longitud de contexto no esta documentada, lo que impide planificar aplicaciones que requieran ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene revisar la licencia del modelo base (Carangueijo-Labs/Super-Carangas-4B) por si impusiera condiciones adicionales.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K_M estan marcadas por el autor como de menor calidad; se recomienda Q4_K_S, Q4_K_M o superiores para uso en produccion. No hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion, lo que puede afectar la calidad en cuantizaciones bajas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicacion reciente y sin validacion comunitaria extensa.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Super-Carangas-4B-GGUF
- Modelo base: https://huggingface.co/Carangueijo-Labs/Super-Carangas-4B
- Pagina de resumen del modelo en hf.tst.eu: https://hf.tst.eu/model#Super-Carangas-4B-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/

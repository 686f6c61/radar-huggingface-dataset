# mradermacher/Ling-3.2-air-i1-GGUF

## Resumen

Ling-3.2-air-i1-GGUF es una coleccion de cuantizaciones GGUF del modelo base inclusionAI/Ling-3.2-air, publicada por el cuantizador mradermacher. El modelo original es un transformer multimodal (vision y lenguaje) de aproximadamente 127.500 millones de parametros, orientado a conversacion e inferencia local. Esta version concreta no introduce cambios arquitectonicos: su valor esta en ofrecer los pesos en formatos comprimidos con calibracion imatrix, lo que permite ejecutar un modelo de gran tamano en hardware de gama alta mediante llama.cpp y derivados.

La relevancia de esta ficha radica en que el repositorio incluye un abanico amplio de cuantizaciones (desde i1-Q2_K de 46,6 GB hasta i1-Q6_K de 104,9 GB), lo que da al desarrollador control real sobre el compromiso entre calidad, VRAM y velocidad. El modelo base declara licencia MIT, un dato poco habitual en modelos de esta escala y que facilita su adopcion comercial.

Conviene subrayar que esta publicacion es una derivacion, no un modelo entrenado desde cero: cualquier evaluacion de capacidades debe remitirse al modelo original inclusionAI/Ling-3.2-air. La informacion disponible sobre arquitectura interna, datos de entrenamiento y benchmarks del modelo base no esta incluida en la model card de esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal de lenguaje y vision; detalles no incluidos en la model card) |
| Parametros totales | 127.486.405.600 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix y cuantizaciones estaticas en el repo hermano) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | GGUF (con calibracion imatrix); el modelo base usa safetensors |
| Tamano del repositorio | 993,0 GB |
| Cuantizacion mas pequena | i1-Q2_K, 46,6 GB |
| Cuantizacion mas grande | i1-Q6_K, 104,9 GB (dividida en 3 partes) |
| Modelo base | inclusionAI/Ling-3.2-air |
| Libreria declarada | transformers |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada. La model card de esta cuantizacion unicamente identifica el modelo de origen (inclusionAI/Ling-3.2-air) y describe el proceso de cuantizacion, sin detallar si se trata de un transformer denso, un MoE, un modelo hibrido ni cuales son sus mecanismos de atencion. El recuento de parametros (127.486.405.600) corresponde a los pesos en safetensors del modelo base.

En cuanto al proceso de esta publicacion, se trata de cuantizaciones ponderadas con fichero imatrix (importancia matrix), generadas con la herramienta de mradermacher a partir del modelo original. La model card indica que se ha empleado quantize_version 2 y output_tensor_quantised 1, y que el repositorio incluye un fichero imatrix de 1,1 GB para que terceros puedan generar sus propias cuantizaciones. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO, ya que esa informacion pertenece al modelo base y no se reproduce aqui.

## Capacidades

- Generacion de texto conversacional: el tag "conversational" de Hugging Face y la orientacion del modelo base apuntan a un uso principal de dialogo multi-turno.
- Procesamiento multimodal: la model card califica explicitamente el modelo como "vision model", por lo que se espera soporte de entrada de imagenes ademas de texto. Los ficheros mmproj, si existen, se alojan en el repositorio estatico hermano.
- Inferencia local en GGUF: compatible con el ecosistema llama.cpp y con las herramientas que consumen este formato.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere que el modelo puede servirse a traves de infraestructura de endpoints compatible.
- Capacidades especificas de razonamiento, codigo, matematicas, tool calling, agentes o modo thinking: no disponibles en la informacion proporcionada.
- Capacidades multilingues: la model card declara unicamente ingles ("en").

## Casos de uso

- Despliegue conversacional autoalojado: usar la cuantizacion i1-Q4_K_M (77,1 GB) como backend de un asistente de chat en infraestructura propia, aprovechando que el formato GGUF permite ejecucion sin dependencias de frameworks de servido complejos.
- Procesamiento de documentos con imagen: al tratarse de un modelo de vision, puede emplearse para tareas de comprension de capturas, diagramas o documentos escaneados combinados con instrucciones en lenguaje natural, siempre que se disponga del fichero mmproj correspondiente del repositorio estatico.
- Experimentacion e investigacion: el fichero imatrix de 1,1 GB y la disponibilidad de cuantizaciones desde Q2 hasta Q6 permiten estudiar el impacto de la compresion en la calidad de salida sobre un modelo de 127.500 millones de parametros.
- Evaluacion comparativa de cuantizaciones: un equipo puede desplegar i1-IQ3_S (55,2 GB) e i1-Q4_K_S (72,5 GB) en paralelo para medir la degradacion de perplexidad y decidir el punto de equilibrio para su caso concreto.
- Fine-tuning o destilacion sobre el modelo base: dado que el modelo original se distribuye con licencia MIT y pesos safetensors, es posible partir de el para ajustes posteriores y usar estas cuantizaciones como referencia de inferencia.
- Servicio de inferencia por lotes en GPU de gama alta: con la version i1-Q6_K (104,9 GB, en tres partes) se puede montar un nodo de inferencia de alta fidelidad para tareas de generacion masiva donde la calidad prima sobre el coste por token.
- Prototipado en estaciones de trabajo con multiples GPU: las cuantizaciones Q3 y Q4 caben en configuraciones de 2 a 4 GPU profesionales, lo que permite validar productos sobre un modelo grande antes de escalar a infraestructura mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas el overhead de contexto y cache KV. Como referencia, i1-Q2_K ronda los 47 GB, i1-Q4_K_M los 77 GB e i1-Q6_K los 105 GB.
- GPU recomendadas: para las cuantizaciones Q4 y superiores se necesitan configuraciones multi-GPU con A100 80 GB, H100 80 GB o similares; las cuantizaciones Q2 y Q3 pueden caber en 2x A100 40 GB o 2x RTX 4090 de 24 GB con reparto de capas, aunque con margen ajustado.
- GPU de consumo: no cabe en una unica RTX 4090 (24 GB) ni en una RTX 3090. Solo es viable en configuraciones multi-GPU de consumo con reparto de capas, y con latencias elevadas.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el tag endpoints_compatible sugiere integracion con infraestructura de endpoints. vLLM y TGI no consumen GGUF de forma nativa, por lo que para esos motores habria que usar el modelo base en safetensors.
- Latencia y throughput: no disponibles. Dependeran fuertemente del numero de GPU, del ancho de banda de memoria y de la cuantizacion elegida; a mayor compresion, mayor velocidad pero menor calidad.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento del modelo base ni de alternativas comparables de la misma categoria, por lo que no es posible establecer una comparativa rigurosa sin inventar cifras.

## Limitaciones y advertencias

- Esta publicacion es una cuantizacion, no un modelo original: la calidad final depende del modelo base y de la agresividad de la compresion. Las versiones Q2 e IQ2 degradan notablemente la salida.
- Idioma: la model card declara unicamente ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de gran escala; no se han publicado evaluaciones especificas en la informacion disponible.
- Sesgos: no documentados en la model card; deben asumirse los del corpus de entrenamiento del modelo base, sobre el que no se aporta detalle.
- Vision: los ficheros mmproj necesarios para el procesamiento de imagenes no estan en este repositorio, sino en el repositorio estatico hermano; sin ellos, el modelo funciona solo como texto.
- Licencia MIT: permite uso comercial, pero conviene verificar los terminos del modelo base inclusionAI/Ling-3.2-air por si existieran condiciones adicionales no reflejadas en esta derivacion.
- Tamano del repositorio: 993 GB en total; la descarga selectiva de una sola cuantizacion es imprescindible para un uso practico.
- Sin datos de benchmarks ni de contexto maximo: no es posible planificar cargas de contexto largo sin consultar la documentacion del modelo base.

## Enlaces

- Repositorio de esta cuantizacion: https://huggingface.co/mradermacher/Ling-3.2-air-i1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Cuantizaciones estaticas del mismo modelo: https://huggingface.co/mradermacher/Ling-3.2-air-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Ling-3.2-air-i1-GGUF
- Guia de uso de GGUF (README de referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de tipos de cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones y FAQ del cuantizador: https://huggingface.co/mradermacher/model_requests

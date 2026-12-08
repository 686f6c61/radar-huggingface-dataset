# mradermacher/Qwen4-35B-A3B-heretic-uncensored-i1-GGUF

## Resumen

Qwen4-35B-A3B-heretic-uncensored-i1-GGUF es una cuantizacion GGUF, generada con imatrix, del modelo aimeri/Qwen4-35B-A3B-heretic-uncensored, que a su vez deriva del Qwen4-35B-A3B de Alibaba. La variante heretic-uncensored se ha sometido a un proceso de abliteration/decensoring para reducir los rechazos y el filtrado de contenido del modelo original. El resultado es un modelo conversacional de arquitectura MoE (mezcla de expertos) con 56.376.690.560 parametros totales, del que solo una fraccion (los 3B activos que indica el nombre) se computa por token.

El trabajo de cuantizacion lo firma mradermacher, un autor habitual en el ecosistema GGUF, y se distribuye bajo licencia Apache 2.0. El repositorio ocupa 697,8 GB e incluye un amplio abanico de cuantizaciones (desde IQ1_S hasta Q6_K), lo que permite desplegar el modelo en hardware muy diverso, desde estaciones de trabajo con GPU de gama alta hasta equipos consumer con memoria unificada.

La relevancia actual es doble: por un lado, ofrece una via practica de ejecutar un MoE de gran tamano en local mediante llama.cpp y formatos GGUF; por otro, la variante uncensored interesa a quienes necesitan un modelo con menos restricciones de rechazo para investigacion, generacion creativa o entornos controlados donde el filtrado por defecto resulta limitante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos); nombre con 35B totales y 3B activos |
| Parametros totales | 56.376.690.560 (dato real de safetensors del modelo base) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | imatrix, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_M, Q3_K_S, IQ3_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (y variantes estaticas en el repo hermano) |
| Idiomas soportados | ingles (language: en en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE). La nomenclatura 35B-A3B indica que el modelo tiene del orden de 35.000 millones de parametros totales pero solo activa aproximadamente 3.000 millones por token, lo que reduce el coste computacional de la inferencia frente a un modelo denso del mismo tamano. El dato real de safetensors (56.376.690.560 parametros) es superior al que sugiere el nombre, algo habitual cuando se incluyen embeddings y capas no expertas en el recuento total.

La variante heretic-uncensored se ha obtenido mediante tecnicas de abliteration/decensoring sobre el Qwen4-35B-A3B original, orientadas a eliminar o atenuar las capas y direcciones de activacion asociadas al rechazo de peticiones. No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de tokens, ni sobre si hubo fases de RLHF o DPO especificas para esta variante. La cuantizacion i1 de mradermacher emplea un fichero imatrix para ponderar la importancia de los tensores durante la cuantizacion, lo que mejora la calidad frente a cuantizaciones estaticas del mismo tamano.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento y respuesta a instrucciones, heredado del Qwen4 base.
- Capacidad multimodal: la model card indica explicitamente que es un modelo de vision y que los ficheros mmproj, si existen, estan en el repositorio estatico hermano.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible; probable por herencia del Qwen4 base, pero no verificable.
- Comportamiento menos restrictivo que el modelo original gracias al proceso de decensoring: menor tasa de rechazos ante peticiones que el modelo base filtraria.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan modos especiales de razonamiento (thinking mode) ni soporte de audio en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar el comportamiento de un modelo abliterated frente al original, comparando tasas de rechazo y calidad de respuesta en el mismo conjunto de prompts.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa que aborde temas sensibles y que el modelo original rechazaria; adecuado porque el decensoring reduce los bloqueos por politica de contenido.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (37 GB) o Q5_K_M (41,9 GB) permiten ejecutar el modelo en equipos con 48-64 GB de memoria unificada o VRAM, sin depender de la nube.
- Prototipado de asistentes conversacionales: el formato GGUF se integra con llama.cpp, Ollama y servidores compatibles con la API de OpenAI, lo que facilita montar un endpoint conversacional en ingles para pruebas internas.
- Analisis de documentos e imagenes: al ser un modelo de vision, puede emplearse en tareas de descripcion de imagenes o extraccion de informacion de capturas, siempre que se descarguen los ficheros mmproj del repositorio estatico.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece mas de veinte variantes de cuantizacion, lo que permite medir el impacto de la compresion en calidad y velocidad sobre el mismo modelo base en un banco de pruebas controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: IQ1_S ~20,8 GB; IQ2_M ~25 GB; IQ3_M ~28,2 GB; Q4_K_M ~37 GB; Q5_K_M ~41,9 GB; Q6_K por encima de 42 GB (tamano exacto no listado en el fragmento disponible).
- GPU recomendadas: A100 40/80 GB o H100 para las cuantizaciones altas con contexto largo; RTX 4090 (24 GB) solo admite las cuantizaciones mas agresivas (IQ1/IQ2) y con contexto reducido.
- Cabe en GPU consumer: si, en RTX 4090 o 3090 solo con IQ1_S/IQ1_M/IQ2_XXS y asumiendo posible offload a RAM; en equipos con memoria unificada (Apple Silicon de 64 GB o mas) caben Q4_K_M y Q5_K_M con holgura.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con la API de OpenAI y cualquier runtime que soporte GGUF; el modelo base puede servirse con vLLM o TGI si se usa el repositorio en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-heretic-uncensored-i1-GGUF (este) | 56,4B totales | 3B | no disponible | Apache 2.0 | GGUF |
| aimeri/Qwen4-35B-A3B-heretic-uncensored (base sin cuantizar) | 56,4B totales | 3B | no disponible | Apache 2.0 | safetensors |
| mradermacher/Qwen4-35B-A3B-heretic-uncensored-GGUF (cuantizaciones estaticas) | 56,4B totales | 3B | no disponible | Apache 2.0 | GGUF |
| Qwen4-35B-A3B original (sin decensoring) | 35B nominales | 3B | no disponible | Apache 2.0 | safetensors |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El proceso de abliteration/decensoring puede degradar la calidad general del modelo y aumentar la probabilidad de respuestas toxicas, sesgadas o inapropiadas; no es apto para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la cuantizacion agresiva (IQ1, IQ2) incrementa ademas la perdida de calidad.
- Idiomas: la model card solo declara ingles; el rendimiento en castellano no esta garantizado.
- Longitud de contexto no documentada; no debe asumirse una ventana concreta sin verificacion.
- Uso comercial permitido por la licencia Apache 2.0, pero la ausencia de filtros de seguridad traslada al desplegador toda la responsabilidad legal y etica sobre el contenido generado.
- Las cuantizaciones de menor tamano (IQ1_S, IQ2_XXS) estan marcadas por el propio autor como de calidad muy baja o "para desesperados"; no son recomendables en produccion.
- El repositorio ocupa 697,8 GB; la descarga completa no es practica y conviene bajar solo la cuantizacion necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-heretic-uncensored-i1-GGUF
- Modelo base sin cuantizar: https://huggingface.co/aimeri/Qwen4-35B-A3B-heretic-uncensored
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen4-35B-A3B-heretic-uncensored-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-heretic-uncensored-i1-GGUF
- Licencia del modelo Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF

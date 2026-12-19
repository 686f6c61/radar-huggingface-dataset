# mradermacher/Qwen2.5-VL-32B-Instruct-abliterated-GGUF

## Resumen

Qwen2.5-VL-32B-Instruct-abliterated-GGUF es la version cuantizada en formato GGUF del modelo multimodal Qwen2.5-VL-32B-Instruct-abliterated, un derivado "abliterated" (con los mecanismos de rechazo suprimidos) del modelo vision-lenguaje Qwen2.5-VL-32B de Alibaba. La cuantizacion la realiza mradermacher, un conocido generador de quants GGUF para llama.cpp, y esta pensada para ejecutar el modelo en hardware de consumo o servidores modestos sin necesidad de GPU de gran capacidad.

El modelo base tiene 32.763.876.352 parametros (aproximadamente 32,8 mil millones) y combina comprension de imagenes con generacion de texto e instrucciones. Al estar en formato GGUF con cuantizaciones desde Q2_K (12,4 GB) hasta Q8_0 (34,9 GB), permite desplegar un modelo de 32B en GPUs de 16-24 GB usando cuantizaciones de 4-5 bits, algo inviable con los pesos originales en bfloat16.

La relevancia actual radica en que ofrece capacidades multimodales de nivel 32B en entornos locales, con la particularidad de estar "abliterated", es decir, con las capas de rechazo modificadas para reducir negativas a peticiones, lo que interesa a quienes necesitan modelos sin filtros para investigacion, red teaming o generacion creativa sin restricciones. El repo acumula 5990 descargas y fue creado en abril de 2025.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), base Qwen2.5-VL |
| Parametros totales | 32.763.876.352 (~32,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (segun metadatos del Hub) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (multi-part y mmproj para el proyector multimodal) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de la familia Qwen2.5-VL, con un codificador de vision acoplado a un modelo de lenguaje de 32B mediante un proyector (mmproj). La version "abliterated" proviene de huihui-ai, que aplica tecnicas de abliteration (direcciones de rechazo eliminadas del espacio de activaciones) sobre el modelo Instruct original de Qwen. No se dispone de datos detallados sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

La cuantizacion GGUF realizada por mradermacher usa el formato de llama.cpp, con quants estaticos y una version separada de quants con imatrix (weighted/imatrix) disponible en otro repositorio. El proyector multimodal se distribuye como archivo mmproj independiente (Q8_0 o f16), necesario para procesar imagenes. No se documentan innovaciones tecnicas adicionales especificas de esta cuantizacion mas alla de las propias del formato GGUF.

## Capacidades

- Generacion de texto e instrucciones en ingles (idioma declarado en metadatos).
- Comprension de imagenes y razonamiento visual (multimodal, requiere cargar el mmproj).
- Razonamiento y resolucion de problemas de nivel 32B.
- Generacion de codigo y matematicas (heredado de Qwen2.5-VL-32B-Instruct).
- Conversacion multi-turno (tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Al estar abliterated, reduce los rechazos ante peticiones que el modelo original filtraria.
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Analisis de imagenes en local: el modelo puede describir, clasificar y responder preguntas sobre imagenes cargando el mmproj junto al GGUF, util para pipelines de inspeccion visual sin enviar datos a la nube.
- Asistente de codigo en estaciones de trabajo: con cuantizacion Q4_K_M (20 GB) puede ejecutarse en una RTX 4090 o A6000 y asistir en generacion y revision de codigo en ingles.
- Investigacion en seguridad y red teaming: la variante abliterated permite estudiar respuestas del modelo sin las capas de rechazo, util para evaluar robustez y sesgos.
- Generacion creativa sin filtros: escritura de ficcion, guiones o contenido donde el modelo original rechazaria ciertas tematicas.
- Procesamiento de documentos con imagenes: extraccion de informacion de capturas, formularios o diagramas combinando vision y texto.
- Despliegue en servidores con VRAM limitada: las cuantizaciones Q2_K (12,4 GB) y Q3_K (14,5-17,3 GB) permiten ejecutar un 32B en GPUs de 16 GB, algo imposible con pesos completos.
- Educacion e investigacion academica: ejecucion local de un modelo multimodal grande sin costes de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una grafica comparativa de perplejidad entre tipos de cuantizacion (enlace externo) y no reporta MMLU, HumanEval, GSM8K ni metricas multimodales para esta version cuantizada.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K ~12,4 GB; Q3_K_S ~14,5 GB; Q3_K_M ~16,0 GB; Q3_K_L ~17,3 GB; IQ4_XS ~18,0 GB; Q4_K_S ~18,9 GB; Q4_K_M ~20,0 GB; Q5_K_S ~22,7 GB; Q5_K_M ~23,4 GB; Q6_K ~27,0 GB; Q8_0 ~34,9 GB. Añadir ~0,8-1,5 GB para el mmproj.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M/Q5_K_M; A6000 (48 GB) o A100 (40/80 GB) para Q6_K y Q8_0; GPUs de 16 GB (RTX 4080, A4000) para Q2_K/Q3_K.
- Cabe en GPU de consumo: si, en RTX 4090 con cuantizaciones de 4-5 bits; en GPUs de 16 GB solo con cuantizaciones de 2-3 bits (con perdida de calidad).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el tag endpoints_compatible sugiere uso via endpoints tipo OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen2.5-VL-32B-Instruct-abliterated-GGUF (este) | ~32,8B | no disponible | Si | Apache 2.0 | GGUF |
| huihui-ai/Qwen2.5-VL-32B-Instruct-abliterated (base) | ~32,8B | no disponible | Si | Apache 2.0 | safetensors |
| Qwen2.5-VL-32B-Instruct (original) | ~32,8B | no disponible | Si | Apache 2.0 | safetensors |
| Qwen2.5-VL-32B-Instruct-abliterated-i1-GGUF (imatrix) | ~32,8B | no disponible | Si | Apache 2.0 | GGUF (imatrix) |

La diferencia principal frente al modelo base es el formato GGUF y las cuantizaciones, que reducen el requisito de VRAM de ~65 GB (bfloat16) a 12-35 GB. Frente al original de Qwen, la version abliterated elimina los mecanismos de rechazo. Frente a la version i1-GGUF del mismo autor, esta usa quants estaticos en lugar de imatrix (mayor calidad en los i1).

## Limitaciones y advertencias

- El modelo esta "abliterated": se han suprimido los mecanismos de rechazo, por lo que puede generar contenido que el modelo original filtraria. No es apto para aplicaciones orientadas al publico sin moderacion adicional.
- Riesgo de alucinacion inherente a modelos de 32B, especialmente en tareas visuales complejas o con imagenes de baja calidad.
- Idioma declarado: solo ingles en los metadatos; el rendimiento en castellano no esta garantizado ni documentado.
- La cuantizacion introduce perdida de calidad, especialmente en Q2_K y Q3_K; para produccion se recomienda Q4_K_M o superior.
- La licencia Apache 2.0 permite uso comercial, pero el caracter abliterated puede implicar riesgos legales o reputacionales segun el uso.
- El repo ocupa 226,1 GB en total por incluir todas las cuantizaciones; descargar solo el archivo necesario.
- No se documentan benchmarks ni evaluaciones de seguridad de la version abliterated.
- Requiere cargar el mmproj para funcionalidad multimodal; sin el, solo funciona como modelo de texto.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/mradermacher/Qwen2.5-VL-32B-Instruct-abliterated-GGUF
- Modelo base abliterated: https://huggingface.co/huihui-ai/Qwen2.5-VL-32B-Instruct-abliterated
- Quants imatrix del mismo autor: https://huggingface.co/mradermacher/Qwen2.5-VL-32B-Instruct-abliterated-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen2.5-VL-32B-Instruct-abliterated-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos del autor: https://huggingface.co/mradermacher/model_requests

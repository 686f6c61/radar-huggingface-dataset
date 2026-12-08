# mradermacher/Qwen4-35B-A3B-heretic-uncensored-GGUF

## Resumen

Qwen4-35B-A3B-heretic-uncensored-GGUF es la version cuantizada en formato GGUF del modelo aimeri/Qwen4-35B-A3B-heretic-uncensored, un derivado "abliterated" o "decensored" del Qwen4-35B-A3B de Alibaba. El trabajo de cuantizacion lo firma mradermacher, un creador habitual de quants para llama.cpp, que publica tanto versiones estaticas (este repositorio) como versiones con imatrix en un repositorio hermano. El modelo base emplea una arquitectura Mixture-of-Experts (MoE) con 35 mil millones de parametros nominales y aproximadamente 3 mil millones activos por token, segun indica el nombre comercial del checkpoint.

La particularidad del checkpoint es que ha sido sometido a un proceso de "abliteration": una tecnica que identifica y neutraliza la direccion residual asociada al rechazo en el espacio de activaciones del transformer, de modo que el modelo deja de producir respuestas de negativa ante peticiones que el modelo original rechazaria. Esto lo hace atractivo para investigacion sobre alineamiento, red teaming y aplicaciones donde las restricciones del modelo base resultan un obstaculo, pero tambien lo convierte en un modelo con riesgos de seguridad y de reputacion considerables.

Este repositorio concreto ofrece unicamente los pesos cuantizados en GGUF (desde Q2_K hasta Q8_0, ademas de los ficheros mmproj para capacidades multimodales), no los pesos originales en safetensors. El modelo se distribuye bajo licencia Apache 2.0 heredada del Qwen4 original, y esta pensado para su uso con llama.cpp y derivados (Ollama, LM Studio, KoboldCpp, etc.).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun nomenclatura del modelo base |
| Parametros totales | 56.376.690.560 (dato real de safetensors del modelo base); el nombre comercial indica 35B nominales |
| Parametros activos | Aproximadamente 3B por token (segun el sufijo A3B del nombre) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles (etiqueta `en` en la model card); otros no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (este repositorio); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts, tal como indica la etiqueta `moe` y el sufijo A3B del nombre (35B totales, 3B activos). El checkpoint original Qwen4-35B-A3B procede de Alibaba; sobre el se aplico un proceso de abliteration que dio lugar a la variante "heretic-uncensored". No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO adicionales tras la abliteration.

La innovacion tecnica del repositorio es la cuantizacion: mradermacher aplica el pipeline de llama.cpp con `quantize_version: 2` y `output_tensor_quantised: 1`, generando quants estaticos (sin imatrix) que van desde 25,7 GB (Q2_K) hasta 60,4 GB (Q8_0). Los ficheros `mmproj` (multimodal projection) en Q8_0 y f16 indican que el modelo base conserva capacidades de vision, aunque no se detalla el codificador visual empleado ni la resolucion de imagen soportada. Existe un repositorio hermano con quants ponderados por imatrix (`Qwen4-35B-A3B-heretic-uncensored-i1-GGUF`) para quienes priorizan calidad sobre velocidad de generacion.

## Capacidades

- Generacion de texto conversacional en ingles, con modo conversacional declarado en las etiquetas del repositorio.
- Razonamiento y respuesta a instrucciones heredados del Qwen4-35B-A3B base, aunque sin garantia de conservacion tras la abliteration.
- Capacidades multimodales: la presencia de ficheros `mmproj` sugiere soporte de entrada de imagenes, si bien no se documenta en detalle.
- Comportamiento "uncensored": el modelo evita las respuestas de rechazo tipicas del modelo alineado original, lo que amplia el espacio de respuestas ante prompts sensibles.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles; el resto no disponible.
- Capacidad especial de "thinking mode": no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento y abliteration: el modelo permite estudiar como varia la tasa de rechazo y la utilidad percibida al eliminar la direccion de rechazo, comparando respuestas con el Qwen4 original en el mismo conjunto de prompts.
- Red teaming y evaluacion de seguridad: util para generar respuestas que un modelo alineado bloquearia y asi probar clasificadores de contenido, filtros y sistemas de moderacion en produccion.
- Generacion creativa sin restricciones tematicas: escritura de ficcion, guiones o narrativa con tematicas adultas o controvertidas donde el modelo base se negaria, desplegado en local con llama.cpp u Ollama.
- Analisis de documentos sensibles en local: al ejecutarse en GGUF sobre hardware propio, permite procesar material confidencial sin enviarlo a APIs externas, con la ventaja de privacidad que ello conlleva.
- Experimentacion multimodal en estacion de trabajo: los ficheros mmproj permiten probar tareas de imagen-texto (descripcion, VQA) en local con llama.cpp, aunque con la cautela de que la calidad multimodal no esta documentada.
- Prototipado rapido de chatbots sin filtros para pruebas internas: util en entornos de desarrollo donde se necesita un modelo que no bloquee consultas de prueba y se quiere evitar la latencia y el coste de APIs comerciales.
- Fine-tuning posterior sobre el checkpoint cuantizado: aunque el GGUF no es el formato ideal, sirve para evaluacion previa antes de invertir en el ajuste del modelo en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (peso de los pesos, sin contar KV cache): Q2_K ~25,7 GB; Q3_K_S ~27,9 GB; Q3_K_M ~29,6 GB; Q3_K_L ~31,0 GB; IQ4_XS ~31,8 GB; Q4_K_S ~35,3 GB; Q4_K_M ~36,7 GB; Q5_K_S ~40,8 GB; Q5_K_M ~41,6 GB; Q6_K ~51,8 GB; Q8_0 ~60,4 GB.
- Los ficheros mmproj anaden 0,7 GB (Q8_0) o 1,0 GB (f16) si se usa la parte multimodal.
- GPU recomendadas: para Q4_K_M o Q5_K_M, una RTX 4090 (24 GB) no basta para cargar todo el modelo en VRAM; se requiere offload parcial a RAM o GPUs de 48 GB o mas (A6000, A100 40/80 GB, H100). Para Q2_K o Q3_K_S, una RTX 4090 con offload parcial o una RTX 3090/4090 de 24 GB con CPU offload es viable.
- Cabe en GPU consumer (24 GB) solo con cuantizaciones muy agresivas y offload parcial a RAM del sistema; el rendimiento dependera del ancho de banda de la memoria RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp, text-generation-webui con backend llama.cpp. vLLM y TGI no soportan GGUF de forma nativa en el momento de redactar esta ficha; para esos motores habria que usar el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependeran del grado de offload, del ancho de banda de la RAM y de la GPU empleada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-heretic-uncensored-GGUF (este) | ~56,4B totales, ~3B activos | No disponible | Apache 2.0 | GGUF | Version abliterated y cuantizada |
| aimeri/Qwen4-35B-A3B-heretic-uncensored | ~56,4B totales, ~3B activos | No disponible | Apache 2.0 | Safetensors | Modelo base sin cuantizar del que deriva este |
| Qwen/Qwen4-35B-A3B | ~56,4B totales, ~3B activos | No disponible | Apache 2.0 | Safetensors | Modelo original alineado de Alibaba, con rechazo ante prompts sensibles |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El proceso de abliteration degrada la alineacion de seguridad: el modelo puede producir contenido violento, sexual, ilegal o danino sin las salvaguardas del Qwen4 original. No es apto para despliegues publicos sin moderacion externa.
- La abliteration tambien puede degradar capacidades generales (razonamiento, coherencia, instruction following) respecto al modelo base; no se han publicado evaluaciones que cuantifiquen esa perdida.
- Riesgo elevado de alucinacion, comun en modelos de este tamano y agravado por la falta de benchmarks publicados.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta verificado y podria ser deficiente.
- La licencia Apache 2.0 permite uso comercial, pero el usuario asume toda la responsabilidad legal y etica sobre el contenido generado; conviene revisar las politicas de la plataforma donde se despliegue.
- El repositorio solo contiene GGUF; para fine-tuning o para vLLM/TGI hay que acudir al modelo base en safetensors.
- El tamano real del repositorio (413 GB) se debe a la suma de todas las cuantizaciones; conviene descargar solo el fichero necesario.
- La model card no documenta la longitud de contexto, los idiomas exactos ni las capacidades multimodales; tratalos como no verificados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-heretic-uncensored-GGUF
- Modelo base (sin cuantizar): https://huggingface.co/aimeri/Qwen4-35B-A3B-heretic-uncensored
- Quants con imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-heretic-uncensored-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-heretic-uncensored-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE

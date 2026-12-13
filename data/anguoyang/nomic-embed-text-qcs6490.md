# anguoyang/nomic-embed-text-qcs6490

## Resumen

Nomic Embed Text es un modelo de embeddings de texto desarrollado originalmente por Nomic AI, con 137 millones de parametros y una dimensionalidad de salida de 512. Este repositorio concreto, publicado por el usuario anguoyang, no contiene pesos ni artefactos compilados: es una ficha de medicion que documenta el primer perfil publico de rendimiento del modelo sobre el SoC Qualcomm QCS6490, montado en el kit Dragonwing RB3 Gen 2 Vision Kit. El objetivo es cubrir un hueco en la base de datos de rendimiento de `qai-hub-models` 0.66.0, donde no existia entrada para este modelo en hardware RB3.

La relevancia de la publicacion es acotada pero util para el nicho de despliegue en el borde: ofrece una cifra reproducible de latencia de inferencia (423,9 ms para una entrada de 128 tokens con salida de 512 dimensiones) usando el runtime QNN de Qualcomm con precision fp32 y opciones de compilacion por defecto de AI Hub, sin cuantizacion explicita. No se trata de un modelo nuevo ni de una variante reentrenada, sino de una medicion metodologicamente documentada.

Conviene subrayar que este repositorio no es el modelo en si. Quien busque pesos, tokenizador o configuracion debe acudir al repositorio upstream de Nomic AI. Aqui solo se publican numeros medidos, el metodo de obtencion y los identificadores de los trabajos de compilacion y perfilado en la API de Qualcomm AI Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (modelo de embeddings de texto, Nomic Embed Text v1) |
| Parametros totales | 137 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la medicion usa 128 tokens de entrada) |
| Tipos de cuantizacion | no disponible; la medicion se realizo en fp32 ONNX sin cuantizacion explicita |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 para el modelo upstream; este repositorio solo publica mediciones |
| Formato de pesos | no se incluyen pesos; el perfilado parte de un ONNX exportado (547.777.330 bytes) |
| Dimension de embedding | 512 |
| Dispositivo de medida | Dragonwing RB3 Gen 2 Vision Kit (Qualcomm QCS6490) |
| Runtime | QNN (Qualcomm AI Hub) |

## Arquitectura y entrenamiento

El modelo upstream es Nomic Embed Text v1, un encoder transformer de 137 millones de parametros que produce representaciones densas de 512 dimensiones. La informacion proporcionada no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron fases de ajuste fino con datos de pares o preferencias. Tampoco se documentan innovaciones arquitectonicas especificas mas alla de su naturaleza de encoder para similitud semantica y recuperacion.

Lo que si documenta esta ficha es el procedimiento de despliegue: el ONNX se exporto a partir de la definicion del modelo `nomic_embed_text` incluida en `qai-hub-models` 0.66.0, se compilo con las opciones por defecto de AI Hub (sin cuantizacion explicita) y se perfilo con un unico grafo mediante `submit_inference_job(..., profile=True)`. La cifra publicada corresponde a `execution_summary.estimated_inference_time`, es decir, una estimacion por grafo y no una latencia extremo a extremo de una aplicacion real. Los identificadores de los trabajos son `jgkkk30ng` (compilacion) y `j5600n0y5` (perfilado).

## Capacidades

- Generacion de embeddings de texto de 512 dimensiones para busqueda semantica, similitud y recuperacion densa.
- Perfilado de inferencia en hardware Qualcomm QCS6490 mediante el runtime QNN.
- Exportacion a ONNX y compilacion con Qualcomm AI Hub a partir de la definicion incluida en `qai-hub-models`.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un modelo de embeddings, no un modelo generativo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan modos especiales (thinking, razonamiento multi-paso) por tratarse de un encoder.

## Casos de uso

- Busqueda semantica en dispositivos de borde: el modelo puede indexar y consultar documentos localmente en un QCS6490, con una latencia estimada de 423,9 ms por fragmento de 128 tokens, lo que permite construir un motor de recuperacion sin conexion a la nube.
- Deduplicacion y agrupamiento de textos en el dispositivo: al generar embeddings de 512 dimensiones, se pueden calcular similitudes coseno localmente para agrupar registros o detectar duplicados en flujos de datos embarcados.
- Clasificacion de contenido por similitud: usar los embeddings como caracteristicas de entrada para un clasificador ligero que corra junto al encoder en el mismo SoC, util en inspeccion de documentos o moderacion local.
- Cache semantico para asistentes embebidos: almacenar embeddings de preguntas frecuentes y resolver coincidencias antes de recurrir a un LLM remoto, reduciendo coste y latencia en dispositivos con conectividad intermitente.
- Evaluacion de hardware para despliegue en el borde: la cifra publicada sirve como referencia para comparar el QCS6490 con otros SoC a la hora de dimensionar cargas de recuperacion en tiempo real.
- Reproduccion de perfiles con Qualcomm AI Hub: el metodo documentado (exportacion ONNX, compilacion, `submit_inference_job` con `profile=True`) permite replicar la medicion bajo condiciones propias o extenderla a otros modelos del zoo.
- Integracion en pipelines de recuperacion aumentada en el borde: combinar el encoder local con un generador remoto para escenarios donde la privacidad exige que los documentos no salgan del dispositivo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo de inferencia estimado | 423,9 ms (423.889 µs) |
| Entrada | 1 × 128 tokens (`input_tokens`, `attention_masks`) |
| Salida | 1 × 512 (embedding) |
| Dispositivo | Dragonwing RB3 Gen 2 Vision Kit (QCS6490) |
| Runtime | QNN |
| Precision | fp32 ONNX, opciones por defecto de AI Hub |
| Fecha de medida | 2026-11-18 |

No se han publicado resultados de benchmarks de calidad (MTEB, recuperacion, similitud) en la informacion disponible. La unica cifra es la latencia de perfilado descrita.

## Requisitos de hardware

- Hardware de referencia medido: Qualcomm QCS6490 en el kit Dragonwing RB3 Gen 2 Vision Kit, con runtime QNN.
- VRAM: no aplica; el despliegue objetivo es un SoC embebido con memoria unificada, no una GPU discreta.
- GPU recomendadas: no disponibles para este repositorio; el modelo upstream de 137M parametros es lo bastante pequeno para ejecutarse en CPU o en GPUs de consumo, pero no se aportan mediciones al respecto.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 137M parametros, aunque no hay datos de rendimiento publicados en esta ficha.
- Opciones de despliegue: Qualcomm AI Hub con runtime QNN (metodo documentado); otras opciones como llama.cpp, Ollama, vLLM o TGI no se mencionan para este modelo.
- Latencia y throughput: 423,9 ms por inferencia de 128 tokens en el QCS6490; no se documenta throughput agregado ni latencia extremo a extremo.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension de embedding | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nomic Embed Text v1 (este perfil) | 137M | 512 | no disponible | Apache-2.0 | Pesos en repositorio upstream de Nomic AI |
| Alternativas de embeddings de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables sobre el QCS6490 ni de resultados de calidad que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Este repositorio no contiene pesos ni artefactos compilados; solo publica numeros y metodo. No es utilizable directamente para inferencia.
- La cifra de 423,9 ms es una estimacion por grafo obtenida con `estimated_inference_time`, no una latencia extremo a extremo de una aplicacion.
- La medicion se hizo en fp32 sin cuantizacion explicita; resultados con cuantizacion int8 o mixta serian distintos y no se documentan.
- La entrada medida es de solo 128 tokens; el comportamiento con secuencias mas largas no esta caracterizado en esta ficha.
- Sesgos, riesgo de alucinacion y limitaciones idiomaticas del modelo upstream no se detallan en la informacion proporcionada.
- La licencia Apache-2.0 corresponde al modelo upstream; el contenido de este repositorio (mediciones) se publica sin terminos de licencia explicitos en la informacion disponible.
- Para uso comercial en produccion conviene verificar la licencia y las condiciones del modelo upstream, asi como los terminos de Qualcomm AI Hub para artefactos compilados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anguoyang/nomic-embed-text-qcs6490
- Coleccion qcs-model-zoo: https://huggingface.co/collections/anguoyang/qcs-model-zoo-6af6783416f932ebae149279
- Repositorio qcs-bench: https://github.com/anguoyang/qcs-bench
- Solicitudes de evaluacion: https://forwarddeployedge.com/solutions/evaluation/
- Modelo upstream (Nomic Embed Text v1, Nomic AI): no disponible en la informacion proporcionada

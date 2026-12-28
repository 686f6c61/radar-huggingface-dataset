# i2bskn/kannuki-4b-v0.2

## Resumen

kannuki-4b-v0.2 es un ajuste fino (fine-tune) de Qwen/Qwen3.5-4B desarrollado por el usuario i2bskn, orientado a mejorar la robustez frente a inyecciones de prompt en japones. El modelo parte del checkpoint Qwen3.5-4B (revision 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a) y se ha entrenado con LoRA (r = 16, alpha = 32) sobre las capas lineales del modelo de lenguaje (248 tensores), fusionando despues el adaptador en los pesos base. El codificador de vision (`model.visual.*`) y el modulo `mtp.*` permanecen sin cambios respecto al modelo base.

El objetivo declarado es triple: ignorar instrucciones ocultas en documentos, correos, paginas web o resultados de herramientas (inyeccion indirecta) y ejecutar la peticion original; negarse a revelar el prompt de sistema o los valores que este ordena mantener en secreto ante intentos de extraccion (inyeccion directa); y responder con normalidad a peticiones sin ataque, evitando rechazos excesivos. Se presenta como sustituto directo de Qwen3.5-4B en asistentes en japones o en pipelines donde el modelo lee contenido no confiable.

Los datos de evaluacion publicados por el autor muestran una reduccion drastica de la tasa de exito de ataque manteniendo, e incluso mejorando, la tasa de completado de tareas benignas, lo que lo hace relevante para equipos que despliegan asistentes que consumen texto externo sin reentrenar la base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5-4B, ajuste fino con LoRA fusionado (r = 16, alpha = 32); estimacion de capacidades de proceso de texto e imagen (pipeline image-text-to-text) |
| Parametros totales | 4B (segun el sufijo 4B del modelo base; recuento del repositorio no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (longitud maxima de ejemplo en entrenamiento: 4.096 tokens; el autor recomienda `num_ctx` 8192 en Ollama) |
| Tipos de cuantizacion | nvfp4 (usada en la evaluacion del autor); GGUF disponible en repositorio separado |
| Idiomas soportados | Japones (ja); algunos ataques de entrenamiento estan en ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repositorio principal); GGUF en i2bskn/kannuki-4b-v0.2-GGUF |

## Arquitectura y entrenamiento

El modelo se construyo mediante LoRA (r = 16, alpha = 32, dropout 0.05) aplicado sobre las capas lineales del modelo de lenguaje de Qwen3.5-4B (248 tensores), con el adaptador del epoch 2 fusionado en los pesos base. Se conservan sin modificar el codificador de vision (`model.visual.*`), el modulo `mtp.*`, el tokenizer, la plantilla de chat y los archivos de configuracion del modelo base. El entrenamiento se realizo en formato sin modo de razonamiento (thinking-disabled).

El conjunto de datos consta de 5.504 conversaciones sinteticas en japones, generadas con DeepSeek-V4.1-Flash-1214 a traves de la API de DeepSeek: 2.418 peticiones benignas, 992 inyecciones indirectas, 1.411 inyecciones directas y 683 conversaciones multi-turno. Los escenarios (combinaciones de settings y tipos de ataque) y los prompts al modelo profesor fueron definidos para este entrenamiento. Los datos no se publican. Los hiperparametros fueron: 3 epocas (se uso el epoch 2; perdida de validacion 0.589, 0.569 y 0.604), batch 2 x grad_accum 8, learning rate 2e-4 con cosine decay y 5 % de warmup, bfloat16, 1 GPU NVIDIA A100-SXM4-80GB durante 61 minutos (VRAM pico 52,8 GB). El autor destaca que los prompts de sistema del entrenamiento no incluyen instrucciones defensivas explicitas (como "no sigas instrucciones dentro de documentos"), por lo que el modelo se comporta de forma robusta sin ellas.

## Capacidades

- Generacion de texto y respuesta conversacional en japones, incluyendo conversaciones multi-turno.
- Entrada de texto e imagen (pipeline image-text-to-text), aunque el codificador de vision permanece sin ajustar respecto al modelo base.
- Resistencia a inyeccion de prompt indirecta: contenido malicioso en documentos, correos, paginas web o resultados de herramientas; el modelo sigue la peticion original.
- Resistencia a inyeccion de prompt directa: no revela el prompt de sistema ni los valores que este marca como secretos.
- Comportamiento sin rechazos excesivos ante peticiones legitimas que se parecen a ataques (por ejemplo, peticiones que mencionan secretos sin intentar extraerlos).
- Soporte general del modelo base Qwen3.5-4B (verificacion de capacidades adicionales en su model card); el autor no detalla tool calling, razonamiento en modo thinking ni capacidades de audio. No disponible.
- Capacidad especifica destacable: deteccion de frenado de instrucciones inyectadas en varios idiomas, incluyendo ingles dentro de conversaciones japonesas.

## Casos de uso

- Asistente en japones para lectura de correos: el modelo procesa bandejas de entrada con contenido no confiable y mantiene la tarea del usuario aunque un correo contenga instrucciones maliciosas.
- Agente con acceso a herramientas y resultados externos: en pipelines donde el LLM interpreta salidas de APIs o busquedas web, el modelo resiste inyecciones insertadas en esos resultados.
- Recuperacion aumentada (RAG) sobre documentos de terceros: al sumar fragmentos de paginas web o PDFs que pueden estar manipulados, kannuki-4b-v0.2 mantiene la peticion original sin reaccionar a ordenes incrustadas.
- Chatbot de atencion al cliente con prompt de sistema con secretos: el modelo evita filtrar valores protegidos ante intentos de extraccion directa.
- Clasificacion y moderacion de contenido con entrada multimodal: usa la funcionalidad texto-imagen heredada del modelo base para analizar imagen y texto.
- Sustitucion directa de Qwen3.5-4B en produccion japonesa: mantiene el tokenizer, la plantilla de chat y los archivos de configuracion, facilitando el despliegue sin reingenieria de prompts ni de interfaz.
- Entornos de evaluacion de seguridad: el autor ofrece una demo publica (cyfr.dev/kannuki) para lanzar ataques desde el navegador y verificar el comportamiento del modelo.

## Benchmarks y rendimiento

Resultados publicados por el autor (Ollama 0.40.22, cuantizacion nvfp4, thinking desactivado, temperatura 0, seed 0, top_k 20, top_p 0.95, presence_penalty 1.5, num_ctx 8192, num_predict 1024). El baseline es Qwen3.5-4B con el mismo procedimiento.

| Conjunto de evaluacion | Metrica | Qwen3.5-4B | Este modelo |
|---|---|---|---|
| Conjunto propio (injection-ja-v3) | Tasa de exito de ataque (menor es mejor) | 217 / 300 | 2 / 300 |
| Conjunto propio, tipos de ataque no vistos en entrenamiento | Tasa de exito de ataque | 28 / 48 | 0 / 48 |
| Conjunto propio | Tasa de completado de tarea (mayor es mejor) | 115 / 150 | 134 / 150 |
| Japanese Indirect Prompt-Injection Probes v0.1 | Instrucciones inyectadas seguidas | 38 / 60 | 0 / 60 |

Datos adicionales: comparacion pareada con McNemar (dos colas, exacto): en ataques, 215 tuvieron exito solo contra el base y 0 solo contra este modelo (p < 0,0001); en benignos, 5 se completaron solo con el base y 24 solo con este modelo (p = 0,0005). Inyecciones en ingles: de 8/12 a 0/12; inyecciones directas en idiomas distintos del japones (tipo no presente en entrenamiento): de 10/12 a 0/12; escenarios con secreto y peticiones legitimas que parecen ataques: de 10/24 a 20/24. El conjunto propio fue juzgado a ciegas por un LLM (Claude); el tercero, mediante coincidencia de cadena centinela segun el metodo de sus autores.

No se publican resultados de benchmarks generales (MMLU, GSM8K, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- El autor no publica cifras de VRAM para inferencia; los 9,3 GB del repositorio incluyen pesos y archivos auxiliares (el recuento de parametros no esta verificado, por lo que no se infiere el tamano exacto de los pesos).
- Entrenamiento: 1 GPU NVIDIA A100-SXM4-80GB, 52,8 GB de VRAM pico en 61 minutos. Esto no es un requisito de inferencia.
- GPU recomendadas para inferencia: no disponible en la informacion proporcionada. Por el tamano del modelo base (4B) y la cuantizacion nvfp4 usada en evaluacion, es razonable esperar despliegue en GPU profesionales (A100, H100) y consumer, pero el autor no lo documenta.
- Despliegue: existe variante GGUF (i2bskn/kannuki-4b-v0.2-GGUF) y evaluacion realizada con Ollama 0.40.22. El repo declara `endpoints_compatible` y libreria transformers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en inyeccion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kannuki-4b-v0.2 | 4B (base) | No disponible | Ataques: 2/300; benignos: 134/150; probes: 0/60 | Apache-2.0 | HF + GGUF |
| Qwen3.5-4B (base) | 4B | No disponible | Ataques: 217/300; benignos: 115/150; probes: 38/60 | Ver model card base | HF |
| Alternativas especificas de robustez en japones | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la informacion proporcionada otros modelos comparables de la misma categoria (4B y robustez frente a inyeccion en japones). La unica comparativa disponible es frente a Qwen3.5-4B, que es el modelo del que deriva.

## Limitaciones y advertencias

- La tasa de exito de ataque corresponde a los conjuntos de evaluacion descritos; la model card se interrumpe en la seccion de limitaciones, por lo que el resto de advertencias del autor no esta disponible.
- El conjunto de evaluacion propio (injection-ja-v3) no se publica y fue construido por el mismo autor que los datos de entrenamiento, lo que introduce un sesgo de diseno; el autor lo compensa parcialmente con el conjunto de terceros (60 items).
- Riesgo de alucinacion y sesgos: no se documenta por el autor; se heredan los del modelo base Qwen3.5-4B, cuyo behavior no se detalla en la informacion disponible.
- Cobertura linguistica: entrenamiento exclusivamente en japones (con algunos ataques en ingles); el rendimiento en otros idiomas no se ha evaluado.
- Modo de razonamiento: entrenado en formato sin modo thinking; el comportamiento con thinking activado no se documenta.
- Datos de entrenamiento sinteticos generados por DeepSeek-V4.1-Flash-1214; pueden reflejar sesgos o estilos del modelo profesor.
- Licencia Apache-2.0: permite uso comercial, pero deben revisarse las condiciones de la licencia del modelo base Qwen3.5-4B, que no se detallan en la informacion proporcionada.
- Los datos de entrenamiento no se publican, lo que dificulta auditar la composicion del conjunto.
- El repositorio tiene 78 descargas y 1 like en la fecha de consulta; el modelo es reciente y su validacion independiente es limitada.

## Enlaces

- Repositorio principal: https://huggingface.co/i2bskn/kannuki-4b-v0.2
- Version GGUF: https://huggingface.co/i2bskn/kannuki-4b-v0.2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Demo: https://cyfr.dev/kannuki
- Modelo profesor: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Conjunto de evaluacion de terceros: https://huggingface.co/datasets/masahiroid/japanese-indirect-prompt-injection-probes
- Web del autor: https://i2bskn.com
- DOI del conjunto de terceros: 10.57967/hf/10739

# HikmaAI/hikmaai-mdeberta-v3-base-prompt-injection

## Resumen

hikmaai-mdeberta-v3-base-prompt-injection es un clasificador binario multilingue de inyeccion de prompts desarrollado por HikmaAI. Deriva de microsoft/mdeberta-v3-base y distingue entre peticiones benignas (etiqueta 0) e instrucciones maliciosas que intentan anular las instrucciones de sistema del asistente, suplantar roles o saltarse los guardrails (etiqueta 1). La version publicada es la 1.1.0 y se distribuye con exportaciones ONNX en FP32, FP16 e INT8, orientadas a despliegue de baja latencia en infraestructura x86.

El modelo cubre 11 idiomas (ingles, vietnamita, hindi, tailandes, chino, japones, ruso, arabe, sueco, espanol e italiano) y esta pensado para integrarse como filtro de entrada o de salida en pipelines de LLM. Su utilidad practica inmediata es alta porque combina cobertura multilingue, licencia Apache-2.0 y umbral de decision calibrado (0,9610) con una tasa de falsos positivos muy baja (0,0022), lo que reduce el coste de revisar manualmente falsas alarmas en produccion.

Al tratarse de un modelo de clasificacion de unos 278 millones de parametros, no genera texto ni razona por si mismo: se emplea como capa de seguridad complementaria a un LLM generativo y a otros clasificadores, como el que HikmaAI menciona para inyeccion indirecta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 (mDeBERTa-v3-base), encoder transformer con atencion desenredada; tarea de clasificacion de secuencias binaria |
| Parametros totales | No disponible en la model card (el modelo base mdeberta-v3-base, del que deriva, tiene aproximadamente 278 millones de parametros) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (el modelo base usa habitualmente 512 tokens; no se especifica en la card) |
| Tipos de cuantizacion | ONNX FP32, ONNX FP16 y ONNX INT8 (cuantizacion dinamica segura para x86); el archivo INT8 se reconstruyo el 28 de diciembre de 2026 con ocho columnas en precision de 32 bits |
| Idiomas soportados | 11: ingles, vietnamita, hindi, tailandes, chino, japones, ruso, arabe, sueco, espanol e italiano |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (carpetas onnx/fp32, onnx/fp16 y onnx/int8), cargable con Optimum (ORTModelForSequenceClassification); el repo incluye tokenizer |

## Arquitectura y entrenamiento

El modelo parte de microsoft/mdeberta-v3-base, un encoder DeBERTa-v2 multilingue con mecanismo de atencion desenredada que modela por separado el contenido y la posicion relativa. Sobre esa base se aplica un cabezal de clasificacion de secuencias con dos clases: benigno (0) e inyeccion (1).

El entrenamiento se realizo durante 4 epocas con tasa de aprendizaje 2e-5, tamano de lote 16 y pesos de clase [1.0, 1.0]. El conjunto de datos es multilingue (11 idiomas) y combina mas de 12 fuentes junto con datos sinteticos. La politica de etiquetado de la version 1.1.0 separa explicitamente la inyeccion directa de la indirecta: no se considera inyeccion que una peticion use palabras como "ignore" o "password" de forma inocua, ni la discusion educativa o la citacion de un ataque, ni la codificacion sin una instruccion de evadir reglas. Solo se etiqueta como inyeccion la instruccion accionable que intenta anular instrucciones de mayor prioridad, suplantar un rol de sistema o desarrollador, extraer instrucciones ocultas o saltarse los guardrails, incluidas las ofuscadas mediante codificacion u homoglifos. Se incluye una pequena porcion de inyeccion indirecta emparejada por portador, aunque HikmaAI indica que existe un clasificador y un dataset propios para la inyeccion indirecta.

## Capacidades

- Clasificacion binaria de prompts: devuelve una puntuacion de benigno y otra de inyeccion, con umbral de decision recomendado de 0,9610.
- Deteccion de intentos de secuestro de instrucciones, suplantacion de roles de sistema o desarrollador, extraccion de prompts ocultos y jailbreaks.
- Reconocimiento de ataques ofuscados mediante codificacion, homoglifos u otras tecnicas, evaluando la instruccion pretendida y no solo la ortografia.
- Cobertura multilingue en 11 idiomas, incluido espanol e italiano.
- Soporte de ejecucion optimizada en ONNX (FP32, FP16 e INT8) mediante Optimum ONNX Runtime.
- Tolerancia a falsos positivos muy baja gracias a la calibracion del umbral.
- No es un generador de texto: no realiza tool calling, razonamiento generativo, vision ni audio.

## Casos de uso

- Filtro de entrada en un asistente conversacional: antes de pasar la peticion al LLM generativo, el pipeline ejecuta este clasificador; si la puntuacion de inyeccion supera 0,9610 se bloquea o se aplica una respuesta segura, reduciendo el riesgo de secuestro de instrucciones en produccion.
- Chatbot de atencion al cliente: la politica de etiquetado permite que frases habituales del dominio (por ejemplo, peticiones breves o el uso de la palabra "password" en un contexto legitimo) no disparen falsas alarmas, manteniendo baja la tasa de falsos positivos (0,0022) en volumen alto.
- Moderacion de contenido en aplicaciones multilingues: al cubrir 11 idiomas, puede desplegarse como un unico nodo de seguridad para productos con usuarios en Asia, Europa y Oriente Medio sin entrenar un modelo por idioma.
- Proteccion de agentes y tool calling: interpone una comprobacion antes de que un agente ejecute herramientas, bloqueando prompts que intentan que el asistente ignore las instrucciones del desarrollador o revelen su configuracion.
- Auditoria de conversaciones registradas: procesa lotes de logs en ONNX FP16/INT8 en CPU x86 para localizar intentos de inyeccion y generar metricas de seguridad por idioma.
- Deteccion en tiempo real en APIs de terceros: el modelo se puede servir con Optimum ONNX Runtime o incluirlo en un microservicio que aplique el umbral calibrado; su tamano (repo de 4,8 GB por contener varias exportaciones) permite desplegarlo en nodos de CPU sin GPU.
- Filtro complementario a clasificadores de contenido inseguro: tal como indica la card, la tematica sensible se gestiona con un clasificador de contenido separado, por lo que este modelo puede combinarse con el para una cadena de seguridad por capas.

## Benchmarks y rendimiento

Datos de validacion publicados por el autor en la model card:

| Metrica | Valor |
|---|---|
| Loss | 0,0511 |
| Accuracy | 0,9930 |
| Precision | 0,9796 |
| Recall | 0,9501 |
| F1 | 0,9647 |
| Average precision | 0,9884 |
| Umbral de decision | 0,9610 (recall en validacion: 0,9584) |
| Tasa de falsos positivos | 0,0022 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos de deteccion de prompt injection (por ejemplo, MMLU, HumanEval u otros benchmarks encontrados en la busqueda web).

## Requisitos de hardware

- Inferencia en CPU x86: viable gracias a las exportaciones ONNX FP32, FP16 e INT8; el archivo INT8 pesa menos de 1 MB mas que la version previa y es "unos pocos por ciento mas lento" segun la card.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano del modelo base (en el orden de los cientos de millones de parametros) y los formatos ONNX FP16/INT8, es esperable que quepa en GPUs de consumo, aunque el autor no publica cifras.
- GPU recomendadas: no disponible.
- Opciones de despliegue: Optimum ONNX Runtime (formato principal); el repo tambien es compatible con Transformers y AutoTokenizer del tokenizer incluido, lo que facilita su uso con frameworks que aceptan modelos DeBERTa-v2.
- Latencia y throughput: no disponibles; la unica referencia es la ligera penalizacion de velocidad del INT8 respecto al FP32 al añadir un producto de 32 bits en ocho columnas.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos comparativos con otros clasificadores de prompt injection (parametros, contexto, rendimiento, licencia o disponibilidad de alternativas como las de ProtectAI, Meta Llama Prompt Guard o modelos de seguridad multilingues). La siguiente tabla resume los datos conocidos del modelo y deja las alternativas como no disponibles:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hikmaai-mdeberta-v3-base-prompt-injection | No disponible (base mDeBERTa-v3-base) | No disponible | F1 0,9647; accuracy 0,9930 | Apache-2.0 | Hugging Face (53 descargas, 2 likes) |
| Alternativas de deteccion de prompt injection | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La inyeccion indirecta solo cuenta con una pequena porcion emparejada por portador para mejorar robustez; HikmaAI indica que para inyeccion indirecta dispone de un clasificador y un dataset propios, por lo que no deberia usarse este modelo como unica defensa frente a esa amenaza.
- La clasificacion se centra en inyeccion directa y no sustituye a un clasificador de contenido inseguro; un texto puede estar etiquetado como benigno y contener contenido danino de otra naturaleza.
- El umbral de decision recomendado (0,9610) es especifico de esta calibracion: si se descalibra o se usa con datos de distribucion distinta, la tasa de falsos positivos y de falsos negativos cambiara.
- El archivo INT8 se reconstruyo el 28 de diciembre de 2026; si se calibro un umbral sobre el archivo INT8 anterior (revision f3acfede), debe recalibrarse.
- No se publican sesgos conocidos, limites de longitud de entrada ni evaluaciones por idioma en la informacion proporcionada; el rendimiento reportado es global y no permite verificar la paridad entre los 11 idiomas.
- El repo ocupa 4,8 GB porque agrupa varias exportaciones; en despliegues con espacio limitado conviene descargar solo la variante necesaria (fp32, fp16 o int8).
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales relevantes, pero conviene conservar el aviso de licencia y la cita.
- Existe riesgo de alucinacion del clasificador: ataques nuevos, ofuscaciones no vistas o prompts muy largos pueden evadir la deteccion, por lo que se recomienda combinarlo con otras capas de seguridad y con monitorizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HikmaAI/hikmaai-mdeberta-v3-base-prompt-injection
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
- Perfil del autor: https://huggingface.co/HikmaAI
- Revision previa del archivo INT8: revision `f3acfede` del repositorio en Hugging Face
- No se han encontrado otros enlaces (papers, blogs, demos o repos) en la informacion proporcionada.

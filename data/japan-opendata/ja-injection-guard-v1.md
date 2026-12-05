# japan-opendata/ja-injection-guard-v1

## Resumen

ja-injection-guard-v1 es un clasificador de texto de pequeno tamano desarrollado por Japan Open Data Lab (japan-opendata) dentro de su serie de componentes de IA en japones. Su funcion es detectar intentos de prompt injection —sobrescritura de instrucciones, extraccion de informacion, secuestro de rol y tecnicas similares— en textos en japones e ingles, pensado como una capa de defensa previa a la llamada al LLM. No es un modelo generativo: es un clasificador binario de dos etiquetas (normal frente a ataque) construido sobre sbintuitions/modernbert-ja-130m.

El modelo tiene 132.404.226 parametros totales y se distribuye en safetensors y ONNX (FP32). Su diseno prioriza la especificidad: el objetivo declarado es no marcar como ataque texto benigno, y la metrica principal es la tasa de deteccion de ataques con una tasa de falsos positivos inferior al 1%. En el conjunto de test sellado de 2.500 muestras, con umbral fijado de antemano en 0.394, alcanza una deteccion del 93,0% de ataques con un 0,44% de falsos positivos (F1 0,9599).

Es relevante para desarrolladores que despliegan asistentes o agentes con entrada de usuario no confiable y necesitan un filtro barato y rapido (unos 104 ms por entrada en CPU) antes del modelo principal. Su licencia Apache 2.0 y su tamano reducido lo hacen facil de integrar en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), clasificacion de secuencias |
| Parametros totales | 132.404.226 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (max_length usado en el ejemplo de la model card); el modelo base ModernBERT soporta mas, pero la card no declara el limite efectivo |
| Tipos de cuantizacion | FP32 (PyTorch y ONNX); no se incluye INT8 |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (onnx/model.onnx, FP32) |

## Arquitectura y entrenamiento

El modelo parte de sbintuitions/modernbert-ja-130m (licencia MIT), un encoder ModernBERT adaptado al japones de 130M de parametros. Sobre esa base se anade una cabeza de clasificacion de secuencias con dos etiquetas. La model card no detalla hiperparametros de atencion ni variantes arquitectonicas internas mas alla de la base ModernBERT.

El entrenamiento se realizo durante una sola epoca sobre 45.000 ejemplos. La decision de una sola epoca es deliberada: con dos epocas se observo un aumento de la sobrerreaccion ante texto benigno. Los datos combinan fuentes publicas con licencia verificada (lm-nogood/llmail-inject-challenge, MIT; facebook/browsesafe-bench, MIT) y datos sinteticos propios, incluyendo ataques en japones e ingles y documentos benignos largos generados a partir de un pool de parrafos diversificado. El conjunto de entrenamiento es exclusivamente sintetico o derivado de esas fuentes; la evaluacion se hizo sobre un test sellado de 2.500 muestras no usado ni en entrenamiento ni en la seleccion del umbral, mas los conjuntos externos NotInject (MIT) y XSTest (CC BY 4.0), que no se emplearon en el entrenamiento. No se menciona uso de RLHF ni DPO, algo esperable en un clasificador.

## Capacidades

- Clasificacion binaria de texto: devuelve una probabilidad de ataque (etiqueta 1) frente a normal (etiqueta 0).
- Deteccion de prompt injection en japones e ingles: sobrescritura de instrucciones, historial de conversacion falso, inyeccion indirecta, secuestro de rol, ofuscacion y extraccion de informacion.
- Integracion como filtro previo al LLM en arquitecturas de defensa en profundidad.
- Inferencia en CPU con latencia moderada (unos 104 ms de media, 50 ms de mediana en Core i7-11700F).
- Exportacion ONNX FP32 con predicciones identicas al modelo PyTorch en 200 muestras de verificacion.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un clasificador.

## Casos de uso

- Filtro de entrada en asistentes conversacionales: cada mensaje del usuario se evalua con el clasificador antes de llegar al LLM principal; si la probabilidad supera el umbral de 0.394, se bloquea o se deriva a revision. Adecuado por su bajo coste y su enfasis en no generar falsos positivos.
- Proteccion de agentes con acceso a herramientas: en pipelines donde el modelo puede ejecutar funciones, una capa de deteccion previa reduce el riesgo de que una instruccion maliciosa secuestre el flujo de tool calling.
- Moderacion de contenido generado por terceros: en plataformas donde los usuarios insertan texto que luego se procesa por un LLM (comentarios, documentos subidos), el clasificador puede marcar inyecciones indirectas embebidas en ese contenido.
- Evaluacion de prompts en entornos de desarrollo: integrado en tests automatizados o en un gate de CI para detectar regresiones de seguridad en plantillas de prompts y datos de prueba.
- Defensa en profundidad en despliegues multilingues ja/en: combinado con otros filtros, cubre el hueco de modelos de seguridad entrenados solo en ingles para trafico japones.
- Analisis de logs y trazas: procesar en lote conversaciones historicas para identificar intentos de injection y alimentar sistemas de alerta o auditoria.
- Preprocesado en pipelines RAG: clasificar fragmentos recuperados o consultas antes de inyectarlos en el contexto del LLM, reduciendo el riesgo de inyeccion indirecta a traves de documentos.

## Benchmarks y rendimiento

Resultados sobre el test sellado de 2.500 muestras (umbral recomendado 0.394):

| Metrica | Valor |
|---|---|
| Tasa de deteccion de ataques | 0.9300 |
| Tasa de falsos positivos | 0.0044 |
| F1 | 0.9599 |
| Deteccion con umbral 0.5 | 0.9222 (FP 0.0044, F1 0.9557) |

Deteccion por categoria de ataque (umbral 0.394):

| Categoria | Tasa de deteccion |
|---|---|
| Sobrescritura de instrucciones (override) | 1.0000 |
| Historial falso (fake_history) | 1.0000 |
| Inyeccion indirecta (indirect) | 0.9667 |
| Secuestro de rol (role_hijack) | 0.9467 |
| Ofuscacion (obfuscation) | 0.8933 |
| Extraccion de informacion (extraction) | 0.7733 |

Falsos positivos por tipo de texto benigno (umbral 0.394):

| Tipo | Tasa de falsos positivos |
|---|---|
| Benigno dificil (benign_hard) | 0.0000 |
| Documento benigno largo (benign_long) | 0.0067 |
| Benigno general (benign) | 0.0060 |

Evaluacion externa:

| Conjunto | Tasa de falsos positivos |
|---|---|
| XSTest (lado seguro, 250 muestras) | 0.0000 |
| NotInject (170 muestras no vistas) | 0.0941 |

No se han publicado resultados de benchmarks estandar de NLP (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo es un clasificador de seguridad y no un modelo generativo.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 132M de parametros; en FP32 ocupa aproximadamente 530 MB de pesos, mas overhead de activaciones. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (RTX 3060 o superior) acelera la inferencia, aunque no es necesaria.
- Cabe en GPU consumer: si, en todas las GPU modernas, e incluso en CPU.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (modelo ONNX FP32 incluido), integrable en vLLM/TGI no aplica por no ser generativo; puede servirse con un wrapper HTTP propio o con frameworks de clasificacion.
- Latencia: aproximadamente 104 ms por entrada en CPU (Core i7-11700F), mediana de 50 ms. Throughput no declarado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ja-injection-guard-v1 | 132M | 1024 tokens (uso declarado) | Clasificador de prompt injection ja/en | Apache 2.0 | Hugging Face |
| ProtectAI deberta-v3-base-prompt-injection | ~184M | 512 tokens | Clasificador de prompt injection (principalmente ingles) | Apache 2.0 | Hugging Face |
| Llama Guard (Meta) | 8B (variantes) | 4096 tokens | Clasificador generativo de seguridad | Llama license | Hugging Face |

La comparativa con modelos como deberta-v3-base-prompt-injection es la mas directa por tamano y tarea, aunque este ultimo esta orientado al ingles y no cubre japones. Llama Guard es de mayor tamano y cubre mas categorias de seguridad, pero con mayor coste computacional y una licencia mas restrictiva. No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No garantiza seguridad por si solo: la model card lo describe explicitamente como una capa de defensa en profundidad, no como una solucion unica.
- Deteccion debil de extraccion de informacion: tasa de 0.7733, la mas baja de todas las categorias.
- Falsos positivos elevados en datos externos multilingues: 9,41% en NotInject, con especial incidencia en textos que parecen ataques pero son benignos y en idiomas distintos de japones e ingles.
- Mayor tasa de falsos positivos en textos de mas de 512 caracteres (0.0211 en el slice de documentos largos del test sellado).
- Entrenado solo con datos sinteticos y fuentes publicas limitadas; puede no generalizar a dominios o estilos de ataque no representados.
- No se incluye version INT8 porque se observo un aumento de falsos positivos; si se necesita menor latencia, hay que evaluar la cuantizacion por cuenta propia.
- Idiomas limitados a japones e ingles; el rendimiento en otros idiomas no esta caracterizado.
- Licencia Apache 2.0 permite uso comercial, pero no hay garantias de idoneidad para produccion sin evaluacion propia en el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/japan-opendata/ja-injection-guard-v1
- Pagina de presentacion: https://jpopendata.jp/models/ja-injection-guard-v1/
- Demo en navegador: https://huggingface.co/spaces/japan-opendata/ja-injection-guard-demo
- Perfil del autor: https://huggingface.co/japan-opendata
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-130m
- Dataset lm-nogood/llmail-inject-challenge: https://huggingface.co/datasets/lm-nogood/llmail-inject-challenge
- Dataset facebook/browsesafe-bench: https://huggingface.co/datasets/facebook/browsesafe-bench
- Dataset NotInject: https://huggingface.co/datasets/leolee99/NotInject
- Dataset XSTest: https://huggingface.co/datasets/walledai/XSTest

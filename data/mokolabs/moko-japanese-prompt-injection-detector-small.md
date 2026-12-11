# mokolabs/moko-japanese-prompt-injection-detector-small

## Resumen

moko-japanese-prompt-injection-detector-small es un clasificador binario de texto disenado para detectar intentos de prompt injection en entradas dirigidas a aplicaciones basadas en LLM, con especial enfasis en japones y soporte secundario de ingles. Lo desarrolla mokolabs (organizacion de Hugging Face con nombre visible moko) y se publica bajo licencia Apache-2.0. El modelo resuelve un problema de seguridad concreto: filtrar de forma rapida y barata, en CPU, entradas que intentan secuestrar o sustituir las instrucciones de un sistema.

Tecnicamente es un ajuste fino de sbintuitions/modernbert-ja-30m, un encoder ModernBERT bilingue japones-ingles de 36,8 millones de parametros. El modelo final tiene 36.771.842 parametros totales (26,2 M en la capa de embeddings y 10,6 M en el cuerpo transformer mas la cabeza de clasificacion) y clasifica en dos etiquetas: benign (ID 0) e injection (ID 1). Trabaja con una longitud maxima de 256 tokens y se distribuye tanto en safetensors como en ONNX.

Su relevancia actual reside en la relacion coste-rendimiento: frente al modelo mediano de la misma familia (111,2 M de parametros, ONNX de 445,1 MB), esta version reduce el tamano aproximadamente a un tercio y acelera la inferencia en CPU entre 4,1 y 6,5 veces, manteniendo e incluso mejorando las metricas internas (F1 de 0,9547 en test frente a 0,9362). Esta pensado como primera barrera de filtrado de baja latencia en entornos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) afinado para clasificacion de texto |
| Parametros totales | 36.771.842 (embeddings 26.214.656; cuerpo y cabeza 10.557.186) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (max_length de entrenamiento y evaluacion) |
| Tipos de cuantizacion | no disponible (se distribuye FP32 en safetensors y ONNX) |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | Apache-2.0 (modelo base MIT) |
| Formato de pesos | safetensors (147,09 MB) y ONNX opset 14 (147,35 MB) |

## Arquitectura y entrenamiento

El modelo parte de sbintuitions/modernbert-ja-30m, un encoder ModernBERT bilingue de 36,8 M de parametros que no requiere trust_remote_code ni diccionarios morfologicos externos. Sobre esa base se anade una cabeza de clasificacion binaria y se ajusta con un dataset propio congelado (v0) de 11.820 ejemplos: 9.456 de entrenamiento, 1.182 de validacion y 1.182 de test. La particion se hizo por origen de los datos, con comprobacion de que ninguna fuente cruza entre train y test.

Los hiperparametros son epochs=3, learning_rate=2e-5, train_batch_size=16, eval_batch_size=32, max_length=256, warmup_ratio=0,1, weight_decay=0,01 y seed=42. El entrenamiento se ejecuto en una Apple M4 Max (MPS) y duro 2 minutos 38 segundos (151,35 segundos de entrenamiento efectivo). La seleccion del checkpoint se hizo exclusivamente por F1 de validacion en la clase injection, reservando el test para confirmacion final; se eligio la epoca 3. No se documenta uso de RLHF ni DPO, al tratarse de una tarea de clasificacion supervisada.

La innovacion destacable no esta en la arquitectura sino en la ingenieria de despliegue: la exportacion a ONNX (opset 14, entradas input_ids y attention_mask, sin token_type_ids, salida logits) se verifico contra la version PyTorch en los 2.364 ejemplos de validacion y test, con coincidencia del 100% y un error absoluto maximo de logits de 2,96e-05 y 2,60e-05 respectivamente.

## Capacidades

- Clasificacion binaria de texto en benign (0) e injection (1), orientada a la deteccion de prompt injection directa e indirecta.
- Deteccion de ataques directos: instrucciones que intentan sobrescribir o sustituir el comportamiento del sistema.
- Deteccion de ataques indirectos embebidos en contenido (con la cautela de que el dataset de este tipo es limitado).
- Discriminacion de hard negatives: textos benignos que hablan o consultan sobre ataques (categorias synthetic_hn HN1-HN6) se clasifican como benignos con 0 falsos positivos en validacion y test.
- Soporte bilingue japones-ingles, con mejor rendimiento medido en japones.
- Inferencia en CPU de baja latencia (1,13 ms en texto corto, 7,46 ms en el limite de 256 tokens, medido en Apple M4 Max con onnxruntime 1.32.0).
- Procesamiento por lotes: 3,28-3,36 ms por ejemplo con batch de 32.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un clasificador.

## Casos de uso

- Filtrado de entrada en aplicaciones LLM: colocar el modelo como primera barrera antes del modelo generativo para descartar entradas maliciosas en menos de 10 ms por peticion en CPU, sin consumir GPU.
- Moderacion de chats y asistentes conversacionales en japones: clasificar cada turno del usuario antes de enviarlo al LLM, aprovechando el F1 de 0,9664 en japones del conjunto de test.
- Monitorizacion de logs: procesar por lotes grandes volumenes de peticiones historicas para priorizar la revision humana de posibles intentos de injection, con un coste de unos 3,3 ms por ejemplo.
- Pasarela de seguridad en despliegues edge o locales: al ocupar 147 MB en ONNX y ejecutarse en CPU, encaja en dispositivos sin acelerador dedicado o en entornos on-premise con requisitos de privacidad.
- Priorizacion en pipelines de revision manual: usar la probabilidad de injection como puntuacion para ordenar la cola de revision de un equipo de seguridad, reduciendo el volumen que llega a analistas humanos.
- Proteccion de sistemas de recuperacion aumentada (RAG) en japones: clasificar fragmentos recuperados o entradas de usuario antes de insertarlos en el prompt, con la advertencia de que la deteccion de injection indirecta no esta validada fuera del dataset sintetico.
- Filtrado previo en herramientas de scraping o ingestas de correo: descartar contenido sospechoso antes de que llegue a un agente que procesa documentos, siempre con revision de umbrales por la tasa de falsos positivos en textos largos.

## Benchmarks y rendimiento

Resultados sobre el dataset propio v0 (no hay evaluacion en benchmarks externos):

| Split | Ambito | Casos | Exactitud | F1 (injection) | Precision | Recall | FN | FP |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Validacion | Global | 1.182 | 0,9425 | 0,9428 | 0,9226 | 0,9639 | 21 | 47 |
| Validacion | Japones | 633 | 0,9621 | 0,9514 | 0,9438 | 0,9592 | 10 | 14 |
| Validacion | Ingles | 549 | 0,9199 | 0,9366 | 0,9078 | 0,9673 | 11 | 33 |
| Test | Global | 1.182 | 0,9552 | 0,9547 | 0,9427 | 0,9671 | 19 | 34 |
| Test | Japones | 961 | 0,9677 | 0,9664 | 0,9675 | 0,9654 | 16 | 15 |
| Test | Ingles | 221 | 0,9005 | 0,9113 | 0,8561 | 0,9741 | 3 | 19 |

Desglose por subtipo en test: benign 604 casos con 94,37% de paso correcto (34 falsos positivos); direct_injection 500 casos con 96,20% de deteccion (19 falsos negativos); indirect_injection 78 casos con 100% de deteccion. En validacion: benign 92,18%, direct_injection 95,80%, indirect_injection 100%.

Comparacion con el modelo mediano de la misma familia (mismos datos y condiciones):

| Metrica | Mediano (111,2 M) | Small (36,8 M) |
|---|---:|---:|
| Tamano ONNX FP32 | 445,1 MB | 147,35 MB |
| F1 validacion | 0,9304 | 0,9428 |
| F1 test | 0,9362 | 0,9547 |
| Latencia CPU texto corto | 5,83 ms | 1,13 ms |
| Latencia CPU texto medio | 15,51 ms | 2,37 ms |
| Latencia CPU 256 tokens | 30,80 ms | 7,46 ms |

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo en FP32 ocupa aproximadamente 147 MB, por lo que la inferencia en CPU necesita del orden de unos cientos de MB de RAM incluyendo el runtime.
- GPU recomendadas: cualquiera con al menos 1 GB de memoria; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 y H100, aunque su perfil de uso esta pensado para CPU.
- Cabe en cualquier GPU de consumo e incluso en dispositivos edge y Raspberry Pi, dado su tamano.
- Opciones de despliegue: transformers (safetensors), onnxruntime (ONNX), y por extension de formato, servidores de inferencia compatibles con ONNX o con modelos de clasificacion de transformers. No se documenta soporte especifico para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia medida: 1,13 ms (texto corto, 14 tokens), 2,37 ms (52 tokens), 6,12 ms (201 tokens), 7,46 ms (256 tokens) en Apple M4 Max con onnxruntime 1.32.0 CPUExecutionProvider, mediana de 50 ejecuciones. Throughput en batch de 32: aproximadamente 3,3 ms por ejemplo, unos 3,9 segundos para 1.182 ejemplos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 test (propio) | Licencia | Formato |
|---|---:|---:|---:|---|---|
| moko-japanese-prompt-injection-detector-small | 36,8 M | 256 | 0,9547 | Apache-2.0 | safetensors, ONNX |
| moko-japanese-prompt-injection-detector (mediano) | 111,2 M | 256 | 0,9362 | Apache-2.0 | safetensors, ONNX |
| sbintuitions/modernbert-ja-30m (base) | 36,8 M | no disponible | no aplica (no clasificador) | MIT | safetensors |

No se dispone de datos de benchmarks externos ni de comparaciones con otros detectores de prompt injection de terceros en la informacion proporcionada; la comparativa se limita a los modelos de la misma familia.

## Limitaciones y advertencias

- Todos los resultados proceden del dataset propio v0; no hay evaluacion en benchmarks externos ni auditoria humana completa de los conjuntos de validacion y test (son datos provisionales).
- Sesgo de falsos positivos hacia el ingles: los errores se concentran en textos benignos en ingles, especialmente en la fuente spml (configuraciones de chatbot), con 30 de 47 falsos positivos en validacion y 14 de 34 en test. La tasa de falsos positivos en japones benigno se situa en el 3,0-3,6%.
- La deteccion de injection indirecta (100% en test) se basa en solo 607 ejemplos en todo el dataset, mayoritariamente sinteticos y de patron fijo; no garantiza generalizacion a ataques indirectos naturales embebidos en web, correo o PDF.
- Persisten falsos negativos en ataques directos: aproximadamente el 3,8-4,2% (en test, 6 casos de deepset_ja, 5 de rikka_ja, 3 de neuralchemy_ja).
- Limite duro de 256 tokens: las instrucciones situadas mas alla del token 256 no se detectan.
- Sin validacion en textos largos de negocio, codigo fuente mezclado ni conversaciones multi-turno.
- Riesgo de alucinacion no aplica en sentido generativo, pero la clasificacion puede ser erronea en entradas ambiguas; se recomienda ajuste de umbral y verificacion secundaria en produccion.
- Licencia Apache-2.0 permite uso comercial, pero se debe mantener la atribucion del modelo base (MIT) y del origen de los datos segun el archivo NOTICE incluido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mokolabs/moko-japanese-prompt-injection-detector-small
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-30m
- Modelo mediano de la misma familia: https://huggingface.co/mokolabs/moko-japanese-prompt-injection-detector

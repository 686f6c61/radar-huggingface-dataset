# japan-opendata/ja-pii-ner-v1

## Resumen

ja-pii-ner-v1 es un modelo encoder de tipo BERT para deteccion de informacion personal identificable (PII) en texto japones. Lo desarrolla Japan Open Data Lab (organizacion japan-opendata) como parte de su "serie de componentes de modelos de IA en japones". El modelo resuelve un problema concreto: localizar con precision de caracter 18 categorias distintas de datos personales (nombres, direcciones, telefonos, correos, numeros de tarjeta, My Number, secretos, etc.) para permitir su redaccion o enmascaramiento en pipelines de privacidad.

Se trata de un fine-tuning de tohoku-nlp/bert-base-japanese-v3, con 110,6 millones de parametros totales, disenado para ejecutarse en CPU. Incluye exportacion ONNX que reproduce exactamente el comportamiento de PyTorch y es compatible con transformers.js y Microsoft Presidio. Su relevancia actual reside en que cubre el japones, un idioma con poca cobertura en herramientas de deteccion de PII, y lo hace con licencia Apache 2.0 y entrenamiento exclusivamente sobre datos sinteticos, lo que evita riesgos de privacidad en el propio dataset.

La evaluacion declarada por el autor reporta un F1 micro de 0,9770 sobre el split de test de nvidia/Nemotron-PII-Japan (10.001 documentos, 43.064 spans), con cero falsos positivos sobre 2.068 documentos sin PII.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (base_model: tohoku-nlp/bert-base-japanese-v3) |
| Parametros totales | 110.645.029 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base BERT japones suele limitarse a 512 tokens, pero no se confirma) |
| Tipos de cuantizacion | FP32 soportado; INT8 dinamico medido pero no publicado (F1 cae a 0,8988); INT8 estatico degrada el modelo |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (onnxruntime) |
| Pipeline | token-classification |
| Etiquetas detectadas | 18: PERSON, ORGANIZATION, ADDRESS, POSTAL_CODE, PHONE, EMAIL, DATE_OF_BIRTH, MY_NUMBER, BANK_ACCOUNT, CREDIT_CARD, DRIVER_LICENSE, PASSPORT, HEALTH_INSURANCE, EMPLOYEE_ID, IP_ADDRESS, URL_PERSONAL, USERNAME, SECRET |
| Dataset de entrenamiento | nvidia/Nemotron-PII-Japan (datos sinteticos) |
| Tamano del repositorio | 0,9 GB |
| Descargas | 251 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de clasificacion de tokens sobre el encoder BERT japones de Tohoku NLP (bert-base-japanese-v3), con 110,6 millones de parametros. La tarea es token-classification en formato BIO: el modelo asigna a cada token una etiqueta de inicio, continuacion o exterior de entidad, y la decodificacion argmax sin umbral produce spans de caracteres exactos. No se trata de un modelo generativo ni de un modelo MoE; es un encoder compacto pensado para inferencia de baja latencia.

El entrenamiento utiliza el dataset nvidia/Nemotron-PII-Japan, compuesto integramente por datos sinteticos. El autor declara explicitamente que no se empleo informacion personal real ni en entrenamiento ni en evaluacion. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO (procedimiento poco habitual en modelos encoder de NER). La innovacion tecnica destacable es la exportacion ONNX FP32 que reproduce exactamente el modelo PyTorch en el conjunto de test completo (identicos TP/FP/FN por etiqueta), junto con un reconocedor personalizado para Microsoft Presidio que devuelve offsets de caracter directamente y evita los problemas de alineacion con la tokenizacion de spaCy en japones.

## Capacidades

- Deteccion de 18 tipos de PII en texto japones con spans de caracteres exactos.
- Clasificacion de tokens en formato BIO con decodificacion argmax sin umbral.
- Enmascaramiento y redaccion mediante el helper `redact.py` incluido en el repositorio (sustituye entidades por etiquetas como `<EMAIL>`).
- Troceado de documentos largos (chunking) y fusion de spans en el helper de produccion.
- Inferencia solo con ONNX Runtime, sin necesidad de PyTorch (ejemplo `examples/onnx_example.py`).
- Integracion con Microsoft Presidio mediante reconocedor personalizado (`presidio_recognizer.py`).
- Compatibilidad con transformers.js para ejecucion en navegador o entornos JavaScript.
- Ejecucion en CPU con latencia de aproximadamente 224 ms por documento en ONNX FP32.
- Capacidad multilingue: no disponible; el modelo solo soporta japones.
- Soporte de tool calling, agentes, vision o audio: no disponible (no son capacidades de este modelo).

## Casos de uso

- Redaccion de documentos antes de compartirlos: el modelo detecta nombres, direcciones, telefonos y correos en textos japoneses y el helper `redact.py` los sustituye por etiquetas, permitiendo anonimizar expedientes antes de enviarlos a terceros.
- Cumplimiento normativo en Japon: integrado en pipelines de tratamiento de datos para localizar My Number, numeros de cuenta bancaria y datos de seguro sanitario, categorias especialmente sensibles bajo la normativa japonesa de proteccion de datos.
- Preprocesamiento de logs y tickets de soporte: al ejecutarse en CPU a 4,46 documentos por segundo en ONNX, puede filtrar grandes volumenes de registros en busca de PII antes de almacenarlos o analizarlos.
- Integracion con Microsoft Presidio: el reconocedor incluido permite anadir deteccion de PII en japones a despliegues existentes de Presidio sin reescribir el pipeline de anonimizacion.
- Ejecucion en el navegador con transformers.js: al ser un modelo de 111M parametros con exportacion ONNX, puede desplegarse en aplicaciones web que redacten texto localmente sin enviar datos al servidor.
- Deteccion de secretos y credenciales: la etiqueta SECRET permite localizar claves y contrasenas embebidas en documentacion o codigo japones, aunque con menor recall (0,80) que el resto de categorias.
- Enmascaramiento previo a entrenamiento de modelos: permite limpiar corpus japoneses de PII antes de usarlos para fine-tuning de otros modelos, reduciendo el riesgo de memorizacion de datos personales.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de nvidia/Nemotron-PII-Japan convertido a spans de caracteres (10.001 documentos, 43.064 spans gold), decodificacion BIO argmax sin umbral:

| Metrica | Valor |
|---|---|
| Precision (micro) | 0,9965 |
| Recall (micro) | 0,9582 |
| F1 (micro) | 0,9770 |
| Tasa de falsos positivos en documentos sin PII | 0,0000 (0 / 2.068 documentos) |

Rendimiento por etiqueta (precision / recall / F1):

| Etiqueta | P | R | F1 |
|---|---|---|---|
| PERSON | 0,9987 | 0,9577 | 0,9778 |
| ORGANIZATION | 0,9918 | 0,8790 | 0,9320 |
| ADDRESS | 0,9919 | 0,9610 | 0,9762 |
| POSTAL_CODE | 1,0000 | 1,0000 | 1,0000 |
| PHONE | 0,9951 | 0,9562 | 0,9753 |
| EMAIL | 1,0000 | 1,0000 | 1,0000 |
| DATE_OF_BIRTH | 1,0000 | 1,0000 | 1,0000 |
| MY_NUMBER | 1,0000 | 1,0000 | 1,0000 |
| BANK_ACCOUNT | 1,0000 | 1,0000 | 1,0000 |
| CREDIT_CARD | 1,0000 | 1,0000 | 1,0000 |
| HEALTH_INSURANCE | 1,0000 | 1,0000 | 1,0000 |
| EMPLOYEE_ID | 0,9992 | 0,9990 | 0,9991 |
| IP_ADDRESS | 0,9984 | 0,9984 | 0,9984 |
| URL_PERSONAL | 1,0000 | 1,0000 | 1,0000 |
| USERNAME | 0,9989 | 0,9978 | 0,9984 |
| SECRET | 0,9620 | 0,8000 | 0,8736 |

DRIVER_LICENSE y PASSPORT no tienen spans gold en este conjunto de test (el dataset de origen no los contiene; solo los aporta el dato sintetico del autor), por lo que no se evaluan en las cifras anteriores.

Velocidad en CPU (Intel i7-11700F, 200 documentos, media por documento):

| Runtime | ms/doc | docs/sec |
|---|---|---|
| PyTorch (fp32) | 813,96 | 1,23 |
| ONNX (fp32) | 224,16 | 4,46 |

Comparativa en el mismo test restringida a las 3 etiquetas que mapean 1 a 1 (PERSON, ORGANIZATION, ADDRESS; 24.149 spans gold):

| Modelo | P | R | F1 (3 etiquetas) |
|---|---|---|---|
| ja-pii-ner-v1 | 0,9947 | 0,9325 | 0,9626 |
| az225/privacy-masker-ja-pii-ner-30m | 0,6343 | 0,6809 | 0,6568 |

El autor advierte que las definiciones de etiqueta difieren: az225 separa toponimos en una etiqueta LOCATION; contando LOCATION como ADDRESS su recall en ADDRESS sube a 0,9821, y su recall en PERSON (0,9961) es superior al de este modelo (0,9577).

## Requisitos de hardware

- VRAM estimada: el modelo FP32 ocupa aproximadamente 440 MB de pesos (111M parametros); la exportacion ONNX FP32 ronda los 440 MB y la version INT8 medida ocupa 188 MB (no publicada).
- Cabe en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, asi como en CPU sin GPU dedicada.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir lotes grandes; para uso interactivo basta una GPU de gama media o incluso CPU.
- Despliegue: transformers (pipeline token-classification), ONNX Runtime (sin PyTorch), transformers.js en navegador, Microsoft Presidio con el reconocedor incluido, y vLLM/TGI no aplican de forma nativa a un encoder de clasificacion de tokens (no es un modelo generativo).
- Latencia medida: 224,16 ms por documento en ONNX FP32 y 813,96 ms en PyTorch FP32 sobre Intel i7-11700F; throughput de 4,46 docs/s en ONNX y 1,23 docs/s en PyTorch.
- La cuantizacion INT8 dinamica reduce el modelo a 188 MB y 122 ms por documento, pero degrada el F1 micro a 0,8988; el autor no la publica y recomienda FP32 como configuracion soportada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 (test propio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ja-pii-ner-v1 | 110,6M | no disponible | 0,9770 micro (16 etiquetas evaluadas) | Apache 2.0 | Hugging Face, ONNX, Presidio |
| az225/privacy-masker-ja-pii-ner-30m | no disponible (nombre sugiere 30M) | no disponible | 0,6568 en 3 etiquetas comunes | no disponible | Hugging Face |
| tohoku-nlp/bert-base-japanese-v3 | no disponible | no disponible | no aplica (modelo base, no fine-tuned para PII) | no disponible | Hugging Face |

La comparacion directa con az225 debe leerse con cautela por las diferencias en definicion de etiquetas descritas en la seccion de benchmarks. No se dispone de datos de otros modelos comparables de deteccion de PII en japones en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta japones; no se ha evaluado su comportamiento en otros idiomas y no debe asumirse transferencia.
- Entrenado exclusivamente con datos sinteticos: el rendimiento sobre texto real de dominios muy especificos (juridico, medico, industrial) puede diferir del reportado en el test sintetico.
- Recall bajo en SECRET (0,80) y en ORGANIZATION (0,8790): puede dejar pasar claves y nombres de organizaciones en produccion.
- DRIVER_LICENSE y PASSPORT no estan evaluados por ausencia de spans gold en el test; su fiabilidad real es desconocida.
- El modelo solo detecta; el enmascaramiento depende del helper `redact.py` o de implementaciones propias, y errores en la fusion de spans pueden dejar PII expuesta.
- La cuantizacion INT8 degrada gravemente el modelo (F1 0,8988 en dinamica, degradacion total en estatica); en produccion debe usarse FP32.
- Riesgo de alucinacion: al ser un modelo de clasificacion de tokens no genera texto, pero puede producir falsos positivos en cadenas que imitan patrones de PII (numeros, correos) sin serlo; el autor reporta cero falsos positivos en 2.068 documentos sin PII, aunque esta cifra corresponde a su conjunto sintetico.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero debe conservarse el aviso de licencia y no se ofrece garantia.
- No se especifica la longitud maxima de contexto; para documentos largos es necesario aplicar chunking, que el helper de produccion implementa pero cuyos efectos sobre la precision no se detallan.
- Sesgos conocidos: no disponible en la informacion proporcionada; al entrenar con datos sinteticos, la distribucion de nombres y direcciones puede no reflejar la diversidad real de Japón.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/japan-opendata/ja-pii-ner-v1
- Perfil del autor: https://huggingface.co/japan-opendata
- Pagina de modelos de Japan Open Data Lab: https://jpopendata.jp/models/
- Modelo base: https://huggingface.co/tohoku-nlp/bert-base-japanese-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-PII-Japan
- Modelo comparable az225: https://huggingface.co/az225/privacy-masker-ja-pii-ner-30m

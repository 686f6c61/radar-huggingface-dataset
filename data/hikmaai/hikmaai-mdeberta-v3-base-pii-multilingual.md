# HikmaAI/hikmaai-mdeberta-v3-base-pii-multilingual

## Resumen

HikmaAI/hikmaai-mdeberta-v3-base-pii-multilingual es un modelo de token classification (NER con etiquetado BIO) orientado a la deteccion de informacion personal identificable (PII), fine-tuned por HikmaAI a partir de microsoft/mdeberta-v3-base. La version publicada es la 1.2.0 y cubre 18 tipos de entidad, entre ellos PERSON, EMAIL, PHONE, CREDIT_CARD, BANK_ACCOUNT, IP_ADDRESS, SECRET, MEDICAL_ID o DEMOGRAPHIC.

El modelo trabaja sobre 11 idiomas (en, vi, hi, th, zh, ja, ru, ar, sv, es, it) y se distribuye en formato ONNX (FP32, FP16 e INT8), lo que lo hace apto para despliegue en infraestructura x86 sin GPU y para tareas de redaccion de datos sensibles en pipelines de datos. Su relevancia actual radica en la combinacion de cobertura multilingue amplia, un conjunto extenso de entidades sensibles y licencia Apache-2.0, condiciones poco comunes en modelos de deteccion de PII multilingues.

En la model card el autor reporta un F1 de 0,9279, con precision de 0,9369 y recall de 0,9191. El repositorio ocupa 9,9 GB, un tamano elevado que refleja las multiples exportaciones incluidas (FP32, FP16 e INT8).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v2/mDeBERTa-v3-base), token classification con etiquetado BIO |
| Parametros totales | No disponible en la informacion proporcionada (modelo base: microsoft/mdeberta-v3-base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX FP32, ONNX FP16 y ONNX INT8 (dynamic quantization x86-safe) |
| Idiomas soportados | 11: en, vi, hi, th, zh, ja, ru, ar, sv, es, it |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (exportaciones FP32, FP16 e INT8); tokenizer incluido en subcarpeta |

## Arquitectura y entrenamiento

El modelo es un encoder transformer basado en mDeBERTa-v3, fine-tuned para token classification con esquema BIO sobre 18 clases de entidad. La salida es una etiqueta por token que se agrupa posteriormente en entidades mediante estrategias de agregacion (en el ejemplo de la model card se usa `aggregation_strategy="simple"`).

Los hiperparametros de entrenamiento reportados son 4 epochs, learning rate 2e-05 y batch size 16. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (en una tarea discriminativa como NER no son habituales). El autor tampoco describe el proceso de destilacion o generacion de etiquetas. La model card si documenta un ajuste tecnico relevante en la exportacion INT8: en cada capa unas pocas columnas de la segunda entrada del feed-forward son mucho mayores que el resto, por lo que una unica escala de 8 bits para todo el tensor eliminaba informacion; esas ocho columnas se procesan ahora mediante un pequeno producto en 32 bits, lo que aproxima la salida a la del modelo FP32 a costa de un incremento de tamano inferior a 1 MB y una ralentizacion de pocos puntos porcentuales.

## Capacidades

- Deteccion de entidades PII en texto libre mediante token classification con 18 tipos: PERSON, EMAIL, PHONE, ADDRESS, LOCATION, ID_NUMBER, CREDIT_CARD, DATE_OF_BIRTH, ORGANIZATION, IP_ADDRESS, URL, USERNAME, PASSWORD, MEDICAL_ID, BANK_ACCOUNT, SECRET, DEVICE_ID y DEMOGRAPHIC.
- Procesamiento multilingue en 11 idiomas, incluyendo espanol, ingles, arabe, chino, japones, ruso, hindi, tailandes, vietnamita, sueco e italiano.
- Inferencia en CPU x86 gracias a las exportaciones ONNX (FP32, FP16 e INT8).
- Integracion con el ecosistema Hugging Face via `optimum.onnxruntime` y el pipeline `token-classification` de Transformers.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes: el modelo es exclusivamente un clasificador de tokens.

## Casos de uso

- Redaccion de datos antes de entrenar modelos: el detector identifica emails, telefonos, tarjetas o cuentas bancarias en corpus multilingues para sustituirlos por marcadores antes de alimentar pipelines de entrenamiento o analitica.
- Cumplimiento de RGPD en logs de aplicaciones: se ejecuta en streaming sobre registros de servidor en espanol, ingles e italiano para enmascarar PII antes de almacenarlos o exportarlos a sistemas de observabilidad.
- Moderacion y seguridad en plataformas UGC: deteccion de credenciales filtradas (PASSWORD, SECRET, USERNAME), IP_ADDRESS y DEVICE_ID en publicaciones o comentarios para activar alertas y retirar contenido.
- Saneamiento de datasets para investigacion clinica o financiera: las clases MEDICAL_ID y BANK_ACCOUNT permiten localizar identificadores sensibles en documentacion de historiales o extractos antes de compartir conjuntos con terceros.
- Enriquecimiento de DLP (data loss prevention): integrado como paso previo a gateways de correo o de subida de ficheros, el modelo marca documentos que contienen datos personales y decide si bloquear o registrar el envio.
- Anonimizacion en atencion al cliente: en transcripciones y tickets multilingues se detectan nombres, direcciones y telefonos para generar versiones redactadas antes de revisiones humanas o analisis de calidad.
- Etiquetado asistido de corpus para entrenar modelos NER propios: el modelo sirve como preetiquetador en herramientas de anotacion, reduciendo el trabajo manual en 11 idiomas con un F1 reportado de 0,9279.

## Benchmarks y rendimiento

La model card solo publica metricas agregadas del conjunto de evaluacion empleado por el autor, sin especificar el dataset ni la comparacion con terceros:

| Metrica | Valor |
|---|---|
| Loss | 0,0648 |
| Precision | 0,9369 |
| Recall | 0,9191 |
| F1 | 0,9279 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni desglose por idioma o por tipo de entidad.

## Requisitos de hardware

- VRAM estimada: no se indica en la informacion disponible. Al tratarse de un encoder base (arquitectura mDeBERTa-v3-base) y distribuirse en ONNX FP32, FP16 e INT8, la inferencia cabe con holgura en GPU de consumo, pero no se aportan cifras concretas de memoria.
- GPU recomendadas: no disponibles. Las exportaciones ONNX estan pensadas para ejecucion en CPU x86 (INT8 dynamic quantization), por lo que GPU no es requisito.
- Compatibilidad con GPU de consumo: probable por tamano de arquitectura, pero no confirmada en la documentacion.
- Opciones de despliegue: `optimum.onnxruntime` con `ORTModelForTokenClassification` y el pipeline `token-classification` de Transformers; el repositorio incluye las exportaciones ONNX y el tokenizer en subcarpetas. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La model card solo indica que la nueva exportacion INT8 es "unos pocos por ciento mas lenta" que la anterior.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada. Como referencia cualitativa de la misma categoria (deteccion multilingue de PII en encoders transformer pequenos), cabria comparar con modelos como Microsoft Presidio (basado en spaCy y reglas), GLiNER o detectores PII derivados de XLM-R, pero no se han facilitado sus metricas ni parametros en la entrada disponible, por lo que no se ofrece tabla comparativa.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hikmaai-mdeberta-v3-base-pii-multilingual | No disponible (base mDeBERTa-v3) | No disponible | 11 | Apache-2.0 | Hugging Face, ONNX |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan analisis de sesgo por idioma, genero o dominio en la model card; el conjunto de evaluacion y su composicion no se detallan.
- Riesgo de alucinacion: al ser un clasificador de tokens no genera texto, pero puede producir falsos positivos o falsos negativos en entidades ambiguas (por ejemplo, ORGANIZATION frente a LOCATION o PERSON) con impacto directo en tareas de enmascarado.
- Limitaciones de idioma y contexto: la longitud maxima de contexto no se declara; el soporte de 11 idiomas no implica el mismo rendimiento en todos ellos, ya que no hay metricas desglosadas.
- Uso comercial: la licencia Apache-2.0 permite uso comercial y modificacion con atribucion; no obstante, conviene revisar las obligaciones de la licencia del modelo base original de Microsoft.
- Caveat de produccion: si se calibro un umbral sobre la exportacion INT8 anterior (revision `1aacd08e`), la model card advierte explicitamente de que debe recalibrarse con la nueva exportacion INT8 publicada el 28 de diciembre de 2026.
- El repositorio ocupa 9,9 GB, lo que puede suponer un coste relevante de almacenamiento y ancho de banda al desplegar en multiples nodos si se descargan todas las exportaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HikmaAI/hikmaai-mdeberta-v3-base-pii-multilingual
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
- Perfil del autor: https://huggingface.co/HikmaAI
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0

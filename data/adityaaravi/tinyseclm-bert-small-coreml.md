# adityaaravi/TinySecLM-BERT-Small-CoreML

## Resumen

TinySecLM-BERT-Small-CoreML es un clasificador binario de textos para deteccion de phishing (correo electronico y SMS) desarrollado por adityaaravi como parte del proyecto de investigacion TinySecLM. Se obtiene a partir de `google/bert_uncased_L-4_H-512_A-8`, un transformer BERT con 4 capas y dimension oculta de 512 (del orden de 29 millones de parametros, cifra no confirmada en la informacion disponible), afinado de forma conjunta con una cabeza de clasificacion de dos clases y posteriormente convertido a Core ML con pesos comprimidos (cuantizacion entera) para ejecucion local en dispositivos Apple.

El modelo resuelve un problema de privacidad y latencia: permitir comprobaciones offline de mensajes sospechosos sin enviar contenido a un servidor. En las pruebas del autor sobre 1.100 textos de validacion SMS alcanza 99,55% de exactitud y 100% de recall, con 3,66 ms de mediana en comprobaciones sucesivas en la CPU de un iPhone 16 y un pico de 25 MiB de memoria de proceso.

Es relevante porque ejemplifica el limite practico de reducir un clasificador de seguridad a un modelo de menos de 4 capas manteniendo utilidad para filtrado en el borde, y porque publica de forma transparente donde falla: en un conjunto sintetico de desafio contextual la exactitud cae al 52,78% y el recall al 11,11%. Es un modelo de investigacion, no un producto de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT uncased (base `google/bert_uncased_L-4_H-512_A-8`, 4 capas, 512 dimensiones) con cabeza de clasificacion binaria |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base se describe como BERT-Small de 4 capas con hidden 512, sin cifra explicita) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens en la inferencia (entrenamiento: 256 para correo, 128 para SMS, con padding a cero) |
| Tipos de cuantizacion | Pesos comprimidos en la conversion a Core ML (referencia interna en INT8); los archivos se distribuyen como programa Core ML fijo |
| Idiomas soportados | Ingles (`en`), vocabulario uncased WordPiece original |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlpackage`, directorio `JointSmall.mlpackage`) |
| Pipeline | `text-classification` (clase 0 = benigno, clase 1 = phishing) |
| Tamano del repositorio | 0,0 GB segun Hugging Face |
| Libreria requerida | `coreml` / `coremltools` 9.0, NumPy 1.26.4, Transformers 4.57.6, macOS |

## Arquitectura y entrenamiento

La base es el BERT uncased L-4 H-512 A-8 con ocho cabezas de atencion, en la revision `606e4d55252882ac25ba1f1d1a182075830f5a90`. Sobre el encoder se anadio una cabeza de clasificacion de dos clases y se afinaron conjuntamente encoder y cabeza, es decir, no es solo un clasificador de cabezal congelado. Con posterioridad se convirtio a un programa Core ML de forma fija y se comprimieron los pesos, conservando el vocabulario uncased original.

El entrenamiento fue supervisionado con etiquetas de conjunto de datos: 87.012 correos de MeAJOR v2.0 y 4.262 textos de Mishra-Soni (403 de ellos phishing). En cada epoca se muestreo con probabilidad uniforme el correo completo o solo su cuerpo, y cada SMS se repitio cuatro veces por epoca. Se uso NVIDIA L4 con autocast BF16, PyTorch 2.8.0, Transformers 4.57.6, semilla 42, AdamW con learning rate 0,00004 y weight decay 0,01, calentamiento del 10%, decaimiento lineal, clipping de gradiente en 1 y tamano de lote 128 durante tres epocas (2.439 pasos). No se mencionan etapas de RLHF ni DPO. Se publica el SHA-256 del fuente FP32 (`3e9a2a69dcdddd955b8874c8b9d6426e21aaa84063d82a77ae5bfe42624f0dfd`) y sumas de verificacion en `SHA256SUMS`.

## Capacidades

- Clasificacion binaria de phishing frente a benigno en correo electronico y SMS, en ingles.
- Inferencia local offline en CPU de dispositivos Apple mediante Core ML, con forma de entrada fija (lote de uno, 256 tokens).
- Salida en logits por clase; el autor recomienda tratar las dos puntuaciones como logits y no como riesgos calibrados.
- Uso como senal orientativa en un flujo de moderacion o filtrado, no como decision automatica.
- Operacion con huella de memoria muy reducida (pico de 25 MiB de proceso en las pruebas del iPhone 16) y latencia de milisegundos en comprobaciones sucesivas.
- Capacidades multilingues: no disponibles; el modelo solo declara ingles.
- Sin soporte documentado de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Filtrado de SMS en el dispositivo en iOS: el clasificador procesa el texto con una ventana de 256 tokens y devuelve una etiqueta local sin salir del telefono, lo que evita enviar mensajes personales a un servidor; encaja en apps de extension o en la propia app Mensajes.
- Aviso orientativo en clientes de correo de escritorio en macOS: integrar el `.mlpackage` en un cliente que preclasifique correos entrantes y los marque para revision humana, aprovechando que no requiere GPU ni red.
- Prototipo de investigacion sobre seguridad en el borde: usar el modelo como referencia INT8 en un banco de pruebas reproducible (se documentan latencias de primera inferencia de 126-231 ms y mediana posterior de 3,66 ms) para medir el coste de reducir capas en tareas de seguridad.
- Deteccion de plantillas genericas de estafa en formularios o chats de corta longitud: con textos de menos de 128 tokens similares a los SMS de entrenamiento, el modelo sirve como primera pasada de triaje en un pipeline interno.
- Analisis de corpus historico de phishing en modo por lotes: aplicando el modelo a colecciones de correo etiquetadas (como las del estudio con 64 phishing de Nazario 2023 y 64 legitimos de SpamAssassin) para obtener una linea base con F1 de 0,7339 y comparar con modelos mayores.
- Educacion y auditoria de sesgos: el estudio publica tasas de falso positivo y falso negativo por conjunto (por ejemplo, FPR 0,51% y FNR 0,00% en SMS; FPR 7,81% y FNR 37,50% en los dos corpus externos), lo que permite ilustrar como cambian las metricas al cambiar la distribucion de datos.
- Pruebas de regresion de conversion de modelos: el autor verifico que el paquete Core ML reproduce la referencia INT8 con una unica discrepancia de 72 decisiones, por lo que el modelo sirve como caso de prueba de pipelines de conversion PyTorch a Core ML.

## Benchmarks y rendimiento

| Conjunto de validacion | N | Exactitud | Precision | Recall | F1 | FPR | FNR |
|---|---:|---:|---:|---:|---:|---:|---:|
| SMS | 1100 | 99,55% | 96,15% | 100,00% | 0,9804 | 0,51% | 0,00% |
| Desafio contextual (sintetico) | 72 | 52,78% | 66,67% | 11,11% | 0,1905 | 5,56% | 88,89% |
| Externos (64 phishing Nazario 2023 + 64 legitimos SpamAssassin) | 128 | 77,34% | 88,89% | 62,50% | 0,7339 | 7,81% | 37,50% |

Notas sobre la medicion: los 1.100 textos de validacion SMS incluyen 125 intentos de phishing; en el desafio contextual sintetico se fallaron 32 de 36 casos de phishing, especialmente cuando la intencion dependia del contexto. En los corpus externos se usaron los cuerpos visibles de los mensajes tras filtrar repeticiones y solapamientos de plantilla, con Core ML en CPU y limite de 256 tokens. Las latencias medidas en el iPhone 16 son de 126-231 ms en las primeras comprobaciones y mediana de 3,66 ms en las posteriores, con pico de 25 MiB de memoria; quedan excluidos el arranque desde Mensajes y la entrega de notificaciones. No se han publicado resultados de MMLU, HumanEval ni GSM8K, que no aplican a este modelo.

## Requisitos de hardware

- Inferencia solo en CPU con Core ML (`ComputeUnit.CPU_ONLY`), pensada para lote de uno y forma fija.
- Huella de memoria observada: pico de 25 MiB de proceso en iPhone 16; no se publica VRAM ni uso de GPU.
- Ejecucion en consumer device: si, en iPhone 16 (documentado) y previsiblemente en otros dispositivos Apple con soporte Core ML; no hay datos para Android ni para CUDA.
- Despliegue en macOS: coremltools 9.0, NumPy 1.26.4 y Transformers 4.57.6 con el directorio completo `JointSmall.mlpackage`; no se documenta vLLM, llama.cpp, Ollama ni TGI porque el artefacto es exclusivamente Core ML.
- Latencia: 126-231 ms en la primera comprobacion y 3,66 ms de mediana en las siguientes, con las 42 comprobaciones sinteticas de SMS por debajo de un segundo de presupuesto total.
- No existe una ruta de ejecucion en Linux, Windows ni CUDA descrita por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinySecLM-BERT-Small-CoreML | No disponible (BERT-L4-H512-A8) | 256 tokens | Clasificacion phishing en el borde, Core ML | Apache 2.0 | Hugging Face + GitHub del proyecto |
| `google/bert_uncased_L-4_H-512_A-8` (modelo base) | BERT-Small de 4 capas | 512 tokens | Representaciones generales, sin cabeza de seguridad | Apache 2.0 | Hugging Face |
| BertForSequenceClassification generica de 4 capas | Comparable al base | 512 tokens | Clasificacion generica de texto | Apache 2.0 (segun base) | Hugging Face |
| Modelos mayores tipo BERT-base o DeBERTa para phishing | Del orden de 110-400 millones (no verificado aqui) | 512 tokens | Mayor capacidad, mayor coste | Variable | Variable |

No hay en la informacion proporcionada comparaciones medidas de este modelo frente a alternativas de la misma tarea con el mismo protocolo; la unica referencia interna es el propio estudio de escalado del autor y la comparacion FP32 frente a INT8/Core ML.

## Limitaciones y advertencias

- Rendimiento muy dependiente del contexto: en el desafio sintetico el recall cae al 11,11% y la exactitud al 52,78%, con 32 de 36 casos de phishing no detectados cuando la intencion solo se deduce del contexto.
- En corpus externos (Nazario 2023 frente a SpamAssassin) la exactitud baja al 77,34%, con 37,50% de falsos negativos; cada clase proviene de una fuente y epoca distintas, de modo que parte del resultado puede reflejar diferencias de estilo de escritura.
- Solo ingles y vocabulario uncased; no hay garantia alguna de comportamiento con otros idiomas o con jerga no vista.
- La ventana de 256 tokens puede truncar el fragmento que da sentido al mensaje, y el propio autor advierte que el truncado puede ocultar la parte relevante.
- Las puntuaciones son logits, no probabilidades calibradas: no deben interpretarse como riesgo cuantitativo.
- No usar la prediccion como unico criterio para bloquear un mensaje, autorizar un pago o confiar en un enlace; las campanas actuales, el contexto del remitente, el historial ausente, la escritura adversarial y los cambios de idioma degradan el rendimiento.
- Riesgo de alucinacion bajo en sentido generativo (es un clasificador), pero persiste el riesgo de clasificacion erronea silenciosa, en especial falsos negativos.
- Privacidad: el modelo puede retener informacion de entrenamiento; se recomienda inferencia local con consentimiento y no registrar mensajes ni salidas.
- Licencia Apache 2.0 permite uso comercial, pero el artefacto solo es ejecutable via Core ML en plataformas Apple; portarlo a otros runtimes exigiria reconvertir desde el fuente FP32 no distribuido en este repositorio.
- Es un modelo de investigacion con 0 descargas y 0 likes en Hugging Face en el momento de la consulta, sin soporte comunitario documentado.

## Enlaces

- Hugging Face: https://huggingface.co/adityaaravi/TinySecLM-BERT-Small-CoreML
- Repositorio GitHub del proyecto: https://github.com/AdityaaRavi/TinySecLM
- Sitio web del proyecto: https://adityaaravi.com/TinySecLM/
- Resultados de investigacion: https://adityaaravi.com/TinySecLM/#training
- Demo en iPhone: https://adityaaravi.com/TinySecLM/#phone
- Protocolo de tiempos SMS: https://github.com/AdityaaRavi/TinySecLM/blob/main/docs/research/sms_filter.md
- Estudio y limitaciones: https://github.com/AdityaaRavi/TinySecLM/blob/main/docs/research/bert_scale.md
- Codigo de entrenamiento (revision fijada): https://github.com/AdityaaRavi/TinySecLM/tree/b644d670ac4d51dd1b3682d765cf088573f96514
- Modelo base en Hugging Face: https://huggingface.co/google/bert_uncased_L-4_H-512_A-8/tree/606e4d55252882ac25ba1f1d1a182075830f5a90
- Archivo de phishing de Jose Nazario (2023): https://monkey.org/~jose/phishing/
- Corpus Apache SpamAssassin `easy_ham_2`: https://spamassassin.apache.org/old/publiccorpus/

# altslate/indic-pii-redactor-base-GGUF

## Resumen

`altslate/indic-pii-redactor-base-GGUF` es la version en formato GGUF del modelo `altslate/indic-pii-redactor-base`, un encoder de 306.939.648 parametros (aproximadamente 307M) especializado en deteccion de datos personales (PII) en texto en ingles, hindi, hinglish y seis idiomas indicos adicionales (marati, bengali, tamil, telugu, gujarati y kannada). Lo desarrolla Altslate Labs y su proposito es localizar y enmascarar informacion personal india antes de enviar texto a registros, sistemas de analitica o a un LLM.

El modelo detecta 16 tipos de entidades: Aadhaar, PAN, GSTIN, IFSC, UPI ID, numero de cuenta bancaria, telefono, voter ID, pasaporte, carnet de conducir, matricula de vehiculo, codigo PIN, nombre, direccion, correo electronico y fecha de nacimiento. Es relevante porque ofrece una alternativa Apache-2.0, ejecutable en CPU propia mediante llama.cpp, frente a modelos PII genericos que no conocen identificadores especificos del contexto indio.

Esta version GGUF no es un modelo conversacional: llama.cpp ejecuta el encoder y devuelve un vector por token, y el script cliente `redact.py` (que depende solo de numpy) aplica las capas finales almacenadas en `head.npz` y convierte esos vectores en etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer para token-classification (base: altslate/indic-pii-redactor-base) |
| Parametros totales | 306.939.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens configurados en llama-server; el modelo fue entrenado con secuencias de hasta 256 tokens |
| Tipos de cuantizacion | Q8_0 y F16 |
| Idiomas soportados | en, hi, mr, bn, ta, te, gu, kn (mas hinglish en el texto de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (encoder) + head.npz (cabezal en float32) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 307M de parametros utilizado como backbone de NER/token-classification. En lugar de generar texto, produce una etiqueta por token tras aplicar las capas finales de clasificacion, que en esta version GGUF se distribuyen aparte en el archivo `head.npz`. La conversion a GGUF se realizo con `convert_hf_to_gguf.py` de llama.cpp sin reentrenar nada: los pesos del encoder son identicos a los del modelo original en PyTorch.

Los datos de entrenamiento, la composicion exacta del dataset y los detalles de refinamiento (RLHF/DPO u otros) no se especifican en esta model card; la informacion remite al card del modelo base `altslate/indic-pii-redactor-base`. Se sabe que se evaluo frente a los conjuntos publicos `indiapii-bench` (969 textos) y `ylemis` (4462 textos), que se usaron para identificar debilidades pero no para entrenar. El modelo fue probado con llama.cpp b12282.

## Capacidades

- Deteccion de entidades PII en texto: 16 tipos (Aadhaar, PAN, GSTIN, IFSC, UPI ID, cuenta bancaria, telefono, voter ID, pasaporte, carnet de conducir, matricula, codigo PIN, nombre, direccion, correo y fecha de nacimiento).
- Salida con offsets de caracteres (`spans`) y funcion de enmascarado directo (`redact`) mediante `redact.py`.
- Soporte multilingue en 8 idiomas: ingles, hindi, marati, bengali, tamil, telugu, gujarati y kannada, ademas de hinglish.
- Ejecucion local sobre CPU mediante llama.cpp, con el servidor en modo `--embedding --pooling none`.
- Verificacion de integridad: si el servidor devuelve numeros invalidos, `redact.py` aborta con error en lugar de tratar el texto como limpio.
- No soporta generacion de texto, chat, tool calling ni modo thinking.

## Casos de uso

- Desidentificacion previa a envio a LLM: pasar los mensajes por `redact.py` con el modelo en servidor local para sustituir Aadhaar, PAN o telefonos por marcadores como `[PAN]` antes de enviarlos a una API externa.
- Sanitizacion de logs y trazas de aplicacion: procesar por lotes los mensajes registrados (fragmentos de unos 167 caracteres, ~38 ms de mediana en Q8_0) para eliminar identificadores personales antes de almacenarlos o enviarlos a sistemas de analitica.
- Cumplimiento de privacidad en atencion al cliente: enmascarar datos personales en conversaciones de soporte en hindi, hinglish o ingles antes de que las transcriba un sistema de QA o de que se reenvien a otro modelo.
- Preprocesado para pipelines de datos y datasets: anonimizar corredores de texto en bengali, tamil o telugu antes de agregarlos o compartirlos con terceros.
- Aplicacion de escritorio o movil en entorno local: al requerir solo numpy y un servidor llama.cpp, permite proteger datos en equipos sin GPU; la model card reporta 38 ms de mediana con Q8_0 en 4 hilos ARM (NVIDIA DGX Spark).
- Filtro en formularios y mensajes de usuario de una aplicacion india: detectar y resaltar antes de persistir identificadores como GSTIN, IFSC o UPI ID que un usuario haya introducido en campos no previstos.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre conjuntos de desarrollo (no son los tests finales) y comparacion con modelos PII en GGUF:

| Conjunto | Metrica | Original (PyTorch) | F16 | Q8_0 |
|---|---|---|---|---|
| Dev en/hi/hinglish, 500 mensajes | recall / precision | 0.998 / 0.994 | 0.998 / 0.994 | 0.998 / 0.994 |
| Dev seis idiomas, 300 | recall / precision | 0.984 / 0.987 | 0.984 / 0.987 | 0.984 / 0.987 |
| Dev seis idiomas con nombres no vistos, 300 | recall / precision | 0.859 / 0.983 | 0.859 / 0.983 | 0.859 / 0.983 |
| indiapii, 969 textos | F1 | 0.952 | 0.952 | 0.952 |
| ylemis, 4462 textos | F1 | 0.983 | 0.983 | 0.983 |

Comparativa con otros modelos PII pequenos (mitades de desarrollo, precision / recall / F1 a nivel de caracter):

| Modelo | indiapii | ylemis |
|---|---|---|
| small (141M) | 0.963 / 0.981 / 0.972 | 0.993 / 0.931 / 0.961 |
| base (307M, este modelo) | 0.912 / 0.997 / 0.952 | 0.968 / 0.998 / 0.983 |
| Kavach-PII-270M (F16) | 0.900 / 0.968 / 0.933 | 0.999 / 0.985 / 0.992 |
| PII-Tracer (0.6B, F16) | 0.854 / 0.998 / 0.920 | 0.865 / 0.999 / 0.927 |

## Requisitos de hardware

- VRAM/RAM: Q8_0 ocupa 341 MB en disco y F16 629 MB; puede ejecutarse en CPU sin GPU.
- GPU recomendadas: cualquier GPU con mas de 1 GB de memoria libre es suficiente; no requiere A100, H100 ni RTX 4090.
- GPU de consumo: cabe con holgura en cualquier GPU consumer.
- Opciones de despliegue: llama.cpp (`llama-server` con `--embedding --pooling none`, `-c 8192 -b 8192 -ub 8192`) y `redact.py` como cliente Python (solo numpy). Ollama y LM Studio no sirven solos porque no aplican el cabezal de clasificacion.
- Latencia reportada: mediana de 38 ms por mensaje (mediana de 167 caracteres), con el 95% por debajo de 107 ms, en Q8_0 con 4 hilos ARM (NVIDIA DGX Spark), cliente incluido.
- En documentos largos hay que trocear en pasajes de hasta 256 tokens, que es la longitud de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Cobertura | indiapii F1 | ylemis F1 | Licencia |
|---|---|---|---|---|---|
| indic-pii-redactor-base (este) | 307M | 16 tipos, 8 idiomas | 0.952 | 0.983 | Apache-2.0 |
| indic-pii-redactor-small | 141M | 3 idiomas (en, hi, hinglish) | 0.972 | 0.961 | no disponible en esta ficha (repo Apache-2.0 en el original) |
| Kavach-PII-270M | 270M | 52 tipos, incluye organizaciones | 0.933 | 0.992 | licencia Gemma |
| PII-Tracer | 0.6B | multilingue general | 0.920 | 0.927 | no disponible |

Kavach-PII-270M rinde mejor en ylemis y cubre mas tipos, pero su licencia es la de Gemma; este modelo es Apache-2.0. PII-Tracer casi no pierde entidades, pero enmascara mas texto no sensible.

## Limitaciones y advertencias

- Confunde numeros de pedido o factura con identificadores: oculta 280 de 280 numeros de pedido de indiapii (la version small oculta el 39%).
- Bajo recall con nombres en escritura nativa no vistos en entrenamiento: solo el 31% de los caracteres se detectan, frente al 97% con nombres comunes.
- No tiene etiquetas para organizaciones, lugares, IDs de salud ni IDs de cliente o cuenta.
- Enmascara numeros que solo se parecen a un Aadhaar; no debe usarse como unico mecanismo en escenarios con consecuencias legales o de seguridad.
- No funciona como modelo de chat: necesita llama.cpp en modo embedding y el cliente `redact.py`; no es usable directamente en Ollama ni en LM Studio.
- Longitud de entrenamiento limitada a 256 tokens; documentos mas largos requieren troceado manual.
- Los resultados de la tabla son de conjuntos de desarrollo, no de tests finales; los tests finales estan en el card del modelo base.
- Numero de descargas y likes en el Hub: 0 en el momento de la consulta, lo que indica que es una publicacion muy reciente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/altslate/indic-pii-redactor-base-GGUF
- Modelo base: https://huggingface.co/altslate/indic-pii-redactor-base
- Version small GGUF: https://huggingface.co/altslate/indic-pii-redactor-small-GGUF
- Dataset indiapii-bench: https://huggingface.co/datasets/maskflow-ai/indiapii-bench
- Dataset ylemis: https://huggingface.co/datasets/Pranshurs/ylemis-india-pii-benchmark
- Modelo comparado Kavach-PII-270M-GGUF: https://huggingface.co/inboxpraveen/Kavach-PII-270M-GGUF
- Modelo comparado PII-Tracer-GGUF: https://huggingface.co/perplexity-ai/PII-Tracer-GGUF

# 2008-horse/horse-american-english

## Resumen

Horse American English (en-US) 1.1 es un modelo especializado en conversión de grafemas a fonemas (grapheme-to-phoneme, G2P) para inglés estadounidense. Dado un palabra escrita con letras, devuelve su pronunciación en el Alfabeto Fonético Internacional (IPA), codificada internamente en símbolos ARPAbet con dígitos de acentuación. Lo desarrolla el autor identificado como 2008-horse, y se distribuye como dos grafos ONNX más un fichero de vocabulario, sin código ni dependencias incluidas.

El modelo resuelve un problema acotado pero recurrente en pipelines de voz: obtener la pronunciación de una palabra sin recurrir a un diccionario cerrado ni a un servicio en línea. Al ejecutarse de forma totalmente local con un runtime ONNX, encaja en sistemas de síntesis de voz (TTS), reconocimiento automático del habla (ASR) o herramientas de enseñanza de pronunciación donde la latencia y la privacidad importan.

La relevancia actual es limitada: el repositorio no tiene descargas ni interacciones, el tamaño es de 0,0 GB (los ficheros declarados suman unos 5,0 MiB), y la licencia es propia, gratuita solo para uso no comercial. No es un modelo de lenguaje generativo, sino un componente fonético de dominio muy restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador-decodificador (encoder + decoder paso a paso) sobre ONNX; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de una palabra de hasta 32 caracteres y hasta 64 pasos de decodificación |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés estadounidense (en-US) |
| Licencia | horse-models-community-license-v2.0 (gratuita para uso no comercial; uso comercial requiere licencia) |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder-step.onnx`) más `vocab.json` |
| Tamano del repo | 0,0 GB (ficheros declarados: ~5,0 MiB) |
| Entrada | palabra en minúsculas, letras a-z y apóstrofos internos, máximo 32 caracteres |
| Salida | símbolos ARPAbet con dígito de acento, convertibles a IPA |

## Arquitectura y entrenamiento

La información disponible describe dos grafos ONNX: un codificador que procesa la secuencia de letras y un decodificador que genera un símbolo fonético por paso, realimentando la salida anterior y manteniendo estados ocultos (h, c) y una máscara de atención. La decodificación es greedy: se elige el símbolo con mayor puntuación, excluyendo los tokens especiales de relleno y de inicio, y se detiene al emitir el símbolo de fin. La presencia de estados h/c y de claves apunta a un mecanismo de atención con memoria recurrente, pero el autor no publica detalles de capas, dimensiones ni mecanismo exacto.

No se han publicado datos sobre el volumen de entrenamiento, la composición del corpus, el uso de RLHF/DPO ni innovaciones técnicas más allá del propio diseño de inferencia. Tampoco hay información sobre el proceso de conversión a ONNX ni sobre la versión del runtime empleada en el entrenamiento. El modelo se probó con `onnxruntime-node` 1.19.2, según la model card.

## Capacidades

- Conversión de una palabra inglesa escrita a su pronunciación en IPA (vía ARPAbet con acentos).
- Funcionamiento totalmente offline, sin servidor ni llamadas de red.
- Entrada restringida a letras a-z y apóstrofos internos, hasta 32 caracteres; normaliza mayúsculas y apóstrofos tipográficos.
- Rechazo controlado de entradas inválidas: devuelve "no result" ante dígitos, guiones, espacios, cadenas vacías o palabras demasiado largas.
- Detección de salidas sin vocal: si la secuencia generada no contiene ningún símbolo vocálico, se descarta el resultado.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto libre.
- No dispone de modo thinking, visión, audio ni capacidades multimodales.
- Monolingüe: únicamente inglés estadounidense; el inglés británico es un modelo separado.

## Casos de uso

- Síntesis de voz (TTS): el modelo proporciona la transcripción fonética de cada palabra para alimentar un sintetizador neuronal o concatenativo, evitando depender de un diccionario de pronunciación cerrado y cubriendo palabras fuera de vocabulario.
- Reconocimiento del habla (ASR): se puede usar para construir el léxico de pronunciaciones del decodificador, generando variantes fonéticas de palabras nuevas o nombres propios.
- Enseñanza de inglés: una aplicación educativa puede mostrar la transcripción IPA de cualquier palabra introducida por el alumno, con acentuación incluida, sin conexión a internet.
- Herramientas de accesibilidad: lectores de pantalla y sistemas de comunicación aumentativa que necesiten pronunciar términos no catalogados en un diccionario estático.
- Preprocesado en pipelines de datos de voz: normalización fonética de corpus de texto para alinear con transcripciones acústicas o para aumentar datos de entrenamiento.
- Aplicaciones de escritorio o móviles embebidas: al ser dos grafos ONNX de unos pocos MiB, cabe en entornos con recursos muy limitados y sin conectividad, integrándose mediante `onnxruntime-node` u otros bindings de ONNX Runtime.
- Diccionarios y correctores de pronunciación: generación automática de entradas IPA para glosarios técnicos, marcas o topónimos que no aparecen en los diccionarios convencionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el tamaño declarado (~5,0 MiB de pesos y vocabulario), la huella de memoria es mínima y cabe en cualquier GPU consumer, e incluso en CPU.
- GPU recomendadas: no se requiere GPU; cualquier GPU con soporte de ONNX Runtime (por ejemplo, RTX 4090, A100, H100) puede ejecutarlo, pero el cuello de botella será el bucle de decodificación paso a paso, no el cómputo.
- Cabe en GPU consumer: sí, con margen amplio; también en CPU y potencialmente en dispositivos de borde.
- Opciones de despliegue: ONNX Runtime (probado con `onnxruntime-node` 1.19.2); otros runtimes compatibles con ONNX no están documentados por el autor.
- Latencia y throughput: no disponibles. La decodificación es secuencial (hasta 64 pasos por palabra), lo que limita el paralelismo por palabra; el procesamiento por lotes no está documentado.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato | Contexto/entrada |
|---|---|---|---|---|---|
| Horse American English (en-US) 1.1 | G2P encoder-decoder | en-US | Propietaria, no comercial gratuita | ONNX | Palabra de hasta 32 caracteres |
| Horse British English (en-GB) | G2P encoder-decoder | en-GB | Propietaria (misma familia) | ONNX | No disponible en esta ficha |
| eSpeak NG | G2P basado en reglas | Múltiples | GPL | Código/binario | Palabra o frase |
| CMU Pronouncing Dictionary | Diccionario léxico | en-US | BSD-like | Texto | Palabras catalogadas |

La comparación con herramientas de código abierto como eSpeak NG o el diccionario CMU es orientativa: no se dispone de datos de rendimiento del modelo de Horse que permitan una comparación cuantitativa. Otras alternativas neuronales de G2P no están identificadas en la información proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo convierte palabras aisladas; no procesa frases, puntuación ni contexto oracional, por lo que no resuelve homógrafos dependientes de contexto.
- Entrada limitada a 32 caracteres y a letras a-z con apóstrofos internos; cualquier otro carácter produce "no result".
- Solo inglés estadounidense; no cubre otras variedades ni otros idiomas.
- Riesgo de error en palabras poco frecuentes, nombres propios y préstamos; el autor no publica tasas de acierto ni evaluación.
- La licencia permite uso no comercial gratuito, pero el uso comercial requiere una licencia adicional; es un caveat crítico para producción.
- El repositorio no incluye código de inferencia: el integrador debe implementar el bucle de decodificación y la conversión ARPAbet-IPA, con el riesgo de errores que ello conlleva.
- Sin descargas ni validación comunitaria: no hay evidencia pública de robustez en producción.
- El modelo no genera texto ni razona; no debe presentarse como un modelo de lenguaje.
- No se documentan sesgos lingüísticos ni de otro tipo; al ser un componente fonético, el riesgo principal es la inexactitud en la pronunciación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/2008-horse/horse-american-english
- Página del modelo: https://2008-horse.com/models/horse-american-english/
- Documentación: https://2008-horse.com/models/horse-american-english/docs/
- Guía de inicio rápido: https://2008-horse.com/models/horse-american-english/docs/quickstart/
- Página de la familia Horse English: https://2008-horse.com/models/horse-english/
- Licencia: fichero `LICENSE` del repositorio (horse-models-community-license-v2.0)

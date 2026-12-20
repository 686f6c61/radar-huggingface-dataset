# empiriolabsai/punctuation-restoration

## Resumen

Punctuation Restoration es un modelo de clasificacion de tokens desarrollado por EmpirioLabs que restaura la puntuacion y las mayusculas iniciales en texto sin formato, tipicamente salida de sistemas de reconocimiento automatico del habla (ASR). En una sola pasada predice los signos terminales `.`, `,`, `?`, `!`, `:`, `-` y la capitalizacion inicial de cada palabra, cubriendo 24 idiomas.

Se trata de un fine-tuning de `jhu-clsp/mmBERT-base`, una arquitectura encoder tipo ModernBERT orientada a contexto largo. El modelo tiene 307.541.006 parametros y soporta ventanas de hasta 8.192 tokens, lo que permite procesar transcripciones de varios parrafos sin trocear en bloques de 512 tokens. Se distribuye con licencia Apache 2.0 y pesos ONNX en precision completa e int8 para ONNX Runtime y transformers.js.

Su relevancia actual radica en que mejora de forma sustancial a los modelos abiertos de referencia en la tarea: segun las mediciones del autor, obtiene 73,5 % de macro-F1 frente al 55,0 % de `oliverguhr/fullstop-punctuation-multilang-large` en 4 idiomas compartidos, y 65,9 % frente al 52,1 % de `kredor/punctuate-all` en 12 idiomas compartidos, sobre transcripciones zero-shot de FLEURS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer tipo ModernBERT (base: `jhu-clsp/mmBERT-base`) |
| Parametros totales | 307.541.006 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | ONNX en precision completa e int8 |
| Idiomas soportados | 24: búlgaro, catalán, checo, danés, neerlandés, inglés, finés, francés, alemán, griego, húngaro, indonesio, italiano, polaco, portugués, rumano, ruso, serbio, eslovaco, esloveno, español, sueco, turco y ucraniano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-base`, un encoder transformer de la familia ModernBERT con atencion de contexto largo, adaptado a clasificacion de tokens. La cabeza de clasificacion emite 14 etiquetas conjuntas que combinan el signo de puntuacion terminal y la capitalizacion inicial de cada token, de modo que puntuacion y truecasing se resuelven en una unica pasada en lugar de en dos etapas separadas.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos no estan disponibles. Si se documenta la evaluacion: 211.767 frases de habla leida retenidas y 8.096 transcripciones de test de FLEURS en los 24 idiomas, con entrada identica (minusculas y sin puntuar) para todos los modelos comparados. Tambien se verifica la equivalencia de las exportaciones ONNX: en 2.400 frases balanceadas (100 por idioma), el ONNX de precision completa coincide con PyTorch en el 100,0 % de los tokens y el int8 en el 99,3 %, con ambos grafos validados en secuencias completas de 8.192 tokens.

## Capacidades

- Restauracion de puntuacion terminal (`.`, `,`, `?`, `!`, `:`, `-`) por token.
- Truecasing: prediccion de mayuscula inicial de palabra en la misma pasada.
- Clasificacion de tokens en 14 etiquetas conjuntas de puntuacion y capitalizacion.
- Cobertura multilingue de 24 idiomas en un solo modelo.
- Contexto de 8.192 tokens para transcripciones de varios parrafos sin chunking.
- Exportacion ONNX (precision completa e int8) para ONNX Runtime y transformers.js.
- Integracion directa en el pipeline `token-classification` de transformers.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es un modelo discriminativo de etiquetado, no generativo.

## Casos de uso

- Postprocesado de ASR en produccion: insertar puntuacion y mayusculas en la salida de Whisper u otros motores antes de mostrarla al usuario, gracias a la ventana de 8.192 tokens que evita trocear transcripciones largas.
- Subtitulado y transcripcion de reuniones: segmentar y puntuar actas automaticas de varias horas procesando bloques de hasta 8.192 tokens por llamada.
- Normalizacion de texto para TTS: preparar texto plano con puntuacion correcta para mejorar la prosodia de sintetizadores de voz.
- Enriquecimiento de corpus para entrenamiento: recuperar puntuacion y mayusculas en datasets de texto limpiado o en minusculas antes de usarlos en fine-tuning.
- Indexacion y busqueda documental: mejorar la legibilidad y la segmentacion por frases de documentos OCR o extraidos de PDF antes de indexarlos.
- Despliegue en navegador o edge: usar los pesos ONNX int8 con transformers.js para puntuar texto en cliente sin backend, con una perdida de 0,6 puntos de macro-F1 respecto a la version completa.
- Procesamiento multilingue en plataformas de atencion al cliente: un unico modelo cubre los 24 idiomas, lo que simplifica el pipeline frente a mantener un modelo por idioma.

## Benchmarks y rendimiento

Datos publicados por el autor (medidos el 2026-12-20). La comparativa head-to-head usa macro-F1 agregada sobre los cinco signos compartidos (`. , ? - :`) en la interseccion exacta de idiomas de cada modelo rival.

| Comparativa (macro-F1 `. , ? - :`) | Solapamiento | Habla leida | FLEURS |
|---|---:|---:|---:|
| Punctuation Restoration vs `oliverguhr/fullstop-punctuation-multilang-large` | 4 idiomas | 74,6 % vs 54,6 % (+20,0 pts) | 73,5 % vs 55,0 % (+18,5 pts) |
| Punctuation Restoration vs `kredor/punctuate-all` | 12 idiomas | 67,9 % vs 49,0 % (+18,9 pts) | 65,9 % vs 52,1 % (+13,8 pts) |

Rendimiento agregado en los 24 idiomas:

| Metrica | Habla leida | FLEURS |
|---|---:|---:|
| Macro-F1 puntuacion (6 signos: `. , ? ! : -`) | 62,7 % | 56,5 % |
| F1 capitalizacion | 95,7 % | 91,5 % |

Resultados por idioma (seleccion; la model card incluye la tabla completa de 24):

| Idioma | Habla leida punct F1 | Habla leida cap F1 | FLEURS punct F1 | FLEURS cap F1 |
|---|---:|---:|---:|---:|
| Español (`es`) | 58,7 % | 95,0 % | 56,9 % | 90,6 % |
| Ingles (`en`) | 66,0 % | 95,7 % | 47,3 % | 90,8 % |
| Aleman (`de`) | 69,9 % | 99,2 % | 62,3 % | 98,2 % |
| Frances (`fr`) | 63,7 % | 96,2 % | 62,2 % | 92,0 % |
| Ruso (`ru`) | 67,8 % | 96,7 % | 67,5 % | 90,4 % |
| Eslovaco (`sk`) | 23,7 % | 59,4 % | 49,7 % | 90,9 % |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1,2 GB solo de pesos (307,5 M de parametros), mas activaciones; con secuencias de 8.192 tokens el pico de memoria crece de forma apreciable.
- En fp16/bf16 los pesos ocupan aproximadamente 0,6 GB; el ONNX int8 reduce el peso del fichero a un rango de 300-400 MB.
- GPU recomendadas: cualquier GPU con 2-4 GB de VRAM para ventanas cortas; para secuencias de 8.192 tokens conviene una GPU con 8-16 GB (RTX 3060/4070 en adelante, A10G, L4). En A100/H100 el modelo queda sobradamente dimensionado y el cuello de botella sera el throughput de batch.
- Cabe en GPU de consumo: si, en tarjetas integradas o dedicadas de gama media (GTX 1660, RTX 3050 en adelante) con ventanas moderadas; en CPU es viable con ONNX Runtime, especialmente en int8.
- Opciones de despliegue: transformers (`AutoModelForTokenClassification`), ONNX Runtime, transformers.js, y servidores compatibles con el pipeline `token-classification` (por ejemplo TGI). No se documenta soporte de llama.cpp ni Ollama por ser un modelo discriminativo, no generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Rendimiento (FLEURS, 5 signos) | Licencia |
|---|---:|---:|---:|---:|---|
| `empiriolabsai/punctuation-restoration` | 307,5 M | 8.192 | 24 | 73,5 % (4 idiomas) / 65,9 % (12 idiomas) | Apache 2.0 |
| `oliverguhr/fullstop-punctuation-multilang-large` | no disponible | no disponible | 4 en solapamiento | 55,0 % (4 idiomas) | no disponible |
| `kredor/punctuate-all` | no disponible | no disponible | 12 en solapamiento | 52,1 % (12 idiomas) | no disponible |

La ventaja medida del modelo de EmpirioLabs es de +18,5 puntos sobre `oliverguhr` y +13,8 puntos sobre `kredor` en FLEURS, con una cobertura de idiomas mayor y un contexto de 8.192 tokens frente al troceado habitual de 512 tokens de los modelos clasicos de puntuacion.

## Limitaciones y advertencias

- Los resultados son mediciones del propio autor; no consta replicacion independiente.
- El rendimiento es desigual por idioma: el eslovaco cae a 23,7 % de F1 de puntuacion y 59,4 % de capitalizacion en habla leida, y el serbio, el esloveno y el griego se situan por debajo del 50 % de F1 de puntuacion en habla leida. En FLEURS el ingles baja a 47,3 % de F1 de puntuacion.
- Es un modelo discriminativo: no genera texto, no razona y no admite instrucciones; solo etiqueta tokens.
- Solo restaura los seis signos documentados (`. , ? ! : -`); no cubre comillas, parentesis, punto y coma ni signos de apertura como `¿` o `¡`, relevantes en espanol.
- Riesgo de alucinacion entendido como insercion erronea de puntuacion: el modelo puede colocar signos donde no corresponden o capitalizar incorrectamente nombres propios y siglas, especialmente en dominios no vistos.
- La licencia Apache 2.0 permite uso comercial sin restricciones, pero no se documentan garantias ni condiciones adicionales del autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe aun validacion de la comunidad.
- La model card no detalla datos de entrenamiento, sesgos conocidos ni evaluaciones de robustez ante ruido de ASR, por lo que conviene validar en el dominio concreto antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/empiriolabsai/punctuation-restoration
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Modelo comparado 1: https://huggingface.co/oliverguhr/fullstop-punctuation-multilang-large
- Modelo comparado 2: https://huggingface.co/kredor/punctuate-all
- Web del autor: https://empiriolabs.ai
- Organizacion en Hugging Face: https://huggingface.co/empiriolabsai
- Plataforma: https://platform.empiriolabs.ai
- Discord: https://discord.gg/bM52azW4ZD

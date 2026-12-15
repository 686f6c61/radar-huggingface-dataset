# Aethra2007/Lumine2-SPX-Edition

## Resumen

Lumine2-SPX-Edition es una conversión independiente de precisión mixta del modelo multimodal Lumine 2, publicada por el usuario Aethra2007 y orientada a los runtimes BasicX 1 UltraFast y SPX 3. Se trata de una variante cuantizada del modelo base LumineResearch/Lumine2, con un empaquetado específico (archivos .spx) que no puede cargarse directamente con Transformers ni con llama.cpp, sino que requiere un lector compatible con SPX.

El modelo está pensado para inferencia multimodal de tipo image-text-to-text y para su uso como agente en entornos de juego, con soporte declarado para inglés y chino. La versión 0B01 se distribuye en dos variantes de precisión mixta (MP3.5b1 y MP3.5b2) que empaquetan 9.653.104.368 parámetros a aproximadamente 3,4842 bits por peso, con un tamaño de archivo de unos 4,2 GB por variante.

Su relevancia actual es limitada pero técnica: se trata de una vista previa técnica con solo 2 descargas y 2 likes, cuya utilidad principal es servir como banco de pruebas para integraciones de backend con hardware Blackwell, Ada y Apple Silicon (M4 Pro y M5) dentro del ecosistema BasicX/SPX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; arquitectura interna no especificada) |
| Parámetros totales | 9.653.104.368 |
| Parámetros activos | no disponible |
| Longitud de contexto | 131.072 posiciones (techo declarado en el protocolo de evaluación) |
| Tipos de cuantización | Precisión mixta SPX: MXFP4_W3, INT3, NVFP4, NF3_64, NF3_32, MXFP4 y BF16 (aproximadamente 3,4842 bits por peso empaquetados) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | .spx (archivo propietario SPX, 775 tensores por archivo; requiere lector compatible con SPX) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Lumine 2 en la documentación proporcionada; la model card solo indica que es un modelo multimodal de tipo image-text-to-text y vision-language-model, y que la variante SPX es una conversión de precisión mixta de LumineResearch/Lumine2. Tampoco se detallan datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

La innovación técnica destacable de esta edición es el esquema de cuantización mixta SPX MP, descrito por el autor como una búsqueda de precisión mixta sobre calidad del modelo, capacidades del hardware, coste de ejecución y presupuestos de memoria, y no como un único algoritmo de cuantización. Ambos paquetes conservan algunos tensores en BF16, y el layout b2 mantiene tensores FP4, por lo que no es un modelo totalmente entero. Cada archivo SPX contiene 775 tensores con un payload empaquetado de 4.204.192.992 bytes. La variante b1 está orientada a FP4 en Blackwell (probada en RTX 5070 bajo Windows), mientras que b2 está pensada para trabajo INT3 más regular, investigación en Ada y un servidor experimental de imagen única en M4 Pro. El runtime de Windows b1 aporta reemplazos MXFP4 calibrados para dos tensores de draft, con un total efectivo de 4.212.581.600 bytes empaquetados.

## Capacidades

- Generación de texto e inferencia multimodal image-text-to-text (visión-lenguaje).
- Procesamiento de observaciones visuales en formato de frames (el protocolo de evaluación usa frames de 1280×720).
- Soporte declarado como game-agent, orientado a aplicaciones interactivas y agentes en entornos de juego.
- Capacidades multilingües limitadas a inglés y chino.
- Integración con backend mediante SDK y ejemplo HTTP del proyecto Stellaria-Studio.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso explícito.

## Casos de uso

- Investigación en inferencia multimodal: el modelo permite estudiar el impacto de la cuantización mixta SPX sobre la calidad de un VLM, comparando NLL y KL frente a la referencia BF16 en 480 casos con 10.083 tokens de teacher forcing.
- Integración de backend en aplicaciones interactivas: mediante el ejemplo HTTP del SDK (observe.py) se puede conectar el modelo a un servicio local que recibe observaciones y devuelve texto, siempre con supervisión humana.
- Agentes de juego experimentales: el tag game-agent y el protocolo de frames alternos de 1280×720 sugieren su uso en bucles de observación-acción, aunque el propio autor advierte de que no se ha validado el rendimiento en juego en bucle cerrado.
- Evaluación de hardware Blackwell: la variante b1 está pensada para FP4 en RTX 5070 y permite medir prefill y decode en un entorno Windows con el runtime 0B01.
- Evaluación de hardware Ada: la variante b2 se orienta a investigación en GPUs Ada (por ejemplo, RTX 4090), con mediciones de prefill y decode documentadas.
- Servidor experimental en Apple Silicon: b2 se ha probado como servidor de imagen única en M4 Pro, con la advertencia de que el servicio Metal puede fallar o producir salida repetitiva y no cumple requisitos de tiempo real.
- Estudio de recuperación en contexto largo: el protocolo usa un historial sintético residente de 130.165 tokens con techo de 131.072 posiciones, útil para analizar rutas adaptativas de selección de historial.

## Benchmarks y rendimiento

Evaluación con teacher forcing sobre 480 casos y 10.083 tokens (NLL medio por token; KL medida desde BF16 hacia el candidato; 224 casos de opción múltiple como subconjunto diagnóstico):

| Modelo | NLL medio | KL desde BF16 | Perplejidad / BF16 | Opciones correctas |
|---|---:|---:|---:|---:|
| Referencia BF16 | 3,9810 | 0 | 1,000 | 48 / 224 |
| MP3.5b1 | 4,1601 | 0,7961 | 1,196 | 57 / 224 |
| MP3.5b2 | 4,1673 | 0,7948 | 1,205 | 59 / 224 |

Protocolo de rendimiento (dos frames alternos de 1280×720, un calentamiento y 20 mediciones, historial sintético residente de 130.165 tokens, techo de 131.072 posiciones, hasta 20 tokens generados; prefill y extremo a extremo en medianas):

| Dispositivo y candidato | Prefill (ms) | Decode (tok/s) | Petición (ms) | Tokens emitidos |
|---|---:|---:|---:|---:|
| RTX 5070 · b1 + draft overlay | 279,65 | 136,65 | 411,46 | 330 |
| RTX 4090 · b2 histórico | 317,32 | 106,35 | 539,40 | 400 |
| RTX 4090 · b2 repetición | 616,32 | 58,88 | 942,06 | 400 |
| M4 Pro · b2 investigación | 8.720,67 | 9,65 | 10.808,69 | 400 |
| M5 · b2 investigación | 21.184,12 | 8,27 | 23.502,05 | 400 |

El autor advierte de que el resultado en RTX 4090 varió de forma material entre ejecuciones y que no se ha demostrado ni la recuperación semántica completa a 128K ni una aceleración universal.

## Requisitos de hardware

- Tamaño de archivo por variante: 4.225.692.922 bytes (b1) y 4.225.697.018 bytes (b2), unos 4,2 GB por archivo .spx; el repositorio completo ocupa 19,3 GB.
- Memoria adicional necesaria: la model card indica que la memoria del modelo, la caché KV, el staging y el scratch son costes adicionales no incluidos en el tamaño del archivo.
- GPU recomendadas: RTX 5070 para b1 (orientado a FP4 en Blackwell, bajo Windows); RTX 4090 para b2 (Ada, investigación); Apple Silicon M4 Pro y M5 para b2 en modo servidor experimental.
- Compatibilidad con GPU de consumo: sí, con RTX 5070 y RTX 4090; no se proporciona runtime para Windows SM89 ni SM86 en el archivo de escritorio 0B01.
- Opciones de despliegue: únicamente el runtime 0B01 de BasicX/SPX (Windows Server con Start-BasicX-Inference.cmd y macOS con Start.command); no es compatible con Transformers, llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: según la tabla de rendimiento anterior; en RTX 5070 con b1 y draft overlay, 136,65 tok/s de decode y 411,46 ms por petición; en M5 con b2, 8,27 tok/s y 23.502,05 ms por petición.
- No existe implementación ROCm cualificada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumine2-SPX-Edition (b1/b2) | 9.653.104.368 (aprox. 3,4842 bpw) | 131.072 posiciones | NLL 4,1601 / 4,1673 frente a BF16 3,9810 | Apache 2.0 | Hugging Face, requiere runtime SPX |
| LumineResearch/Lumine2 (BF16) | no disponible | no disponible | NLL 3,9810 (referencia) | no disponible | Hugging Face |
| Otros VLM de tamaño comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría; la única referencia directa es el modelo base Lumine 2 en BF16, del que esta edición es una conversión cuantizada.

## Limitaciones y advertencias

- Vista previa técnica: el autor la describe explícitamente como technical preview, no como versión lista para producción.
- Formato propietario: los archivos .spx requieren un lector compatible con SPX y no se pueden cargar con Transformers ni llama.cpp; no se deben renombrar los archivos ni mezclar componentes de runtime entre variantes.
- Servicio Metal experimental: puede fallar o producir salida repetitiva y no cumple requisitos de tiempo real.
- Las acciones generadas pueden ser incorrectas o repetitivas; el autor recomienda no depender de ellas sin supervisión humana.
- No se ha validado la recuperación semántica completa a 128K ni el rendimiento en juego en bucle cerrado.
- Las diferencias en opción múltiple (57/224 y 59/224 frente a 48/224) no establecen superioridad de capacidad, según el propio autor.
- La divergencia a nivel de token no garantiza acciones seguras o efectivas.
- Idiomas limitados a inglés y chino.
- Sin implementación ROCm cualificada y sin runtime Windows SM89/SM86 en el archivo de escritorio 0B01.
- El resultado en RTX 4090 varió de forma material entre ejecuciones (106,35 frente a 58,88 tok/s).
- Riesgo de sesgos y alucinaciones no documentado en la información disponible; no se han publicado evaluaciones de sesgo.
- Uso comercial permitido por la licencia Apache 2.0, pero el autor restringe el uso a investigación, aplicaciones interactivas e integración de backend con permiso, y prohíbe capturar material privado o reproducir instrucciones antiguas.

## Enlaces

- Hugging Face: https://huggingface.co/Aethra2007/Lumine2-SPX-Edition
- Modelo base: https://huggingface.co/LumineResearch/Lumine2
- Aplicaciones y SDK (release 0B01): https://github.com/Stellaria-Studio/Lumine2-SPX-Edition/releases/tag/0B01
- Repositorio en inglés: https://github.com/Stellaria-Studio/Lumine2-SPX-Edition
- README en chino simplificado: https://github.com/Stellaria-Studio/Lumine2-SPX-Edition/blob/0B01/README.zh-CN.md
- Ejemplo HTTP del SDK: https://github.com/Stellaria-Studio/Lumine2-SPX-Edition/blob/0B01/sdk/observe.py
- Pruebas del servicio empaquetado y baselines de historial completo: https://github.com/Stellaria-Studio/Lumine2-SPX-Edition/blob/0B01/BENCHMARKS.md

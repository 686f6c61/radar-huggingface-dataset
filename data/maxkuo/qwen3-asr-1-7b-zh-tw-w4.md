# Maxkuo/Qwen3-ASR-1.7B-zh-TW-W4

## Resumen

Qwen3-ASR-1.7B-zh-TW-W4 es una version cuantizada a 4 bits del modelo de reconocimiento automatico del habla Maxkuo/Qwen3-ASR-1.7B-zh-TW, un fine-tuning de Qwen3-ASR-1.7B orientado a mandarin de Taiwan y a code-switching mandarin-ingles. Lo publica el usuario Maxkuo en Hugging Face y su proposito es reducir el peso de los pesos de 4,7 GB a 2,7 GB para su despliegue en vLLM, manteniendo una precision cercana a la del modelo sin cuantizar.

La cuantizacion es mixta: las capas lineales del decodificador de texto se cuantizan con GPTQ a 4 bits, salvo el 10 % de grupos de capas mas sensibles, que se conservan a 8 bits, todo ello en formato compressed-tensors. El codificador de audio, los embeddings y la cabeza de salida permanecen en BF16. La relevancia actual reside en que permite ejecutar un ASR especializado en mandarin de Taiwan en GPUs de consumo con un coste de memoria mucho menor y sin una perdida medible en las tareas principales de transcripcion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (codificador de audio + decodificador de texto transformer); cuantizacion GPTQ mixta en el decodificador |
| Parametros totales | 1,7 B (denominacion del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ 4 bits y 8 bits (mixta), formato compressed-tensors; resto en BF16 |
| Idiomas soportados | zh (mandarin de Taiwan y mandarin continental), en |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (model.safetensors, 2.682.160.664 bytes) |

## Arquitectura y entrenamiento

El modelo es un sistema de reconocimiento automatico del habla compuesto por un codificador de audio y un decodificador de texto basado en la familia Qwen3. La cuantizacion se aplico exclusivamente a las proyecciones lineales q/k/v/o y gate/up/down de las 28 capas del decodificador de texto (196 capas lineales agrupadas en 112 grupos). El codificador de audio, los embeddings y el lm_head se mantienen en BF16, ya que vLLM no cuantiza el codificador de audio de Qwen3-ASR.

El proceso de cuantizacion empleo GPTQ simetrico con una escala por cada 128 canales de entrada, damping de 0,01 y sin reordenacion de activaciones. La calibracion utilizo 512 clips: 256 de mandarin de Taiwan de corpus comercialmente utilizables, 128 de mandarin continental y 128 de ingles (Common Voice English, con hablantes separados del conjunto de test en ingles). El modelo transcribe primero cada clip y despues ejecuta el prompt junto con su propia transcripcion por el decodificador para recoger las entradas de cada capa. La precision mixta se determino con una pasada GPTQ independiente sobre los 128 clips en ingles, que ordeno los grupos de capas por error de cuantizacion y mantuvo a 8 bits el 10 % mas sensible (12 grupos).

## Capacidades

- Transcripcion de voz a texto en mandarin de Taiwan y mandarin continental.
- Reconocimiento de code-switching mandarin-ingles dentro de una misma frase.
- Transcripcion de ingles.
- Manejo de audio de reuniones y grabaciones largas (evaluado en sesiones de reunion).
- Robustez frente a silencios y ruido: en la revision del 15 de diciembre de 2026, el modelo no inventa frases en 0 de 153 silencios reales de Common Voice, 0 de 300 ruidos modulados sinteticos y 3 de 100 toses.
- Integracion con vLLM mediante la deteccion automatica de la configuracion de cuantizacion en config.json.
- No se documentan capacidades de tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Transcripcion de reuniones en mandarin de Taiwan: el modelo mantiene un CER medio de 23,38 en cuatro sesiones de reunion, el mejor resultado de la comparativa presentada, lo que lo hace adecuado para actas automaticas de reuniones con varios hablantes.
- Subtitulado de clases y conferencias: en el conjunto NTUML2021 de 2.000 intervenciones obtiene un 5,40 % de error, por debajo de la mayoria de alternativas, por lo que sirve para generar transcripciones de material docente en mandarin.
- Transcripcion de sesiones parlamentarias: en el conjunto Legislative Yuan IVOD (947 intervenciones, sustituciones y eliminaciones) obtiene un 5,90 %, adecuado para sistemas de archivo y busqueda de actas.
- Atendimiento de code-switching en atencion al cliente: con un 8,65 % de error en ASCEND (439 intervenciones), puede transcribir conversaciones donde el hablante alterna mandarin e ingles, comun en entornos profesionales taiwaneses.
- Despliegue en GPU de consumo: al ocupar 2,7 GB de pesos en lugar de 4,7 GB, cabe en tarjetas como la RTX 3060 Ti, donde se midio una mediana de 0,103 s por intervencion de 3 a 10 s a traves de vLLM, lo que permite transcripcion casi en tiempo real en equipos modestos.
- Procesado por lotes de corpus en ingles y mandarin: en GigaSpeechBench (5.222 intervenciones, 12 dominios) obtiene un 4,04 % de error y en ingles un 14,75 % de media en tres conjuntos, util para pipelines de generacion de datos de entrenamiento o indexacion de audio.
- Integracion en servidores de inferencia con vLLM: la configuracion de cuantizacion se lee automaticamente de config.json y la memoria ahorrada en pesos se destina a la cache KV, lo que permite mayor concurrencia con la misma GPU.

## Benchmarks y rendimiento

Tasas de error en porcentaje; la precision de ejecucion de cada modelo se indica en la cabecera de columna.

| Conjunto de test | Intervenciones | TEA-ASR-1.1 (BF16) | Breeze-ASR-25 (BF16) | Qwen3-ASR-1.7B (fp8) | Qwen3-ASR-1.7B-zh-TW (fp8) | Este modelo (4-bit) | Build 4-bit anterior (2026-12-13) |
|---|---|---|---|---|---|---|---|
| Common Voice 19 zh-TW test | 5.013 | 3,62 | 7,09 | 3,75 | 3,17 | 3,34 | 3,37 |
| NTUML2021 lectures | 2.000 | 6,42 | 8,66 | 8,87 | 5,46 | 5,40 | 5,40 |
| Legislative Yuan IVOD, sustituciones + eliminaciones | 947 | 6,69 | 5,50 | 5,85 | 5,80 | 5,90 | 6,02 |
| ASCEND test (code-switching) | 439 | 9,57 | 17,17 | 10,13 | 8,44 | 8,65 | 8,72 |
| GigaSpeechBench Mandarin, 12 dominios | 5.222 | 4,97 | 10,72 | 3,93 | 3,94 | 4,04 | 4,00 |
| Reuniones, 4 sesiones, CER medio | — | 30,29 | 30,80 | 23,63 | 23,51 | 23,38 | 23,46 |
| Frases en ingles, media de 3 conjuntos | 2.513 | 26,27 | 21,65 | 16,16 | 14,48 | 14,75 | 15,24 |

Frente al Qwen3-ASR-1.7B base, la media en mandarin de Taiwan, code-switching y reuniones es 1,47 puntos menor (IC 95 %: 1,27 a 1,67), frente a 1,44 del fine-tuning sin cuantizar, por lo que la cuantizacion no supone una perdida medible en esas tareas. En ingles la mejora es de 1,41 puntos (IC 95 %: 0,65 a 2,30), frente a 1,67 del fine-tuning sin cuantizar.

Velocidad: una build de precision mixta con la misma estructura (12 de 112 grupos a 8 bits) midio una mediana de 0,103 s por intervencion en una RTX 3060 Ti a traves de vLLM (100 intervenciones de ASCEND de 3 a 10 s, una peticion a la vez, dos rondas intercaladas), frente a 0,121-0,123 s del modelo base en fp8; esta build concreta no se volvio a medir.

## Requisitos de hardware

- VRAM estimada para inferencia: pesos de 2,7 GB en 4 bits mixtos; con cache KV y overhead de vLLM, cabe comodamente en GPUs de 8 GB o mas.
- GPU recomendadas: RTX 3060 Ti (medida en la model card), RTX 4090, A100, H100; cualquier GPU con al menos 8 GB de VRAM.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores como la RTX 3060 Ti.
- Opciones de despliegue: vLLM (soporte nativo de compressed-tensors y deteccion automatica desde config.json). No se documentan otros motores como llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: 0,103 s por intervencion de 3 a 10 s en RTX 3060 Ti con vLLM (una peticion a la vez) en una build de estructura identica.

## Comparativa con modelos similares

| Modelo | Parametros | Precision | Licencia | Error medio relevante |
|---|---|---|---|---|
| Este modelo (Qwen3-ASR-1.7B-zh-TW-W4) | 1,7 B | 4 bits mixtos (GPTQ) | cc-by-sa-4.0 | 3,34 en CV19 zh-TW; 5,40 en NTUML2021; 14,75 en ingles |
| Qwen3-ASR-1.7B-zh-TW (fp8) | 1,7 B | fp8 | no disponible | 3,17 en CV19 zh-TW; 5,46 en NTUML2021; 14,48 en ingles |
| Qwen3-ASR-1.7B (fp8) | 1,7 B | fp8 | no disponible | 3,75 en CV19 zh-TW; 8,87 en NTUML2021; 16,16 en ingles |
| TEA-ASR-1.1 (BF16) | no disponible | BF16 | no disponible | 3,62 en CV19 zh-TW; 6,42 en NTUML2021; 26,27 en ingles |
| Breeze-ASR-25 (BF16) | no disponible | BF16 | no disponible | 7,09 en CV19 zh-TW; 8,66 en NTUML2021; 21,65 en ingles |

## Limitaciones y advertencias

- Alucinacion en ruido: en la grabacion de 5 s de ruido de sala que origino el problema, y en 5 de 7 copias escaladas en volumen, esta build sigue inventando una frase donde el modelo sin cuantizar no produce nada; el autor esta probando otras recetas de cuantizacion.
- Regresion en ingles: la cuantizacion reduce parte de la mejora en ingles del fine-tuning (1,41 frente a 1,67 puntos de mejora sobre el base); si el ingles es prioritario, el autor recomienda usar el modelo sin cuantizar en fp8.
- Restricciones de licencia: cc-by-sa-4.0 exige atribucion y compartir igual; puede ser restrictiva para uso comercial propietario.
- Sesgos y dominio: el modelo esta especializado en mandarin de Taiwan y code-switching; su rendimiento en otros idiomas o variantes no esta documentado.
- Longitud de contexto: no disponible; no se especifica la duracion maxima de audio soportada.
- Soporte de motores: la cuantizacion esta pensada para vLLM; no se garantiza su funcionamiento en otros motores de inferencia.
- Recuento de parametros no verificado y repo de 8,0 GB, mayor que el archivo de pesos individual por la presencia de otros ficheros.
- Solo 64 descargas y 1 like en el momento de la consulta: modelo con adopcion muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-W4
- Modelo base (sin cuantizar): https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW
- Repositorio de Qwen3-ASR-1.7B (referencia de la familia): no disponible en la informacion proporcionada

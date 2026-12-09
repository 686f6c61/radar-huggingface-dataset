# Me-Daniel/Nemotron-3.5-Bolt-E2B-GGUF

## Resumen

Nemotron 3.5 Bolt E2B GGUF es una cuantización en formato GGUF del modelo NVIDIA Nemotron 3.5 Bolt E2B, un modelo pequeno de razonamiento y tool calling construido sobre Gemma 4 E2B. Lo publica el usuario Me-Daniel en Hugging Face y esta pensado para su uso con llama.cpp. El modelo base lo desarrolla NVIDIA y se distribuye bajo licencia OpenMDW 1.1. El repo contiene 4.647.450.147 parametros segun los pesos safetensors del modelo original.

La aportacion principal de esta ficha no es el modelo en si, sino el proceso de cuantizacion: el autor afirma que su archivo de 3,4 GB queda aproximadamente un 43% mas cerca del modelo BF16 original (en divergencia KL) que los archivos Q4_K_M estandar del mismo tamano, y que su archivo de 2,7 GB queda un 34% mas cerca que un IQ3_XXS equivalente. Esto lo consigue asignando mas bits a las partes pequenas pero sensibles del modelo (claves y valores de atencion, compuertas por capa, proyecciones) y manteniendo la tabla de embeddings por capa en memoria de CPU.

El modelo es multimodal (image-text-to-text, con soporte de audio segun el proyector mmproj) y esta orientado a conversacion, razonamiento con modo thinking y llamadas a herramientas. Es relevante para desarrolladores que quieran desplegar un modelo pequeno de razonamiento en hardware modesto, incluidos telefonos, con una fidelidad al original superior a la de las cuantizaciones convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Gemma 4 E2B (modelo base NVIDIA Nemotron 3.5 Bolt E2B) |
| Parametros totales | 4.647.450.147 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (3,4 GB), IQ3_XXS (2,7 GB); proyector mmproj en F16 (1,0 GB) |
| Idiomas soportados | no disponible (la model card menciona evaluacion en ingles y aleman) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | GGUF (para llama.cpp); modelo base en BF16 safetensors |

## Arquitectura y entrenamiento

El modelo base es Nemotron 3.5 Bolt E2B de NVIDIA, descrito en la model card como un modelo pequeno de razonamiento y tool calling construido sobre Gemma 4 E2B. La arquitectura concreta (atencion, capas, mecanismo de mezcla de expertos) no se detalla en la informacion disponible; la model card solo indica que el modelo tiene 35 capas y que aproximadamente la mitad de los pesos (1,8 GiB de 3,4 GB) residen en una tabla de embeddings por capa que llama.cpp mantiene en memoria de CPU. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica destacable esta en la cuantizacion, no en el entrenamiento. El autor describe un proceso en cuatro pasos: (1) asignar 8 y 6 bits a las partes pequenas pero sensibles (claves y valores de atencion reutilizados por 20 capas posteriores, compuertas de entrada y proyecciones por capa, salida de atencion, que suman unos 100 MB) y bajar un paso la cabeza de salida para compensar; (2) generar una imatrix propia a partir de texto mixto renderizado con la plantilla de chat del modelo, con thinking activado e incluyendo tool calls; (3) usar Q5_0 en la cabeza de salida en lugar de Q5_K por velocidad en Metal; (4) partir de los pesos BF16 de NVIDIA, sin copiar tensores de otros archivos. El proyector de vision y audio se convierte desde los mismos pesos.

## Capacidades

- Generacion de texto conversacional con plantilla de chat propia.
- Razonamiento en modo thinking, activado por defecto y desactivable con `--reasoning off`.
- Tool calling y function calling, con datos de evaluacion especificos para chats con llamadas a herramientas.
- Procesamiento de imagenes (pipeline image-text-to-text) mediante el proyector mmproj.
- Procesamiento de audio segun la model card del proyector mmproj.
- Capacidades multilingues: la model card evalua en ingles y aleman, pero no se publica una lista oficial de idiomas.
- Compatible con endpoints (tag `endpoints_compatible`) y con el ecosistema llama.cpp.

## Casos de uso

- Asistente conversacional local en portatiles: el archivo de 3,4 GB con 1,4 GiB en GPU y 1,8 GiB en CPU permite ejecutar un modelo de razonamiento con tool calling en equipos sin GPU dedicada de gran capacidad.
- Despliegue en telefonos y dispositivos de gama baja: el archivo IQ3_XXS de 2,7 GB (0,96 GiB en GPU, 1,5 GiB en CPU) esta pensado para escenarios donde cada gigabyte cuenta, asumiendo mayor deriva respecto al original.
- Agentes con llamadas a herramientas: el modelo esta entrenado para tool calling y la cuantizacion conserva mejor la fidelidad en chats con tool calls (KL 0,026 frente a 0,040 de Q4_K_M estandar), lo que lo hace adecuado para pipelines de agentes que invocan APIs.
- Razonamiento con modo thinking en entornos con recursos limitados: permite activar o desactivar el razonamiento segun la latencia requerida, con temperatura 1.0 y top-p 0.95 recomendados por NVIDIA.
- Procesamiento multimodal de imagenes y audio en local: con el proyector mmproj F16 de 1,0 GB se pueden analizar imagenes (la model card menciona una prueba con formas y un numero) y audio sin depender de servicios en la nube.
- Prototipado e investigacion de cuantizacion: el repo documenta metodologia, metricas KL y comparativas con otras cuantizaciones, lo que lo convierte en material util para estudiar tecnicas de cuantizacion con imatrix.
- Servicio de inferencia ligero con llama-server: el comando `llama-server -hf Me-Daniel/Nemotron-3.5-Bolt-E2B-GGUF -ngl 99 --jinja` levanta un endpoint compatible con la API de chat.

## Benchmarks y rendimiento

La model card no incluye benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.); el autor lo indica explicitamente: "We ran no task benchmarks". Los unicos datos de rendimiento son metricas de fidelidad de cuantizacion (divergencia KL respecto al modelo BF16) y velocidad de generacion.

| Metrica | Este 3,4 GB | Q4_K_M (mradermacher i1) 3,4 GB | Q4_K_M (NVIDIA) 4,1 GB | Este 2,7 GB | IQ3_XXS (mradermacher i1) 2,7 GB |
|---|---|---|---|---|---|
| KL, Wikipedia ingles | 0,068 | 0,125 | 0,125 | 0,46 | 0,72 |
| KL, codigo | 0,038 | 0,065 | 0,067 | 0,25 | 0,42 |
| KL, Wikipedia aleman | 0,082 | 0,155 | 0,153 | 0,58 | 0,91 |
| KL, libros | 0,085 | 0,141 | 0,143 | 0,63 | 0,78 |
| KL, chats con tool calls | 0,026 | 0,040 | 0,041 | 0,15 | 0,23 |
| Mismo token top que BF16 | 88-97% | 84-97% | 84-97% | 67-93% | 64-91% |

El autor reporta que la KL global del archivo de 3,4 GB es 0,57 veces la de cualquiera de los dos Q4_K_M (intervalo del 95%: 0,55-0,59), y la del archivo de 2,7 GB es 0,66 veces la del IQ3_XXS (0,64-0,67). En respuestas generadas por el propio modelo (thinking activado, puntuando solo sus propios tokens), la relacion es 0,59 en 84 prompts de chat y 0,55 en 48 prompts de tool calling para el archivo de 3,4 GB; 0,66 y 0,48 para el de 2,7 GB.

| Archivo | Pesos en GPU | Embeddings por capa (CPU) | Velocidad de generacion |
|---|---|---|---|
| Este 3,4 GB | 1,4 GiB | 1,8 GiB | 69 tokens/s |
| Q4_K_M (mradermacher i1) | 1,4 GiB | 1,8 GiB | 69 tokens/s |
| Este 2,7 GB | 0,96 GiB | 1,5 GiB | 75 tokens/s |
| IQ3_XXS (mradermacher i1) | 0,96 GiB | 1,5 GiB | 70 tokens/s |

Medido en un Mac M5 Pro con Metal y llama.cpp b12973 (9 de diciembre de 2026).

## Requisitos de hardware

- VRAM para inferencia: 1,4 GiB en GPU para el archivo de 3,4 GB y 0,96 GiB para el de 2,7 GB; el resto de pesos (1,8 GiB y 1,5 GiB respectivamente) residen en memoria de CPU.
- Memoria de sistema: al menos 1,8 GiB adicionales para la tabla de embeddings por capa en el archivo de 3,4 GB, mas el espacio del proyector mmproj (1,0 GB) si se usa vision o audio.
- GPU recomendadas: el autor solo documenta pruebas en un Mac M5 Pro con Metal. No se publican datos para A100, H100, RTX 4090 u otras GPU; no disponible.
- Cabe en GPU consumer: si, en la mayoria de GPU consumer modernas, dado que la GPU solo necesita ~1,4 GiB; tambien es viable en CPU pura o en telefonos con el archivo de 2,7 GB.
- Opciones de despliegue: llama.cpp (probado en b12973 con soporte de Gemma 4), llama-server con `-hf` y `--jinja`. Otros motores (vLLM, TGI, Ollama) no estan documentados en la informacion disponible.
- Latencia y throughput: 69 tokens/s para el archivo de 3,4 GB y 75 tokens/s para el de 2,7 GB en un M5 Pro; no hay datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nemotron 3.5 Bolt E2B (este GGUF, 3,4 GB) | 4.647.450.147 | no disponible | GGUF Q4_K_M | OpenMDW 1.1 | KL 0,57x frente a Q4_K_M estandar |
| Nemotron 3.5 Bolt E2B Q4_K_M (mradermacher i1) | 4.647.450.147 | no disponible | GGUF Q4_K_M | OpenMDW 1.1 | Misma velocidad, mayor KL |
| Nemotron 3.5 Bolt E2B Q4_K_M (NVIDIA) | 4.647.450.147 | no disponible | GGUF Q4_K_M (4,1 GB) | OpenMDW 1.1 | Mayor tamano, mayor KL |
| Nemotron 3.5 Bolt E2B IQ3_XXS (mradermacher i1) | 4.647.450.147 | no disponible | GGUF IQ3_XXS | OpenMDW 1.1 | Alternativa de 2,7 GB |

No se dispone de datos para comparar con modelos de otras familias (por ejemplo, Gemma 4 E2B original u otros modelos pequenos de razonamiento) en la informacion proporcionada.

## Limitaciones y advertencias

- La metrica KL mide cercania al original, no calidad en tareas; el autor no ejecuto benchmarks de tareas y solo verifico una imagen de prueba (formas y un numero).
- El archivo de 2,7 GB coincide con el token top del original solo entre el 67% y el 93% de las veces; el autor recomienda el archivo de 3,4 GB si el espacio lo permite.
- Solo se probo en un Mac con una compilacion de llama.cpp (b12973); el comportamiento en otras plataformas y motores no esta verificado.
- Requiere una version de llama.cpp con soporte de Gemma 4; versiones anteriores pueden no cargar el modelo.
- No se publica lista oficial de idiomas soportados; la evaluacion se limita a ingles y aleman.
- No se detallan sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- Licencia OpenMDW 1.1: es una licencia "other" con nombre propio; conviene revisar sus terminos en el enlace oficial antes de un uso comercial.
- El modelo base es de NVIDIA; esta ficha es una cuantizacion de terceros y su calidad depende del proceso descrito por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Me-Daniel/Nemotron-3.5-Bolt-E2B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Cuantizaciones de referencia de mradermacher: no disponible (enlace no incluido en la informacion proporcionada)
- llama.cpp: no disponible (enlace no incluido en la informacion proporcionada)

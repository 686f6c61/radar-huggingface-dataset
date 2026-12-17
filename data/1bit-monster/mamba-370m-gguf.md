# 1bit-MONSTER/Mamba-370M-GGUF

## Resumen

Mamba-370M-GGUF es la conversion a formato GGUF del modelo base state-spaces/mamba-370m, realizada por el proyecto 1bit-MONSTER. Se trata de un modelo de lenguaje de arquitectura Mamba-1 pura (modelo de espacio de estados, SSM), sin atencion ni capas MoE, con 371.516.416 parametros y un vocabulario de 50.280 tokens. El modelo original fue desarrollado por el equipo state-spaces y esta publicado bajo licencia Apache 2.0.

La relevancia de este repositorio es doble. Por un lado, ofrece pesos GGUF listos para usar con llama.cpp y con el motor 1bit, incluyendo una version f16 recomendada y cuatro cuantizaciones (Q8_0, Q6_K, Q5_K_M, Q4_K_M). Por otro, documenta una correccion del kernel Vulkan `SSM_SCAN` para Mamba-1 que elevo la velocidad de decodificacion de 25,8 tok/s a 173,5 tok/s en hardware Strix Halo, convirtiendo el modelo en un caso de referencia reproducible para validar implementaciones de SSM.

El autor advierte explicitamente que las cuantizaciones no alcanzan su umbral de calidad (same top-1 >= 95 % frente a f16): la mejor, Q8_0, mide 92,16 %. Por tanto, el archivo recomendado para calidad es el f16 (715 MiB), y las cuantizaciones se ofrecen solo para entornos con memoria restringida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba-1 (SSM, sin atencion ni MoE) |
| Parametros totales | 371.516.416 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q4_K_M (Q4_0, IQ4_XS y Q3_K_M pendientes de publicar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Vocabulario | 50.280 tokens |
| Tamano del repo | 2,0 GB |
| Tamano de ficheros | f16 715 MiB; Q8_0 385 MiB; Q6_K 301 MiB; Q5_K_M 259 MiB; Q4_K_M 222 MiB |
| Modelo base | state-spaces/mamba-370m (via state-spaces/mamba-370m-hf@b519127f) |
| SHA256 del f16 fuente | d77303b0e3063c0e329265d3c2bed501d64c3e465f9dab3a57f17f4737b46465 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Mamba-1, un modelo de espacio de estados selectivo que sustituye la atencion por un mecanismo de recurrencia con parametros dependientes de la entrada. No contiene capas de atencion ni mezcla de expertos, lo que da lugar a una complejidad lineal en la longitud de secuencia durante la inferencia. Los pesos proceden de state-spaces/mamba-370m, convertidos desde su copia en formato transformers (state-spaces/mamba-370m-hf) en la revision b519127f.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, el numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacada en este repositorio no es del modelo en si, sino de la infraestructura de inferencia: la correccion del kernel Vulkan `SSM_SCAN` de llama.cpp para Mamba-1, que elimino una brecha de correccion y rendimiento que limitaba la velocidad de decodificacion. Ademas, el autor documenta un bug en el matmul repacked de CPU de llama.cpp para pesos q4_0 e iq4_nl que afectaba a la lectura de la entrada `ssm_dt` de Mamba; el fallo esta corregido en su fork (llama.cpp#514, engine#3531) y como mitigacion temporal en builds antiguos de CPU se puede usar `--no-repack`.

## Capacidades

- Generacion de texto autoregresiva mediante arquitectura SSM pura, sin mecanismo de atencion.
- Razonamiento y generacion de codigo: capacidades propias de un modelo de lenguaje de 370 M de parametros, sin datos especificos publicados en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo thinking: no disponible.
- Vision, audio u otras modalidades: no disponibles.
- Ejecucion en CPU y GPU mediante llama.cpp y el motor 1bit (ruta GGUF, backend HRX y Vulkan).

## Casos de uso

- Validacion y benchmarking de implementaciones SSM: el repositorio existe principalmente para reproducir la mejora del kernel Vulkan `SSM_SCAN` (de 25,8 a 173,5 tok/s en Strix Halo) y verificar la correccion de kernels Mamba-1 en llama.cpp y motores derivados.
- Pruebas de regresion de cuantizacion: los ficheros Q8_0, Q6_K, Q5_K_M y Q4_K_M permiten medir KLD y same top-1 frente al f16 con `llama-perplexity --kl-divergence`, util para auditar pipelines de cuantizacion en modelos SSM.
- Inferencia en entornos con memoria muy limitada: las cuantizaciones de 222 a 385 MiB permiten ejecutar un modelo de lenguaje en dispositivos con poca RAM o VRAM, aceptando la perdida de calidad documentada.
- Experimentacion educativa con arquitecturas no transformer: al ser Mamba-1 pura y de tamano reducido, sirve para estudiar el comportamiento de modelos de espacio de estados frente a transformers en tareas de generacion de texto.
- Integracion en pipelines de llama.cpp: el formato GGUF y el comando `llama-quantize` documentado permiten reconstruir cada cuantizacion desde el f16 fuente, facilitando la reproducibilidad en CI.
- Demostracion de despliegue con el motor 1bit: el comando `1bit serve -m mamba-370m-f16.gguf --device hrx` sirve como ejemplo minimo de despliegue en GPU HRX (Strix Halo).

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 (Radeon 8060S, Strix Halo) con llama.cpp build 5776842df, `--device HRX0 -ngl 99`, `llama-bench -p 512 -n 128 -r 3` (2026-11-27, una ventana en una maquina compartida):

| Prueba | Resultado |
|---|---|
| Prefill pp512 (f16) | 3.723 +/- 37 tok/s |
| Decode tg128 (f16) | 135 +/- 1,7 tok/s |

Medicion anterior (2026-09) con el backend Vulkan del motor, ya retirado: pp512 6.530 tok/s, tg128 163 tok/s.

Calidad de cuantizaciones frente al f16 (llama-perplexity --kl-divergence, CPU, fork 345dbad3c, `-c 512 --chunks 8`, wikitext-2 173c87a5):

| Fichero | Tamano | KLD medio vs f16 | Same top-1 | HRX tg128 |
|---|---|---|---|---|
| mamba-370m-f16.gguf (recomendado) | 715 MiB | 0 (referencia) | 99,95 % (self) | 135 tok/s |
| mamba-370m-Q8_0.gguf | 385 MiB | 0,0186 | 92,16 % | 167 tok/s |
| mamba-370m-Q6_K.gguf | 301 MiB | 0,1320 | 78,78 % | 197 tok/s |
| mamba-370m-Q5_K_M.gguf | 259 MiB | 0,1508 | 76,47 % | 103 tok/s |
| mamba-370m-Q4_K_M.gguf | 222 MiB | 0,2546 | 72,21 % | 108 tok/s |

Tipos pendientes de publicar (medidos tras corregir el bug de CPU, en el fork): Q4_0 0,287 KLD medio, IQ4_XS 0,177, Q3_K_M 0,560. Con builds antiguos de CPU, esos tipos producian ruido (KLD ~21, same top-1 ~2 %).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: f16 715 MiB; Q8_0 385 MiB; Q6_K 301 MiB; Q5_K_M 259 MiB; Q4_K_M 222 MiB (mas overhead del runtime).
- GPU recomendadas: el autor reporta mediciones en AMD Ryzen AI Max+ 395 con Radeon 8060S (Strix Halo) mediante la ruta HRX; no se publican mediciones en A100, H100 ni RTX 4090.
- Cabe en cualquier GPU consumer actual e incluso en CPU, dado el tamano inferior a 1 GB en todas las variantes.
- Opciones de despliegue: llama.cpp (ruta GGUF), motor 1bit (`1bit serve -m mamba-370m-f16.gguf --device hrx`), backend Vulkan (retirado en el motor), y `llama-quantize` para reconstruir cuantizaciones. No se menciona soporte de vLLM, Ollama ni TGI.
- Latencia y throughput: en Strix Halo con HRX, prefill 3.723 tok/s y decode 135 tok/s (f16); con Vulkan anterior, 6.530 tok/s de prefill y 163 tok/s de decode. El autor cita una mejora del kernel `SSM_SCAN` que llevo el decode de 25,8 a 173,5 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Mamba-370M-GGUF (este repo) | 371,5 M | Mamba-1 (SSM) | no disponible | Apache 2.0 | GGUF | Cuantizaciones por debajo del umbral de calidad del autor; f16 recomendado |
| state-spaces/mamba-370m | 371,5 M | Mamba-1 (SSM) | no disponible | Apache 2.0 | pesos originales / transformers | Modelo base sin cuantizar; origen de esta conversion |
| state-spaces/mamba-370m-hf | 371,5 M | Mamba-1 (SSM) | no disponible | Apache 2.0 | transformers | Copia en formato Hugging Face usada para la conversion a GGUF |

No se dispone en la informacion proporcionada de comparativas con modelos transformer de tamano similar (por ejemplo, familias de 300-400 M parametros); no disponible.

## Limitaciones y advertencias

- Calidad de cuantizacion insuficiente segun el propio autor: ninguna cuantizacion alcanza el umbral de same top-1 >= 95 % frente al f16; Q8_0 se queda en 92,16 % y Q4_K_M en 72,21 %. Para calidad, usar el f16.
- Mamba-370M es especialmente sensible a la cuantizacion, segun la model card.
- Bug conocido en llama.cpp de CPU para pesos q4_0 e iq4_nl con Mamba (lectura incorrecta de `ssm_dt`), corregido en el fork del autor; con builds antiguos de CPU usar `--no-repack`. Los tipos Q4_0, IQ4_XS y Q3_K_M aun no estan publicados en este repo.
- Riesgo de alucinacion: no documentado en la informacion disponible, pero es esperable en un modelo de 370 M parametros sin datos de evaluacion publicados.
- Idiomas soportados no declarados; no hay garantia de cobertura multilingue.
- Longitud de contexto no disponible; no se debe asumir una ventana concreta sin verificarla.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial con las obligaciones de atribucion y aviso correspondientes.
- El modelo no incluye atencion ni MoE; herramientas y flujos disenados para transformers con atencion pueden requerir adaptaciones.
- Mediciones de rendimiento realizadas en una maquina compartida y en una unica ventana; pueden variar en otros entornos.
- No hay tarjeta Loom para el bloque mamba en el pin del motor (port en seguimiento, engine#3741).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Mamba-370M-GGUF
- Modelo base: https://huggingface.co/state-spaces/mamba-370m
- Copia transformers del modelo base: https://huggingface.co/state-spaces/mamba-370m-hf
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Registro de calidad de este modelo: https://github.com/1bit-MONSTER/engine/blob/main/registry/quality-runs/Mamba-370M-GGUF/run.md
- Pull request del fix de llama.cpp: https://github.com/1bit-MONSTER/llama.cpp/pull/514
- Issue del bug de CPU: https://github.com/1bit-MONSTER/engine/issues/3531
- Issue de publicacion: https://github.com/1bit-MONSTER/engine/issues/3723
- Issue del port Loom: https://github.com/1bit-MONSTER/engine/issues/3741
- Familia de modelos del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de inicio del autor: https://huggingface.co/1bit-MONSTER#start-here

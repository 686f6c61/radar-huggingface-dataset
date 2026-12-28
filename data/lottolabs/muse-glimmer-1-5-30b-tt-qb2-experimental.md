# Lottolabs/Muse-Glimmer-1.5-30B-TT-QB2-Experimental

## Resumen

Muse-Glimmer-1.5-30B-TT-QB2-Experimental es un paquete de codigo de inferencia experimental publicado por Lottolabs para ejecutar un modelo de lenguaje de aproximadamente 30.000 millones de parametros (denominado Glimmer 1.5) sobre la plataforma Tenstorrent QuietBox (QB2) con cuatro chips Blackhole y el stack bajo nivel `tt-metal`. La publicacion no contiene pesos del modelo: el repositorio de Hugging Face solo distribuye codigo, scripts de arranque, parches y utilidades de cuantizacion asociadas a una release concreta de GitHub (`LottoLottoLotto/qb2-baremetal@v0.2.0-exp-glimmer-1.5-30b`) etiquetada como `v0.2.0-exp` para un seguimiento de version y benchmarks en LocalMaxxing.

El foco tecnico es la decodificacion especulativa con un drafter propio (`dflash2.py`), kernels personalizados para escritura de filas KV y top-16 de logits en chip, y un esquema de cuantizacion propietario denominado Scaled-BFP4 (BFP4 multiplicado por un factor `1 + j/8` por cada 16 valores, 4,78 bits por peso). El autor reporta 85,63 tok/s en modo greedy con los pesos originales y 96,04 tok/s con los pesos escalados, frente a 63,29 tok/s de la version anterior, en un servidor HTTP local de un solo usuario.

Su relevancia es acotada pero util para quien trabaja con aceleradores Tenstorrent: documenta mediciones reales (latencia por paso de verificacion, aceptacion del drafter, KL frente al modelo BF16) y advierte explicitamente de riesgos de calidad, como bucles en respuestas generadas con los pesos escalados. Es un artefacto de investigacion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con decodificacion especulativa (drafter `dflash2`); no se detalla en la informacion disponible si es denso o MoE |
| Parametros totales | Aproximadamente 30.000 millones (segun el nombre del repositorio) |
| Parametros activos | no disponible |
| Longitud de contexto | No especificada; el autor solo ha medido contextos de hasta 12.288 tokens (la comprobacion de respuesta larga llego a unos 7.000) |
| Tipos de cuantizacion | BFP8, BFP4 (GPTQ) y Scaled-BFP4 (4,78 bits por peso); se menciona ademas NVFP4 (GPTQ) solo como simulacion en GPU |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No se distribuyen pesos en el repositorio; se citan ficheros packed de pesos escalados (`~/work/scratch/bfp4_scaled/packed`) y pesos originales BFP8/BFP4. No se indica formato estandar (safetensors, GGUF) |

## Arquitectura y entrenamiento

La informacion disponible no documenta el entrenamiento del modelo base: no se indican tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO. Lo que si se detalla es la pila de inferencia construida alrededor del modelo. El servidor (`server/app.py`) expone una API HTTP en el puerto 8000, restringida a 127.0.0.1, y utiliza decodificacion especulativa: un drafter propone 16 candidatos por ciclo que luego se verifican en un paso de verificacion de 16 filas. El drafter emplea matmuls multicast en 1D, cada chip devuelve sus propios logits y el top-16 se calcula en los chips mediante los kernels custom `top_rows.*`.

Las principales innovaciones tecnicas documentadas son: escritura de todas las filas KV de un paso de verificacion y del contexto del drafter con una sola operacion por capa (`cache_rows.*`), verificacion de posiciones antes de cada carga y rechazo de trazas de verificacion de ancho multiple cuando hay cache circular, liberacion de trazas en cualquier salida (`lifecycle.py`), y pesos Scaled-BFP4 con kernels de streaming propios (`stream*`, `glimmer.py`). El autor comprueba que la escritura KV de una operacion es bit-identica a la actualizacion estandar en 2.011 reproducciones de trazas (un chip y malla) y en las 52 capas del modelo, incluido el punto donde la cache deslizante da la vuelta en 2.304.

## Capacidades

- Generacion de texto autoregresiva en modo greedy y con muestreo (temperatura 1.0, top-p 0.95, top-k 64 en las mediciones).
- Razonamiento y generacion de codigo evaluados de forma implicita: las pruebas de calidad usan preguntas de HumanEval, MATH-500 nivel 5 y AIME 2025 con esfuerzo medio y hasta 8.192 tokens nuevos.
- Decodificacion especulativa con aceptacion del drafter de 6,86 tokens por ciclo con pesos originales y 6,84 con pesos escalados.
- Inferencia local sobre cuatro chips Tenstorrent Blackhole (QuietBox 2) mediante `tt-metal`, con cache de kernels configurable (`GLIMMER_KERNEL_CACHE`).
- Seleccion de pesos en tiempo de arranque mediante la variable de entorno `GLIMMER_WEIGHTS` (`original` o `scaled`).
- Soporte de parche independiente para corregir el fallo de prompts largos en `glimmer-tt` (`glimmer_server_long_prompt_fix.patch`).
- No se documentan capacidades de vision, audio, tool calling ni function calling.

## Casos de uso

- Evaluacion de decodificacion especulativa en hardware no GPU: el repositorio sirve para medir ganancia de tok/s de un drafter sobre chips Blackhole, con datos de referencia concretos (45,3 ms por paso de verificacion de 16 filas antes, 38,7 ms con pesos originales y 30,6 ms con escalados).
- Validacion de kernels personalizados en `tt-metal`: los scripts permiten reproducir la comprobacion de bit-igualdad de la escritura KV de una operacion frente a la actualizacion estandar, util para equipos que desarrollan kernels propios de atencion.
- Investigacion sobre cuantizacion de baja precision: el autor publica valores de divergencia KL frente al modelo BF16 en 16 pasajes retenidos (BFP8 0,0008; escalado 0,0218; BFP4 stock 0,0364; NVFP4 simulado en GPU 0,0214), lo que permite comparar esquemas de 4 bits.
- Analisis de calidad gratuita frente a precision: las pruebas sobre 328 preguntas (324 aciertos con pesos originales y 320 con escalados) y el recuento de bucles (3 de 25 respuestas greedy con pesos escalados) sirven para caracterizar el compromiso precision-latencia de una cuantizacion propia.
- Punto de partida para portar decodificacion especulativa a otros aceleradores: la separacion entre `dflash2.py`, `cache_rows.*` y `top_rows.*` ofrece una referencia de diseno reutilizable.
- Reproduccion de benchmarks en servidor HTTP local: el servidor en 127.0.0.1 con 14 prompts de Stage 5 permite medir tok/s en el cliente de forma reproducible, siempre con un unico usuario.
- Pruebas de robustez con prompts largos: el parche `glimmer_server_long_prompt_fix.patch` corrige la sobrescritura de prompts por encima de 2.048 tokens durante el calentamiento de trazas, escenario relevante para pipelines con entradas extensas.

## Benchmarks y rendimiento

El autor publica mediciones propias de throughput y calidad, no de benchmarks estandar completos:

| Medicion | glimmer-tt (19 dic) | Pesos originales | Pesos escalados |
|---|---:|---:|---:|
| Greedy, tok/s en cliente (14 prompts Stage 5) | 63,29 | 85,63 | 96,04 |
| Muestreo (1.0, 0.95, 64), tok/s en cliente | 48,68 | 65,15 | 76,66 |
| Decodificacion simple en proceso, tok/s | no disponible | 28,6 | 37,1 |
| Paso de verificacion de 16 filas, ms | 45,3 | 38,7 | 30,6 |
| Tokens aceptados por ciclo del drafter (28 textos) | no disponible | 6,86 | 6,84 |
| KL frente a BF16 (16 pasajes retenidos) | no disponible | 0,0008 (BFP8) / 0,0364 (BFP4 GPTQ) | 0,0218 |
| Aciertos con 328 preguntas (HumanEval, MATH-500 nivel 5, AIME 2025) | no disponible | 324 | 320 |
| Bucles en 25 preguntas repetidas (greedy / muestreado) | no disponible | 0 / no disponible | 3 / 1 |
| Aciertos muestreando 125 respuestas (25 preguntas) | no disponible | 112 | 111 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval en porcentaje, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Requiere los cuatro chips Tenstorrent Blackhole de un QuietBox 2; el script de arranque falla si no estan todos.
- Con pesos escalados, la copia BFP8 queda cargada durante el prefill: alrededor de 7 GB por chip.
- El autor cita un cambio que reduce el peso a 4,78 bits por valor (Scaled-BFP4), pero no publica el consumo total de memoria por chip.
- No cabe en GPU de consumo: la pila de inferencia es especifica de `tt-metal` y chips Tenstorrent, no de CUDA. No se documentan rutas de despliegue en vLLM, llama.cpp, Ollama ni TGI.
- Despliegue mediante `./server/start_server.sh` (escucha solo en 127.0.0.1:8000) y parada con `./server/stop_server.sh` (SIGTERM); timeout de operacion de 30 s en el script.
- Latencia por paso de verificacion de 16 filas: 30,6 a 38,7 ms segun pesos. Throughput de hasta 96,04 tok/s en greedy con un unico usuario.
- Tiempo de carga: entre 34 y 56 s.
- El servidor atiende una solicitud cada vez; no hay mediciones con varios usuarios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-TT-QB2-Experimental | ~30B | no especificada (medido hasta 12.288) | 85,63-96,04 tok/s greedy en QuietBox (4 chips) | Apache 2.0 | Solo codigo en Hugging Face y GitHub; sin pesos |
| glimmer-tt (version anterior d27fdb0) | ~30B | 2.048 tokens en prompts (fallo de sobrescritura) | 63,29 tok/s greedy | no disponible | Referencia interna del autor, no distribucion publica |
| glimmer-mixed (`mixed`, en prueba) | ~30B | no disponible | BFP8 en capas 36-51; reduce a la mitad la KL de los pesos escalados | no disponible | En desarrollo, sin distribucion |

No hay otras alternativas comparables con datos verificables en la informacion disponible; el resto de modelos de 30.000 millones ejecutados en GPU no son directamente comparables por la plataforma de destino.

## Limitaciones y advertencias

- Compromiso de calidad de los pesos escalados: bucles en 3 de 25 respuestas greedy y en 1 de 125 muestreadas (ninguno con pesos originales). El autor recomienda usar `GLIMMER_WEIGHTS=original` por defecto.
- Las respuestas muestreadas pueden cambiar al activar el drafter, incluso con la misma semilla: 2 de 14 cambiaron al introducir `top_rows`.
- Con prompts cortos, el texto greedy especulativo difiere del simple a partir de algunos tokens (entre 6 y 512) porque el servidor usa trazas de otras formas para el prefill.
- La decodificacion especulativa con el commit d27fdb0 divergia del texto greedy simple en 3 prompts de servidor de 2.198 a 2.873 tokens, desde el cuarto token.
- No se ha medido el comportamiento por encima de 12.288 tokens de contexto; la comprobacion de respuesta larga llego a unos 7.000.
- Una sola solicitud concurrente: el servidor procesa una peticion cada vez y no se ha probado con varios usuarios.
- Ejecuciones largas de `glimmer-next`: probadas durante unos 7 minutos; sin `top_rows`, la misma version aguanto mas de una hora.
- No se ha probado la desconexion de un cliente durante la escritura de una respuesta larga.
- El repositorio no contiene pesos del modelo; las rutas del README son rutas locales del autor (`~/work/...`) y la rama `scaled-bfp4` no esta confirmada en el repositorio.
- Requiere hardware Tenstorrent Blackhole; no es portable a GPU sin un port completo y no se documenta alternativa de despliegue.
- La licencia Apache 2.0 se aplica al codigo publicado, pero la ausencia de pesos impide usarla como modelo listo para produccion; las condiciones de los pesos del modelo subyacente no se detallan en la informacion disponible.
- Riesgo de alucinacion no cuantificado: no se han publicado tasas de alucinacion ni evaluaciones en castellano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lottolabs/Muse-Glimmer-1.5-30B-TT-QB2-Experimental
- Release del codigo fuente: https://github.com/LottoLottoLotto/qb2-baremetal/releases/tag/v0.2.0-exp-glimmer-1.5-30b
- LocalMaxxing: https://www.localmaxxing.com

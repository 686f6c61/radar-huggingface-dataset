# AXERA-TECH/MiniCPM5-1B-AX650-llama.cpp

## Resumen

MiniCPM5-1B-AX650-llama.cpp es una adaptacion de la distribucion del modelo MiniCPM5-1B (desarrollado por OpenBMB, con 1.080.632.832 parametros) para su ejecucion en los procesadores NPU de borde de Axera, concretamente las plataformas AX650 y AX650N. El repositorio, publicado por AXERA-TECH, empaqueta los pesos originales en formato GGUF de 8 bits (`Q8_0`, 1,07 GiB) junto con binarios ARM64 de `llama.cpp` compilados para el backend NPU `ggml-axera`, scripts de arranque y de benchmark.

El problema que resuelve es la ejecucion de un LLM conversacional de aproximadamente 1.000 millones de parametros directamente sobre la NPU de una placa de bajo consumo y poca memoria, sin degradar a CPU. Segun los datos del autor, la inferencia se realiza al 100 % en la NPU, con un rendimiento medido en AX650N de 1.462,5 tok/s en prefill (`pp512`) y 22,88 tok/s en decodificacion (`tg128`), consumiendo 341,1 MiB de memoria del sistema en estado estacionario y 1.151,8 MiB de CMM con contexto de 8.192 tokens.

Su relevancia actual radica en que permite desplegar un modelo Apache-2.0 en chino e ingles sobre hardware de borde con 2 GiB de RAM de sistema y 4 GiB de CMM, empleando el formato estandar GGUF y una API compatible con OpenAI, lo que facilita la integracion en dispositivos empotrados sin GPU tradicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MiniCPM5-1B; ejecucion mediante llama.cpp con backend NPU ggml-axera) |
| Parametros totales | 1.080.632.832 |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | 8.192 tokens (valor por defecto de `-c 8192` en los scripts y en las pruebas de rendimiento) |
| Tipos de cuantizacion | Q8_0 (8 bits, unico peso incluido en el repositorio, 1,07 GiB) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 (heredada del modelo base openbmb/MiniCPM5-1B) |
| Formato de pesos | GGUF (`MiniCPM5-1B-Q8_0.gguf`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base MiniCPM5-1B (tipo de transformer, capas, dimensiones, mecanismo de atencion ni datos de entrenamiento como numero de tokens, composicion del dataset o tecnicas de alineacion como RLHF o DPO). Lo que si documenta el repositorio es la capa de ejecucion: un backend generico de NPU denominado `ggml-axera` que permite ejecutar pesos GGUF estandar de la comunidad en las placas AX650 y AX650N, con adaptacion "Day-0" al formato de pesos y ejecucion completa en NPU sin retorno a CPU.

Los binarios incluidos corresponden a una compilacion de `llama.cpp` de version `e0501bdf3` para ARM64, con las herramientas `llama-server`, `llama-cli`, `llama-completion`, `llama-mtmd-cli`, `llama-bench` y `llama-perplexity`. El autor reporta una fidelidad numerica sobre WikiText-2 con un Mean KLD de 0,0022 frente a la referencia en precision completa y un ratio de perplexidad de 1,002x, comparable al Mean KLD de 0,0025 obtenido en CPU con el mismo fichero.

## Capacidades

- Generacion de texto y conversacion multi-turno en chino e ingles, con etiqueta de pipeline `conversational`.
- Ejecucion de inferencia al 100 % en NPU, sin trazas de retorno a CPU, con prefill por lotes (`-b 512 -ub 512`) y atencion flash habilitada (`-fa 1`).
- Soporte de contexto de hasta 8.192 tokens con degradacion controlada medida (ver seccion de rendimiento).
- Servicio HTTP compatible con la API de OpenAI (`llama-server`, puerto 8080 por defecto), con soporte de concurrencia configurable (`NP=2`).
- Ejecucion desde linea de comandos para dialogo interactivo y completado de un solo turno.
- Herramientas de evaluacion incluidas: `llama-bench` para throughput y `llama-perplexity` para calidad numerica.
- Capacidades de tool calling, agentes, razonamiento multi-paso, vision o audio: no disponibles en la informacion del repositorio.

## Casos de uso

- Asitencia conversacional en dispositivo de borde: el modelo responde en chino e ingles con una ventana de 8.192 tokens y un servicio compatible con OpenAI, adecuado para cajas fisicas, asistentes de voz o terminales de atencion sin conexion a la nube.
- Procesamiento de documentos largos en la placa: con 8.192 tokens de contexto y un prefill de 1.099,9 tok/s a 2.048 tokens, se pueden resumir o extraer datos de contratos, informes y correos directamente en el dispositivo antes de enviar la respuesta.
- Clasificacion y enrutamiento de solicitudes en kioscos o pasarelas industriales: la latencia de decodificacion de 22,88 tok/s a contexto corto permite clasificar tickets, correos o formularios y decidir acciones sin salir del dispositivo.
- Generacion de respuestas de ayuda en redes con conectividad intermitente: al residir los pesos (1,07 GiB) localmente en la placa, el sistema sigue operativo aunque se pierda la conexion al backend.
- Prototipado de asistentes multi-turno con dos usuarios concurrentes: el script `run.sh` permite arrancar con `NP=2 CTX=8192`, de modo que dos sesiones comparten 1.151,8 MiB de CMM.
- Integracion en paneles de control o equipos de robotica empotrada que necesitan interpretar instrucciones en lenguaje natural con un consumo de 341,1 MiB de memoria de sistema estacionaria y 2 GiB de RAM como requisito holgado.
- Evaluacion y control de calidad de despliegues en NPU: los binarios `llama-bench` y `llama-perplexity` permiten medir en la propia placa el impacto de cambios de contexto, lotes o horas de ejecucion en la precision del modelo.

## Benchmarks y rendimiento

Los datos son mediciones del autor en una placa AX650N con 4 GiB de CMM, con el fichero `MiniCPM5-1B-Q8_0.gguf` (1,07 GiB) y la compilacion `e0501bdf3`, un solo usuario. No se publican resultados academicos del modelo base (MMLU, HumanEval, GSM8K, etc.).

Throughput medido con `llama-bench` (`-ngl 99 -fa 1 -b 512 -ub 512`):

| Metrica | Resultado |
|---|---|
| `pp512` (prefill, 512 tokens) | 1.462,5 tok/s |
| `pp2048` (prefill, 2.048 tokens) | 1.099,9 tok/s |
| `pp4096` (prefill, 4.096 tokens) | 904,6 tok/s |
| `tg128` (decodificacion, 128 tokens) | 22,88 tok/s |

Precision numerica sobre WikiText-2: Mean KLD 0,0022 y ratio de perplexidad 1,002x frente a la referencia en precision completa; en CPU con el mismo fichero, Mean KLD 0,0025 y ratio 1,002x.

Degradacion en contexto largo (`tg64`):

| Profundidad de contexto | Decode (tok/s) | Caida relativa |
|---|---:|---:|
| d0 (contexto corto) | 22,96 | 100 % (referencia) |
| d4096 (4K) | 19,77 | -13,9 % |
| d7680 (cerca de 8K) | 17,97 | -21,7 % |

Memoria con `-c 8192` y `-np 1` (solo texto):

| Metrica | Valor |
|---|---:|
| CMM (delta) | 1.151,8 MiB |
| Memoria del sistema en regimen estable (`VmRSS`) | 341,1 MiB |
| Pico del sistema (`VmHWM`) | 342,7 MiB |

## Requisitos de hardware

- Placa objetivo: Axera AX650 o AX650N, con 4 GiB de CMM recomendados y 2 GiB de RAM de sistema como requisito holgado (medicion real de 341,1 MiB estacionarios).
- No se ejecuta en GPU commodity (RTX 4090, A100, H100); el artefacto es un binario ARM64 con backend NPU `ggml-axera`, especifico de la plataforma AX650/AX650N.
- Almacenamiento: pesos (1,07 GiB) mas binarios, aproximadamente 1,2 GiB en total; se recomienda reservar 2 GiB libres.
- Dependencias: solo las bibliotecas estandar del sistema en `/soc/lib`; los scripts configuran automaticamente `LD_LIBRARY_PATH` y se invocan con `sh`.
- Despliegue: `llama-server` (API compatible con OpenAI en el puerto 8080 por defecto), `llama-cli`, `llama-completion` y `llama-mtmd-cli`, todos en `bin/`. La parada limpia del servicio se realiza con `Ctrl+C` (SIGINT) para liberar la NPU y la memoria CMM.
- Latencia y throughput: 1.462,5 tok/s de prefill y 22,88 tok/s de decodificacion en un solo usuario; con contexto cercano a 8K, el decode baja a 17,97 tok/s.
- vLLM, Ollama y TGI no estan documentados para esta distribucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| AXERA-TECH/MiniCPM5-1B-AX650-llama.cpp | 1.080.632.832 | 8.192 tokens (por defecto) | pp512 1.462,5 tok/s, tg128 22,88 tok/s en AX650N (autor) | Apache-2.0 | Hugging Face, binarios NPU AX650/AX650N |
| openbmb/MiniCPM5-1B (modelo base) | 1.080.632.832 | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Otros modelos de ~1B en GGUF para CPU | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de contexto de otros modelos comparables en la informacion proporcionada, por lo que la comparativa de rendimiento con alternativas del mismo tamano no puede establecerse.

## Limitaciones y advertencias

- No se documento arquitectura, datos de entrenamiento ni sesgos del modelo base; no hay evaluaciones de sesgo ni de toxicidad.
- Riesgo de alucinacion inherente a un modelo de ~1.000 millones de parametros; no se ofrece cuantificacion de exactitud en tareas factuales.
- Idiomas limitados a chino e ingles; no hay soporte declarado de castellano.
- Ventana de contexto de 8.192 tokens con caida de velocidad de hasta el 21,7 % al acercarse al limite; no hay datos de calidad (perplejidad) a 8K.
- Licencia Apache-2.0 heredada del modelo base; el autor no anade restricciones adicionales conocidas, pero conviene verificar la licencia del modelo base antes de un uso comercial.
- Restriccion de hardware: solo funciona en placas AX650/AX650N con el binario ARM64 proporcionado; no es portable a GPU x86.
- Los binarios corresponden a una compilacion concreta (`e0501bdf3`); versiones distintas de `llama.cpp` pueden requerir los binarios del repositorio.
- El servicio debe detenerse con `Ctrl+C` (SIGINT) para liberar correctamente los recursos de NPU y CMM; un cierre no controlado puede dejar memoria retenida.
- El repositorio se publica con 0 descargas y 0 likes en el momento de esta ficha: no existe validacion independiente de los resultados reportados por el autor.
- No hay confirmacion de soporte de tool calling, agentes o modo de razonamiento en esta distribucion.

## Enlaces

- Hugging Face: https://huggingface.co/AXERA-TECH/MiniCPM5-1B-AX650-llama.cpp
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Autores: https://huggingface.co/AXERA-TECH
- Repositorio de llama.cpp (backend de referencia): no se incluye enlace en la informacion del repositorio.

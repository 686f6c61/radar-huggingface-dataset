# ivp5/DeepSeek-V4.1-Flash-1017-ds4m1

## Resumen

DeepSeek-V4.1-Flash-1017-ds4m1 es un pack de cuantizacion GGUF del modelo base DeepSeek-V4.1-Flash-1017 (arquitectura Mixture of Experts), publicado por el usuario ivp5 con licencia MIT. Su proposito no es ofrecer una cuantizacion generica, sino un formato especifico para Apple Silicon (Metal) que permite ejecutar el modelo completo, con sus 384 expertos enrutados y las tablas Engram, en un unico Mac con chip M1 Max y 64 GB de memoria unificada mediante streaming desde SSD hacia una cache de 38 GiB.

El pack incorpora el motor ds4-m1 (rama 1017-hy4), derivado del proyecto ds4 de antirez con parches propios de Metal, Neural Engine y streaming SSD, ademas de un speculative drafter entrenado. En la version del 19 de noviembre de 2026 reporta 41,1 tok/s de decodificacion y 312,5 tok/s de prefill a 1.045 MHz de reloj de GPU, con 595 tokens y 17,9 s por tarea de codigo resuelta en un agente.

Es relevante ahora porque demuestra que un MoE de centenares de gigabytes puede funcionar de forma interactiva en hardware de consumo de gama alta con memoria unificada, sin GPU de clase数据中心, a costa de un diseno muy acoplado entre pesos, cache y motor. El repositorio ocupa 496,7 GB y registra 6.547 descargas y 4 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con expertos enrutados, tablas Engram y atencion; modelo base DeepSeek-V4.1-Flash-1017 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el pack contiene los 384 expertos enrutados) |
| Longitud de contexto | no disponible (el pack declara una anchura de indice de atencion de 512 y ventanas de prefill de 128-144 filas) |
| Tipos de cuantizacion | Pesos de 4 bits con matrices densas a rango completo; expertos enrutados en ficheros de streaming y cache de 38 GiB; comparado en la model card con 1,55 bpw EXL3/REXL3 y UD-IQ2_XXS |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF, con ficheros auxiliares `*_trained.bin` para expertos enrutados y pack de cache aparte para el servidor |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de DeepSeek que el pack ejecuta sin podar: los 384 expertos enrutados estan presentes y se transmiten por streaming desde el SSD hacia una cache de 38 GiB, mientras el resto de pesos (atencion, embeddings, tablas Engram) permanece residente en memoria. El pack usa pesos de 4 bits para las matrices densas, con dos familias de matrices de atencion (la segunda etapa de la proyeccion de consulta y el par de salida de atencion) almacenadas a rango completo tras comprobar que el recorte de rango, y no la precision de 4 bits, era lo que desviaba las decisiones en los puntos donde una repeticion se detiene o continua; esas matrices ocupan 5,14 GB frente a los 3,03 GB de la version recortada. La anchura del indice de atencion es de 512.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. Los datos de entrenamiento propios del pack son los expertos enrutados de 20 capas, reentrenados contra las salidas del modelo oficial (`*_trained.bin`), y un draft model especulativo entrenado para el motor. La version del 19 de noviembre de 2026 corrige un fallo de ventana de atencion obsoleta en pasos de prefill de 130-144 filas, evita que un parametro de una llamada a herramienta se escriba dos veces y cierra la llamada cuando todos los parametros del esquema estan escritos.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking", con etiquetas think gestionadas por el motor.
- Llamada a herramientas (tool calling) con validacion contra esquema: un parametro ya escrito no se repite y la llamada se cierra al completar sus parametros.
- Uso como agente de codigo con razonamiento multi-paso: el pack resuelve tareas de arreglo de bugs y de agente de codigo en bucle.
- Decodificacion especulativa mediante un draft model entrenado.
- Ejecucion local en Apple Silicon con Metal y uso del Neural Engine.
- Enrutadores de expertos entrenados para aproximar las salidas del modelo oficial (KL 0,047 y top-1 92,8 % en 8 sesiones de agente, medido sobre expertos enrutados).
- Capacidades multilingues: no disponible.

## Casos de uso

- Agente de codigo local en un Mac: el pack resuelve 15 de 15 tareas de agente de codigo en un proceso y 10 de 10 tareas de arreglo de bugs recien generadas (108,6 s y 2.369 tokens por solucion), con lo que permite mantener un asistente de programacion sin conexion en un M1 Max de 64 GB.
- Reparacion automatica de errores en repositorios pequenos o medianos: con 595 tokens y 17,9 s por tarea resuelta, el coste por iteracion es bajo y el bucle se detiene por detector de repeticiones sin intervencion manual.
- Automatizacion con llamadas a herramientas: el motor impone el esquema de las llamadas a funcion, de modo que un pipeline que expone API locales (sistema de ficheros, shell, pruebas) obtiene llamadas sintacticamente validas por construccion.
- Prototipado de agentes de investigacion y auditoria: la ventana de atencion de indice de 512 y el soporte de razonamiento permiten encadenar lecturas de documentos de 130-144 filas de prefill, el rango exacto en el que se corrigio el defecto de ventana.
- Evaluacion comparativa de cuantizaciones: la model card publica KL y top-1 frente al modelo oficial con un protocolo reproducible (wiki1100, e2e_eval, long17k) utilizable para medir otras cuantizaciones del mismo modelo base.
- Despliegue con servidor: el pack incluye `ds4-server`, que lee ficheros de expertos distintos del mismo pack y suma 445 GB de descarga frente a los 292 GB del agente y la CLI, para servir el modelo por red en la misma maquina.
- Docencia y laboratorio de arquitecturas MoE: al estar todos los expertos y las tablas Engram en el pack, permite inspeccionar el enrutado de expertos y el efecto del streaming SSD sobre la latencia.

## Benchmarks y rendimiento

| Metrica | 2026-11-08 | 2026-11-19 |
|---|---:|---:|
| Tareas de agente de codigo resueltas (15 tareas, un proceso) | 15 / 15 | 15 / 15 |
| Tokens por tarea resuelta | 822 | 595 (x0,72) |
| Segundos por tarea resuelta | 20,1 | 17,9 (x0,89) |
| Decodificacion | 48,4 tok/s a 1.061 MHz (45,6 por GHz) | 41,1 tok/s a 1.045 MHz (39,3 por GHz) |
| Prefill | 342,6 tok/s a 1.061 MHz (322,9 por GHz) | 312,5 tok/s a 1.045 MHz (299,0 por GHz) |

| Comparacion de fidelidad | ds4m1 | vcruz305 SAGE 1.55 bpw (EXL3/REXL3) | Unsloth UD-IQ2_XXS (GGUF) |
|---|---|---|---|
| Expertos enrutados frente a oficial, mismo test (8 sesiones de agente) | KL 0,047, top-1 92,8 % | REXL3: KL 0,091, top-1 89,9 % | no disponible |
| wiki1100, solo expertos enrutados (1.099 posiciones) | KL 0,324, top-1 85,1 % | REXL3: KL 0,380, top-1 83,9 % | no disponible |
| wiki1100, modelo completo | KL 0,833, top-1 73,6 % | EXL3: KL 0,088, top-1 88,2 % (su propia particion) | KL 0,203, top-1 90,5 % (su propia particion) |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible. Si se reportan, ademas, 10 de 10 tareas de arreglo de bugs recien generadas (3 de modulos mas dificiles) a 108,6 s y 2.369 tokens por solucion, sin paradas por bucle.

## Requisitos de hardware

- Inferencia en un unico Apple M1 Max con 64 GB de memoria unificada; los expertos enrutados se transmiten desde SSD hacia una cache de 38 GiB y el resto queda residente en memoria.
- Descarga de 292 GB para el agente y la CLI, 445 GB si se incluyen los ficheros del servidor; el repositorio completo ocupa 496,7 GB.
- Reloj de GPU medido a 1.045-1.061 MHz bajo carga sostenida; a 1.296 MHz se estiman aproximadamente 48 tok/s de decodificacion y 378 tok/s de prefill aplicando los exponentes medidos de 0,69 (decode) y 0,88 (prefill).
- No esta pensado para GPU NVIDIA ni AMD; las alternativas de la comparativa requieren una GPU de clase 128 GB (108,5 GiB residentes) en el caso de EXL3/REXL3 o llama.cpp con 300,5 GB de pesos en el caso de UD-IQ2_XXS.
- Despliegue: motor propio ds4-m1, rama `1017-hy4`, con binarios de agente, CLI y `ds4-server`; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 41,1 tok/s decode y 312,5 tok/s prefill a 1.045 MHz; 17,9 s y 595 tokens por tarea de codigo resuelta; 36,7 frente a 36,2 tok/s en una ejecucion emparejada al anadir la validacion de esquema de tool calls.

## Comparativa con modelos similares

| Criterio | ds4m1 (este repo) | vcruz305 SAGE 1.55 bpw (EXL3/REXL3) | Unsloth UD-IQ2_XXS (GGUF) |
|---|---|---|---|
| Hardware | M1 Max, 64 GB | GPU de clase 128 GB (108,5 GiB) | llama.cpp, 300,5 GB de pesos |
| Descarga | 292 GB (445 GB con servidor) | 320 GB | 300,5 GB |
| Decodificacion | 41,1 tok/s a 1.045 MHz | no disponible | no disponible |
| Prefill | 312,5 tok/s a 1.045 MHz | no disponible | no disponible |
| Calidad modelo completo (wiki1100) | KL 0,833, top-1 73,6 % | EXL3: KL 0,088, top-1 88,2 % | KL 0,203, top-1 90,5 % |
| Licencia | MIT | no disponible | no disponible |
| Disponibilidad | Hugging Face, 6.547 descargas | no disponible | no disponible |

Nota: las cifras de calidad de la ultima fila se miden sobre particiones distintas en cada pack y no son directamente comparables entre si; el propio autor lo advierte. El modelo sucesor DeepSeek V4.1 Flash 1214 tiene pack y motor propios en `ivp5/DeepSeek-V4.1-Flash-1214-ds4m1`.

## Limitaciones y advertencias

- El repositorio no declara idiomas soportados, longitud de contexto ni numero de parametros; cualquier estimacion de coste o de ventana debe validarse con el modelo base.
- Alucinacion y repeticiones: el modelo oficial y este build tienden a repetir una linea ya escrita dos veces cuando la peticion no fija cuantas se quieren; el build continuo una repeticion sembrada en 5 de 8 muestras, frente a 19 de 20 documentos del modelo oficial. En uso como agente lo corta el detector de bucles; una peticion con numero explicito se respeta exactamente (20 de 20 y 12 de 12).
- La fidelidad al modelo oficial es menor en el modelo completo (KL 0,833, top-1 73,6 %) que en los expertos enrutados (KL 0,047, top-1 92,8 %); la cuantizacion es adecuada para uso agente pero no es equivalente al modelo original.
- Rendimiento dependiente de la temperatura y del limite de potencia: bajo carga sostenida el reloj cae a 1.000-1.050 MHz, por lo que las cifras por GHz son las que deben compararse entre ejecuciones.
- Requiere SSD rapido y 38 GiB de cache libre para el streaming de expertos; no es un unico fichero autocontenido al estilo de un GGUF convencional: agente, CLI y servidor leen ficheros de expertos distintos del mismo pack.
- La licencia del pack es MIT, pero la del modelo base no se indica en la informacion disponible; hay que verificar los terminos de DeepSeek antes de uso comercial.
- La version del 19 de noviembre corrige defectos de la del 8 de noviembre (ventana de atencion obsoleta en prefill de 130-144 filas, matrices de atencion a rango reducido, parametros duplicados en tool calls); el servidor conserva la configuracion y los ficheros del 8 de noviembre.
- Un cambio en los pesos que elimine la tendencia a repetir esta pendiente y no forma parte de esta release.

## Enlaces

- Hugging Face: https://huggingface.co/ivp5/DeepSeek-V4.1-Flash-1017-ds4m1
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Modelo sucesor (V4.1 Flash 1214): https://huggingface.co/ivp5/DeepSeek-V4.1-Flash-1214-ds4m1
- Motor ds4-m1, rama 1017-hy4: https://github.com/ivp5/ds4-m1/tree/1017-hy4
- Motor ds4 de antirez: https://github.com/antirez/ds4

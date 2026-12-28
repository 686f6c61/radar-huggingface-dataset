# ivp5/Hy4-flash-ds4-m1

## Resumen

Hy4-flash-ds4-m1 es un paquete de pesos GGUF cuantizados del modelo Hy4-flash de Tencent, preparado por el usuario ivp5 para ejecutarlo en Macs con Apple Silicon mediante el runner ds4-m1. No es un modelo nuevo: es una distribucion derivada de dos repositorios previos, tencent/Hy4-flash (pesos originales) y AngelSlim/Hy4-flash-GGUF (cuantizacion IQ2_AH), con un primer shard convertido, dos listas de proyeccion y una mascara de tokens.

El objetivo declarado es ejecutar un agente de programacion local en un Mac de 64 GB, editando proyectos, revisando propuestas de parche o sirviendo una API compatible con OpenAI en localhost. La relevancia practica esta en las cifras medidas que aporta el autor: 27-30 tok/s de decodificacion y 134-260 tok/s de prefill en un M1 Max de 64 GB sobre tareas de LiveCodeBench Hard, y 57-59 tok/s de decodificacion en una edicion corta de codigo.

La distribucion ocupa 47,3 GB en este repositorio y requiere ademas el segundo shard de AngelSlim (63,4 GB), en total unos 110,7 GB en disco. El autor no publica arquitectura, numero de parametros, contexto nativo ni idiomas del modelo base; esa informacion no esta disponible en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete es una cuantizacion GGUF del modelo base tencent/Hy4-flash; la model card no describe la arquitectura) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens por defecto en el runtime ds4-m1 (contexto nativo del modelo base no disponible) |
| Tipos de cuantizacion | GGUF IQ2_AH (shard de AngelSlim); primer shard convertido por ivp5 |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-1.0 (campo `license: other` con `license_name: tencent-hy-1.0`) |
| Formato de pesos | GGUF, repartido en cinco ficheros (47.328.170.414 bytes en este repo + 63.360.616.128 bytes del segundo shard de AngelSlim) |
| Repositorio base | tencent/Hy4-flash y AngelSlim/Hy4-flash-GGUF |
| Runtime objetivo | ds4-m1 (ARM64 macOS, Metal, Xcode Command Line Tools, Python 3) |
| Descargas | 1.618 |
| Likes | 0 |
| Fecha de creacion | 2026-12-13 |
| Ultima actualizacion | 2026-12-28 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base ni su proceso de entrenamiento: no hay datos sobre tipo de red, composicion del dataset, numero de tokens vistos, ni si hubo RLHF, DPO o entrenamiento con razonamiento. Tampoco hay informacion sobre innovaciones como decodificacion especulativa nativa o atencion lineal.

Lo unico documentado a nivel tecnico es el runtime ds4-m1, que usa un esquema de decodificacion especulativa con borradores y pasadas de verificacion: en las tres reparaciones de LiveCodeBench Hard se aceptaron entre 1.094 y 1.255 borradores de entre 2.191 y 2.413 generados, con entre 2,57 y 3,01 tokens verificados por pasada. El motor lee las filas de n-gramas bajo demanda, comparte una cache para expertos enrutados y solapa el computo en Metal con lecturas de SSD, lo que indica un modelo de tipo mixture-of-experts, aunque el numero de expertos y parametros activos no se detalla. El runner decide cuanta parte del modelo mantiene residente en memoria al arrancar.

## Capacidades

- Edicion directa de ficheros en un proyecto local mediante el agente `ds4-agent --hy4 --chdir /path/to/project`.
- Modo de propuesta revisada (`--propose --think`), que reserva espacio para una edicion comprobada sin modificar el original.
- Generacion de codigo orientada a reparacion de fallos: tres problemas de LiveCodeBench Hard resueltos con todos los tests publicos y ocultos en verde.
- Razonamiento de varios pasos en tareas de programacion competitiva (subsecuencias, fronteras de subarrays, caminos en escalera).
- Tool calling y function calling: la model card indica que el servidor nativo paso ocho comprobaciones en vivo que incluyen llamadas a herramientas, cadenas de parada y respuestas en streaming coincidentes.
- Servidor local compatible con API OpenAI en `http://127.0.0.1:8000/v1` con modelo `hy4-flash`.
- Modo conversacional y de edicion corta con contexto de 4.096 tokens por defecto.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Agente de programacion local en un Mac de 64 GB: con `./ds4-agent --hy4 --chdir` el modelo edita ficheros de un proyecto directamente, sin enviar codigo a la nube, con un coste de latencia de 69-78 s por reparacion compleja y 6,7-9,6 s por edicion corta.
- Revision de parches en flujo de trabajo: mediante `--propose` el agente propone una correccion que el desarrollador contrasta con su propio checker antes de aplicarla, lo que encaja en revisiones de codigo asistidas sin escritura directa.
- Reparacion de fallos en algoritmos: los resultados en LiveCodeBench Hard (paso de 27/27, 28/28 y 28/28 tests) lo hacen util para iterar sobre soluciones competitivas o funciones con casos limite mal cubiertos.
- Servicio de chat local para una aplicacion de escritorio: `./ds4-server --hy4` expone una API compatible con OpenAI en localhost, apta para prototipos que no pueden salir a servicios externos.
- Generacion y correccion de logica de dominios acotados: el ejemplo de reservas (edicion de un fichero con 157.781 historias de eventos verificadas) muestra el patron de aplicar cambios pequenos y comprobables sobre una aplicacion existente.
- Experimentacion con decodificacion especulativa sobre Apple Silicon: el paquete sirve como banco de pruebas de cuantizacion IQ2_AH con cache compartida de expertos y verificacion por borradores, con metricas publicadas de aceptacion y repeticiones.
- Auditoria de codigo en entornos con requisito de residencia de datos: al ejecutarse integramente en disco y GPU locales, permite revisar ficheros sensibles sin trasladarlos a terceros.

## Benchmarks y rendimiento

Los datos siguientes son mediciones del autor sobre un M1 Max de 64 GB y no equivalen al pass@1 estandar de LiveCodeBench.

| Tarea | Resultado | Decode (tok/s) | Prefill (tok/s) | Borradores aceptados | Aprueban por pasada (tokens/pasada) | 8-gramas repetidos | Tiempo total |
|---|---|---:|---:|---:|---:|---:|---:|
| Booking | tests PASS 157.781/157.781 | 56,6 (138 en 2,44 s) | 197,4 (464 en 2,35 s) | 114/162 | 24 (5,75) | 10/131 | 6,67 s |
| Booking, lanzador final | tests PASS 157.781/157.781 | 59,0 (138 en 2,34 s) | 226,3 (464 en 2,05 s) | 114/162 | 24 (5,75) | 10/131 | 9,63 s |
| Subsequence powers, 3345 | tests PASS 28/28 | 28,0 (1.775 en 63,30 s) | 240,0 (948 en 3,95 s) | 1.158/2.191 | 617 (2,88) | 83/512 | 69,83 s |
| Subarray boundaries, 3382 | tests PASS 28/28 | 27,0 (1.791 en 66,33 s) | 134,1 (1.073 en 8,00 s) | 1.094/2.227 | 697 (2,57) | 12/512 | 77,94 s |
| Staircase paths, 3414 | tests PASS 27/27 | 30,0 (1.878 en 62,67 s) | 259,9 (998 en 3,84 s) | 1.255/2.413 | 623 (3,01) | 5/512 | 70,06 s |

Resumen de la tabla cabecera de la model card: 3 reparaciones de LiveCodeBench Hard todas aprobadas con 28,3 tok/s de decodificacion y 191,2 tok/s de prefill (69,83-77,94 s cada una), y una edicion corta de reservas con dos ejecuciones aprobadas a 57,7 tok/s y 210,9 tok/s (6,67 s y 9,63 s). La tarea 3414 se genero despues de congelar codigo y evaluador; el candidato anterior se quedo sin tokens en las tres reparaciones. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Espacio en SSD local: 110,69 GB para los cinco ficheros del modelo (47,3 GB de este repo mas 63,4 GB del segundo shard de AngelSlim), mas espacio para compilar el runtime.
- Memoria: probado en un M1 Max con 64 GB de RAM unificada. El runner elige cuanta parte mantiene residente; otros procesos y paginas de fichero calientes alteran el resultado.
- GPU Apple Silicon: el motor usa Metal y lee filas de n-gramas bajo demanda con cache compartida para expertos enrutados y solape de computo con lecturas de SSD.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el paquete esta orientado a Apple Silicon y su primer shard es una conversion especifica del autor.
- Consumer GPU compatible documentada: ninguna; el requisito de 110,69 GB de disco y el diseno con lectura desde SSD sugieren un regimen intensivo en memoria frente a VRAM.
- Opciones de despliegue: runtime propio ds4-m1 (agente `ds4-agent` y servidor `ds4-server`); no se documenta soporte con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos en M1 Max 64 GB: prefill de 134-260 tok/s en tareas complejas y 197-226 tok/s en la edicion corta; decodificacion de 27-30 tok/s en tareas complejas y 57-59 tok/s en la edicion corta; 69,83-77,94 s por reparacion completa incluyendo arranque y verificaciones, 6,67 s y 9,63 s en la edicion corta.
- Restricciones operativas: ejecutar un solo proceso de modelo a la vez; contexto por defecto de 4.096 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ivp5/Hy4-flash-ds4-m1 | no disponible | 4.096 por defecto en ds4-m1 | 27-30 tok/s decode y 134-260 tok/s prefill en M1 Max; 3/3 en LiveCodeBench Hard | tencent-hy-1.0 | Hugging Face |
| tencent/Hy4-flash | no disponible | no disponible | no disponible | tencent-hy-1.0 (modelo base) | Hugging Face |
| AngelSlim/Hy4-flash-GGUF | no disponible | no disponible | no disponible | no disponible en la informacion dada | Hugging Face |
| Alternativas GGUF para Apple Silicon de una misma familia y tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes en la informacion proporcionada para comparar con modelos de otros desarrolladores de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no incluye evaluacion de sesgos.
- Riesgo de alucinacion: la edicion corta de reservas produjo 10 secuencias de 8 tokens repetidas de 131, y la tarea Subsequence powers genero 83 de 512 8-gramas repetidos; en tareas largas el modelo puede entrar en bucles de repeticion.
- El alcance de los resultados es limitado: tres reparaciones de LiveCodeBench Hard con retroalimentacion de tests publicos no son el pass@1 estandar del benchmark y no permiten extrapolar rendimiento general.
- Contexto reducido: 4.096 tokens por defecto en el runtime, insuficiente para repositorios grandes o documentos extensos sin troceado.
- Idiomas soportados no documentados; no hay garantia de calidad en castellano u otros idiomas.
- Licencia `tencent-hy-1.0` (campo `license: other`): hay que revisar el fichero LICENSE antes de cualquier uso comercial, ya que las condiciones no se resumen en la model card.
- Dependencia de dos repositorios y de un commit concreto de ds4-m1 para reproducir las mediciones.
- El motor lee pesos desde SSD: el rendimiento depende del estado de la cache de ficheros y de otras aplicaciones abiertas en la maquina.
- Solo se soporta ARM64 macOS con Metal; no hay binarios documentados para Linux, Windows o CUDA.
- El agente edita ficheros directamente; el autor recomienda usar un checkout desechable o el modo `--propose` y revisar el codigo generado antes de usarlo.
- Debe ejecutarse un unico proceso de modelo a la vez; concurrencia no documentada.
- Requiere 110,69 GB libres en SSD local mas espacio para compilar, lo que descarta equipos con discos pequenos.

## Enlaces

- Hugging Face: https://huggingface.co/ivp5/Hy4-flash-ds4-m1
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Cuantizacion GGUF de origen: https://huggingface.co/AngelSlim/Hy4-flash-GGUF
- Segundo shard de AngelSlim (IQ2_AH): https://huggingface.co/AngelSlim/Hy4-flash-GGUF/blob/c50d4dd30be42f2b91138e5731de0e2f32ad56b2/Hy4-flash-IQ2_AH-00002-of-00002.gguf
- Repositorio ds4-m1 (commit referenciado): https://github.com/ivp5/ds4-m1/tree/28eb8ce956ee1baf78e09080697e1f6953ad0000
- Guia de instalacion y resolucion de problemas: https://github.com/ivp5/ds4-m1/blob/28eb8ce956ee1baf78e09080697e1f6953ad0000/HY4.md
- Metricas completas: https://github.com/ivp5/ds4-m1/blob/28eb8ce956ee1baf78e09080697e1f6953ad0000/docs/PERFORMANCE.md
- Propuesta revisada: https://github.com/ivp5/ds4-m1/blob/28eb8ce956ee1baf78e09080697e1f6953ad0000/HY4.md#review-a-checked-proposal
- Cliente local en streaming: https://github.com/ivp5/ds4-m1/blob/28eb8ce956ee1baf78e09080697e1f6953ad0000/HY4.md#serve-a-local-client
- Licencia: fichero LICENSE del repositorio de Hugging Face (tencent-hy-1.0)

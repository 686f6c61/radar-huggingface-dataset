# 1bit-MONSTER/Qwen2.5-Coder-7B-Instruct-GGUF

## Resumen

Repositorio GGUF de `Qwen2.5-Coder-7B-Instruct`, el modelo de codigo de 7.615.616.512 parametros desarrollado por Qwen (Alibaba). El autor, 1bit-MONSTER, no recuantiza ni convierte: rehospeda los bytes originales de `Qwen/Qwen2.5-Coder-7B-Instruct-GGUF` en la revision `13fb94bfda8c8cf22497dc57b78f391a9acb426a`, con un unico fichero `qwen2.5-coder-7b-instruct-q4_k_m.gguf` de cuantizacion Q4_K_M.

El interes de esta ficha es doble: por un lado, ofrece una copia verificable del Q4_K_M oficial de Qwen bajo licencia Apache 2.0; por otro, publica mediciones propias de calidad de cuantizacion y de rendimiento. El autor advierte explicitamente de que el fichero queda por debajo de su umbral de calidad: 94,6 % de coincidencia top-1 y KLD media de 0,0127 frente al FP16 de referencia, cuando su criterio para una cuantizacion publicitada es del 95 %. Recomienda usar Q8_0 o superior si prima la calidad.

La relevancia actual es practica: permite ejecutar un modelo de codigo de 7B en GPU de consumo y en plataformas como AMD Strix Halo, con cifras publicadas de throughput (47 tok/s de generacion, 2.084 tok/s de prefill).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-7B-Instruct); detalles finos de la arquitectura: no disponible en la informacion proporcionada |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico fichero incluido en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio contiene una unica pieza: `qwen2.5-coder-7b-instruct-q4_k_m.gguf`, copia sin modificar del GGUF Q4_K_M publicado por Qwen en `Qwen/Qwen2.5-Coder-7B-Instruct-GGUF` en la revision `13fb94bfda8c8cf22497dc57b78f391a9acb426a` (sha256 de referencia `688cb5d19a53f918…`). Segun la model card, el autor no ha recuantizado, convertido ni reescrito la ficha del modelo base; el repo es un espejo con mediciones anadidas.

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre etapas de RLHF o DPO del modelo base. La unica medicion tecnica propia es la evaluacion de la cuantizacion: 8 ventanas de 512 tokens sobre wikitext-2 en CPU con `llama-perplexity --kl-divergence` (fork `345dbad3c`), comparando contra el FP16 oficial, con resultado de 94,6 % de coincidencia top-1 y KLD media de 0,0127. El autor lo declara por debajo de su estandar de calidad del 95 %.

## Capacidades

- Generacion de codigo y asistencia de programacion (el modelo base es la variante Instruct de Qwen2.5-Coder).
- Generacion de texto y conversacion; el repo esta etiquetado como `conversational`.
- Capacidad de seguir instrucciones en formato chat (variante Instruct).
- Compatibilidad con endpoints: el repo incluye la etiqueta `endpoints_compatible`.
-Tool calling / function calling, modo razonamiento, agentes multi-paso, capacidades multilingues, vision o audio: no disponible en la informacion proporcionada.
- La model card menciona que, en la medicion del 2026-11-27, el fichero respondio correctamente a una pregunta conocida como comprobacion basica.

## Casos de uso

- Asistente de codigo local en portatil o estacion de trabajo con GPU de consumo: el fichero Q4_K_M ocupa aproximadamente 4,7 GB y se ejecuta con llama.cpp, Ollama o el motor 1bit, lo que permite autocompletado y explicacion de codigo sin depender de la nube.
- Despliegue en hardware Strix Halo (Ryzen AI Max+ 395): el autor publica throughput medido de 2.084 tok/s de prefill y 47 tok/s de generacion con `--device HRX0 -ngl 99`, cifras adecuadas para uso interactivo de un solo usuario.
- Integracion en pipelines de revision de codigo: al ser un GGUF compatible con `endpoints_compatible`, puede servirse detras de una API compatible con OpenAI mediante llama.cpp server y consultarse desde un bot de revision de pull requests.
- Prototipado rapido de agentes de programacion: el modelo base Instruct soporta conversacion multiturno, lo que permite iterar en entornos de desarrollo de bajo coste antes de escalar a un modelo mayor.
- Documentacion tecnica y comentarios de codigo: generacion de docstrings y explicaciones a partir de fragmentos fuente, tarea adecuada para un 7B en cuantizacion Q4_K_M con memoria limitada.
- Pruebas comparativas de calidad de cuantizacion: el repositorio incluye metodologia reproducible (`llama-perplexity --kl-divergence`, wikitext-2, 8 ventanas de 512) para validar si Q4_K_M es aceptable frente a Q8_0 o FP16 en un caso de uso concreto.
- Entorno de laboratorio 1bit OS: ejecucion con `1bit serve -m qwen2.5-coder-7b-instruct-q4_k_m.gguf --device hrx` para evaluar el motor sobre Strix Halo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Las unicas mediciones proporcionadas son de rendimiento de inferencia y de fidelidad de la cuantizacion:

| Metrica | Valor | Entorno |
|---|---|---|
| pp512 (prefill) | 2.084 ± 15 tok/s | AMD Ryzen AI Max+ 395 (Radeon 8060S), llama.cpp build `5776842df`, `--device HRX0 -ngl 99`, `llama-bench -p 512 -n 128 -r 3`, 2026-11-27 |
| tg128 (generacion) | 47 ± 0,2 tok/s | Mismo entorno, misma fecha |
| pp512 / tg128 (Vulkan, backend retirado) | 1.224 tok/s / 41,7 tok/s | 2026-09 |
| Coincidencia top-1 vs FP16 | 94,6 % | 8 x 512 tokens, wikitext-2, CPU |
| KLD media vs FP16 | 0,0127 | Mismo experimento |
| Umbral de calidad declarado por el autor | 95 % | Criterio interno para cuantizaciones publicadas |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 4,7 GB de tamano de repo para el unico fichero Q4_K_M; el autor indica que el uso de calidad recomendado es Q8_0 o superior, con mayor huella.
- GPU recomendadas: no se listan GPU concretas de NVIDIA o AMD en la informacion. El caso medido es AMD Ryzen AI Max+ 395 con GPU integrada Radeon 8060S y NPU XDNA 2, ejecutando Linux y el motor 1bit.
- Consumer GPU: con ~4,7 GB de pesos, entra en GPU de consumo de 8 GB o mas, siempre que se use un runtime GGUF (llama.cpp, Ollama); el autor no aporta mediciones en tarjetas NVIDIA o AMD discretas.
- Opciones de despliegue: llama.cpp (ruta usada por el motor 1bit), Ollama (formato GGUF), el motor 1bit (`1bit serve -m qwen2.5-coder-7b-instruct-q4_k_m.gguf --device hrx`), y cualquier servidor GGUF compatible con endpoints. vLLM o TGI no estan mencionados.
- Latencia y throughput: 47 tok/s de generacion y 2.084 tok/s de prefill medidos en Strix Halo con Q4_K_M; en el backend Vulkan anterior, 41,7 y 1.224 tok/s respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (`1bit-MONSTER/Qwen2.5-Coder-7B-Instruct-GGUF`, Q4_K_M) | 7.615.616.512 | no disponible | 47 tok/s tg128, 2.084 tok/s pp512 en Strix Halo; 94,6 % top-1 vs FP16 | Apache 2.0 | Hugging Face, 4,7 GB, 1.413 descargas, 1 like |
| `Qwen/Qwen2.5-Coder-7B-Instruct-GGUF` (origen) | 7.615.616.512 | no disponible | No comparable: es el FP16 y los GGUF de referencia frente a los que se mide este repo | Apache 2.0 | Hugging Face, revision `13fb94bf` |
| `Qwen/Qwen2.5-Coder-7B-Instruct` (pesos originales) | 7.615.616.512 | no disponible | No disponible en la informacion | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos de codigo de tamano equivalente en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad de cuantizacion: el propio autor marca el fichero como por debajo de su estandar (94,6 % frente al 95 % exigido, KLD 0,0127). Recomienda Q8_0 o superior cuando la calidad sea prioritaria.
- Es un espejo: los pesos son los bytes de Qwen sin cambios; cualquier problema del Q4_K_M oficial se hereda, y las mediciones de rendimiento son de un unico entorno (Strix Halo, una ventana en una maquina compartida, 3 repeticiones).
- El repositorio es de baja traccion: 1 like y 1.413 descargas, sin mantenimiento documentado mas alla de la actualizacion del 2026-12-28; conviene fijar la revision `13fb94bfda8c8cf22497dc57b78f391a9acb426a` en produccion.
- Sesgos, riesgo de alucinacion y limitaciones de idioma: no hay informacion especifica en la model card rehospedada; el modelo base es de codigo y puede alucinar APIs, funciones o rutas inexistentes, por lo que las salidas deben validarse con tests.
- Longitud de contexto y comportamiento multilingue no documentados en esta informacion; consultar la ficha oficial de Qwen antes de asumir ventanas largas.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial con atribucion, pero no aparecen clausulas adicionales especificadas en este repo; conviene revisar la licencia de los pesos originales.
- Soporte de backends limitado en la documentacion: solo se detalla la ruta llama.cpp/1bit; no hay evidencia publicada para vLLM ni TGI en formato GGUF.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen2.5-Coder-7B-Instruct-GGUF
- Modelo base (pesos Instruct): https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- GGUF oficial de Qwen: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct-GGUF
- Motor 1bit en GitHub: https://github.com/1bit-MONSTER/engine
- Guia de Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodologia de medicion: https://1bit.gg/bench.html
- Notas semanales de laboratorio: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
- Familias de modelos del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de partida del autor: https://huggingface.co/1bit-MONSTER#start-here

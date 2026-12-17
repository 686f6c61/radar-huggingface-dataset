# 1bit-MONSTER/MiniCPM5-2B-GGUF

## Resumen

MiniCPM5-2B-GGUF es un reempaquetado (mirror) del archivo cuantizado Q4_K_M publicado por OpenBMB para su modelo MiniCPM5-2B, un transformer denso de 2.516.756.480 parametros (~2,5B) con licencia Apache 2.0. El repositorio lo mantiene el usuario 1bit-MONSTER y no introduce cambios en los pesos: reproduce byte a byte la revision `8ad02b786ab81e33d465e1c80562640c55ab2877` del GGUF original de OpenBMB, anadiendo unicamente mediciones de rendimiento y una advertencia de calidad.

Su relevancia es practica: sirve como punto de entrada para ejecutar MiniCPM5-2B en hardware de consumo mediante llama.cpp o el motor propio de 1bit-MONSTER, con datos medidos de throughput en un AMD Ryzen AI Max+ 395 (Radeon 8060S). El propio autor advierte de que la cuantizacion Q4_K_M queda por debajo de su umbral de calidad interno (86,5 % de coincidencia top-1 frente al F16, con KLD media de 0,0682), por lo que recomienda Q8_0 o superior para uso sensible a la calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MiniCPM5-2B de OpenBMB; no se detalla en la informacion proporcionada) |
| Parametros totales | 2.516.756.480 (~2,5B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo incluido en este repo); el repo base de OpenBMB ofrece F16 y, segun la model card, Q8_0 y superiores |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card de este repositorio no describe el modelo base: se limita a indicar que los bytes del GGUF de OpenBMB se rehospedan sin modificaciones y que la cuantizacion es responsabilidad de OpenBMB.

La unica innovacion tecnica documentada en este repo es de tipo operativo: la integracion con el motor de 1bit-MONSTER (ruta llama.cpp GGUF sobre backend HRX/Vulkan) y las mediciones asociadas. No se mencionan tecnicas como decodificacion especulativa, atencion lineal ni arquitecturas hibridas.

## Capacidades

- Generacion de texto conversacional (el repo esta etiquetado como `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Ejecucion local en GPU de consumo mediante llama.cpp y el motor 1bit.
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling o agentes: no disponibles en la informacion proporcionada.
- Soporte multilingue: no disponible.
- Modos especiales (thinking, audio, vision): no disponibles.

## Casos de uso

- Inferencia local en PC de sobremesa con GPU integrada: el modelo cabe en 1,6 GB de repo y se ejecuta con llama.cpp sobre un Ryzen AI Max+ 395 a 112 tok/s de generacion, lo que permite asistentes conversacionales offline sin GPU dedicada.
- Prototipado rapido de chatbots: al ser un modelo de ~2,5B en Q4_K_M, se puede cargar en minutos en cualquier maquina con 4-6 GB de VRAM o RAM unificada para validar prompts y flujos conversacionales antes de escalar a modelos mayores.
- Pruebas de integracion con el motor 1bit: el repo incluye el comando `1bit serve -m MiniCPM5-2B-Q4_K_M.gguf --device hrx`, pensado para validar el pipeline HRX/Vulkan en Strix Halo.
- Evaluacion comparativa de cuantizaciones: al estar medido el KLD frente al F16, sirve como caso de estudio para decidir si Q4_K_M es aceptable en una tarea concreta o conviene subir a Q8_0.
- Despliegue en entornos con memoria muy limitada: 1,6 GB de pesos permite embeber el modelo en contenedores pequenos o dispositivos edge con 4 GB de RAM.
- Generacion de texto de bajo coste en lotes: el throughput de prefill medido (2.777 tok/s en pp512) lo hace adecuado para tareas de clasificacion o resumen de documentos cortos en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos medidos son de rendimiento de inferencia y de fidelidad de la cuantizacion:

| Metrica | Valor | Contexto |
|---|---|---|
| Coincidencia top-1 vs F16 | 86,5 % | 8 x 512 wikitext-2, CPU, 2026-12-16 |
| KLD media vs F16 | 0,0682 | `llama-perplexity --kl-divergence`, fork 345dbad3c |
| pp512 (prefill) | 2.777 ± 312 tok/s | Ryzen AI Max+ 395 (Radeon 8060S), HRX, llama.cpp build 5776842df |
| tg128 (generacion) | 112 ± 1,1 tok/s | mismo entorno, `llama-bench -p 512 -n 128 -r 3` |
| pp512 (Vulkan, retirado) | 4.179 tok/s | 2026-09, backend Vulkan ya eliminado |
| tg128 (Vulkan, retirado) | 106 tok/s | 2026-09 |

El autor fija su umbral de calidad para una cuantizacion anunciada en el 95 % de coincidencia top-1; Q4_K_M queda por debajo, por lo que recomienda Q8_0 o superior para uso sensible a la calidad.

## Requisitos de hardware

- VRAM estimada: ~2-3 GB para el archivo Q4_K_M (repo de 1,6 GB) mas overhead de contexto KV; con Q8_0 o F16 sube a ~3-6 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; el repo esta medido especificamente en AMD Ryzen AI Max+ 395 con Radeon 8060S (memoria unificada) mediante el backend HRX.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (por ejemplo GTX 1650, RTX 3050, RTX 4060) usando llama.cpp.
- Opciones de despliegue: llama.cpp (ruta estandar GGUF), motor 1bit-MONSTER (`1bit serve --device hrx`), y cualquier runtime compatible con GGUF. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: 2.777 tok/s de prefill y 112 tok/s de generacion en Ryzen AI Max+ 395 con HRX; 4.179 tok/s y 106 tok/s respectivamente con el antiguo backend Vulkan.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de MiniCPM5-2B frente a alternativas, por lo que la comparativa se limita a caracteristicas verificables de la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B (Q4_K_M, este repo) | ~2,5B | no disponible | Apache 2.0 | GGUF | Hugging Face (mirror de 1bit-MONSTER) |
| MiniCPM5-2B (F16, repo OpenBMB) | ~2,5B | no disponible | Apache 2.0 | GGUF | Hugging Face (openbmb/MiniCPM5-2B-GGUF) |
| Alternativas de ~2-3B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Calidad de cuantizacion: Q4_K_M obtiene un 86,5 % de coincidencia top-1 frente al F16, por debajo del umbral del 95 % que el propio autor considera aceptable; para produccion sensible a la calidad se recomienda Q8_0 o superior.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; al ser un modelo de ~2,5B es esperable una tasa mayor que en modelos de mayor tamano, pero no hay datos que lo respalden en este repo.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion y sin restricciones copyleft; se hereda del modelo base.
- Caveat de produccion: el repo es un mirror sin cambios en los pesos; cualquier problema de calidad del modelo base aplica igualmente aqui. Las mediciones de rendimiento se tomaron en una unica ventana y en una maquina compartida, por lo que la varianza puede ser mayor en otros entornos.
- El backend Vulkan que producia mejores cifras de prefill fue retirado; las cifras actuales corresponden a HRX.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/MiniCPM5-2B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- GGUF original de OpenBMB: https://huggingface.co/openbmb/MiniCPM5-2B-GGUF
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de inicio del autor: https://huggingface.co/1bit-MONSTER#start-here

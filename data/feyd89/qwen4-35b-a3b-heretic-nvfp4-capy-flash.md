# Feyd89/Qwen4-35B-A3B-Heretic-NVFP4-capy-flash

## Resumen

Qwen4-35B-A3B-Heretic-NVFP4-capy-flash es un artefacto listo para servir del modelo yanauto/Qwen4-35B-A3B-Heretic, una version "uncensored" del Qwen4-35B-A3B de Qwen obtenida mediante una ablacion de rango 3 que preserva la norma y deja intacto el experto compartido. El autor de esta ficha, Feyd89, se limita a convertirlo al formato NVFP4 (a16) propietario de capy-flash, manteniendo la misma receta, flags y hardware que su artefacto de referencia Qwen4-35B-A3B-NVFP4-capy-flash.

El modelo es un transformer MoE con 35.000 millones de parametros totales y 3.000 millones activos (de ahi el sufijo A3B), con torre de vision y pipeline image-text-to-text. La cuantizacion NVFP4 con precision de activaciones a16 reduce el peso del repositorio a 42,8 GB, lo que permite ejecutarlo en dos GPUs consumer de 16 GB (RTX 5070 Ti, arquitectura sm_120) mediante el runtime capy-flash v0.17.0 o superior.

Su relevancia actual es doble: por un lado, demuestra que un MoE de 35B con vision puede servirse en hardware consumer de gama alta mediante cuantizacion de 4 bits; por otro, ofrece una variante sin filtros de rechazo para casos de uso donde los modelos alineados resultan excesivamente restrictivos, con la advertencia de que el propio autor recomienda un uso responsable y conforme a la ley.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion y Gated DeltaNet, torre de vision y capa MTP (multi-token prediction) |
| Parametros totales | 35B (aproximado, segun nomenclatura Qwen4-35B-A3B) |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 con activaciones a16 (receta qwen3_8_flash_next_nvfp4_a16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .ninfer (formato propietario de capy-flash, dividido en dos ficheros: principal y part-0001) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con 256 expertos enrutados mas un experto compartido, combinando capas de atencion con capas Gated DeltaNet (una variante de atencion lineal con estado recurrente) y una torre de vision para entrada de imagenes. Incluye una capa MTP (multi-token prediction) que actua como cabezal de borrador para decodificacion especulativa.

La variante Heretic de yanauto aplica una ablacion de rango 3 que preserva la norma sobre las capas de texto 8 a 33: concretamente modifica las proyecciones de salida de atencion y Gated DeltaNet y las proyecciones down de los 256 expertos enrutados, dejando intacto el experto compartido. El resto del modelo (capas 0-7 y 34-39, routers, embeddings, cabezal de salida, torre de vision, tokenizador y plantilla de chat) es identico byte a byte al release original. La capa MTP proviene del repositorio de yanauto y corresponde al MTP original de Qwen previo al reentrenamiento del 7 de diciembre, por lo que la tasa de aceptacion de borradores es menor y la decodificacion resulta mas lenta.

La conversion a NVFP4 se realiza en un solo paso desde los pesos BF16 mediante el conversor de capy-flash v0.17.8, con los componentes text, mtp y vision. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y razonamiento en un MoE de 35B con 3B activos.
- Procesamiento de imagenes y texto (pipeline image-text-to-text) mediante torre de vision.
- Generacion de codigo y tareas agenticas: el autor reporta resultados en un bench privado de 9 tareas de coding agentico con OpenCode.
- Decodificacion especulativa mediante capa MTP (multi-token prediction), con menor tasa de aceptacion que el release original por usar el MTP previo al reentrenamiento.
- Modo thinking desactivable (el autor reporta mediciones con thinking off).
- Soporte de mascaras de scripts CJK mediante la opcion --mask-scripts cjk del runtime.
- Comportamiento "uncensored": el modelo deja de rechazar la mayoria de peticiones que el original rechaza.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Coding agentico en local: el modelo puede integrarse en flujos tipo OpenCode para tareas de edicion de codigo multi-paso, con un score de 0.34 [0.11-0.59] en el bench privado de capy-flash, comparable al release original (0.32 [0.14-0.51]).
- Asistente multimodal en hardware consumer: al caber en dos RTX 5070 Ti de 16 GB, permite desplegar un modelo con vision y 35B de parametros totales en estaciones de trabajo sin GPUs de datacenter.
- Investigacion sobre alineacion y censura: la ablacion de rango 3 documentada por yanauto sirve como caso de estudio reproducible para estudiar como se distribuyen los comportamientos de rechazo en un MoE.
- Generacion de texto creativo sin filtros: para aplicaciones donde los modelos alineados rechazan contenido legitimo (ficcion, roleplay, temas sensibles), el modelo responde sin negativas por defecto.
- Procesamiento de documentos con imagenes: la torre de vision permite extraer informacion de capturas, formularios o diagramas combinada con razonamiento textual.
- Evaluacion comparativa de cuantizacion: el artefacto permite medir el impacto de NVFP4 a16 frente a BF16 en un MoE de 35B, aunque el autor no ha publicado KL divergence contra el modelo BF16.
- Servicio de inferencia de alta velocidad: con unos 300 tok/s en dos RTX 5070 Ti (thinking off, 1.500 tokens), es adecuado para aplicaciones interactivas con requisitos de latencia estrictos.

## Benchmarks y rendimiento

| Benchmark | Qwen4-35B-A3B-Heretic-NVFP4 | Qwen4-35B-A3B-NVFP4 (release) | Notas |
|---|---|---|---|
| Agentic coding (bench privado capy-flash, 9 tareas) | 0.34 [0.11-0.59] (27 runs) | 0.32 [0.14-0.51] (81 runs) | Evaluado a ciegas por Claude Opus 5 con OpenCode |
| Throughput (2x RTX 5070 Ti, thinking off, 1.500 tokens) | ~300 tok/s | 357 tok/s | Diferencia atribuida al MTP previo al reentrenamiento |
| KL divergence vs BF16 | no medido | no medido | El autor indica explicitamente que no se ha medido |
| GSM8K | no medido | no medido | No disponible |
| MMLU-Pro | no medido | no medido | No disponible |

## Requisitos de hardware

- VRAM: el artefacto ocupa 42,8 GB en disco y esta disenado para ejecutarse en dos GPUs de 16 GB (32 GB totales de VRAM) con arquitectura sm_120 (RTX 5070 Ti).
- GPUs recomendadas: dos RTX 5070 Ti de 16 GB (configuracion medida por el autor). No se reportan mediciones en A100, H100 ni otras GPUs de datacenter.
- RAM del sistema: aproximadamente 28 GB libres al arrancar, segun el autor.
- Disco: 47 GB necesarios.
- Sistema operativo y drivers: Linux x86_64, driver CUDA 13.1.
- Opciones de despliegue: runtime capy-flash v0.17.0 o superior (instalacion via install.sh del repositorio de ValerioDolci/capy-flash). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 300 tok/s en dos RTX 5070 Ti con thinking off y 1.500 tokens generados, frente a 357 tok/s del release original en las mismas condiciones.
- Opciones adicionales del runtime: soporte de imagenes, mascaras de scripts CJK (--mask-scripts cjk), KV cache en RAM y peticiones concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento agentico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Feyd89/Qwen4-35B-A3B-Heretic-NVFP4-capy-flash | 35B totales / 3B activos | no disponible | 0.34 [0.11-0.59] | Apache 2.0 | Hugging Face, formato .ninfer |
| Feyd89/Qwen4-35B-A3B-NVFP4-capy-flash | 35B totales / 3B activos | no disponible | 0.32 [0.14-0.51] | Apache 2.0 | Hugging Face, formato .ninfer |
| yanauto/Qwen4-35B-A3B-Heretic | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face, pesos BF16 |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |

La diferencia principal entre las variantes Heretic y el release original es el comportamiento de rechazo: la Heretic deja de rechazar la mayoria de peticiones que el original rechaza, a costa de un throughput ligeramente menor (~300 frente a 357 tok/s) por el uso del MTP previo al reentrenamiento. El rendimiento agentico medido es estadisticamente indistinguible al nivel de resolucion del bench.

## Limitaciones y advertencias

- El modelo es una version "uncensored": deja de rechazar la mayoria de peticiones que el original rechaza, lo que implica riesgo de generar contenido inapropiado, danino o ilegal. El propio autor advierte de usarlo de forma responsable y conforme a la ley.
- La ablacion de rango 3 puede degradar sutilmente la calidad en dominios no medidos; el autor no ha publicado KL divergence contra el modelo BF16 ni evaluaciones en GSM8K o MMLU-Pro.
- La capa MTP proviene del modelo previo al reentrenamiento del 7 de diciembre, por lo que la decodificacion especulativa acepta menos borradores y el throughput baja de 357 a ~300 tok/s.
- El artefacto solo es compatible con el runtime capy-flash v0.17.0 o superior en formato .ninfer; no hay versiones GGUF ni safetensors publicadas por este autor.
- El artefacto esta dividido en dos ficheros (.ninfer y .ninfer.part-0001) cuyos nombres deben conservarse; el fichero draft_shortlist.txt debe mantenerse en una carpeta separada del release original.
- Requiere dos GPUs sm_120 de 16 GB, Linux x86_64, driver CUDA 13.1, ~28 GB de RAM libre y 47 GB de disco; no se ha verificado en otras configuraciones.
- Los datos de benchmarks provienen de un bench privado de 9 tareas con 27 runs y evaluacion a ciegas por Claude Opus 5, con intervalos de confianza amplios (0.11-0.59), por lo que la comparacion con el release no alcanza significacion estadistica.
- No se dispone de informacion sobre idiomas soportados, longitud de contexto ni sesgos conocidos.
- La licencia Apache 2.0 permite uso comercial, pero el uso de una variante uncensored puede incumplir politicas de plataformas o normativas sectoriales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Feyd89/Qwen4-35B-A3B-Heretic-NVFP4-capy-flash
- Modelo base (Heretic): https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Artefacto de referencia: https://huggingface.co/Feyd89/Qwen4-35B-A3B-NVFP4-capy-flash
- Runtime capy-flash: https://github.com/ValerioDolci/capy-flash
- Bench agentico de capy-flash: https://github.com/ValerioDolci/capy-flash/blob/main/docs/reports/agentic-bench.md

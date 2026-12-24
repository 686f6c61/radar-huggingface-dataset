# flintglass/Gemma-4-26B-A4B-PrismCpp-GGUF

## Resumen

`flintglass/Gemma-4-26B-A4B-PrismCpp-GGUF` es la version cuantizada en GGUF (Q4_K_M, 15,64 GB) del ajuste fino `flintglass/Gemma-4-26B-A4B-PrismCpp` (Wave 50), un especialista en C++20 construido sobre `google/gemma-4-26b-a4b-it`. El modelo base es un Mixture-of-Experts de 25.233.142.046 parametros totales con aproximadamente 4.000 millones de parametros activos, segun la nomenclatura A4B del identificador. El ajuste se realizo sobre `flintglass/PrismCpp-Hard-Corpus` (3.200 ejemplos de entrenamiento, 300 de validacion y 500 de test retenido), un corpus sintetico cuyas soluciones se verificaron con GCC `g++` en modo C++20 con `-Werror`, UBSan y `_GLIBCXX_DEBUG`.

El problema que aborda es la generacion de codigo C++20 que compila sin advertencias y pasa pruebas unitarias ocultas bajo sanitizadores. Segun la model card, el ajuste eleva el Pass@1 en el conjunto `hard_test` (n=500) del 43,20 % al 60,00 % frente al mismo modelo base evaluado con la misma configuracion, y reduce la longitud media de salida de 1648,9 a 1043,7 tokens (una reduccion del 36,7 %). Es relevante ahora porque combina un modelo de 4.000 millones de parametros activos con un perfil de cuantizacion Q4_K_M que cabe en una GPU de consumo de 24 GB, frente a alternativas densas o MoE mucho mayores que necesitan hardware de centro de datos.

La distribucion del repositorio es de 16,8 GB, la licencia declarada es Apache-2.0 y la model card no publica datos de idiomas soportados mas alla de la marca `conversational`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), inferida a partir del identificador A4B y del rotulo "26B MoE / 4B active" de la model card; detalles de capas y atencion no disponibles |
| Parametros totales | 25.233.142.046 |
| Parametros activos | No disponible de forma explicita en metadatos; la model card indica "26B MoE / 4B active", es decir, aproximadamente 4.000 millones |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada en este repositorio) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Gemma-4-26B-A4B-PrismCpp-Q4_K_M.gguf`, 15,64 GB) |

Adicionalmente: el identificador en el Hub es `flintglass/Gemma-4-26B-A4B-PrismCpp-GGUF`, el pipeline no esta declarado y la ficha esta etiquetada como `conversational`, `endpoints_compatible`, `llama.cpp` y `ollama`.

## Arquitectura y entrenamiento

El punto de partida es `google/gemma-4-26b-a4b-it`, un modelo Mixture-of-Experts con 25.233.142.046 parametros totales y un subconjunto de expertos activado por token (la model card lo describe como "26B MoE / 4B active"). La arquitectura es de tipo transformer con capas de mezcla de expertos dispersas; la informacion proporcionada no detalla el numero de capas, la dimension del estado oculto, el numero de expertos por capa ni el mecanismo de atencion concreto.

El ajuste fino se realizo como adaptador PEFT LoRA (`flintglass/Gemma-4-26B-A4B-PrismCpp`) sobre el corpus `flintglass/PrismCpp-Hard-Corpus`, con 3.200 ejemplos de entrenamiento, 300 de validacion y 500 de test retenido `hard_test`. La senal de supervision procede de soluciones sintetizadas por profesores bajo licencia Apache-2.0 y verificadas en vivo con GCC `g++` usando el conjunto de banderas `-std=c++20 -O2 -Wall -Wextra -Werror -fsanitize=undefined -fno-sanitize-recover=all -D_GLIBCXX_DEBUG`, tanto contra pruebas unitarias visibles como contra pruebas ocultas adversariales. La seleccion de checkpoint se hizo exclusivamente con la perdida de validacion (`best_epoch=1`). No se describe en la informacion disponible el uso de RLHF, DPO ni otros metodos de alineacion adicionales.

La innovacion tecnica destacable es el ciclo de verificacion por compilador: cada ejemplo de entrenamiento esta cualificado por el compilador y los sanitizadores, de modo que el modelo aprende a emitir codigo que compila sin advertencias y sin comportamiento indefinido detectable, no solo a emitir codigo sintacticamente plausible. Esto se refleja en las metricas de tasa de compilacion sin advertencias (del 54,2 % al 75,0 %) y en la reduccion de la verbosidad de salida.

## Capacidades

- Generacion de codigo C++20 orientado a bibliotecas header-only y a contenedores/estilos de programacion de sistemas (la model card menciona "lock-free style ring buffer" como ejemplo de prompt).
- Generacion de codigo que compila de forma limpia con `-Wall -Wextra -Werror`.
- Codigo libre de comportamiento indefinido detectable bajo UBSan (`-fsanitize=undefined -fno-sanitize-recover=all`) y con comprobaciones extra de la biblioteca estandar activadas (`_GLIBCXX_DEBUG`).
- Uso de solo STL: las soluciones evaluadas son autocontenidas y no dependen de bibliotecas de terceros.
- Interaccion conversacional: el perfil esta etiquetado como `conversational` y los endpoints compatibles estan declarados (`endpoints_compatible`).
- Generacion de codigo mas concisa: reduccion media del 36,7 % en tokens de salida respecto al modelo base en el mismo conjunto de evaluacion.
- Capacidades generales heredadas del modelo base (razonamiento, matematicas, tool calling, agentes): no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento, vision o audio: no disponibles.

## Casos de uso

- Generacion de codigo C++20 en pipelines de integracion continua: el modelo puede recibir como prompt una especificacion de interfaz y emitir un header que pase la etapa de compilacion con `-Werror` y con UBSan activado, reduciendo las iteraciones de correccion en la etapa de build.
- Revision de codigo con foco en comportamiento indefinido: ante un fragmento de C++20, el modelo puede proponer reescrituras que eliminen advertencias del compilador y accesos que UBSan detectaria, como parte de un paso automatizado de pre-revision en un pull request.
- Sintesis de estructuras de datos de sistemas: la model card cita explicitamente el caso de un anillo (ring buffer) sin bloqueos y header-only, un dominio donde la supervision del ajuste es densa y las pruebas son deterministas.
- Prototipado rapido de utilidades STL-only: al generar codigo autocontenido sin dependencias externas, se puede integrar en entornos aislados (sandboxes de compilacion, entornos de formacion) sin gestionar un arbol de dependencias.
- Generacion de pruebas unitarias de compatibilidad C++20: el modelo puede producir pruebas que ejerciten a la vez la compilacion estricta y el comportamiento bajo sanitizadores, dado que su entrenamiento se define por ese criterio de aceptacion.
- Asistente de codigo dentro de un IDE mediante endpoints compatibles con la API de OpenAI: el repositorio declara `endpoints_compatible`, por lo que puede exponerse a traves de `llama.cpp`/Ollama y consumirse desde clientes conversacionales en un entorno de desarrollo local.
- Despliegue en equipos de desarrollador con GPU de 24 GB: al ser un MoE con unos 4.000 millones de parametros activos en formato Q4_K_M de 15,64 GB, el modelo puede ejecutarse localmente para tareas de codigo sin GPU de centro de datos.

## Benchmarks y rendimiento

La model card publica resultados sobre el conjunto `hard_test` (n=500) bajo el mismo arnes de verificacion C++20 con `-Werror`, UBSan y `_GLIBCXX_DEBUG`. No se publican MMLU, HumanEval ni GSM8K.

| Modelo | All-Cpp20 Pass@1 | Compilacion sin advertencias | Pass visible | Pass oculto | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT (`google/gemma-4-31b-it`) | 61,40 % | 73,8 % | 73,6 % | 61,4 % | 1323,0 |
| `flintglass/Gemma-4-26B-A4B-PrismCpp` (26B MoE / 4B activos) | 60,00 % | 75,0 % | 74,0 % | 60,0 % | 1043,7 |
| GPT-OSS-120B (`openai/gpt-oss-120b`) | 57,60 % | 79,4 % | 76,8 % | 57,6 % | 2090,0 |
| DeepSeek-V3.2 (`deepseek/deepseek-v3.2`) | 45,80 % | 73,4 % | 66,2 % | 45,8 % | 1200,9 |
| Gemma-4-26B-A4B-IT sin ajustar (`google/gemma-4-26b-a4b-it`) | 43,20 % | 54,2 % | 52,8 % | 43,2 % | 1648,9 |
| Qwen3.8-27B (`qwen/qwen3.5-27b`) | 29,40 % | 50,6 % | 46,4 % | 29,4 % | 1621,9 |
| Qwen3.6-35B-A3B (`qwen/qwen3.6-35b-a3b`) | 25,20 % | 49,6 % | 42,8 % | 25,2 % | 1432,6 |

Variacion frente al modelo base con el mismo arnes: +16,80 puntos de Pass@1 (de 43,20 % a 60,00 %), +20,8 puntos de tasa de compilacion sin advertencias (de 54,2 % a 75,0 %) y una reduccion del 36,7 % en tokens medios de salida (de 1648,9 a 1043,7). Los resultados corresponden al adaptador ajustado; la model card no desglosa las metricas de esta cuantizacion Q4_K_M en particular.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 15,64 GB, por lo que se necesita al menos ese tamano de memoria de pesos mas la cache KV y las estructuras de `llama.cpp`. No se publican requisitos oficiales.
- Compatibilidad con GPU de consumo: por el tamano del archivo (15,64 GB) cabe en GPUs de 24 GB, como una RTX 4090 o RTX 3090, con margen para cache KV segun la longitud de contexto configurada.
- GPU de centro de datos: tecnicamente compatible con A100 (40/80 GB), H100 y similares, aunque el modelo esta pensado para despliegue con `llama.cpp`; no se publican requisitos ni configuraciones recomendadas.
- Opciones de despliegue: `llama.cpp` (`llama-cli -hf flintglass/Gemma-4-26B-A4B-PrismCpp-GGUF:Q4_K_M`) y Ollama (`ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismCpp-GGUF:Q4_K_M`). El repositorio esta etiquetado como `endpoints_compatible`. No se mencionan vLLM, TGI ni otros motores.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia estructural, solo son activos unos 4.000 millones de parametros por token, lo que reduce el coste por token frente a un modelo denso equivalente en el mismo formato.

## Comparativa con modelos similares

| Modelo | Parametros | Pass@1 en `hard_test` | Compilacion sin advertencias | Licencia | Disponibilidad en GGUF Q4_K_M |
|---|---|---|---|---|---|
| `flintglass/Gemma-4-26B-A4B-PrismCpp-GGUF` | 25.233.142.046 totales, ~4.000 millones activos | 60,00 % | 75,0 % | Apache-2.0 | Si, en este repositorio |
| `google/gemma-4-26b-a4b-it` (base) | 25.233.142.046 totales, ~4.000 millones activos | 43,20 % | 54,2 % | No disponible en la informacion | No disponible en la informacion |
| `google/gemma-4-31b-it` | No disponible | 61,40 % | 73,8 % | No disponible en la informacion | No disponible en la informacion |
| `openai/gpt-oss-120b` | No disponible | 57,60 % | 79,4 % | No disponible en la informacion | No disponible en la informacion |
| `qwen/qwen3.6-35b-a3b` | No disponible | 25,20 % | 49,6 % | No disponible en la informacion | No disponible en la informacion |

La comparativa se limita al arnes `hard_test` propio del autor. La ficha no dispone de resultados de MMLU, HumanEval u otros benchmarks publicos para estos modelos, ni de datos de longitud de contexto que permitan comparar esa dimension.

## Limitaciones y advertencias

- La evaluacion es auto-contenida y sintetica: las pruebas cubren headers C++20 puros de STL; segun la propia model card, los proyectos CMake con multiples unidades de traduccion y las bibliotecas C++ de terceros quedan fuera de la distribucion evaluada, por lo que el rendimiento fuera de ese dominio no esta caracterizado.
- Sesgo de dominio: el ajuste se realizo sobre 3.200 ejemplos de un corpus sintetico generado por profesores; puede degradar capacidades generales del modelo base fuera de tareas de codigo C++20.
- No hay datos publicados de sesgos sociales, idiomas soportados, comportamiento en conversaciones largas ni riesgo de alucinacion especifico de esta cuantizacion.
- Alucinacion de API: en tareas de C++ las respuestas se pueden verificar de forma determinista con un compilador, pero nada garantiza que el codigo emitido fuera de C++ (explicaciones, configuraciones, scripts de build) sea correcto.
- Cuantizacion: solo se publica Q4_K_M; la perdida de precision frente al adaptador sin cuantizar no esta cuantificada en la model card.
- Licencia: Apache-2.0 declarada para el adaptador y para el corpus de entrenamiento, pero la licencia de uso del modelo base `google/gemma-4-26b-a4b-it` no se detalla en la informacion disponible y debe verificarse antes de un despliegue en produccion.
- Cifras de benchmark de terceros: las filas de `gpt-oss-120b`, DeepSeek-V3.2 y los Qwen provienen del propio autor del ajuste, sin verificacion externa.
- Repositorio recien creado y sin traccion demostrada: 0 descargas y 0 likes en el momento de redactar esta ficha, lo que desaconseja asumir soporte de la comunidad.
- La longitud de contexto no esta documentada, lo que impide dimensionar la cache KV y el coste de atencion en inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismCpp-GGUF
- Adaptador PEFT LoRA del autor: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismCpp
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCpp-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it

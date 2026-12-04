# alphaZimuth/Qwen4-35B-A3B-Uncensored-APEX-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-APEX-GGUF es un conjunto de cuantizaciones GGUF publicadas por alphaZimuth a partir del checkpoint BF16 OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez deriva del modelo original Qwen/Qwen4-35B-A3B de Qwen. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros nominales (55.518.065.792 parametros totales segun el recuento de safetensors) y aproximadamente 3.000 millones de parametros activos por token, segun la nomenclatura A3B. La variante "Uncensored" elimina las capas de rechazo del modelo original.

Esta publicacion no introduce pesos nuevos: es un trabajo de cuantizacion con recetas por tensor (APEX-I) calibradas con imatrix sobre 279.552 tokens, mas un fichero companion opcional para decodificacion especulativa mediante multi-token prediction (MTP) nativo. Se ofrecen cuatro niveles (Quality, Compact, Mini, Nano) entre 23,89 GB y 43,94 GB en disco, todos ejecutables en llama.cpp con soporte de la arquitectura `qwen4exp` y `draft-mtp`.

Su relevancia practica es doble: permite desplegar un MoE de 55.000 millones de parametros en hardware de consumo con offload parcial de expertos a CPU, y anade decodificacion especulativa MTP para acelerar la generacion. El checkpoint base incluye innovaciones como hyper-connections y una tabla de embeddings n-gram por capa (PLE), que las recetas de cuantizacion tratan con precision diferenciada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura `qwen4exp` en llama.cpp), con hyper-connections y tabla PLE por capa |
| Parametros totales | 55.518.065.792 |
| Parametros activos | Aproximadamente 3.000 millones (nomenclatura A3B; cifra exacta no disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada (la verificacion local uso 1.024 tokens) |
| Tipos de cuantizacion | Q6_K, Q8_0, Q5_0, IQ4_XS, Q4_K, Q5_K, Q4_0, IQ3_XXS, IQ3_S, Q3_K, IQ2_XXS, Q2_K (segun nivel APEX-I) |
| Idiomas soportados | No disponibles (el corpus de calibracion incluye prosa multilingue, codigo y conversaciones) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el checkpoint base) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos: de los 55.518 millones de parametros totales, solo alrededor de 3.000 millones se activan por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. La arquitectura `qwen4exp` incorpora ademas hyper-connections y una tabla de embeddings n-gram por capa (PLE), que en estas cuantizaciones recibe tratamiento especifico (Q5_0 en Quality, Q4_0 en el resto de niveles). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

El trabajo de alphaZimuth se centra en la cuantizacion: genero un GGUF BF16 de calibracion en Q4_K_M, calculo una imatrix con 546 bloques de 512 tokens (279.552 tokens en total) compuestos por prosa multilingue, codigo y 137 conversaciones renderizadas con la plantilla de chat de Qwen4, incluyendo tool calls. La calibracion observo 10.234 de los 10.240 expertos enrutados (99,94%); Mini y Nano reservan mayor precision para bloques frontera y bloques con expertos no observados. Los tensores MTP nativos se extraen del mismo snapshot BF16 y se publican como fichero Q8_0 separado de 2,01 GB, compartido por los cuatro niveles.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat de Qwen4.
- Razonamiento y generacion de codigo (el corpus de calibracion incluye codigo y tool calls).
- Soporte de tool calling / function calling, segun la plantilla de chat empleada en la calibracion.
- Decodificacion especulativa mediante MTP nativo con el fichero companion (`--spec-type draft-mtp`).
- Capacidad multilingue: la calibracion incluye prosa multilingue y se verifico una explicacion en chino; el inventario exacto de idiomas no esta disponible.
- Modo "uncensored": el checkpoint base elimina las capas de rechazo del modelo original, lo que amplia el rango de respuestas pero incrementa el riesgo de contenido inapropiado.
- No se documentan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Despliegue local de un MoE de gran tamano: con el nivel Compact (32,48 GB) y offload de 18 capas de expertos a CPU (`-ncmoe 18`), el modelo cabe en una GPU de consumo de gama alta con memoria suficiente, permitiendo inferencia privada sin servicios en la nube.
- Generacion de codigo asistida en estaciones de trabajo: el soporte de tool calling y la plantilla de chat de Qwen4 permiten integrarlo en asistentes de IDE o pipelines de revision que invocan funciones externas.
- Aceleracion de inferencia en produccion: el fichero MTP Q8_0 habilita decodificacion especulativa; en las pruebas del autor se aceptaron 49 de 60 borradores en el prompt de lista de enteros, lo que reduce el numero de pasos de decodificacion.
- Experimentacion con contenido sin filtros: la variante Uncensored es adecuada para investigacion sobre seguridad, red teaming y evaluacion de sesgos, siempre en entornos controlados.
- Prototipado de agentes multi-paso: la ventana de contexto (no documentada) y el soporte de tool calls permiten cadenas de razonamiento con llamadas a herramientas, aunque la verificacion local se limito a 1.024 tokens.
- Despliegue en servidores con llama-server: la configuracion probada (`--lazy-mode on`, `-ngl 99`, `-fa on`) permite servir el modelo con lectura bajo demanda de la tabla PLE, util para equipos con memoria limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo documenta una verificacion local cualitativa con decodificacion especulativa:

| Nivel | Lista de enteros (formato) | Borradores aceptados (lista) | Borradores aceptados (explicacion en chino) |
|---|---|---|---|
| Quality | Pass | 49 / 60 | 89 / 208 |
| Compact | Pass | 49 / 60 | 83 / 225 |
| Mini | Pass | 49 / 60 | 90 / 205 |
| Nano | Pass | 49 / 60 | 88 / 207 |

Pruebas realizadas con thinking desactivado, temperatura 0 y contexto de 1.024 tokens. La explicacion en chino supero la frase unica solicitada y alcanzo el limite de 160 tokens de salida en todos los niveles.

## Requisitos de hardware

- VRAM estimada: aproximadamente el tamano del fichero GGUF mas overhead de contexto y cache KV. Quality 43,94 GB, Compact 32,48 GB, Mini 27,84 GB, Nano 23,89 GB; el fichero MTP anade 2,01 GB.
- GPU probada por el autor: RTX 5090 D v2 en Windows con llama.cpp b12973.
- Offload de expertos a CPU probado: `-ncmoe 30` (Quality), `-ncmoe 18` (Compact y Mini), `-ncmoe 14` (Nano).
- GPU de consumo: Nano y Mini pueden caber en GPUs de 24-32 GB con offload parcial; Compact y Quality requieren 32 GB o mas, o bien offload adicional a RAM.
- Opciones de despliegue: llama.cpp con soporte de `qwen4exp` y `draft-mtp` (probado con `llama-server`). No se documenta compatibilidad con vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles; la decodificacion especulativa MTP mejora la tasa de aceptacion de borradores (49/60 en el caso medido), pero no se publican tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-APEX-GGUF (este) | 55.518.065.792 | ~3.000 millones | No disponible | Apache 2.0 | GGUF |
| Qwen/Qwen4-35B-A3B (original) | 35.000 millones (nominal) | ~3.000 millones | No disponible | No disponible en la informacion | Safetensors |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | No disponible | ~3.000 millones | No disponible | No disponible en la informacion | Safetensors (BF16) |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": la eliminacion de capas de rechazo aumenta el riesgo de generar contenido inapropiado, danino o ilegal; requiere moderacion externa en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de factualidad.
- Contexto: la verificacion local se limito a 1.024 tokens y no se especifica la longitud maxima soportada.
- Idiomas: el inventario exacto no esta disponible; la calidad fuera de los idiomas del corpus de calibracion no esta verificada.
- La cuantizacion agresiva (Nano, IQ2_XXS) puede degradar la calidad frente a Quality; el autor no publica metricas de perplejidad por nivel.
- Requiere una build de llama.cpp que soporte `qwen4exp` y `draft-mtp` (probada b12973); versiones anteriores no cargaran el modelo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Uncensored puede estar sujeto a las condiciones del modelo original de Qwen, no detalladas en la informacion disponible.
- El fichero MTP es opcional; sin el, se pierde la aceleracion por decodificacion especulativa.

## Enlaces

- [alphaZimuth/Qwen4-35B-A3B-Uncensored-APEX-GGUF en Hugging Face](https://huggingface.co/alphaZimuth/Qwen4-35B-A3B-Uncensored-APEX-GGUF)
- [OpenUncensored/Qwen4-35B-A3B-Uncensored](https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored)
- [Revision BF16 fijada del checkpoint base](https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/e347b9c6954e6a2277e6805247cc8497488b2c2a)
- [Qwen/Qwen4-35B-A3B (checkpoint original)](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [llama.cpp release b12973](https://github.com/ggml-org/llama.cpp/releases/tag/b12973)
- [Corpus de calibracion](https://gist.github.com/bartowski1182/e26453c0404e24eb317543ec5360f87a)

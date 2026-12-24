# CATCamp/binaric-qwen2.5-coder-gguf

## Resumen

Binaric Qwen2.5-Coder GGUF (v3) es un paquete de pesos cuantizados en formato GGUF de Qwen2.5-Coder, en variantes de 7B y 14B parametros, afinados mediante SFT sobre programas RVSDG `.sexpr` verificados por compilador del proyecto Binaric. Lo publica el usuario CATCamp en Hugging Face y esta pensado para generar programas en el lenguaje intermedio RVSDG (Regionalized Value-State Dependence Graph) en lugar de lenguajes convencionales como C, Python o Rust.

El modelo resuelve un problema muy concreto: que un LLM local produzca representaciones IR validas sintacticamente y verificables semanticamente. Para ello se entrega junto a una gramatica GBNF de `llama.cpp` (`binaric.gbnf`) que restringe la decodificacion al formato `.sexpr`, dos Modelfiles de Ollama y el dataset de SFT `CATCamp/binaric-rvsdg-sft-v3`. La relevancia practica esta en que la inferencia puede ejecutarse completamente offline en una GPU de consumo (12 GB) con calidad cercana al modelo en `bf16`.

La ficha se refiere al export GGUF de 14B (14.770.033.664 parametros segun los metadatos del Hub), aunque el repositorio agrupa tambien los ficheros del 7B. La licencia es Apache 2.0, heredada de los modelos base Qwen2.5-Coder Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen2.5-Coder Instruct); no es MoE |
| Parametros totales | 14.770.033.664 (14B); variante 7B tambien incluida en el repo |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4096 tokens en la configuracion de referencia (`-c 4096`); la ventana nativa de Qwen2.5-Coder no se documenta en la ficha del autor |
| Tipos de cuantizacion | Q4_K_M (7B y 14B), Q8_0 (7B); tambien disponibles pesos `bf16` del modelo fuente |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama), mas adaptadores LoRA separados en el repo hermano |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-Coder Instruct sin modificaciones estructurales: un transformer denso con atencion causal, adaptado mediante ajuste supervisado (SFT) sobre el dataset `CATCamp/binaric-rvsdg-sft-v3`, compuesto por programas RVSDG `.sexpr` verificados por el compilador Binaric. Se publican dos tamanos, 7B y 14B, con adaptadores LoRA independientes para cada uno. No se documenta en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de RLHF o DPO.

La innovacion tecnica relevante no esta en la arquitectura del modelo sino en el pipeline de inferencia: se distribuye una gramatica GBNF (`binaric.gbnf`) que obliga al decodificador a emitir programas validos en formato `.sexpr` (aceptando tanto la expresion desnuda como bloques cercados con el literal de bloque `sexpr`), lo que reduce drasticamente los errores de sintaxis. El flujo recomendado incluye ademas una "tarjeta de referencia compacta" (`binaric skill --compact`) como mensaje de sistema y hasta dos reintentos de reparacion ante errores del compilador (`binaric check`), una estrategia de self-repair iterativa con verificacion externa.

## Capacidades

- Generacion de codigo en el lenguaje intermedio RVSDG expresado como S-expressions, orientada a compilacion y verificacion automatica.
- Cumplimiento estricto de gramatica via GBNF en `llama.cpp` (decodificacion restringida), tanto por peticion en `llama-server` como global con `llama-cli --grammar-file`.
- Razonamiento multi-paso acotado: el flujo `+card, r2` incluye hasta dos reintentos guiados por los errores reportados por `binaric check`.
- Capacidad de usar una tarjeta de referencia compacta (`binaric skill --compact --effects <csv>`) en el mensaje de sistema para fijar el vocabulario de efectos disponible.
- Conversacional: el pipeline del modelo es `text-generation` con tag `conversational` y esquema compatible con endpoints OpenAI (`/v1/chat/completions`).
- Multilingueidad: no disponible (no se documentan idiomas naturales soportados; el dominio de entrenamiento es SFT sobre IR).
- Capacidades multimodales, de audio, vision o tool calling: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion offline de IR para compiladores: el modelo produce programas RVSDG `.sexpr` que se pueden pasar directamente a `binaric check` y a las pruebas funcionales, lo que permite integrarlo como generador de candidatos en un pipeline de sintesis o superoptimizacion.
- Superoptimizacion y reescritura de expresiones: dada una region RVSDG concreta y una tarjeta de efectos, el modelo propone variantes equivalentes en formato `.sexpr` que luego se validan funcionalmente con el arnes de pruebas, usando el modo `r2` para corregir dos veces los fallos de compilacion.
- Asistente de desarrollo de compiladores: con un contexto de 4096 tokens y la gramatica GBNF, el modelo puede servir como copiloto local para escribir transformaciones sobre IR sin depender de un servicio en la nube.
- Entorno aislado y sin conectividad: al distribuirse como GGUF con Ollama Modelfiles, el modelo cabe en una RTX 3060 de 12 GB y permite generar `.sexpr` en maquinas sin acceso a Internet, escenario comun en laboratorios de compiladores o entornos de investigacion con datos sensibles.
- Evaluacion y sintesis de conjuntos de prueba para IR: el modelo puede generar programas `.sexpr` de forma masiva que despues se compilan y ejecutan para auditar la propia implementacion de Binaric, con coste de generacion de 2,4 a 4,7 segundos por muestra segun cuantizacion.
- Integracion en pipelines de servidor compatibles con OpenAI: `llama-server` expone `/v1/chat/completions`, de modo que un cliente existente puede sustituir un endpoint remoto por este modelo local fijando `"temperature": 0` y pasando la gramatica por peticion.
- Reproducibilidad de investigacion: los pesos Q4_K_M de 14B con GBNF alcanzan 24/25 en compilacion a primer intento sobre 25 tareas reservadas, lo que permite fijar resultados de partida reproducibles en un solo GPU de gama media.

## Benchmarks y rendimiento

Evaluacion del autor sobre 25 tareas reservadas (0 leakage) con la tarjeta compacta (`+card`) y hasta dos reintentos ante error de compilador (`r2`); rendimiento local medido en una RTX 3060 de 12 GB con `llama-server -ngl 99 -c 4096`.

| Modelo | Modo / Runtime | Tamano | Chk 1er intento | Chk final | Prueba funcional | Att media | Caracteres medios | Latencia |
|---|---|---|---|---|---|---|---|---|
| 7B Base | `+card, r2` (`bf16`) | — | 3/25 (12%) | 5/25 (20%) | 4/25 (16%) | 2,68 | 371 | — |
| 7B v3 | `+card, r2` (`bf16`) | 15 GB | 22/25 (88%) | 24/25 (96%) | 22/25 (88%) | 1,16 | 264 | — |
| 7B v3 `Q4_K_M` | `+card, r2` (RTX 3060) | 4,4 GB | 22/25 (88%) | 24/25 (96%) | 21/25 (84%) | 1,16 | 262 | 2,37 s |
| 7B v3 `Q4_K_M` + GBNF | `+card, r2` (RTX 3060) | 4,4 GB | 22/25 (88%) | 23/25 (92%) | 20/25 (80%) | 1,20 | 301 | 3,21 s |
| 7B v3 `Q8_0` | `+card, r2` (RTX 3060) | 7,6 GB | 21/25 (84%) | 23/25 (92%) | 22/25 (88%) | 1,24 | 278 | 4,15 s |
| 7B v3 `Q8_0` + GBNF | `+card, r2` (RTX 3060) | 7,6 GB | 21/25 (84%) | 24/25 (96%) | 22/25 (88%) | 1,24 | 278 | 4,41 s |
| 14B Base | `+card, r2` (`bf16`) | — | 6/25 (24%) | 7/25 (28%) | 7/25 (28%) | 2,52 | 378 | — |
| 14B v3 | `+card, 1-shot` (`bf16`) | 28 GB | 23/25 (92%) | 23/25 (92%) | 22/25 (88%) | 1,00 | 258 | — |
| 14B v3 | `+card, r2` (`bf16`) | 28 GB | 23/25 (92%) | 24/25 (96%) | 23/25 (92%) | 1,12 | 257 | — |
| 14B v3 `Q4_K_M` | `+card, r2` (RTX 3060) | 8,4 GB | 23/25 (92%) | 23/25 (92%) | 21/25 (84%) | 1,16 | 263 | 4,70 s |
| 14B v3 `Q4_K_M` + GBNF | `+card, r2` (RTX 3060) | 8,4 GB | 24/25 (96%) | 24/25 (96%) | 22/25 (88%) | 1,08 | 263 | 4,11 s |

Observaciones directas de la tabla: la cuantizacion Q4_K_M del 14B conserva la tasa de compilacion final (24/25) frente a `bf16`; la gramatica GBNF sobre 14B Q4_K_M sube la tasa a primer intento de 23/25 a 24/25 y reduce la latencia medida de 4,70 s a 4,11 s en esa configuracion. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada: alrededor de 9-10 GB para inferencia del 14B en Q4_K_M con contexto de 4096 (fichero de 8,4 GB mas cache KV); alrededor de 7,6 GB para el 7B Q8_0 y 4,4 GB para el 7B Q4_K_M.
- GPU recomendadas: el autor valida en una unica RTX 3060 de 12 GB con `-ngl 99 -c 4096`. Cualquier GPU con 12 GB o mas (RTX 3060/4070/3080 Ti, RTX 4090, A100, H100) es suficiente; para `bf16` del 14B se necesitan en torno a 28 GB (A100 40 GB, H100, o dos GPU de 24 GB).
- Cabe en GPU de consumo: si, tanto el 7B (Q4_K_M o Q8_0) como el 14B Q4_K_M caben en 12 GB.
- Opciones de despliegue: `llama.cpp` (`llama-server` y `llama-cli` con `--grammar-file`), Ollama mediante los Modelfiles incluidos (`Modelfile.14b-q4`, `Modelfile.7b-q8`). No se documenta soporte en vLLM o TGI.
- Latencia y throughput: 2,37 s de media por tarea para 7B Q4_K_M, 3,21 s con GBNF; 4,70 s para 14B Q4_K_M y 4,11 s con GBNF; 4,15-4,41 s para 7B Q8_0. El throughput en tokens por segundo no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Binaric Qwen2.5-Coder 14B v3 Q4_K_M + GBNF | 14,77B | 4096 en la config del autor | 24/25 compilacion primer intento, 22/25 funcional | Apache 2.0 | GGUF y LoRA en Hugging Face |
| Binaric Qwen2.5-Coder 7B v3 Q8_0 + GBNF | 7B aprox. | 4096 en la config del autor | 24/25 final, 22/25 funcional | Apache 2.0 | GGUF y LoRA en Hugging Face |
| Qwen2.5-Coder 14B Instruct (base) evaluado como 14B Base | 14,77B | ventana nativa no documentada aqui | 7/25 compilacion final, 7/25 funcional | Apache 2.0 | Pesos completos en el Hub de Qwen |
| Qwen2.5-Coder 7B Instruct (base) evaluado como 7B Base | 7B aprox. | ventana nativa no documentada aqui | 5/25 compilacion final, 4/25 funcional | Apache 2.0 | Pesos completos en el Hub de Qwen |

La comparativa se limita a las variantes base que el propio autor reporta, porque no se dispone de informacion sobre otros modelos afinados para generacion de IR RVSDG. La diferencia de partida es marcada: de 5/25 a 24/25 en compilacion final para el 7B y de 7/25 a 24/25 para el 14B.

## Limitaciones y advertencias

- Riesgo de alucinacion sintactica y semantica: el modelo genera programas IR plausibles pero no necesariamente equivalentes; la verificacion con `binaric check` y las pruebas funcionales es obligatoria antes de usar cualquier salida.
- Dependencia del andamiaje: los resultados reportados asumen la tarjeta compacta (`binaric skill --compact`) como mensaje de sistema y hasta dos reintentos de correccion. Sin ese prompt y sin reintentos, la tasa de exito esperada es inferior.
- Contexto efectivo limitado a 4096 tokens en las mediciones publicadas; no hay datos sobre rendimiento con ventanas mayores.
- Idioma: no se documentan idiomas naturales soportados; el ajuste se ha hecho sobre datos SFT del dominio IR, con posibles efectos de degradacion en conversacion general.
- Licencia Apache 2.0, compatible con uso comercial, pero hereda cualquier condicion de los modelos base Qwen2.5-Coder Instruct.
- Repositorio mezcla tamanos (7B y 14B) y los metadatos del Hub declaran 14.770.033.664 parametros de pesos completos; conviene verificar el fichero descargado antes de desplegar.
- Traccion nula en el Hub en la fecha de creacion (0 descargas, 0 likes), lo que implica ausencia de validacion independiente por terceros.
- Los resultados de benchmark son 25 tareas reservadas del propio autor, con un unico conjunto de pruebas y una unica GPU (RTX 3060); no hay evaluacion externa ni resultados estandar.
- El campo de idiomas aparece como no disponible y la model card no detalla el contenido exacto del dataset de SFT, por lo que no se puede auditar la cobertura de dominios de efectos ni de construcciones RVSDG.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CATCamp/binaric-qwen2.5-coder-gguf
- Dataset de SFT: https://huggingface.co/datasets/CATCamp/binaric-rvsdg-sft-v3
- Adaptadores LoRA 14B: https://huggingface.co/CATCamp/binaric-qwen2.5-coder-14b-v3-lora
- Adaptadores LoRA 7B: https://huggingface.co/CATCamp/binaric-qwen2.5-coder-7b-v3-lora
- Repositorio del compilador Binaric: https://github.com/lpreimesberger/Binaric
- Directorio de la libreria canonica: https://thatcatcamp.github.io/binaric-directory/

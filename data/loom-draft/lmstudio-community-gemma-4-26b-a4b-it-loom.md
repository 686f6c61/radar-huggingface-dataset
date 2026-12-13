# loom-draft/lmstudio-community-gemma-4-26B-A4B-it-loom

## Resumen

Este repositorio no contiene un modelo de lenguaje en sentido estricto, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el autor `loom-draft` para servir el checkpoint GGUF sin modificar `lmstudio-community/gemma-4-26B-A4B-it-GGUF`, concretamente el fichero `gemma-4-26B-A4B-it-Q4_K_M.gguf`. El paquete esta orientado a dos aceleradores AMD concretos: la APU Ryzen AI Max+ 395 «Strix Halo» (gfx1151) y la GPU Radeon AI PRO R9700 (gfx1201, 32 GB), y se genera con el flujo de trabajo `loom-skills` del ecosistema Loom.

El modelo subyacente es Gemma 4 26B A4B en variante instruct, una arquitectura de mezcla de expertos con 26 mil millones de parametros totales y aproximadamente 4 mil millones activos por token, con una ventana de contexto nativa de 262.144 tokens segun la propia model card del paquete. La aportacion de este repositorio es el empaquetado y la configuracion de servicio: incluye presets de memoria, soporte de decodificacion especulativa mediante el draft DFlash y mediciones de rendimiento frente a llama.cpp en las dos GPU AMD mencionadas.

Es relevante ahora porque documenta una via de ejecucion de un MoE de 26B en hardware AMD de consumo y de estacion de trabajo, con mejoras medidas de entre el 59 % y el 98 % en decodificacion y prefill respecto a llama.cpp ROCm, y porque ejemplifica el formato de distribucion Loom como alternativa a los runners convencionales. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un tamano de 0,0 GB, lo que sugiere que los pesos no estan alojados aqui sino referenciados desde el repositorio base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mezcla de expertos (MoE) transformer, segun la nomenclatura A4B del modelo base; detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 26B (segun el identificador del modelo base) |
| Parametros activos | aproximadamente 4B por token (segun el sufijo A4B) |
| Longitud de contexto | 262.144 tokens nativos; el preset para R9700 sirve hasta 26.624 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unico fichero GGUF referenciado); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT (para el paquete Loom); licencia del modelo base no disponible en la informacion proporcionada |
| Formato de pesos | GGUF (Q4_K_M), empaquetado como paquete Loom con programas `.loom` y `model.json` |

## Arquitectura y entrenamiento

El paquete no define una arquitectura propia: envuelve el checkpoint GGUF `gemma-4-26B-A4B-it-Q4_K_M.gguf` publicado por `lmstudio-community`, derivado a su vez del modelo Gemma 4 26B A4B instruct de Google. Por el identificador, se trata de un transformer con mezcla de expertos de 26B parametros totales y unos 4B activos por token, lo que permite servir el modelo con un coste computacional por token proximo al de un modelo denso de 4B. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica del repositorio esta en la capa de servicio. El paquete incorpora decodificacion especulativa con un modelo draft DFlash (`Anbeeld/gemma-4-26B-A4B-it-DFlash-GGUF`, fichero `gemma4-26b-a4b-it-dflash-Q4_K_M.gguf`) con profundidad de borrador 1 en Loom, y una tasa de tokens aceptados del 62 %. Ademas, el preset fija el pool de memoria por adelantado (`--pool_backing=fixed`), precarga los pesos en host (`--parameter_mode=preload`) y usa espera activa en las finalizaciones de GPU (`completion_spin_ns=4294967295`), parametros que condicionan las cifras de rendimiento publicadas.

## Capacidades

- Generacion de texto conversacional en formato chat mediante una API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento opcional controlable con `chat_template_kwargs.enable_thinking`; en los ejemplos de la model card aparece desactivado.
- Procesamiento de prompts largos: el preset para R9700 admite hasta 26.624 tokens por peticion sobre una ventana nativa de 262.144.
- Decodificacion especulativa integrada con draft DFlash, con un 62 % de tokens aceptados en las pruebas publicadas.
- Servicio multipeticion: las mediciones incluyen un escenario de 4 flujos paralelos con decodificacion agregada.
- Capacidades de tool calling, agentes, vision, audio y multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio local de chat sobre Strix Halo: el paquete se instala con `pipx install "hrx-loom[hf]==0.2.0"` y se sirve con `loom-serve`, ofreciendo una API compatible con OpenAI en `127.0.0.1:8080` para integrarse en clientes existentes sin cambios de codigo.
- Procesamiento de documentos largos en R9700: con hasta 26.624 tokens por peticion y un prefill de 1.569 tok/s en prompts de 32k, es adecuado para resumir o extraer informacion de contratos, informes o expedientes que no caben en modelos de contexto corto.
- Asistentes de codigo en estacion de trabajo AMD: un MoE de 26B con 4B activos y 50 tok/s de decodificacion a 32k de contexto permite autocompletado y explicacion de codigo en local, sin depender de APIs externas.
- Despliegue en laboratorio o docencia: el formato Loom con presets fijos simplifica reproducir un entorno de inferencia identico entre maquinas con la misma GPU, util para practicas y experimentos comparativos.
- Evaluacion comparativa de motores de inferencia: las tablas de rendimiento frente a llama.cpp ROCm y Vulkan sirven como referencia para decidir el motor en hardware AMD gfx1151 o gfx1201.
- Generacion aumentada por recuperacion (RAG): la ventana nativa de 262.144 tokens y el throughput de prefill de 2.046 tok/s en documentos de 1k permiten inyectar varios fragmentos recuperados por consulta con latencia contenida.
- Atencion al cliente automatizada multi-turno: la decodificacion sostenida de 50 tok/s a 32k de contexto hace viable mantener historiales largos de conversacion en un servicio local.

## Benchmarks y rendimiento

Rendimiento del paquete Loom frente a llama.cpp, medido en Strix Halo (gfx1151) con el mismo GGUF y los mismos prompts. Medianas de 3 sesiones (6 en el caso de 4 flujos):

| Metrica | llama.cpp ROCm | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline | llama.cpp Vulkan |
|---|---|---|---|---|---|---|
| Decodificacion tok/s, prompt corto | 34,2 | 67,6 | +98 % | 95,8 | 71 % | 21,7 |
| Decodificacion tok/s, contexto 2k | 32,7 | 53,9 | +65 % | 83,0 | 65 % | 20,4 |
| Decodificacion tok/s, contexto 32k | 25,8 | 50,0 | +94 % | 62,4 | 80 % | 19,5 |
| Prefill tok/s, documento 1k | 1231,8 | 2046,4 | +66 % | 9141,6 | 22 % | 971,0 |
| Prefill tok/s, documento 2k | 1305,0 | 2106,8 | +61 % | 8752,8 | 24 % | 1071,3 |
| Prefill tok/s, documento 8k | 1278,4 | 2037,4 | +59 % | 8146,9 | 25 % | 1075,5 |
| Prefill tok/s, documento 16k | 1143,5 | 1865,5 | +63 % | 7470,8 | 25 % | 978,7 |
| Prefill tok/s, documento 32k | 917,0 | 1569,2 | +71 % | 6407,4 | 24 % | 810,1 |
| 4 flujos, decodificacion agregada tok/s | 133,5 | 159,0 | +19 % | 275,5 | 58 % | 126,9 |
| Decodificacion especulativa, tokens aceptados | no aplica | 62 % | no aplica | no aplica | no aplica | no aplica |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- GPU objetivo: AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB de VRAM).
- VRAM estimada para inferencia: no disponible de forma explicita; en la R9700 de 32 GB el preset dimensiona el pool de memoria para servir hasta 26.624 tokens por peticion.
- GPU de consumo: el paquete esta pensado para hardware AMD integrado o de estacion de trabajo; no se documenta soporte para GPUs NVIDIA ni para modelos consumer de gama media.
- Despliegue: exclusivamente mediante `hrx-loom[hf]==0.2.0` (`loom-fetch` y `loom-serve`); no se mencionan vLLM, llama.cpp, Ollama ni TGI como opciones de servicio de este paquete, aunque llama.cpp se usa como referencia comparativa.
- Latencia y throughput: en Strix Halo, 67,6 tok/s de decodificacion con prompt corto, 50,0 tok/s a 32k de contexto y prefill de 1.569 a 2.107 tok/s segun el tamano del documento; con 4 flujos paralelos, 159,0 tok/s agregados.
- Decodificacion especulativa: requiere el draft DFlash Q4_K_M adicional; la tasa de aceptacion medida es del 62 %.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-26B-A4B-it (paquete Loom) | 26B totales, ~4B activos | 262.144 nativos; 26.624 por peticion en R9700 | 67,6 tok/s decodificacion y 2.046 tok/s prefill en Strix Halo (Loom) | MIT para el paquete; base no disponible | Hugging Face (0 descargas) |
| gemma-4-26B-A4B-it servido con llama.cpp ROCm b1374 | 26B totales, ~4B activos | segun configuracion del servidor | 34,2 tok/s decodificacion y 1.231 tok/s prefill en Strix Halo | no disponible | llama.cpp |
| gemma-4-26B-A4B-it servido con llama.cpp Vulkan b12211 | 26B totales, ~4B activos | segun configuracion del servidor | 21,7 tok/s decodificacion y 971 tok/s prefill en Strix Halo | no disponible | llama.cpp |
| Otros modelos comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene los pesos: el tamano es de 0,0 GB y el paquete referencia el GGUF del repositorio base `lmstudio-community/gemma-4-26B-A4B-it-GGUF`; sin ese checkpoint el paquete no es funcional.
- Dependencia de hardware muy concreta: solo se documentan Strix Halo (gfx1151) y Radeon AI PRO R9700 (gfx1201); no hay garantia de funcionamiento en otras GPU AMD ni en NVIDIA.
- Las cifras de rendimiento se midieron con ajustes especificos (espera activa con `completion_spin_ns=4294967295`, pool fijo y precarga) y contra una unica build de llama.cpp medida en una fecha distinta; no son comparaciones con barrido de ajustes en ninguno de los dos motores.
- La ventana efectiva en R9700 queda limitada a 26.624 tokens por peticion frente a los 262.144 nativos, por el dimensionado del pool de memoria del preset.
- El modo de razonamiento esta desactivado en los ejemplos de la model card; su comportamiento y calidad no estan documentados.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones del modelo base; deben consultarse en la model card de `lmstudio-community/gemma-4-26B-A4B-it-GGUF`.
- La licencia MIT declarada corresponde al paquete Loom; la licencia del checkpoint base no se indica en la informacion proporcionada y debe verificarse antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes, por lo que no cuenta con validacion de la comunidad.
- Los resultados de busqueda web obtenidos corresponden a servicios no relacionados (grabador de pantalla Loom y una marca de ropa), por lo que no aportan informacion adicional sobre este modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-gemma-4-26B-A4B-it-loom
- Modelo base GGUF: https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-GGUF
- Modelo draft DFlash: https://huggingface.co/Anbeeld/gemma-4-26B-A4B-it-DFlash-GGUF
- Repositorio del sistema Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Medicion de llama.cpp (DevLab Dispatch run 43376548212): https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300361
- Medicion de Loom (DevLab Dispatch run 44088689861): https://github.com/loom-fun/loom-skills/actions/runs/44088689861/job/134057909497

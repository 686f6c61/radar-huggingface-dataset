# loom-draft/mradermacher-Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated-loom

## Resumen

`loom-draft/mradermacher-Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated-loom` es un paquete de ejecucion para la plataforma Loom (runtime de inferencia sobre ROCm/hrx-system orientado a GPUs AMD) que empaqueta el checkpoint GGUF `Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated.Q4_K_M.gguf`, derivado a su vez de Qwen3-30B-A3B-Instruct-2507 y modificado por mradermacher y huihui-ai mediante una tecnica de "abliteration" que elimina los mecanismos de rechazo del modelo base. El paquete ha sido generado con la herramienta `loom-port` (compilacion `2f95d7bbcc`) sin intervencion de un LLM en el bucle de generacion.

El modelo subyacente es un transformer de tipo Mixture-of-Experts (MoE) con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que lo hace especialmente adecuado para inferencia en hardware con memoria unificada como el AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), con una ventana de contexto configurada de 40.960 tokens por peticion y un maximo de 4.096 tokens de salida.

Su relevancia es acotada: se trata de un borrador de runtime (la propia model card advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas) y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta. Es interesante como ejemplo de empaquetado nativo de pesos GGUF para GPUs AMD via Loom, no como un modelo nuevo con mejoras de capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun el modelo base Qwen3-30B-A3B-Instruct-2507 |
| Parametros totales | 30.000 millones (30B) |
| Parametros activos | aproximadamente 3.000 millones (3B) por token |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete Loom usa pesos generados (`weights.loom`) a partir de ese GGUF |
| Idiomas soportados | no disponibles en la ficha del paquete; el modelo base Qwen3 soporta multiples idiomas |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; el paquete distribuye programas `.loom`, `weights.loom`, `model.json`, `tokenizer.json`, `llm_config.json` e `info.json` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-30B-A3B-Instruct-2507, un transformer MoE de 30B parametros totales con unos 3B activos por token, disenado para reducir el coste computacional de la inferencia manteniendo la capacidad de un modelo denso de mayor tamano. Sobre esa base, huihui-ai y mradermacher aplicaron una tecnica de abliteration que modifica los pesos para suprimir la tendencia del modelo a rechazar peticiones, y mradermacher publico el resultado en formato GGUF cuantizado (Q4_K_M entre otras variantes). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

El paquete Loom no reentrena ni modifica el checkpoint: genera programas `.loom` (kernels y grafo de ejecucion) a partir del GGUF original mediante `loom-port`, una herramienta de generacion de codigo para el runtime ROCm/hrx-system. La model card indica que la generacion se hizo sin un LLM en el bucle y que el paquete esta construido contra una revision concreta de hrx-system (`4804a0259e`) con backports de runtime, lo que implica que las versiones estables publicadas de hrx-loom y Lemonade no pueden servirlo todavia. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa (marcada como "not applicable") ni atencion lineal.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento y modo "thinking": la model card del paquete lo marca como "not determined"; el modelo base Qwen3-Instruct-2507 soporta etiquetas think, pero no hay evidencia registrada en el paquete Loom.
- Tool calling / function calling: marcado como "not determined" en la tabla de caracteristicas del paquete.
- Capacidades multilingues: no documentadas en el paquete; el modelo base Qwen3 es multilingue.
- Vision y audio: no aplicables (el modelo es solo texto).
- Concurrencia: 1 peticion concurrente.
- Maximo de tokens de salida: 4.096 (preset `max_tokens`).
- Muestreo (temperature, top_k, seed): marcado como "not determined".
- Decodificacion especulativa: no aplicable.

## Casos de uso

- Inferencia local en AMD Strix Halo (Ryzen AI Max+ 395): el paquete esta disenado especificamente para gfx1151 con memoria unificada, de modo que un MoE de 30B en Q4_K_M (unos 18-19 GB de pesos) puede cargarse en la memoria compartida del APU sin GPU dedicada. Es el caso de uso principal declarado en la model card.
- Experimentacion con runtimes ROCm alternativos: desarrolladores que quieran evaluar el stack Loom frente a llama.cpp en hardware AMD pueden usar este paquete como banco de pruebas, aunque las mediciones de rendimiento aun no se han re-medido.
- Servicio de chat local via API OpenAI: con `loom-serve` o `lemonade pull`, se puede levantar un endpoint `/v1/chat/completions` en `127.0.0.1:8080` para integrarlo en aplicaciones locales que hablen el protocolo OpenAI.
- Prototipado de asistentes sin filtros de contenido: al tratarse de un modelo abliterated, puede usarse en investigacion sobre seguridad, red-teaming o generacion de contenido que los modelos alineados rechazan, siempre dentro del marco legal y etico aplicable.
- Evaluacion de pipelines de cuantizacion GGUF: el paquete permite comparar la salida del GGUF Q4_K_M ejecutado en Loom frente a la referencia de llama.cpp mediante las puertas de correccion (`golden`, `compare`, `kl`), aunque en esta version no hay resultados registrados.
- Docencia y formacion en inferencia MoE: el modelo ilustra el comportamiento de un MoE 30B/3B activos y las diferencias entre backends de inferencia en un entorno controlado de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento en Strix Halo (gfx1151) "not yet re-measured" y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni latencias o throughput medidos para este paquete.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint Q4_K_M de un MoE de 30B ocupa aproximadamente 18-19 GB de pesos; con contexto de 40.960 tokens y overhead de runtime, se recomienda al menos 24 GB de memoria accesible.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con memoria unificada; es el hardware para el que se genera el paquete.
- GPU dedicadas: no se documenta compatibilidad con A100, H100 ni RTX 4090 en la informacion disponible; el runtime Loom es especifico de ROCm/AMD.
- Consumer GPU: no hay evidencia de que quepa en GPUs de consumo con menos de 24 GB; el modelo base en Q4_K_M no cabria en una RTX 4090 de 24 GB junto con contexto largo sin offloading.
- Opciones de despliegue: `lemonade pull loom-draft/mradermacher-Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated-loom`, o `loom-serve` compilado desde el commit `2f95d7bbcc` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`. Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia.
- Latencia y throughput: no disponibles; no se han re-medido en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este paquete (Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated, Loom Q4_K_M) | 30B totales / 3B activos | 40.960 tokens | MIT | Paquete Loom, runtime en borrador | Sin mediciones de rendimiento registradas |
| Qwen3-30B-A3B-Instruct-2507 (original) | 30B totales / 3B activos | 256K tokens (segun ficha del modelo base, no verificado en esta consulta) | Apache 2.0 (modelo base) | GGUF y safetensors ampliamente disponibles | Modelo alineado, sin abliteration |
| mradermacher/Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated-GGUF | 30B totales / 3B activos | dependiente del runtime | MIT | GGUF en Hugging Face | Checkpoint de origen del paquete Loom, ejecutable con llama.cpp |
| Qwen2.5-32B-Instruct | 32B densos | 128K tokens | Apache 2.0 | Amplia | Alternativa densa de tamano similar, mayor coste de inferencia al no ser MoE |

## Limitaciones y advertencias

- Modelo abliterated: la supresion de los mecanismos de rechazo implica que el modelo puede generar contenido que los modelos alineados bloquean; no es adecuado para despliegues de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: no hay evaluaciones registradas en el paquete que cuantifiquen la tasa de alucinacion; el modelo base Qwen3-30B-A3B es propenso a alucinar en tareas factuales sin herramientas de busqueda.
- Runtime en borrador: la model card advierte de que el paquete se genero contra una revision no publicada de hrx-system y que las versiones estables de hrx-loom 0.3.0 y Lemonade no pueden servirlo; es necesario compilar `loom-serve` desde el commit indicado.
- Sin puertas de correccion verificadas: todas las puertas de calidad (`golden`, `compare`, `kl`, `agent`, etc.) aparecen como "not yet re-measured", por lo que no hay evidencia de que la salida coincida con la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion concurrente y maximo de 4.096 tokens de salida, lo que restringe su uso en servicios de alta carga.
- Tool calling y modo thinking sin determinar: no se puede asumir soporte de function calling ni de razonamiento extendido en este paquete.
- Idiomas no documentados en la ficha del paquete; el rendimiento en castellano no esta verificado.
- Licencia MIT del paquete, pero el modelo base Qwen3 tiene su propia licencia (Apache 2.0 segun la ficha publica de Qwen, no verificada aqui); conviene revisar ambas antes de uso comercial.
- Repositorio con 0 descargas y 0 likes y tamano de 0.0 GB en la ficha: puede tratarse de un paquete incompleto o de un borrador sin pesos subidos, lo que impediria su uso real.
- La busqueda web no devolvio informacion relevante sobre este modelo (los resultados corresponden a la aplicacion de grabacion de pantalla Loom y a una marca de ropa homonima).

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated-loom
- Checkpoint GGUF de origen: https://huggingface.co/mradermacher/Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/2f95d7bbcc8e5c508c38e3cda603508d387caba8
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/

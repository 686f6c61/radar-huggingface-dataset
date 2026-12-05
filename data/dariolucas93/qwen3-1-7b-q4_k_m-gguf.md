# dariolucas93/Qwen3-1.7B-Q4_K_M-GGUF

## Resumen

`dariolucas93/Qwen3-1.7B-Q4_K_M-GGUF` es una cuantizacion en formato GGUF (tipo Q4_K_M) del modelo base Qwen/Qwen3-1.7B, publicada por el usuario dariolucas93. No se trata de un modelo entrenado desde cero, sino de una conversion de pesos generada con el espacio GGUF-my-repo de llama.cpp para facilitar la inferencia local en CPU y GPU de gama baja. El modelo hereda la arquitectura y las capacidades del Qwen3-1.7B original de Alibaba, con 2.031.739.904 parametros totales y licencia Apache 2.0.

El interes practico de esta publicacion reside en su reducido tamano (fichero de 1,28 GB) y en las pruebas empiricas documentadas por el autor en hardware modesto: un Dell Latitude 5591 con Core i7-8850H, 16 GB de RAM y una GeForce MX130 de 2 GB. Con Ollama, el modelo alcanza una velocidad mediana de 13,62 tokens/s y un uso de memoria de 2,0 GB, repartiendo la carga entre CPU (65 %) y GPU (35 %). Es, por tanto, una opcion realista para prototipos de asistentes conversacionales en espanol sobre equipos sin GPU dedicada de altas prestaciones.

La model card declara el espanol como idioma principal y documenta un caso de uso concreto: un asistente de atencion al cliente ficticio ("RiegoBot") para una empresa de kits de riego. Las pruebas comparativas con la version Q8_0 del mismo autor muestran que la cuantizacion Q4_K_M es casi tres veces mas rapida pero pierde precision en tareas de conocimiento general y calculo, lo que condiciona su idoneidad segun el caso de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; en las pruebas se uso `num_ctx 4096` |
| Tipos de cuantizacion | Q4_K_M (este repo); existe Q8_0 del mismo autor |
| Idiomas soportados | Espanol (declarado en la model card); resto no disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3-1.7B) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Esta publicacion no entrena un modelo nuevo: es una conversion de los pesos de Qwen/Qwen3-1.7B al formato GGUF mediante el espacio GGUF-my-repo de ggml-org, que ejecuta el pipeline de cuantizacion de llama.cpp. La arquitectura subyacente es la del Qwen3-1.7B original (transformer decoder-only, con modo de razonamiento activable mediante etiquetas think), pero la model card de esta cuantizacion no aporta detalles sobre numero de tokens de entrenamiento, composicion del dataset ni fases de RLHF o DPO. Esos datos habria que consultarlos en la model card del modelo base.

La innovacion tecnica relevante aqui es la propia cuantizacion Q4_K_M, que reduce los pesos a aproximadamente 4 bits por parametro con una mezcla de cuantizacion K-quant, logrando un fichero de 1,28 GB frente a los 2,17 GB de la version Q8_0. El autor documenta que el modelo soporta el modo de razonamiento desactivable mediante la directiva `/no_think`, lo que permite obtener respuestas directas sin la sobrecarga de tokens de razonamiento.

## Capacidades

- Generacion de texto conversacional en espanol, orientada a asistentes de atencion al cliente.
- Traduccion, resumen y programacion basica, segun las pruebas del autor.
- Reconocimiento de limites de conocimiento: el modelo admite no saber datos futuros (por ejemplo, quien gano el Mundial de 2030).
- Modo de razonamiento activable o desactivable mediante etiquetas think y la directiva `/no_think`.
- Generacion de JSON bajo peticion, aunque en las pruebas lo envuelve en un bloque de codigo Markdown.
- Soporte de conversaciones multi-turno con contexto configurable (probado con `num_ctx 4096`).
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada en espanol: el autor valida un asistente ("RiegoBot") con `temperature 0.2` y contexto de 4096 tokens, adecuado para conversaciones multi-turno sobre productos concretos en equipos sin GPU potente.
- Prototipado en portatiles de gama media: con 2,0 GB de memoria en uso y 13,62 tokens/s en un i7-8850H con MX130, permite iterar sobre prompts y flujos conversacionales sin infraestructura dedicada.
- Generacion de respuestas de soporte tecnico con plantilla de sistema: el `Modelfile` de ejemplo demuestra como fijar tono, idioma y politica de "no inventar datos" mediante el mensaje de sistema.
- Traduccion y resumen de textos breves: el autor confirma que ambas tareas funcionan tanto en Q4_K_M como en Q8_0, util para procesamiento por lotes en local.
- Asistencia de programacion basica: la model card indica que el modelo "programa", aunque sin detallar lenguajes ni calidad; sirve para snippets y no para pipelines de produccion criticos.
- Despliegue en entornos con restricciones de red o privacidad: al ejecutarse con Ollama o llama.cpp en local y con licencia Apache 2.0, encaja en escenarios donde los datos no pueden salir del equipo.
- Educacion y demos: el propio autor lo publica como tarea de un ciclo formativo (2º DAM), lo que lo hace util para ensenar cuantizacion e inferencia local.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K). El autor aporta, en cambio, mediciones empiricas comparativas entre Q4_K_M y Q8_0 en su equipo de prueba:

| Metrica | Q4_K_M (este repo) | Q8_0 |
|---|---|---|
| Tamano del fichero .gguf | 1,28 GB | 2,17 GB |
| Memoria en uso (`ollama ps`) | 2,0 GB (65 % CPU / 35 % GPU) | 2,8 GB (77 % CPU / 23 % GPU) |
| Velocidad (mediana de 3, eval rate) | 13,62 tokens/s | 4,56 tokens/s |
| Bateria de 10 preguntas (sobre 20) | 14 | 19 |

Errores concretos detectados en Q4_K_M: respondio que la capital de Australia es Sydney, calculo mal un problema sencillo de manzanas (5 en lugar de 6) y uso cuatro frases cuando se pedian tres. Q8_0 acerto las tres. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 2,0 GB de memoria en uso con Ollama segun el autor; el fichero GGUF ocupa 1,28 GB en disco.
- GPU recomendadas: no se especifican; el autor lo probo con una NVIDIA GeForce MX130 de 2 GB, que basta para una particion parcial.
- Compatibilidad con GPU de consumo: si, cabe en GPUs de gama baja y en CPU. En el equipo de prueba, Ollama repartio la carga con un 65 % en CPU y un 35 % en GPU.
- CPU de referencia: Intel Core i7-8850H (2,6 GHz) con 16 GB de RAM.
- Opciones de despliegue: Ollama (`ollama pull hf.co/dariolucas93/Qwen3-1.7B-Q4_K_M-GGUF`) y llama.cpp (`llama-cli --hf-repo ... --hf-file qwen3-1.7b-q4_k_m.gguf`). No se documentan vLLM ni TGI para este formato.
- Latencia y throughput: 13,62 tokens/s de mediana (eval rate) en el hardware descrito; no hay datos de latencia de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| dariolucas93/Qwen3-1.7B-Q4_K_M-GGUF | 2.031.739.904 | No disponible (probado a 4096) | GGUF Q4_K_M | Apache 2.0 | 13,62 tokens/s en i7-8850H + MX130; 14/20 en bateria de prueba |
| dariolucas93/Qwen3-1.7B-Q8_0-GGUF | 2.031.739.904 | No disponible | GGUF Q8_0 | Apache 2.0 | 4,56 tokens/s; 19/20 en la misma bateria; 2,17 GB |
| Qwen/Qwen3-1.7B (base) | 2.031.739.904 | No disponible en la informacion proporcionada | Safetensors | Apache 2.0 | Modelo original sin cuantizar; requiere mas memoria |

No se dispone de datos de benchmarks estandar que permitan comparar con otras familias de modelos de tamano similar (Llama 3.2 1B, Gemma 3 1B, Phi-3-mini) en la informacion proporcionada.

## Limitaciones y advertencias

- Precision degradada por la cuantizacion Q4_K_M: el autor documenta errores de conocimiento general (capital de Australia) y de calculo multi-paso que Q8_0 no comete. No conviene usarlo para datos que no vayan a revisarse.
- Incumplimiento de restricciones de formato: cuando se pide "solo un JSON", lo devuelve dentro de un bloque de codigo Markdown; tampoco respeta siempre limites como "en tres frases".
- Riesgo de alucinacion en datos factuales y calculos; el propio prompt de sistema de ejemplo incluye la instruccion de no inventar datos.
- Contexto limitado en las pruebas (4096 tokens); la model card no declara la longitud de contexto nativa del modelo base.
- Idiomas: solo se declara espanol; el rendimiento en otras lenguas no esta documentado en esta publicacion.
- Licencia Apache 2.0 permite uso comercial, pero la calidad de la cuantizacion Q4_K_M hace recomendable validar en el caso de uso concreto antes de desplegar en produccion.
- Publicacion de caracter educativo (tarea de ciclo formativo), con 253 descargas y 0 likes en el momento de la consulta; no hay garantia de mantenimiento ni soporte por parte del autor.
- No se documentan capacidades de tool calling, agentes ni vision; no debe asumirse su disponibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dariolucas93/Qwen3-1.7B-Q4_K_M-GGUF
- Repositorio Q8_0 del mismo autor: https://huggingface.co/dariolucas93/Qwen3-1.7B-Q8_0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/blob/main/LICENSE
- Espacio GGUF-my-repo (llama.cpp): https://huggingface.co/spaces/ggml-org/gguf-my-repo

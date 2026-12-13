# ColdTensor/Laguna-XS-2.1-Coldfit-13GB-GGUF

## Resumen

Laguna XS 2.1 Coldfit 13GB es una cuantizacion GGUF del modelo base poolside/Laguna-XS-2.1, un modelo de lenguaje de arquitectura MoE (mixture of experts) orientado a generacion de codigo. Lo desarrolla ColdTensor como edicion de cuantizacion y el modelo original pertenece a Poolside. El paquete resuelve un problema muy concreto: hacer que un modelo de 33.442.617.088 parametros totales, cuyo archivo original en precision completa ocupa 66,9 GB, quepa en una unica GPU de consumo de 16 o 24 GB sin eliminar ningun experto.

La clave tecnica es que la cuantizacion Coldfit conserva el conjunto completo de 256 expertos por capa en los 41 niveles del modelo, comprimiendo el archivo hasta 13,6 GB. Esto permite ejecutar tareas de depuracion y generacion de codigo en local con llama.cpp, manteniendo el codigo del usuario en su propia maquina. El contexto maximo del modelo es de 262.144 tokens (256K), aunque en tarjetas de 16 GB la recomendacion practica es arrancar con 16K.

La relevancia actual es clara para desarrolladores que quieren un asistente de codigo privado y autoalojado, con una ventana de contexto amplia y una perdida de calidad medida frente al original de entre 0,7 y 2,0 puntos en cuatro pruebas, con un 85,9% en HumanEval+ frente al 86,8% del modelo sin cuantizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer, 41 capas, 256 expertos por capa |
| Parametros totales | 33.442.617.088 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K) maximo; 16K recomendado en GPU de 16 GB |
| Tipos de cuantizacion | GGUF Coldfit (13,6 GB); KV cache configurable en f16 o q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | openmdw-1.1 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE de 41 capas y 256 expertos por capa, con un total de 33.442.617.088 parametros. La model card no detalla el numero de parametros activos por token, la composicion del dataset de entrenamiento ni si hubo fases de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada. El modelo original ocupa 66,9 GB en su formato de referencia.

La innovacion de esta edicion es la cuantizacion Coldfit, que reduce el archivo de 66,9 GB a 13,6 GB manteniendo los 256 expertos de cada capa, es decir, sin podar expertos. El autor reporta que los 41 niveles se cargan en la GPU y que en una tarjeta de 24 GB el modelo usa 14.082 MiB a 16K de contexto. La model card tambien documenta el uso de atencion con ventana deslizante (los buffers incluyen sliding-window KV cache) y recomienda desactivar `--swa-full`. El modelo soporta modo de razonamiento (thinking) con un presupuesto de tokens configurable, que el autor considera el ajuste mas importante para evitar que el modelo agote el limite sin producir respuesta.

## Capacidades

- Generacion de codigo: escritura de parches, tests de regresion y trazado de errores a partir de un test fallido y los archivos implicados.
- Razonamiento con modo thinking: presupuesto de 4.096 tokens de razonamiento para codigo y 2.048 para el resto de tareas.
- Depuracion asistida: analisis de fallos, propuesta de parches y generacion de tests de regresion en un mismo flujo.
- Conversacion multi-turno: la model card lo etiqueta como conversational y ofrece una API compatible con OpenAI mediante `llama-server`.
- Matematicas y tareas de chat: el autor reporta respuestas en todas las pruebas exploratorias de codigo, matematicas y chat con los ajustes recomendados.
- Contexto largo: ventana de hasta 262.144 tokens para sesiones extensas de codigo.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: la model card menciona que Poolside recomienda ciertos ajustes para "agentic coding", pero no detalla el soporte de agentes.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Vision y audio: no disponibles.

## Casos de uso

- Depuracion local de tests fallidos: se entrega al modelo el test que falla y los archivos que toca, y se le pide trazar el bug, proponer un parche y escribir el test de regresion. El modelo es adecuado porque el contexto de 16K a 256K permite incluir varios archivos y el modo thinking ayuda a razonar sobre la causa raiz.
- Asistente de codigo privado en estacion de trabajo: con una GPU de 16 GB y 16K de contexto, el desarrollador ejecuta el modelo con llama.cpp sin enviar codigo a servicios externos, lo que encaja en entornos con requisitos de confidencialidad.
- Revision de parches en pipelines de CI: el modelo puede analizar diffs y archivos relacionados dentro de un contexto de 64K o 128K en tarjetas de 24 GB, generando comentarios o tests adicionales antes de fusionar.
- Generacion de tests de regresion: a partir de un bug report y el codigo afectado, el modelo produce casos de prueba concretos; el presupuesto de thinking de 4.096 tokens para codigo favorece respuestas completas.
- Chat tecnico multi-turno autoalojado: mediante `llama-server` con API compatible con OpenAI en el puerto 8080, se integra en herramientas internas de soporte a desarrolladores sin depender de la nube.
- Analisis de repositorios grandes: con la ventana completa de 256K y KV cache en q8_0 en una GPU de 24 GB, el modelo puede trabajar sobre sesiones largas que abarcan varios modulos de un proyecto.
- Prototipado de herramientas de codigo: al ser un GGUF ejecutable con llama.cpp y con flags documentados, sirve para validar flujos de asistencia al codigo antes de invertir en infraestructura mayor.

## Benchmarks y rendimiento

| Prueba | Coldfit 13GB | Original (sin cuantizar) | Diferencia |
|---|---|---|---|
| HumanEval+ | 85,9% | 86,8% | 0,9 puntos |
| Resto de pruebas (4 en total) | no disponible | no disponible | entre 0,7 y 2,0 puntos |

La model card indica que la brecha entre la edicion Coldfit y el original oscilo entre 0,7 y 2,0 puntos en cuatro pruebas, pero solo publica el resultado concreto de HumanEval+. No se han publicado resultados de MMLU, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada a 16K de contexto: 14.082 MiB de uso del motor en una GPU de 24 GB (medido con `nvidia-smi`), con unos 2.302 MiB libres en una tarjeta de 16.384 MiB.
- VRAM estimada a 8K: 13.754 MiB; a 32K: 14.738 MiB con KV cache f16.
- En tarjetas de 24 GB: 32K usa 14.291,27 MiB (f16) o 13.703,18 MiB (q8_0); 64K usa 15.603,27 MiB (f16) o 14.543,18 MiB (q8_0); 128K usa 18.227,27 MiB (f16) o 16.223,18 MiB (q8_0); 256K usa 23.475,27 MiB (f16) o 19.583,18 MiB (q8_0).
- Hay que sumar unos 450 MiB de driver (el autor midio entre 425 y 464 MiB) y el consumo del escritorio.
- GPU recomendadas: tarjetas de 16 GB para 16K de contexto y de 24 GB para 64K-128K comodos o 256K con KV cache q8_0.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB y 24 GB; el autor probo en una GPU de consumo de 24 GB.
- Opciones de despliegue: llama.cpp (build b12359 probado para el modelo; el autor menciona tambien la build 11511 de llama.cpp estandar para medir buffers), con `llama-server` (API compatible con OpenAI), `llama-cli` y descarga via `huggingface-cli`.
- Flags recomendados: `-ngl 999` (las 41 capas en GPU), `-fa on` (flash attention), `-np 1` (un slot), `-ctk f16 -ctv f16` o `-ctk q8_0 -ctv q8_0`, y dejar `--swa-full` desactivado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Laguna XS 2.1 Coldfit 13GB (este) | 33.442.617.088 totales, MoE | 256K | openmdw-1.1 | GGUF 13,6 GB | HumanEval+ 85,9%; conserva 256 expertos por capa |
| poolside/Laguna-XS-2.1 (original) | 33.442.617.088 totales, MoE | 256K | openmdw-1.1 | safetensors (66,9 GB) | HumanEval+ 86,8%; requiere mucha mas VRAM |
| Otras alternativas de codigo autoalojadas | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

La unica comparacion documentada es contra el modelo base sin cuantizar. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad por cuantizacion: entre 0,7 y 2,0 puntos en cuatro pruebas, con 0,9 puntos en HumanEval+ (85,9% frente a 86,8%).
- Idioma: el modelo solo declara soporte de ingles (`language: en`); el rendimiento en castellano no esta documentado.
- Contexto en hardware limitado: en una GPU de 16 GB, 32K deja unos 1,6 GiB libres y 256K con KV cache f16 en 24 GB deja unos 1,1 GB antes de la sobrecarga del driver, por lo que solo es viable en una tarjeta dedicada.
- Riesgo de sobrepensamiento: el autor advierte que la penalizacion por repeticion no ayuda y aumenta el overthinking; el presupuesto de thinking es necesario para evitar respuestas vacias al agotar el limite de tokens.
- Respuestas vacias o erroneas: la model card sugiere actualizar llama.cpp antes de sospechar del archivo si la primera respuesta es vacia o basura.
- Alucinacion y sesgos: no se documentan sesgos conocidos ni tasas de alucinacion en la informacion proporcionada.
- Licencia: openmdw-1.1, con enlace al texto en el repositorio del modelo base; conviene revisar sus terminos para uso comercial en produccion.
- Dependencia de version de llama.cpp: requiere una build que soporte Laguna (probada b12359), lo que puede limitar la portabilidad a otras herramientas de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ColdTensor/Laguna-XS-2.1-Coldfit-13GB-GGUF
- Descarga directa del GGUF: https://huggingface.co/ColdTensor/Laguna-XS-2.1-Coldfit-13GB-GGUF/resolve/main/Laguna-XS-2.1-Coldfit-13GB.gguf?download=true
- Modelo base: https://huggingface.co/poolside/Laguna-XS-2.1
- Licencia del modelo base: https://huggingface.co/poolside/Laguna-XS-2.1/blob/main/LICENSE.md

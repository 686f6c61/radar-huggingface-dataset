# IndiaAILabs/starfish-v1-4b-uncensored-GGUF

## Resumen

Starfish-v1 4B (GGUF) es la version cuantizada en formato GGUF del modelo IndiaAILabs/starfish-v1-4b-uncensored, desarrollado por IndiaAILabs. Se trata de un modelo de generacion de texto de aproximadamente 3.660 millones de parametros, orientado a conversacion y disenado para ejecutarse en local con llama.cpp y runtimes compatibles como Ollama, LM Studio y la aplicacion movil PocketPal AI.

Su relevancia actual radica en que ofrece una alternativa de despliegue en dispositivo (on-device), con una unica cuantizacion Q4_K_M de 2,2 GB que cabe en telefonos con 6 GB de RAM, manteniendo soporte para ingles e hindi. El modelo se distribuye bajo licencia Apache 2.0 y se presenta como "uncensored", es decir, con comportamiento de rechazo reducido o eliminado, lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer segun el pipeline text-generation; no se detalla en la informacion) |
| Parametros totales | 3.659.737.600 (aproximadamente 4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; los ejemplos de uso emplean -c 4096 y n_ctx=4096 |
| Tipos de cuantizacion | Q4_K_M (unica publicada en el repositorio) |
| Idiomas soportados | en (ingles), hi (hindi) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de transformer, atencion, normalizacion, etc.), ni el volumen o composicion de los datos de entrenamiento, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Lo unico confirmado es que el modelo base es IndiaAILabs/starfish-v1-4b-uncensored, con aproximadamente 3.660 millones de parametros, y que esta publicacion es una cuantizacion GGUF realizada por el mismo autor.

Como innovacion tecnica destacable, la model card subraya la cuantizacion Q4_K_M, que reduce el peso a 2,2 GB y permite ejecucion en dispositivos moviles mediante PocketPal AI, ademas de compatibilidad con llama.cpp, Ollama, LM Studio y llama-cpp-python. El modelo se etiqueta como "uncensored", lo que implica que se ha reducido o eliminado el comportamiento de rechazo del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, etiqueta conversational).
- Soporte multilingue limitado a ingles e hindi.
- Ejecucion local en llama.cpp, Ollama, LM Studio y llama-cpp-python mediante API compatible con OpenAI (llama-server).
- Ejecucion en dispositivo movil (Android e iOS) a traves de PocketPal AI, con funcionamiento offline tras la descarga.
- Comportamiento "uncensored": menor tasa de rechazos ante solicitudes sensibles.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito; no disponible.

## Casos de uso

- Asistente conversacional en movil sin conexion: el archivo Q4_K_M (2,2 GB) se carga en PocketPal AI en telefonos con al menos 6 GB de RAM, permitiendo chat offline en ingles o hindi sin enviar datos a la nube.
- Prototipado local de chatbots: con llama-server se levanta una API compatible con OpenAI en el puerto 8080, util para integrar el modelo en prototipos de aplicaciones conversacionales sin coste de inferencia en la nube.
- Educacion financiera basica: la model card incluye un ejemplo de explicacion de fondos de inversion (mutual funds), escenario adecuado para un asistente de divulgacion en ingles o hindi.
- Investigacion sobre comportamiento "uncensored": util para estudiar tasas de rechazo, sesgos y seguridad en modelos abiertos, comparando respuestas frente a versiones alineadas.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse completamente en local, encaja en escenarios donde los datos no pueden salir del dispositivo o de la maquina.
- Generacion de texto creativo y conversacional en ingles e hindi: el modelo esta orientado a conversacion y puede emplearse para redaccion informal o asistencia de escritura.
- Evaluacion de cuantizacion: comparar la calidad de Q4_K_M frente a los pesos originales para decidir el formato de despliegue en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2 GB para el archivo Q4_K_M, mas memoria adicional para el contexto (el ejemplo usa 4096 tokens).
- GPU recomendadas: no disponible; la model card no especifica GPU concretas.
- Cabe en GPU de consumo: si, al tratarse de un modelo de 4B en Q4_K_M (2,2 GB), es compatible con GPU de consumo con al menos 4 GB de VRAM, aunque la informacion no detalla modelos concretos.
- Movil: al menos 6 GB de RAM para el archivo Q4_K_M segun la model card; se recomienda cerrar aplicaciones pesadas y reducir la longitud de contexto si la carga falla.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio, llama-cpp-python y PocketPal AI.
- Latencia y throughput estimados: no disponible; la model card indica que la velocidad y el uso de memoria en dispositivo dependen del hardware del telefono.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La model card no incluye comparativas con otras alternativas de 4B.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Starfish-v1 4B GGUF | ~3,66B | no disponible (ejemplos con 4096) | apache-2.0 | GGUF (Q4_K_M) | Ingles e hindi, "uncensored", orientado a movil |
| Alternativas de 4B | no disponible | no disponible | no disponible | no disponible | No se aportan datos comparativos |

## Limitaciones y advertencias

- El modelo tiene el comportamiento de rechazo debilitado o eliminado y puede generar contenido danino, ofensivo, sesgado o factualmente incorrecto.
- No es adecuado para despliegue a usuarios finales sin salvaguardas adicionales (moderacion, filtrado de entrada y salida, registro).
- Las cuantizaciones de menor numero de bits pierden calidad respecto a los pesos originales; Q4_K_M es la unica cuantizacion publicada.
- Riesgo de alucinacion: la model card advierte de verificar las salidas antes de usarlas en decisiones medicas, legales o financieras.
- Cobertura idiomatica limitada a ingles e hindi; no se documenta soporte para castellano ni otros idiomas.
- El rendimiento en dispositivo depende en gran medida del hardware del telefono.
- La licencia Apache 2.0 permite uso comercial, pero el usuario es responsable del cumplimiento legal y de los terminos de la licencia.
- No se documentan arquitectura, datos de entrenamiento, contexto maximo oficial ni benchmarks, lo que limita la evaluacion tecnica.

## Enlaces

- Repositorio GGUF: https://huggingface.co/IndiaAILabs/starfish-v1-4b-uncensored-GGUF
- Modelo base: https://huggingface.co/IndiaAILabs/starfish-v1-4b-uncensored
- PocketPal AI (app movil): https://github.com/a-ghorbani/pocketpal-ai

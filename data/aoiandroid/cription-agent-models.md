# aoiandroid/cription-agent-models

## Resumen

`aoiandroid/cription-agent-models` es un repositorio de distribucion que contiene copias sin modificar de dos modelos LiteRT-LM empleados por el asistente en dispositivo de la aplicacion Cription. No se trata de un modelo entrenado por el autor: el repositorio actua como espejo de pesos oficiales para que la app los descargue mediante un fichero `models.json`. Los modelos originales son FunctionGemma 270M (variante `functiongemma-mobile-actions_q8_ekv1024.litertlm`) y Gemma 3 1B IT (variante `gemma3-1b-it-int4.litertlm`), ambos publicados por la organizacion `litert-community`.

La funcion del conjunto es una arquitectura de dos etapas: un modelo pequeno (FunctionGemma 270M) actua como enrutador de seleccion de herramientas y un modelo mayor (Gemma 3 1B IT) genera respuestas y resumenes. Ambos estan cuantizados y empaquetados en formato `.litertlm`, disenado para inferencia en dispositivo con LiteRT-LM, lo que permite ejecutar el asistente sin conexion y sin enviar datos a servidores externos.

Su relevancia practica es la de servir como ejemplo reproducible de despliegue on-device con function calling: muestra como combinar un router de 270M parametros con un modelo conversacional de 1B en un unico flujo de agente local. El repositorio ocupa 0,9 GB y acumula 88 descargas, con licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3 y FunctionGemma), empaquetado LiteRT-LM |
| Parametros totales | 270M (router FunctionGemma) + 1B (Gemma 3 1B IT) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens en el router (`ekv1024`); no disponible para el modelo de chat |
| Tipos de cuantizacion | int8 en el router (`q8`), int4 en el modelo de chat (`int4`) |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento

El repositorio no aporta informacion sobre el entrenamiento: son copias sin modificar de modelos publicados por `litert-community`. FunctionGemma 270M es una variante especializada en function calling derivada de la familia Gemma, cuantizada a int8 y con una ventana de clave-valor de 1024 tokens (`ekv1024`), lo que limita el contexto del enrutador a ese tamano. Gemma 3 1B IT es la version instruction-tuned de 1B parametros de Gemma 3, cuantizada a int4 para reducir el espacio en disco y la memoria en dispositivo.

La innovacion tecnica del conjunto no esta en los pesos sino en el empaquetado y la orquestacion: el formato `.litertlm` integra pesos y metadatos para el runtime LiteRT-LM, y la separacion router/chat permite que la seleccion de herramientas la resuelva un modelo de 270M, reservando el modelo de 1B para la generacion de lenguaje natural. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Seleccion de herramientas y function calling mediante el router FunctionGemma 270M, orientado a acciones moviles.
- Generacion de texto y resumenes conversacionales con Gemma 3 1B IT en modo instruction-tuned.
- Ejecucion completamente en dispositivo mediante LiteRT-LM, sin dependencia de red.
- Flujo de agente en dos etapas: enrutamiento de la intencion y posterior respuesta o sintesis.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio y modo de razonamiento explicito: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente movil sin conexion: la app descarga ambos modelos y ejecuta el enrutador y el generador localmente, de modo que las consultas del usuario no salen del dispositivo.
- Automatizacion de acciones en el telefono: el router de 270M clasifica la intencion del usuario y selecciona la funcion adecuada (por ejemplo, crear un recordatorio o consultar un dato local) antes de invocar el modelo de chat.
- Resumen de contenido local: Gemma 3 1B IT puede sintetizar notas o mensajes almacenados en el dispositivo, con la ventaja de que el texto no se transmite a terceros.
- Prototipado de agentes on-device: sirve como referencia para desarrolladores que quieran replicar una arquitectura router + generador con LiteRT-LM en Android u otros entornos compatibles.
- Asistentes de privacidad reforzada: en entornos con requisitos de residencia de datos, el conjunto evita el envio de prompts a APIs externas.
- Distribucion reproducible de modelos: el repositorio y su `models.json` permiten a la app fijar versiones concretas de pesos y verificar su origen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 0,9 GB, coherente con un modelo int4 de 1B y un router int8 de 270M.
- GPU recomendadas: no disponibles; el runtime objetivo es LiteRT-LM en dispositivo (CPU/GPU/NPU moviles), no servidores con A100 o H100.
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada.
- Opciones de despliegue: LiteRT-LM; no se indica soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aoiandroid/cription-agent-models | 270M + 1B | 1024 (router); no disponible (chat) | `.litertlm` | Gemma | Hugging Face |
| litert-community/Gemma3-1B-IT | 1B | no disponible | `.litertlm` | Gemma | Hugging Face |
| litert-community/functiongemma-mobile-actions_q8_ekv1024.litertlm | 270M | 1024 | `.litertlm` | Gemma | Hugging Face |
| Gemma 3 1B IT (formato original) | 1B | no disponible | safetensors | Gemma | Hugging Face |

Los tres primeros son esencialmente los mismos pesos; la diferencia es el empaquetado y la orquestacion. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- No es un modelo nuevo: cualquier limitacion de FunctionGemma 270M o Gemma 3 1B IT se hereda sin cambios.
- Ventana de contexto del router limitada a 1024 tokens, lo que restringe conversaciones largas en la fase de seleccion de herramientas.
- Riesgo de alucinacion propio de un modelo de 1B parametros, especialmente en tareas de conocimiento factual.
- Idiomas soportados no documentados; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- Licencia Gemma: el uso comercial esta sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy; es necesario revisar el fichero `NOTICE` del repositorio.
- El repositorio no incluye pipeline declarado, metricas ni documentacion de evaluacion, por lo que la calidad debe medirse por cuenta propia.
- Dependencia del runtime LiteRT-LM: no hay garantia de compatibilidad con otros motores de inferencia.

## Enlaces

- Repositorio: https://huggingface.co/aoiandroid/cription-agent-models
- Modelo base (router): https://huggingface.co/litert-community/functiongemma-mobile-actions_q8_ekv1024.litertlm
- Modelo base (chat): https://huggingface.co/litert-community/Gemma3-1B-IT
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido: https://ai.google.dev/gemma/prohibited_use_policy

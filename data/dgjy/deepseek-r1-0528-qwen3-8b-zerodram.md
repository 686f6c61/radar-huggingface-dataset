# dgjy/DeepSeek-R1-0528-Qwen3-8B-ZeroDRAM

## Resumen

DeepSeek-R1-0528-Qwen3-8B-ZeroDRAM es una cuantización especializada del modelo de razonamiento DeepSeek-R1-0528-Qwen3-8B, publicada por el usuario dgjy y pensada para ejecutarse con el motor ZeroDRAM. El modelo original combina la arquitectura Qwen3 con destilación de trazas de razonamiento de DeepSeek-R1, orientado a matemáticas, lógica y generación de código. Esta versión reduce el peso de los ficheros de 16,4 GB a un único fichero de 3,6 GB.

El interés de esta variante es la inferencia en equipos sin GPU dedicada: según la model card, funciona con un límite de memoria de unos 4 GB (o sin límite) y puede ejecutarse en un ordenador convencional con CPU. La model card reporta 8,7 tokens por segundo con 8 hilos en un Intel Xeon a 2,2 GHz, y una divergencia de 0,096 respecto a las probabilidades del modelo original.

Es importante señalar que no son los pesos originales: son pesos redondeados y reajustados por el compresor de ZeroDRAM, por lo que las respuestas difieren del modelo base y el fichero solo funciona con ZeroDRAM 2.1 o superior. No está fabricado ni verificado por DeepSeek.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3-8B (modelo de razonamiento), segun el modelo base |
| Parametros totales | 8B (aproximadamente, segun el autor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Formato propio ZeroDRAM (.zdram); pesos redondeados y reajustados por compresor; sin informacion sobre bits exactos |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | Fichero unico .zdram (compatible solo con ZeroDRAM 2.1 o superior) |

## Arquitectura y entrenamiento

El modelo parte de deepseek-ai/DeepSeek-R1-0528-Qwen3-8B, un modelo denso de 8B parametros derivado de Qwen3 y ajustado con trazas de razonamiento de DeepSeek-R1 (modo de pensamiento previo a la respuesta). La model card de esta variante no detalla la composicion del dataset de entrenamiento ni procesos de RLHF/DPO; esa informacion corresponde al modelo base y no se incluye en la informacion proporcionada.

La innovacion tecnica de esta publicacion es la compresion propia de ZeroDRAM: los pesos se redondean y se reajustan para encajar en un fichero de 3,6 GB, con una divergencia de 0,096 frente a las probabilidades del modelo original en textos no usados durante la compresion. El motor ZeroDRAM carga el fichero y permite ajustar el limite de memoria total del proceso en MB (por ejemplo, 4000), lo que afecta a la velocidad pero no a la respuesta.

## Capacidades

- Generacion de texto y razonamiento de tipo "pensar antes de responder" (etiquetas think), orientado a matematicas, logica y codigo.
- Conversacion multichat (chat) mediante la interfaz de linea de comandos o la pagina web con API de estilo OpenAI del motor ZeroDRAM.
- Generacion de codigo.
- Capacidades multilingues limitadas a ingles y chino.
- No se menciona soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Razonamiento matematico y logico offline en portatiles sin GPU: el modelo puede resolver problemas paso a paso en modo pensamiento con un consumo de memoria de unos 4 GB.
- Asistencia de programacion en entornos con recursos limitados: generacion de funciones y explicaciones de codigo en un equipo de desarrollo sin tarjeta grafica dedicada.
- Investigacion educativa sobre cuantizacion de modelos de razonamiento: comparar la divergencia de probabilidades (0,096) y los resultados de examen (69,2% frente a 68,9%) respecto al modelo original.
- Despliegue local con interfaz OpenAI: el comando `serve deepseek-r1-8b --open` levanta una pagina de chat y una interfaz compatible con programas externos, util para integrar el modelo en prototipos locales.
- Procesamiento de texto en ingles y chino en entornos sin conectividad, dado que el modelo se ejecuta localmente desde un fichero unico.
- Evaluacion comparativa de motores de inferencia: la model card incluye pruebas de este fichero frente a versiones de llama.cpp, utiles para decisiones de despliegue.
- Estudio de casos con recursos restringidos: si la memoria es muy baja, la propia model card recomienda Qwen3-30B-A3B-Instruct-2507-ZeroDRAM porque un token solo requiere una parte pequena del modelo (MoE).

## Benchmarks y rendimiento

Los datos publicados en la model card son:

| Modelo | Tamano | Divergencia | MMLU (979 preguntas) |
|---|---|---|---|
| Original | 16,4 GB | 0 | 68,9% |
| Este fichero | 3,6 GB | 0,096 | 69,2% |

No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 4 GB de RAM para un rendimiento aceptable; con menos memoria sigue funcionando, a una velocidad similar a la de lectura del fichero por disco en cada token.
- GPU: la model card menciona un consumo de memoria de 77? (segun el texto, "NVIDIA A100 77" con la opcion `--gpu`; el dato exacto no esta claro). No se detallan GPU consumer compatibles.
- CPU: 8,7 tokens por segundo con 8 hilos de un Intel Xeon a 2,2 GHz.
- Disco: fichero unico de 3,6 GB.
- Despliegue: solo mediante el motor ZeroDRAM 2.1 o superior (CLI, modo `serve` con interfaz web estilo OpenAI, y app para macOS). No es compatible con llama.cpp, Transformers, vLLM, Ollama ni TGI.
- Ajuste de memoria: parametro `--memory` en MB para limitar el proceso; afecta a la velocidad, no a la respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-0528-Qwen3-8B (original) | 8B | no disponible | MMLU 68,9%; divergencia 0 | MIT | Hugging Face |
| Este modelo (ZeroDRAM) | 8B | no disponible | MMLU 69,2%; divergencia 0,096 | MIT | Hugging Face, solo con ZeroDRAM |
| Qwen3-30B-A3B-Instruct-2507-ZeroDRAM | 30B (MoE) | no disponible | no disponible | no disponible | Hugging Face, solo con ZeroDRAM |

La model card recomienda Qwen3-30B-A3B-Instruct-2507-ZeroDRAM cuando hay poca memoria, porque al ser MoE cada token solo necesita una parte pequena del modelo.

## Limitaciones y advertencias

- No son los pesos originales: las respuestas difieren del modelo DeepSeek original (divergencia 0,096 en probabilidades).
- Compatibilidad exclusiva con ZeroDRAM 2.1 o superior; no funciona con llama.cpp, Transformers, vLLM, Ollama ni otros motores.
- No esta fabricado ni revisado por DeepSeek; no debe considerarse una publicacion oficial del modelo base.
- Con menos de unos 4 GB de memoria la velocidad cae al ritmo de lectura del fichero por token en disco.
- Idiomas soportados limitados a ingles y chino.
- No se documentan capacidades de tool calling, agentes, vision ni audio.
- No se detalla la longitud de contexto ni el riesgo de alucinacion especifico de esta variante; por tratarse de un modelo de razonamiento, conviene validar las respuestas en produccion.
- El fichero no incluye informacion sobre sesgos conocidos en la documentacion disponible.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, por lo que no hay validacion comunitaria publica.
- Se puede verificar la integridad con el SHA-256 indicado: `f2c8c8bd3c252c825748277a096ecea5cd23249caa865046acd874cd7ae8ac50  deepseek-r1-8b.zdram`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dgjy/DeepSeek-R1-0528-Qwen3-8B-ZeroDRAM
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B
- Repositorio ZeroDRAM: https://github.com/andreaaaaaaaaa11111/ZeroDRAM
- Compresor de ZeroDRAM: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/tree/main/large
- Resultados comparativos: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/blob/main/docs/results.md#large-models
- Aplicacion para macOS: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/releases/latest/download/ZeroDRAM-mac.zip
- Qwen3-30B-A3B-Instruct-2507-ZeroDRAM: https://huggingface.co/dgjy/Qwen3-30B-A3B-Instruct-2507-ZeroDRAM

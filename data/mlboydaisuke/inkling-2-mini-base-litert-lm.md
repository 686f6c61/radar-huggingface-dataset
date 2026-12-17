# mlboydaisuke/Inkling-2-Mini-Base-LiteRT-LM

## Resumen

Inkling-2-Mini-Base-LiteRT-LM es una conversion a formato LiteRT-LM del modelo base `thinkingmachines/Inkling-2-Mini-Base`, publicada por el usuario mlboydaisuke. Se trata de un unico fichero `.litertlm` de 26,24 GB en cuantizacion int8, pensado para ejecutarse en CPU mediante la libreria `litert-lm-nightly` (version 0.21.0.dev20261213). El modelo original es un transformer de tipo MoE (mixture of experts) preentrenado, entrenado con contextos de hasta 512K tokens, y esta conversion conserva esa arquitectura pero limita el contexto efectivo a 2.048 tokens.

El modelo es un modelo base: continua el texto que se le proporciona y no responde como asistente conversacional. No incluye plantilla de chat ni postentrenamiento de seguridad, por lo que no debe usarse directamente en produccion ni en aplicaciones de cara al usuario. Su relevancia radica en que permite desplegar un modelo MoE de gran tamano en CPU sin GPU, aunque con un consumo de memoria elevado (hasta 27,3 GB en Linux x86-64 en el ejemplo del autor) y con precision limitada frente al original en PyTorch bf16.

Esta ficha se basa exclusivamente en la informacion disponible en la model card y en los metadatos de Hugging Face; muchos datos del modelo original (parametros, benchmarks, idiomas) no se detallan en la conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts); el original usa convoluciones cortas con estado en ejecucion, segun la model card |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 2.048 tokens en esta conversion (el original se entreno con hasta 512K) |
| Tipos de cuantizacion | int8 (pesos por canal en los expertos y en la mayoria de capas lineales); routers, sesgo de posicion relativa y proyecciones de residuo de atencion sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (sujeta ademas a la Model Acceptable Use Policy del autor) |
| Formato de pesos | `.litertlm` (un unico fichero LiteRT-LM); el original almacena expertos en NVFP4 y MXFP8 |

## Arquitectura y entrenamiento

El modelo original es un transformer de tipo MoE. La conversion se realizo con LiteRT Torch a partir de la revision `b733a3f3232b24bf3f8015d80ca16705d972d40a` del autor, que almacena los expertos en NVFP4 y MXFP8. En la version LiteRT-LM, los expertos se ejecutan mediante la operacion `moe` de LiteRT con pesos int8 por canal; la mayoria de las demas capas lineales tambien son int8, mientras que los routers, el sesgo de posicion relativa y las proyecciones de residuo de atencion permanecen sin cuantizar. El tokenizador es el `tokenizer.json` original, copiado byte a byte, y no hay plantilla de chat.

La model card menciona que el modelo mantiene un estado en ejecucion para sus convoluciones cortas, lo que implica que una misma instancia de Engine puede arrastrar estado entre conversaciones (se referencia el issue LiteRT-LM#3165, aunque una comprobacion con este fichero no lo reprodujo). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; el modelo es base y, segun la card, no recibio postentrenamiento de seguridad.

## Capacidades

- Generacion de texto autoregresiva en modo continuacion; no es un asistente de chat.
- Razonamiento basico y listas (el ejemplo de la card genera los diez primeros numeros primos).
- Generacion de codigo (el ejemplo de la card incluye una funcion de Python que coincidio en los 32 tokens con el modelo original).
- Solo texto: el original acepta imagenes, pero esta conversion no.
- No soporta tool calling ni function calling (es un modelo base sin postentrenamiento).
- No soporta agentes ni razonamiento multi-paso estructurado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No incluye modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Experimentacion con modelos MoE en CPU: permite probar un modelo MoE de gran tamano en equipos sin GPU mediante `litert-lm-nightly`, util para investigacion sobre inferencia en dispositivo.
- Evaluacion de cuantizacion int8: la card compara la salida del fichero int8 con el original en PyTorch bf16 (126/128 tokens siguientes identicos con contexto forzado; 69/128 en continuacion libre), lo que sirve para estudiar el impacto de la cuantizacion.
- Prototipado de continuacion de texto: con prompts cortos (hasta 2.048 tokens compartidos entre prompt y continuacion) se puede usar para completar texto tecnico o listas.
- Generacion de codigo en entornos aislados: el ejemplo de la card muestra una funcion de Python que coincide con el original, adecuado para pruebas de generacion de codigo sin GPU.
- Investigacion sobre estado de convoluciones cortas: el modelo mantiene estado en ejecucion, lo que permite estudiar el comportamiento de sesiones y la reutilizacion de Engine.
- Pruebas de portabilidad entre plataformas: la card reporta el mismo resultado en Linux x86-64 y en Apple M4 Max (128 GB, macOS 27.0), util para validar despliegues multiplataforma en CPU.
- No es adecuado para atencion al cliente, agentes, tool calling ni produccion de cara al usuario, al ser un modelo base sin seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la informacion disponible. La model card solo reporta una comparacion de precision frente al original en PyTorch (bf16, CPU) con `litert-lm-nightly` 0.21.0.dev20261213 en Linux x86-64, sobre cuatro textos de 32 tokens greedy:

| Comprobacion | Fichero int8 |
|---|---:|
| Siguiente token identico dado el texto original hasta el momento | 126 / 128 |
| Continuacion libre, tokens identicos en la misma posicion | 69 / 128 |

La card advierte que cuatro textos cortos son una muestra pequena y que no se ejecuto ningun benchmark de calidad. En continuacion libre, un token distinto puede cambiar todo el texto posterior: la funcion de Python coincidio en los 32 tokens, mientras que el relato se desvio del original tras 12 tokens.

## Requisitos de hardware

- VRAM: no aplica, la ejecucion es en CPU; el ejemplo en Linux x86-64 consumio hasta 27,3 GB de memoria contando las partes del fichero leidas.
- GPU: no soportada en esta version; en el Mac M4 Max la creacion del Engine en GPU falla con error.
- Consumer GPU: no aplica (no hay soporte GPU en esta release).
- Telefonos: no probado; el fichero ocupa 26,24 GB.
- Despliegue: `litert-lm-nightly` 0.21.0.dev20261213 (con Python 3.11 o superior), backend `lm.Backend.CPU(thread_count=4)` en el ejemplo; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Cache: la primera ejecucion escribe una cache de 1,17 GB junto al fichero.
- Latencia y throughput: no disponibles; la card indica que la velocidad aun se esta ajustando.
- Nota de compatibilidad: con `litert-lm` 0.20.1 el fichero carga y genera texto, pero la salida difiere de la nightly en ambos prompts probados; la precision reportada solo se verifico con la nightly.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con alternativas concretas: la informacion proporcionada no incluye parametros, contexto ni benchmarks de modelos comparables. Como referencia interna, la card menciona dos variantes relacionadas:

| Modelo | Relacion | Contexto | Formato | Licencia |
|---|---|---|---|---|
| Inkling-2-Mini-Base-LiteRT-LM (este) | Conversion int8 del base | 2.048 tokens | `.litertlm` | Apache 2.0 |
| thinkingmachines/Inkling-2-Mini-Base | Modelo original | hasta 512K en entrenamiento | no disponible | Apache 2.0 |
| litert-community/Inkling-2-Mini | Version de chat para LiteRT-LM | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo base sin postentrenamiento de seguridad: continua texto danino en lugar de rechazarlo; el autor original no recomienda usarlo directamente en produccion ni en aplicaciones de cara al usuario.
- Riesgo de alucinacion: no se han publicado evaluaciones de calidad; la comparacion con el original se limita a cuatro textos de 32 tokens.
- Contexto limitado a 2.048 tokens compartidos entre prompt y continuacion; un prompt mas largo termina con error `RESOURCE_EXHAUSTED` y obliga a crear un nuevo Engine.
- Estado persistente: el modelo mantiene estado en ejecucion para sus convoluciones cortas; la card recomienda crear un Engine por texto para evitar contaminacion entre conversaciones (issue LiteRT-LM#3165).
- Sin soporte GPU en esta release; solo CPU.
- No probado en telefonos por el tamano del fichero (26,24 GB).
- La version `litert-lm` 0.20.1 produce salidas distintas de la nightly; usar la nightly 0.21.0.dev20261213.
- Licencia Apache 2.0, pero sujeta a la Model Acceptable Use Policy del autor original, que cubre tambien versiones modificadas como esta.
- Idiomas soportados no disponibles; el tokenizador es el original.
- Solo texto: no procesa imagenes, a diferencia del modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/Inkling-2-Mini-Base-LiteRT-LM
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Version de chat: https://huggingface.co/litert-community/Inkling-2-Mini
- LiteRT-LM (GitHub): https://github.com/google-ai-edge/LiteRT-LM
- LiteRT Torch (GitHub): https://github.com/google-ai-edge/litert-torch
- Issue LiteRT-LM#3165: https://github.com/google-ai-edge/LiteRT-LM/issues/3165
- Model Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia: https://huggingface.co/mlboydaisuke/Inkling-2-Mini-Base-LiteRT-LM/blob/main/LICENSE
- Fichero de pesos: https://huggingface.co/mlboydaisuke/Inkling-2-Mini-Base-LiteRT-LM/blob/main/Inkling-2-Mini-Base_int8.litertlm

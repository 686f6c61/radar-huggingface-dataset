# litert-community/granite-4.1-8b

## Resumen

Granite-4.1-8B en formato LiteRT-LM es una conversion del modelo instructivo ibm-granite/granite-4.1-8b de IBM al runtime LiteRT-LM de Google, pensada para inferencia on-device y en el borde (edge). El modelo base es un transformer decoder-only denso de 8.791.592.960 parametros en bf16 segun el conteo del Hub (8.38 B sin la copia almacenada de la tabla de salida compartida), con arquitectura GQA, RoPE, SwiGLU, RMSNorm y embeddings de entrada/salida compartidos: 40 capas, tamano oculto 4096, 32 cabezas de atencion con 8 cabezas KV y vocabulario de 100.352 tokens. El contexto del modelo base es de 128K tokens, pero los archivos LiteRT-LM se publican con 4096 tokens de contexto.

La relevancia de esta publicacion reside en que permite ejecutar un modelo de 8B con calidad cercana a bf16 en dispositivos de consumo: movil Android con 12 GB de memoria (archivo int4) o CPU de ordenador (archivo int8). La model card reporta 58,3 tok/s de decodificacion en la GPU de un Mac Studio M4 Max con el archivo int4 y 5,3-5,4 tok/s en la GPU de un Galaxy S26, y puntuaciones de GSM8K (n=100) de 96 en bf16, 95 en int8 y 93 en int4.

Granite-4.1-8B proviene de IBM, especialmente ajustado con fine-tuning supervisado y alineamiento por refuerzo para tool calling, seguimiento de instrucciones y chat. La conversion la mantiene la comunidad litert-community bajo licencia Apache 2.0 y se apoya en las herramientas litert-torch 0.9.4 y litert-lm 0.18.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (GQA, RoPE, SwiGLU, RMSNorm, embeddings de entrada/salida compartidos) |
| Parametros totales | 8.791.592.960 en bf16 con copia de la tabla de salida compartida; 8,38 B sin ella |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128K en el modelo base; 4096 en los archivos LiteRT-LM |
| Tipos de cuantizacion | int8 (dinamica en lineales, activaciones en float) e int4 (blockwise-32 + OCTAV en lineales, embeddings int8); bf16 en el modelo base |
| Idiomas soportados | 12 idiomas segun IBM, de ingles a chino; la lista concreta no esta disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (runtime LiteRT-LM); el modelo base en el Hub usa el formato de transformers |

Detalles de las capas: 40 capas, tamano oculto 4096, 32 cabezas de atencion, 8 cabezas KV, vocabulario de 100.352 tokens con embeddings atados.

## Arquitectura y entrenamiento

El modelo base Granite-4.1-8B es un transformer decoder-only denso de IBM con attention grouped-query (GQA, 32 cabezas de consulta y 8 de clave/valor), RoPE para posiciones, activacion SwiGLU y normalizacion RMSNorm. La tabla de embeddings de entrada y salida esta compartida. Segun IBM, el modelo fue lanzado el 29 de abril de 2026 y se obtuvo haciendo fine-tuning de Granite-4.1-8B-Base sobre conjuntos de instrucciones abiertos y datos sinteticos recopilados internamente, con fine-tuning supervisado (SFT) y alineamiento mediante aprendizaje por refuerzo para tool calling, seguimiento de instrucciones y chat.

La conversion a LiteRT-LM no cambia la arquitectura del modelo: produce dos archivos con el grafo GPU-compuesto para el runtime de Google. El archivo int8 usa cuantizacion int8 dinamica en las capas lineales con activaciones en float; el archivo int4 usa cuantizacion blockwise de bloque 32 con OCTAV en las lineales y embeddings en int8. En ambos casos la tabla de embeddings se almacena en una seccion separada (419.484.080 bytes), lo que permite que los pesos principales queden por debajo de 2 GiB en int4 (4.731.041.056 bytes) aunque no en int8 (8.528.914.704 bytes). El numero de tokens de entrenamiento y la composicion exacta del dataset no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto en modo instructivo y chat multi-turno.
- Tool calling y function calling: el alineamiento por refuerzo del modelo base esta orientado explicitamente a esta capacidad.
- Seguimiento de instrucciones y conversacion; evaluado en la model card con 8 preguntas de control (8/8 en int8, int4 y bf16) y con verificaciones de longitud de prompt, conversacion de tres turnos y generacion larga de hasta 512 tokens.
- Razonamiento matematico basico y de varios pasos: GSM8K (n=100) con 96 en bf16, 95 en int8 y 93 en int4.
- Generacion de codigo: la model card no aporta benchmarks especificos de codigo (HumanEval, etc.), no disponible.
- Multilingue: 12 idiomas segun IBM; la lista completa no esta disponible en la informacion proporcionada.
- Ejecucion on-device en GPU (Mac, Android) y CPU (ordenadores y moviles), con delegacion completa de las 7 firmas del decoder en la GPU del Mac y de las 7 firmas int4 en la GPU del Galaxy S26 (1860/1661/1693 operaciones en el delegado OpenCL).
- Modo `run` simple del runtime litert-lm: verificado con "Paris" como respuesta a la pregunta de capital de Francia en litert-lm 0.17.1.

## Casos de uso

- Asistente de chat on-device en moviles Android con 12 GB de RAM: el archivo int4 (5,15 GB) cabe en memoria y decodifica a 5,3-5,4 tok/s en la GPU de un Galaxy S26, suficiente para respuestas conversacionales de 256 tokens en torno a 60 segundos. Adecuado porque no requiere conexion ni servidor.
- Copiloto de desarrollo local en portatil Mac: con el archivo int4 sobre la GPU de un Mac Studio M4 Max se obtienen 58,3 tok/s, lo que permite iterar sobre generacion de codigo y explicaciones sin enviar datos a servicios externos.
- Procesamiento de documentos largos en CPU de escritorio: el archivo int8 (8,95 GB) realiza un prefill de 1024 tokens y decodificacion de 256 tokens en 35,3 s en CPU de Mac M4 Max, y en la model card se reporta una copia correcta de un numero de 48 digitos sobre 9 prompts largos en CPU, lo que lo hace apto para extraccion de datos en prompts largos donde la GPU presenta problemas.
- Agentes locales con tool calling en aplicaciones de escritorio: el modelo base esta alineado por refuerzo para function calling, asi que puede orquestar llamadas a funciones locales (calendario, shell, APIs del sistema) en un runtime ligero sin servidor.
- Evaluacion y prototipado de modelos edge en Android: la conversion permite medir latencia real en hardware (Pixel 8a, Galaxy S26) dentro de una estrategia de despliegue mobile; el Pixel 8a agoto memoria con int4, lo que sirve para dimensionar requisitos.
- Clasificacion y resumen de textos confidenciales en entornos sin red: la inferencia local con Apache 2.0 permite procesar informacion sensible sin salir del dispositivo.
- Traduccion y asistencia multilingue en aplicaciones embebidas: con 12 idiomas declarados por IBM, el modelo puede atender interfaces y chats en varios idiomas sobre el mismo runtime.
- Transcripcion de comandos y generacion de respuestas fijas en automatizacion industrial: el runtime permite desplegar en CPU sin GPU con un archivo de 8,95 GB y latencia por token medible.

## Benchmarks y rendimiento

| Prueba | bf16 (transformers/MPS) | int8 (Mac GPU) | int4 (Mac GPU) | Notas |
|---|---|---|---|---|
| GSM8K (n=100, greedy, 1024 tokens max.) | 96 | 95 | 93 | Prompts con instruccion paso a paso; no comparable con el 92,49 de IBM |
| Verificacion de 8 preguntas | 8/8 | 8/8 CPU y GPU | 8/8 CPU y GPU | Temperatura 0 |
| 7 firmas del decoder delegadas en GPU | n/a | 7/7 (Mac) | 7/7 (Mac) y 7/7 (Galaxy S26, OpenCL) | Embeddings con 1 op en CPU |

Tiempos para prefill de 1024 tokens mas decodificacion de 256 tokens a contexto 2048:

| Configuracion | Mac M4 Max | Galaxy S26 | Pixel 8a |
|---|---|---|---|
| int4 GPU | 5,81 s | 58,7 s y 59,6 s | detenido por falta de memoria |
| int8 GPU | 6,98 s | no ejecutado | no ejecutado (archivo mayor que la RAM) |
| int8 CPU | 35,3 s | no ejecutado | no ejecutado |
| int4 CPU | 41,8 s | no ejecutado | no ejecutado |

Velocidad de decodificacion reportada: 58,3 tok/s (int4, GPU Mac M4 Max) y 5,3-5,4 tok/s (int4, GPU Galaxy S26). IFEval no se ejecuto para este modelo. No se han publicado resultados de benchmarks de codigo ni de razonamiento fuera de GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria para inferencia: 5,15 GB para el archivo int4 (pesos principales 4,41 GiB mas seccion de embeddings de 419.484.080 bytes) y 8,95 GB para el int8 (pesos principales 7,94 GiB mas la misma seccion de embeddings).
- GPU recomendadas: GPU de Mac (M4 Max probado, 58,3 tok/s en int4), GPU de Android (Galaxy S26 probado); no se reportan datos para A100, H100 ni RTX 4090.
- Consumer GPU: si cabe en GPU de portatiles Mac con al menos 5,15 GB de memoria unificada disponibles para int4; en Android, solo en dispositivos con 12 GB de RAM (el Pixel 8a se quedo sin memoria con int4).
- Opciones de despliegue: runtime LiteRT-LM (litert-lm 0.18.0, probado tambien con 0.17.1), con binario Android precompilado; el modelo base puede ejecutarse en transformers (probado en MPS). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: prefill de 1024 tokens y decodificacion de 256 tokens en 5,81 s en Mac M4 Max con int4 GPU y en 58,7 s en Galaxy S26; el int8 CPU tarda 35,3 s en Mac, mas rapido que int4 CPU (41,8 s) porque su prefill es el doble de rapido.
- iOS: no medido; los pesos principales int8 (7,94 GiB) e int4 (4,41 GiB) superan los 2 GiB y la model card remite a la explicacion del modelo granite-4.1-3b sobre el motivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/objetivo | Licencia |
|---|---|---|---|---|
| granular-4.1-8b (LiteRT-LM, este) | 8,79 B (bf16, con copia de salida) | 4096 en los archivos | `.litertlm`, on-device GPU/CPU | Apache 2.0 |
| ibm-granite/granite-4.1-8b (original) | 8,79 B | 128K | transformers, bf16 | Apache 2.0 |
| litert-community/granite-4.1-3b | no disponible | no disponible | `.litertlm` | Apache 2.0 |
| Otros 8B densos de codigo abierto | no disponible | no disponible | no disponible | no disponible |

La comparacion pertinente es frente al modelo base de IBM y a su version 3B convertida por la misma comunidad: la version 8B mantiene la licencia Apache 2.0 y la arquitectura, pero recorta el contexto de 128K a 4096 y ofrece dos niveles de cuantizacion con calidad medida (GSM8K 95 en int8 y 93 en int4 frente a 96 en bf16). No hay datos en la informacion proporcionada para comparar con otros modelos de 8B de terceros (Llama, Qwen, Gemma, etc.), por lo que ese dato no esta disponible.

## Limitaciones y advertencias

- Contexto reducido: los archivos LiteRT-LM se publican con 4096 tokens, frente a los 128K del modelo base de IBM; no sirven para tareas que requieran ventanas muy largas.
- Problema conocido en GPU con prompts largos: en GPU con ajustes por defecto, los archivos pueden copiar mal numeros largos o entrar en repeticiones sin error cuando el prompt supera aproximadamente 2048 tokens (contando texto de sistema y turnos previos). La model card recomienda usar CPU si los prompts pueden llegar a esa longitud; la prueba no se realizo con estos archivos concretos.
- Comportamiento en iOS no verificado: los pesos principales superan 2 GiB en ambos archivos, por lo que no se ha probado en iOS.
- Riesgo de alucinacion y sesgos: al ser un modelo denso de 8B ajustado con datos sinteticos internos de IBM, puede presentar sesgos de dichos datos y alucinaciones en tareas fuera de su distribucion; no hay auditoria de sesgos reportada en la informacion disponible.
- Evaluacion limitada: los benchmarks publicados se reducen a GSM8K con 100 preguntas y una verificacion de 8 preguntas; IFEval no se ejecuto y las puntuaciones no son comparables con las de IBM (92,49).
- Rendimiento en movil medido en un unico dispositivo (Galaxy S26, 5,3-5,4 tok/s); el Pixel 8a fallo por falta de memoria, lo que limita el despliegue a terminales de gama alta con 12 GB.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base de IBM y de los datos de entrenamiento, no detalladas en la informacion disponible.
- La conversion es de la comunidad (litert-community), no oficial de IBM; las actualizaciones del runtime litert-lm pueden afectar la compatibilidad (probado con 0.18.0 y 0.17.1).
- La model card recomienda usar el archivo int4 para GPU de Mac o Android con 12 GB y el int8 para CPU de ordenador; elegir mal el archivo reduce el rendimiento o impide la ejecucion en el dispositivo.
- Los archivos `.litertlm` requieren el runtime LiteRT-LM; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/litert-community/granite-4.1-8b
- Archivo int4: https://huggingface.co/litert-community/granite-4.1-8b/blob/main/granite-4.1-8b_int4.litertlm
- Archivo int8: https://huggingface.co/litert-community/granite-4.1-8b/blob/main/granite-4.1-8b_int8.litertlm
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b
- Modelo 3B convertido: https://huggingface.co/litert-community/granite-4.1-3b
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Script de verificacion de calidad: https://github.com/john-rocky/hf-to-litertlm/blob/main/scripts/verify_quality.py

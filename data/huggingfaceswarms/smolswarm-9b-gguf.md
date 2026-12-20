# HuggingFaceSwarms/SmolSwarm-9B-GGUF

## Resumen

SmolSwarm-9B-GGUF es la distribucion en formato GGUF de SmolSwarm-9B, un modelo de 8.953.803.264 parametros desarrollado por HuggingFaceSwarms y obtenido mediante ajuste fino de Qwen3.5-9B. El objetivo del modelo no es solo resolver tareas de forma aislada, sino colaborar con copias de si mismo: varios agentes abordan el mismo problema matematico en paralelo y coordinan sus resultados a traves de un tablero de mensajes compartido. El repositorio GGUF incluye una conversion BF16 de referencia, ocho cuantizaciones, el proyector de vision y la matriz de importancia usada para generar las cuantizaciones.

La relevancia practica de esta publicacion reside en que permite ejecutar el modelo en local con llama.cpp, con opciones que van desde 5,68 GB (Q4_K_M) hasta 17,92 GB (BF16), lo que lo hace accesible a GPU de consumo. El modelo soporta hasta 262.144 tokens de contexto, aunque la configuracion de ejemplo documentada usa 8.192 tokens para mantener bajo el consumo de memoria. La licencia es Apache 2.0 y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-9B (familia etiquetada como `qwen3_5`); detalles finos no disponibles |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 262.144 tokens; ejemplo documentado con `-c 8192` |
| Tipos de cuantizacion | BF16, Q4_K_M, Mixed-Q4_K_XL, Q5_K_M, Mixed-Q5_K_XL, Q6_K, Mixed-Q6_K_XL, Q8_0, Mixed-Q8_K_XL |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); 32 bloques y 427 tensores por fichero de lenguaje |

Tabla de ficheros publicados (tamanos en GB decimales):

| Fichero | GB | Contenido |
|---|---:|---|
| SmolSwarm-9B-BF16.gguf | 17,92 | Conversion BF16 con 177 tensores F32 retenidos |
| SmolSwarm-9B-Q4_K_M.gguf | 5,68 | Q4_K_M con salida Q6_K |
| SmolSwarm-9B-Mixed-Q4_K_XL.gguf | 5,97 | Base Q4_K_M con 10 IQ4_XS y 48 tensores F16 |
| SmolSwarm-9B-Q5_K_M.gguf | 6,58 | Q5_K_M con salida Q6_K |
| SmolSwarm-9B-Mixed-Q5_K_XL.gguf | 6,74 | Base Q5_K_M con 86 Q6_K y 48 F16 |
| SmolSwarm-9B-Q6_K.gguf | 7,46 | Q6_K con 72 tensores Q8_0 |
| SmolSwarm-9B-Mixed-Q6_K_XL.gguf | 8,76 | Base Q6_K con 72 F16 |
| SmolSwarm-9B-Q8_0.gguf | 9,53 | 250 matrices Q8_0 |
| SmolSwarm-9B-Mixed-Q8_K_XL.gguf | 12,97 | Base Q8_0 con 117 F16, incluidas embeddings y salida |
| mmproj-BF16.gguf | 0,92 | Proyector de vision BF16 |
| smolswarm-imatrix.gguf | 0,005 | Matriz de importancia (estadisticas de activacion) |

## Arquitectura y entrenamiento

SmolSwarm-9B es un ajuste fino de Qwen3.5-9B orientado a la colaboracion multi-agente. La model card indica que varios agentes trabajan en paralelo sobre el mismo problema matematico y se coordinan mediante un tablero de mensajes compartido; el modelo esta entrenado para desempenar su papel dentro de ese protocolo. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

El dataset asociado es `HuggingFaceSwarms/FineSwarms-Math`, lo que confirma el enfoque en matematicas. El modelo fue entrenado y evaluado con el modo de razonamiento desactivado (`--reasoning off`), y la configuracion de muestreo de referencia es temperatura 1.0, top-p 1.0 y top-k 40. Las cuantizaciones `Mixed-*` son builds propios modelados sobre los disenos de tensores de las cuantizaciones UD de Unsloth, sin ser publicaciones oficiales de Unsloth.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento matematico y resolucion de problemas, con enfasis en colaboracion entre agentes.
- Coordinacion multi-agente mediante tablero de mensajes compartido: el modelo esta ajustado para operar como miembro de un equipo de copias de si mismo.
- Capacidad de vision mediante el proyector `mmproj-BF16.gguf` (el modelo de texto funciona sin el).
- Contexto largo de hasta 262.144 tokens, adecuado para transcripciones extensas de swarm.
- Compatible con endpoints (`endpoints_compatible`) y con el servidor OpenAI-compatible de llama.cpp.
- Etiquetas think presentes en el formato de chat, aunque el modelo se entrena y evalua con el razonamiento desactivado.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Resolucion colaborativa de problemas matematicos: desplegar varias instancias del modelo con pi-swarm para que aborden el mismo problema en paralelo y contrasten resultados en un tablero compartido, aprovechando el ajuste especifico para ese protocolo.
- Inferencia local en estaciones de trabajo: usar la cuantizacion Q4_K_M (5,68 GB) con llama-server para disponer de un asistente matematico en ingles sin depender de la nube.
- Analisis de documentos extensos con contexto largo: aprovechar la ventana de hasta 262.144 tokens para procesar transcripciones o informes largos, elevando `-c` por encima de los 8.192 tokens del ejemplo.
- Flujos con entrada de imagenes: cargar `mmproj-BF16.gguf` junto al modelo de texto para tareas que combinen imagen y razonamiento matematico, como interpretar graficos o enunciados escaneados.
- Evaluacion y experimentacion en investigacion sobre sistemas multi-agente: el modelo y el dataset FineSwarms-Math permiten reproducir y comparar protocolos de coordinacion entre agentes.
- Integracion en pipelines con API compatible con OpenAI: el servidor de llama.cpp expone una interfaz compatible, lo que facilita sustituir llamadas a APIs externas en prototipos de agentes.
- Despliegue en entornos con recursos limitados: las variantes Q4_K_M y Mixed-Q4_K_XL (menos de 6 GB) permiten ejecutar el modelo en GPU de consumo con cuantizacion agresiva manteniendo el formato de chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha de SmolSwarm-9B para los datos de evaluacion, pero esos numeros no aparecen en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni overhead): aproximadamente 5,7 GB con Q4_K_M, 6,6 GB con Q5_K_M, 7,5 GB con Q6_K, 9,5 GB con Q8_0 y 17,9 GB con BF16. El proyector de vision anade unos 0,92 GB si se usa.
- GPU recomendadas: H100 o A100 para BF16 y contextos muy largos; RTX 4090 (24 GB) para Q8_0 o BF16 con contexto moderado; RTX 4080/4070 Ti (16 GB) para Q6_K o Q8_0; RTX 4060 Ti 16 GB o RTX 4070 (12 GB) para Q4_K_M y Q5_K_M.
- Cabe en GPU de consumo: si, con las cuantizaciones Q4_K_M a Q8_0 en tarjetas de 8-24 GB; la variante BF16 requiere al menos 20 GB libres para pesos mas overhead.
- Opciones de despliegue: llama.cpp (probado con el build b9354), llama-server con API compatible con OpenAI, llama-cli, y pi-swarm como extension de Pi para equipos de agentes locales. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La configuracion de ejemplo usa `-ngl 99` (todas las capas en GPU) y `-c 8192` para mantener bajo el consumo de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolSwarm-9B-GGUF | 8.953.803.264 | Hasta 262.144 tokens | Multi-agente y matematicas (fine-tune de Qwen3.5-9B) | Apache 2.0 | GGUF en Hugging Face, 18.077 descargas, 22 likes |
| SmolSwarm-9B | 8.953.803.264 | Hasta 262.144 tokens | Igual, pesos originales | Apache 2.0 | Repositorio base en Hugging Face |
| Qwen3.5-9B | no disponible en la informacion | no disponible | Modelo base generalista | no disponible | Modelo base referenciado |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a su version original.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al ser un fine-tune de Qwen3.5-9B y entrenarse solo en ingles con un dataset matematico, es previsible un sesgo hacia ese dominio y idioma.
- Riesgo de alucinacion: no se cuantifica; el modelo esta especializado en matematicas y coordinacion multi-agente, por lo que su comportamiento fuera de ese dominio no esta validado.
- Limitaciones de contexto e idioma: solo ingles declarado; el contexto de 262.144 tokens es soportado por el modelo, pero la configuracion de ejemplo usa 8.192 tokens y las transcripciones de swarm pueden requerir elevarlo, con el coste de memoria correspondiente.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; conviene revisar las condiciones del modelo base Qwen3.5-9B si se redistribuye.
- Caveats para produccion: el modelo se entrena y evalua con el razonamiento desactivado (`--reasoning off`), por lo que activar el modo think puede degradar los resultados respecto a la configuracion de referencia. Las cuantizaciones `Mixed-*` no son publicaciones oficiales de Unsloth. La matriz de importancia y el proyector de vision son ficheros auxiliares que deben descargarse por separado. No se documenta soporte de tool calling, lo que limita su uso en pipelines de agentes que dependan de function calling.

## Enlaces

- Repositorio GGUF: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B-GGUF
- Modelo base SmolSwarm-9B: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Blog: https://huggingface.co/blog/smolswarm
- Codigo: https://github.com/huggingface/smol-swarm
- pi-swarm: https://github.com/huggingface/pi-swarm
- Dataset FineSwarms-Math: https://huggingface.co/datasets/HuggingFaceSwarms/FineSwarms-Math
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit de llama.cpp probado (b9354): https://github.com/ggml-org/llama.cpp/commit/9777256c3130fa3201327bfab44bae187f7caea2
- Demo pi-swarm: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B-GGUF/resolve/main/figures/pi-swarm-demo.mp4

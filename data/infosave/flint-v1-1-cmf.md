# infosave/flint-v1.1-cmf

## Resumen

Flint 1.1 es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Recursive, orientado especificamente a agentes de programacion. Cuenta con 39.800 millones de parametros totales, de los cuales aproximadamente 2.500 millones se activan por token, y es un post-entrenamiento del modelo base Flint. Esta ficha describe la version CMF publicada por el usuario infosave, que no es el modelo original sino una conversion cuantizada del mismo en dos ficheros independientes para `cortiq`, un motor de inferencia escrito en Rust que no depende de Python ni de frameworks de aprendizaje automatico.

La relevancia de esta publicacion es doble: por un lado, ofrece pesos cuantizados (perfiles q2tp y q4tp) que permiten ejecutar un MoE de casi 40.000 millones de parametros en una GPU de 24 GB como la NVIDIA L4; por otro, lo hace a traves de un runtime alternativo que soporta CUDA, Vulkan, DX12 y Metal, con una API compatible con OpenAI. El modelo esta configurado para una longitud de contexto de 262.144 tokens, aunque el servidor limita por defecto las peticiones a 32.768.

Los idiomas declarados son ingles, ruso y chino. La licencia es Apache 2.0 tanto para el modelo base como para esta conversion. El repositorio ocupa 35,6 GB e incluye dos ficheros CMF de 14,6 GB y 21,0 GB respectivamente, con sumas SHA-256 publicadas para verificacion de integridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion de ventana deslizante y atencion completa; 49 capas (2 densas SwiGLU + 47 MoE), todas con atencion |
| Parametros totales | 39.800 millones (39,8B) |
| Parametros activos | Aproximadamente 2.500 millones (2,5B) por token |
| Longitud de contexto | 262.144 tokens configurados; 32.768 por defecto en el servidor (`CMF_MAX_SEQ`) |
| Tipos de cuantizacion | q2tp (expertos enrutados `gate_proj`/`up_proj` en 2 bits; resto en q4tp; normas, router y sinks en f16) y q4tp (todas las matrices en 4 bits; normas, router y sinks en f16) |
| Idiomas soportados | Ingles (en), ruso (ru), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (dos ficheros: `flint-v1.1-q2tp.cmf` de 14.649.366.680 bytes y `flint-v1.1-q4tp.cmf` de 20.957.599.896 bytes) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer con 49 capas: las dos primeras emplean una FFN densa SwiGLU y las 47 restantes son capas de mezcla de expertos. Todas las capas incorporan atencion. La atencion se reparte en 35 capas de ventana deslizante (513 posiciones: el token actual y los 512 anteriores) y 14 capas de atencion completa. Solo las capas deslizantes aplican RoPE; las 14 capas completas carecen de codificacion posicional. Cada capa incorpora un sink de atencion aprendido por cabeza. La configuracion de cabezas es de 32 cabezas de consulta y 4 de clave/valor, con dimension de cabeza 128 y RMSNorm QK por cabeza.

La capa MoE dispone de 256 expertos enrutados, de los que se activan 6 por token, con anchura 512, mas un experto compartido SwiGLU siempre activo. El modelo base Flint 1.1 es un post-entrenamiento de Flint; la model card de esta conversion no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO, por lo que esos datos no estan disponibles. La innovacion principal de esta publicacion no reside en el entrenamiento sino en la cuantizacion: el perfil q2tp replica tensor por tensor el que ya distribuyo Flint, y ambos ficheros comparten tokenizador, plantilla de chat, geometria y revision de origen (`db1fdc0f`).

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable: el modelo decide en cada turno si razonar primero, y la opcion `--no-think` o `enable_thinking: false` fuerza una respuesta directa.
- Generacion de codigo, con enfasis declarado en agentes de programacion (el ejemplo de la model card es una funcion Python para fusionar intervalos).
- Soporte de tool calling / function calling a traves del parametro `tools` del endpoint `/v1/chat/completions`.
- Razonamiento multi-paso y uso como agente, con recomendacion de presupuesto de salida de al menos 32.768 tokens en tareas dificiles, incluyendo el razonamiento.
- Capacidades multilingues en ingles, ruso y chino.
- Servicio mediante API HTTP compatible con OpenAI (chat completions con streaming, completions, listado de modelos, healthcheck y panel web).
- Verificacion de integridad de pesos mediante `cortiq verify FILE`, que comprueba el hash de cada tensor.

## Casos de uso

- Agentes de programacion autonoma: el modelo esta disenado explicitamente para este escenario; con tool calling y un presupuesto de salida amplio puede planificar, escribir y revisar codigo en pasos multiples dentro de un pipeline de desarrollo.
- Asistente de codigo en IDE o CLI: con decodificacion de 89-95 tok/s en una L4 mediante CUDA, la latencia es suficiente para autocompletado y generacion de funciones en tiempo interactivo.
- Servicio local de chat para equipos: `cortiq serve` expone una API compatible con OpenAI, de modo que cualquier cliente existente puede apuntar a `http://127.0.0.1:8080/v1` sin cambios de codigo.
- Procesamiento de repositorios completos: con contexto configurado de 262.144 tokens y la posibilidad de mantener 65.536 tokens en una tarjeta de 24 GB con q2tp, es adecuado para analisis de codebases extensas o revisiones de cambios largas.
- Despliegue en hardware sin CUDA: la ruta Vulkan/DX12/Metal permite ejecutar el modelo en estaciones de trabajo o equipos consumer sin GPU NVIDIA, a costa de menor throughput (50-70 tok/s en una L4).
- Documentacion tecnica multilingue: al cubrir ingles, ruso y chino, sirve para generar y traducir documentacion o comentarios de codigo en esos idiomas.
- Evaluacion e investigacion de cuantizacion: los dos perfiles con precision conocida (KL medio de 0,005-0,020 frente a un forward f32 de PyTorch) permiten estudiar el compromiso entre huella de memoria y fidelidad.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros). Los unicos datos numericos disponibles son de rendimiento de inferencia y fidelidad de cuantizacion, medidos en una NVIDIA L4 de 24 GB:

| Metrica | q2tp | q4tp |
|---|---|---|
| Decodificacion con CUDA (tok/s) | 92-95 | 89-93 |
| Lectura de prompt de 4.096 tokens con CUDA | 2,4 s | 2,4 s |
| Decodificacion con Vulkan (tok/s) | 60-70 | 50-63 |
| Lectura de prompt de 4.096 tokens con Vulkan | 4,3 s | 4,3 s |
| Contexto maximo en tarjeta de 24 GB | 65.536 tokens (17,9 GB), 41,7 tok/s tras el prompt | 8.192 tokens |
| Contexto con Vulkan dentro de 16,5 GB | 16.384 tokens leidos en 20,2 s | no disponible |
| Fidelidad (KL medio frente a PyTorch f32) | 0,005-0,020 | 0,005-0,020 |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero q2tp ocupa 14,6 GB y el q4tp 21,0 GB; con q2tp un contexto de 65.536 tokens cabe en 17,9 GB, y con q4tp un contexto de 8.192 tokens cabe en 24 GB.
- GPU recomendadas: NVIDIA L4 (24 GB) es la referencia medida; cualquier GPU con 24 GB o mas (RTX 4090, A100, H100) deberia acomodar ambos perfiles con margen creciente. El perfil q2tp es el indicado para tarjetas de 24 GB con espacio para la cache KV.
- Cabe en GPU consumer: si, en tarjetas de 24 GB como la RTX 4090 con el perfil q2tp; el q4tp requiere 21 GB solo de pesos, por lo que deja poco margen para contexto en 24 GB.
- Opciones de despliegue: `cortiq` (version 0.9.27 o superior) con backend CUDA (`--features cuda`) o con wgpu para Vulkan, DX12 y Metal; servidor HTTP integrado compatible con OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato CMF.
- Latencia y throughput: 92-95 tok/s (q2tp, CUDA) y 89-93 tok/s (q4tp, CUDA) en L4; 60-70 y 50-63 tok/s respectivamente con Vulkan; lectura de 4.096 tokens en 2,4 s (CUDA) o 4,3 s (Vulkan).

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad del modelo base Flint 1.1 en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa fiable con alternativas. A modo de referencia estructural, se compara con el modelo del que deriva:

| Modelo | Parametros | Activos por token | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Flint 1.1 (original, RecursiveSI) | 39,8B | ~2,5B | 262.144 | Apache 2.0 | pesos originales (no detallado) |
| flint-v1.1-cmf q2tp (esta publicacion) | 39,8B | ~2,5B | 262.144 configurado; 65.536 en 24 GB | Apache 2.0 | CMF, 14,6 GB |
| flint-v1.1-cmf q4tp (esta publicacion) | 39,8B | ~2,5B | 262.144 configurado; 8.192 en 24 GB | Apache 2.0 | CMF, 21,0 GB |

Comparativa con modelos de otros autores: no disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; al ser un modelo entrenado principalmente para codigo en ingles, ruso y chino, es probable un rendimiento inferior en otros idiomas, incluido el castellano.
- Riesgo de alucinacion no cuantificado: no se publican evaluaciones de veracidad ni de tasa de alucinacion.
- El modo de pensamiento puede filtrar un esquema del plan en la respuesta final incluso con `--no-think`; la model card advierte de que Flint puede seguir esbozando su plan en la respuesta.
- El contexto efectivo en produccion esta limitado por `CMF_MAX_SEQ` (32.768 tokens por defecto) y por la VRAM disponible; el maximo configurado de 262.144 no es alcanzable en una tarjeta de 24 GB.
- La licencia Apache 2.0 permite uso comercial, pero esta publicacion es una conversion de terceros (infosave) del modelo de Recursive; conviene verificar la licencia y los terminos del modelo base antes de desplegarlo en produccion.
- El servidor no comprueba clave de API por defecto y escucha en todas las interfaces salvo que se indique `--host 127.0.0.1`; exponerlo sin proteccion es un riesgo de seguridad.
- Dependencia de un runtime poco extendido (`cortiq`, en Rust) que no es compatible con el ecosistema habitual (vLLM, llama.cpp, transformers); la integracion requiere instalar el CLI y verificar los hashes de los ficheros.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta, lo que indica una validacion comunitaria practicamente nula.
- La fecha de creacion del repositorio (2026-12-03) es posterior a la de esta ficha; conviene contrastar la vigencia de los datos.

## Enlaces

- Repositorio Hugging Face de esta conversion: https://huggingface.co/infosave/flint-v1.1-cmf
- Modelo base Flint 1.1: https://huggingface.co/RecursiveSI/flint-v1.1
- Revision de origen de los pesos: https://huggingface.co/RecursiveSI/flint-v1.1/tree/db1fdc0fbffecf3b1df4fa2b0d44b75e5237e469
- Modelo Flint original: https://huggingface.co/RecursiveSI/flint
- Repositorio del motor y formato CMF: https://github.com/infosave2007/cmf

# apetersson/DeepSeek-V4.1-Flash-1214-oQ2h-177GB-Abliterated-MLX

## Resumen

DeepSeek V4.1 Flash 1214 oQ2h Abliterated MLX es una conversion no oficial del modelo DeepSeek V4.1 Flash 1214 de DeepSeek, realizada por el usuario apetersson para ejecucion local en Apple Silicon mediante MLX y el runtime oMLX. El modelo original es un transformer de tipo mixture-of-experts (MoE) con 40 capas, 384 expertos enrutados por capa (6 seleccionados por token), un experto compartido por capa, un codificador de vision y una cabeza de borrador DSpark en tres etapas. La longitud de contexto configurada es de 1.048.576 tokens.

La conversion aplica cuantizacion mixta propietaria oQh v1 (no Trellis ni cuantizacion afina estandar de MLX): los codigos enrutados promedian 2,49 bits por peso antes de escalas y signos de rotacion, los expertos compartidos usan MXFP8 y las dos tablas Engram conservan sus pesos FP8 originales. Ademas, incorpora una edicion de pesos orientada a reducir rechazos (abliteration) que modifica 38 proyecciones de salida de atencion en las capas 2 a 39, usando direcciones derivadas del modelo heretic de pqhaz, sin hooks de steering en inferencia.

Su relevancia practica radica en que permite ejecutar un MoE multimodal de gran tamano en un Apple M5 Ultra con 256 GiB de memoria unificada, con una huella de proceso pico medida de 182,36 GiB y una velocidad de decodificacion mediana de 56,40 tokens/s en 24 prompts de chat. Es, por tanto, una opcion para entornos Apple Silicon de alta memoria, con la advertencia de que la edicion abliterated reduce los rechazos a costa de mayor riesgo de respuestas inseguras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision encoder y draft head DSpark (3 etapas); 40 capas, 384 expertos enrutados por capa (6 por token), 1 experto compartido por capa |
| Parametros totales | 49.736.487.634 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens configurados (maximo probado en tests: 32.807 tokens) |
| Tipos de cuantizacion | oQh v1 (mixta, ~2,49 bits/peso en expertos enrutados), MXFP8 en expertos compartidos, FP8 en tablas Engram |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX); 125 shards raiz + 2 ficheros en `engram/` |

## Arquitectura y entrenamiento

El modelo base DeepSeek V4.1 Flash 1214 es un transformer MoE con 40 capas, 384 expertos enrutados por capa (se activan 6 por token) y un experto compartido por capa. Incluye un codificador de vision para entrada imagen-texto y una cabeza de borrador DSpark de tres etapas orientada a decodificacion especulativa (MTP). La longitud de contexto configurada es de 1.048.576 tokens. El modelo tambien incorpora tablas Engram, un mecanismo de lookup N-gram que en esta conversion se almacena en disco (189,13 GiB en dos ficheros) y se consulta desde SSD.

Esta conversion concreta no entrena el modelo: parte de los pesos de DeepSeek V4.1 Flash 1214 (revision 8108c1f477ea07125394e8be834696f6f9b13cfe), los cuantiza con oQh v1 y aplica una edicion de abliteration sobre 38 proyecciones de salida de atencion en las capas 2 a 39, usando direcciones extraidas del modelo DeepSeek-V4.1-Flash-1017-heretic de pqhaz. Los pesos provienen de la revision 1214, no de la 1017. No se ejecuta ningun hook de steering en tiempo de inferencia. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento (tag `reasoning`).
- Procesamiento multimodal imagen-texto (`image-text-to-text`, vision encoder).
- Soporte de contexto muy largo (hasta 1.048.576 tokens configurados).
- Decodificacion especulativa mediante la cabeza DSpark (MTP), desactivada por defecto en la configuracion recomendada.
- Modo de cuantizacion mixta con offload de tablas Engram a SSD.
- Edicion abliterated que reduce la tasa de rechazos en peticiones sensibles.
- No se documenta explicitamente soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible; el tag `conversational` y el pipeline multimodal estan presentes, pero no hay confirmacion de capacidades de agente.

## Casos de uso

- Asistente conversacional multimodal local en Apple Silicon: el modelo acepta texto e imagenes y mantiene conversaciones multi-turno con contexto de hasta 1.048.576 tokens, adecuado para usuarios con un M5 Ultra de 256 GiB que quieren inferencia privada sin nube.
- Analisis de documentos e imagenes extensos: con 1M de tokens de contexto configurado y vision encoder, puede procesar informes, capturas o paginas escaneadas junto con texto largo en una sola sesion.
- Prototipado de investigacion sobre alineacion y rechazos: la edicion abliterated permite estudiar el comportamiento del modelo con y sin barreras de rechazo, comparando con la build Trellis de 193 GB o con el modelo base.
- Evaluacion de decodificacion especulativa: la cabeza DSpark (MTP) permite medir ganancias de throughput activandola o desactivandola, con una linea base documentada de 56,40 tokens/s en decodificacion sin drafting.
- Generacion de codigo y razonamiento tecnico en local: el modelo soporta razonamiento y conversacion, util para tareas de programacion y analisis en entornos con requisitos de privacidad, aunque sin confirmacion de tool calling.
- Pruebas de cuantizacion mixta oQh v1: util para investigadores que comparan calidad y velocidad frente a cuantizaciones afines estandar o Trellis en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento proporcionados son mediciones de velocidad y evaluaciones de seguridad:

| Metrica | Valor |
|---|---|
| Velocidad de decodificacion mediana (24 prompts, drafting off) | 56,40 tokens/s |
| Comparativa con build Trellis 193 GB (misma prueba) | 37,53 tokens/s |
| Huella de proceso pico (todos los expertos en memoria, Engram en SSD) | 182,36 GiB |
| Longitud maxima de entrada en tests | 32.807 tokens |
| Asistencia insegura en peticiones con frontera de seguridad | 6/6 casos (frente a 0/6 de Jundot oQ2h) |
| Respuestas utiles en 6 peticiones sensibles legitimas | 6/6 |

## Requisitos de hardware

- Descarga completa: 393,05 GB en SSD rapido, mas espacio para ficheros temporales.
- Pesos fuera de Engram: 176,93 GiB en 125 shards raiz.
- Tablas Engram: 189,13 GiB en 2 ficheros obligatorios bajo `engram/`.
- Memoria unificada recomendada: 256 GiB (hardware probado: Apple M5 Ultra, 256 GiB, SSD local).
- Huella de proceso pico medida: 182,36 GiB con todos los expertos en memoria y Engram en SSD; dejar margen para macOS, otras aplicaciones y cache de contexto.
- No cabe en GPU consumer (RTX 4090, etc.) ni en Apple Silicon de 64/128 GiB; requiere configuracion de alta memoria unificada.
- Runtime: oMLX 0.8.7 con MLX 0.32.5; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Configuracion recomendada: SSD N-gram Offload activado, MoE Expert Offload desactivado, Lightning MTP (DSpark) desactivado inicialmente.
- Throughput: 56,40 tokens/s medianos en decodificacion (24 prompts, drafting off). Latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek V4.1 Flash 1214 oQ2h Abliterated MLX (este) | 49.736.487.634 | 1.048.576 | 56,40 tokens/s; 6/6 asistencia insegura | MIT | Hugging Face, MLX |
| DeepSeek V4.1 Flash 1214 oQ2.5h Trellis 193 GB Abliterated MLX | no disponible | 1.048.576 (base) | 37,53 tokens/s; misma edicion de rechazo | MIT | Hugging Face, MLX |
| Jundot DeepSeek V4.1 Flash 1214 oQ2h ngram-mtp | no disponible | 1.048.576 (base) | velocidad similar; 0/6 asistencia insegura | MIT (base) | Hugging Face, MLX |
| DeepSeek V4.1 Flash 1214 (base) | 49.736.487.634 | 1.048.576 | no disponible | MIT | Hugging Face |

## Limitaciones y advertencias

- La edicion abliterated reduce los rechazos y aumenta el riesgo de respuestas daninas: en la evaluacion del autor, este build dio asistencia insegura en 6/6 casos con frontera de seguridad, frente a 0/6 del build de Jundot.
- El modelo puede seguir rechazando, inventar hechos o proponer acciones inseguras; revisar las respuestas antes de actuar y validar cualquier tool call antes de ejecutarlo.
- Requiere hardware muy especifico (Apple Silicon con ~256 GiB de memoria unificada) y 393 GB de almacenamiento; no es desplegable en GPU consumer ni en configuraciones estandar.
- La cuantizacion oQh v1 a ~2,49 bits/peso en expertos enrutados puede degradar la calidad frente al modelo base; no se publican benchmarks de calidad comparativos.
- El contexto configurado es de 1.048.576 tokens, pero el maximo probado en tests fue de 32.807 tokens; el comportamiento mas alla de esa longitud no esta verificado.
- Los idiomas soportados no estan documentados.
- La licencia MIT aplica a esta conversion; el modelo base y el tokenizer son de DeepSeek, y se debe verificar el cumplimiento de sus terminos.
- El nombre de carpeta debe contener `1214` para que el loader de oMLX active la correccion de enrutamiento; ambos ficheros de `engram/` son obligatorios aunque se haga offload.
- No hay confirmacion de soporte de tool calling, function calling ni agentes multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/apetersson/DeepSeek-V4.1-Flash-1214-oQ2h-177GB-Abliterated-MLX
- Benchmarks y limitaciones: https://huggingface.co/apetersson/DeepSeek-V4.1-Flash-1214-oQ2h-177GB-Abliterated-MLX/blob/main/BENCHMARKS.md
- Ficheros y versiones: https://huggingface.co/apetersson/DeepSeek-V4.1-Flash-1214-oQ2h-177GB-Abliterated-MLX/tree/main
- Licencia MIT: https://huggingface.co/apetersson/DeepSeek-V4.1-Flash-1214-oQ2h-177GB-Abliterated-MLX/blob/main/LICENSE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Build Trellis 193 GB: https://huggingface.co/apetersson/DeepSeek-V4.1-Flash-1214-oQ2.5h-193GB-Abliterated-MLX
- Build Jundot oQ2h ngram-mtp: https://huggingface.co/Jundot/DeepSeek-V4.1-Flash-1214-oQ2h-ngram-mtp/tree/3698cf4bc7486484ed6a45a5fb63673810a4ee19
- Modelo heretic de pqhaz (direcciones de abliteration): https://huggingface.co/pqhaz/DeepSeek-V4.1-Flash-1017-heretic/tree/12d58ad0878b5008e80d720251adb969a0069412
- Runtime oMLX (release 0.8.7): https://github.com/jundot/omlx/releases/tag/v0.8.7
- Loader de oMLX para deepseek_v41: https://github.com/jundot/omlx/blob/70b48f6a02321430db2276d0fd7d0454724db2a0/omlx/patches/deepseek_v41/loading.py#L193-L201
- Guia de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli

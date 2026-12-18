# amynporb/Qwen4-35B-A3B-Hermes

## Resumen

Qwen4-35B-A3B-Hermes es una reproduccion cuantizada del modelo base Qwen/Qwen4-35B-A3B (arquitectura MoE multimodal de Qwen) fusionada con un adaptador de instrucciones de la comunidad Hermes y empaquetada para el runtime NInfer. El autor es el usuario de Hugging Face amynporb, y el artefacto esta orientado a despliegue de agentes sobre una unica GPU de 24 GB (RTX 3090), con vision y decodificacion especulativa mediante cabeza MTP habilitadas.

El modelo combina pesos de texto cuantizados a IQ3_S (generados con llama.cpp e imatrix), una torre de vision en BF16 procedente de un proyecto comunitario y una tabla n-gram/PLE separada en BF16 que se sirve desde RAM del host. La ventana de contexto declarada en la configuracion de servicio alcanza 262.144 tokens con KV en int8, lo que lo hace relevante para flujos agenticos de contexto largo en hardware de consumo.

La ficha se basa exclusivamente en la informacion publicada en el repositorio de Hugging Face; los datos no presentes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4MoeForConditionalGeneration), 40 capas, hidden 2048, 256 expertos por capa con top-k 8, full_attention_interval=4, ngram_size=3 |
| Parametros totales | 56.376.690.560 (metadatos del Hub); ~35B en el modelo base segun el nombre |
| Parametros activos | No disponible (top-k 8 sobre 256 expertos por capa; el nombre indica A3B, ~3B activos) |
| Longitud de contexto | 262.144 tokens (configuracion de servicio con KV int8, 2 slots) |
| Tipos de cuantizacion | IQ3_S (texto), BF16 (torre de vision y tabla n-gram/PLE), Q8_0 en el mmproj de origen |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | .ninfer (runtime NInfer) y GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 capas con 256 expertos por capa y enrutamiento top-k 8, con atencion completa cada 4 capas (full_attention_interval=4) y un mecanismo de n-gramas con ngram_size=3. Sobre el se aplico un adaptador LoRA de rango 32 y alpha 64 (escala 2.0) limitado exclusivamente a las proyecciones de atencion q/k/v/o de las capas 3, 7, 11, ..., 39 (40 tensores en total). La fusion se realizo en BF16 con Scale-QLoRA: se parchearon 40/40 objetivos y los 1426 tensores no objetivo quedaron byte-identicos, con un error relativo maximo de 1.042e-04.

La cuantizacion a IQ3_S se hizo con llama.cpp (ggml 4897f07) usando una imatrix publica. La torre de vision proviene de un mmproj GGUF Q8_0 y se almacena en BF16 (~0.45B parametros, 333 tensores). La tabla n-gram/PLE (20.48B parametros, forma [128, 160003584]) se mantiene como artefacto BF16 separado y se sirve desde RAM del host. Se incluye tambien el bloque de prediccion multi-token (MTP). No se detallan en la informacion disponible los datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas no especificados (idiomas no disponibles).
- Razonamiento y ejecucion de tareas agenticas de multiples pasos (evaluado en Terminal-Bench 2.1).
- Procesamiento de imagen y texto (pipeline image-text-to-text): la torre de vision responde correctamente a entradas visuales (prueba con imagen de cuadrado rojo respondida como "42").
- Contexto largo de hasta 262.144 tokens con KV en int8 y dos slots concurrentes.
- Decodificacion especulativa mediante cabeza MTP (multi-token prediction).
- Soporte de servidor compatible con API de chat estilo OpenAI (openai_chat_completions) a traves de NInfer.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Agentes autonomos de terminal: el modelo fue evaluado con el harness Harbor 0.28.0 y el agente Pi sobre la suite Terminal-Bench 2.1 (89 tareas), obteniendo 6 tareas resueltas; es adecuado para tareas de shell, gestion de ficheros y scripting en un unico RTX 3090.
- Asistente conversacional de contexto largo: con 262.144 tokens de ventana y KV int8, puede mantener conversaciones multi-turno extensas o analizar documentos largos sin truncar.
- Analisis de imagenes en flujos de trabajo: la torre de vision en BF16 permite responder preguntas sobre capturas, diagramas o imagenes dentro de un pipeline de texto e imagen.
- Despliegue en hardware de consumo: cabe en 24 GB de VRAM (23.1 GiB usados en la prueba), lo que permite servir el modelo en una RTX 3090 sin infraestructura de datacenter.
- Servicio concurrente de baja latencia: con --max-concurrency 2 y ~120 tok/s por sesion (~240 tok/s agregados), es util para prototipos de API o entornos de desarrollo compartidos.
- Reproduccion y auditoria de cuantizaciones: el repositorio incluye scripts de merge, cuantizacion, conversion y verificacion, util para validar integridad de pesos y trazabilidad de artefactos.
- Experimentacion con decodificacion especulativa: la inclusion de la cabeza MTP permite medir el impacto de la prediccion multi-token en throughput sobre el runtime NInfer.

## Benchmarks y rendimiento

Resultados declarados por el autor, verificados el 2026-12-15 en 1x RTX 3090 con --max-context 262144 --kv-dtype int8 --max-concurrency 2 --vision --vision-residency overlay y la tabla n-gram BF16 desde RAM:

| Prueba | Resultado |
|---|---|
| Contexto | 262.144 tokens; KV 524.288 int8; 2 slots |
| Texto | "PONG" a 210 tok/s |
| Vision | Respondio "42" a una imagen de cuadrado rojo |
| Velocidad (stream unico, generacion de 256 tokens) | 186.3 tok/s |
| Concurrencia 2 | Ambas HTTP 200 en ~0.9 s, ~120 tok/s cada una (~240 tok/s agregados) |
| Memoria GPU | 23.1 GiB / 24 GiB (runtime 6.88 GiB, ~1.0 GiB libre) |
| Integridad del merge | 40/40 objetivos de atencion parcheados; 1426/1426 tensores no objetivo byte-identicos; peor error relativo 1.042e-04 |
| Transferencia de artefactos | .ninfer de 16.922.504.960 B y tabla de 40.960.921.600 B descargados byte-exactos (aria2c) |

Terminal-Bench 2.1 (Harbor 0.28.0, agente pi 1.10.0, 89 tareas, un intento cada una):

| Metrica | Resultado |
|---|---|
| Recompensa media (Harbor) | 0.0698 |
| Tareas aprobadas (recompensa 1.0) | 6 / 89 |
| Tareas con recompensa 0.0 | 80 |
| Excepciones | 4 (1 timeout de agente, 1 timeout de setup, 2 salidas no cero) |
| Tiempo total | 3 h 44 m 38 s |
| Tokens | 17.400.589 entrada (16.920.587 en cache), 551.117 salida |

Tareas aprobadas: break-filter-js-from-html, build-pmars, cancel-async-tasks, configure-git-webserver, count-dataset-tokens, crack-7z-hash. El harness CLI de Hermes no llego a una ejecucion puntuada por fallos de compatibilidad del propio harness; la puntuacion es con el agente Pi y se reporta tal cual.

## Requisitos de hardware

- VRAM estimada para inferencia: ~23.1 GiB en la configuracion de servicio probada (texto IQ3_S, vision BF16, KV int8, 2 slots) sobre una GPU de 24 GB.
- GPU recomendadas: RTX 3090 (24 GB) es el objetivo declarado y validado; no se han publicado mediciones en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, en RTX 3090 de 24 GB; el margen libre es de ~1.0 GiB, por lo que no se recomienda reducir la VRAM disponible.
- Opciones de despliegue: NInfer (ninfer-serve, runtime principal con soporte de vision, MTP y tabla n-gram separada) y llama.cpp mediante el GGUF IQ3_S (~26 GiB, con la tabla n-gram incluida).
- Latencia y throughput: 210 tok/s en prueba de texto corta, 186.3 tok/s en stream unico con generacion de 256 tokens, ~120 tok/s por sesion con concurrencia 2 (~240 tok/s agregados).
- La tabla n-gram/PLE BF16 (~40.96 GB) debe residir en RAM del host, no en VRAM.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. La tabla siguiente recoge unicamente los datos disponibles de este modelo y marca como no disponibles los del resto.

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Hermes (este) | 56.376.690.560 totales en metadatos; ~35B en el nombre, MoE A3B | 262.144 tokens | 186.3 tok/s en stream unico; Terminal-Bench 2.1: 6/89 | other | Hugging Face (amynporb/Qwen4-35B-A3B-Hermes), 1.286 descargas |
| Qwen/Qwen4-35B-A3B (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face (referenciado como base_model) |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El rendimiento agentico medido es bajo: 6 de 89 tareas aprobadas en Terminal-Bench 2.1 y recompensa media de 0.0698, con 4 excepciones por timeouts o salidas no cero.
- El harness CLI de Hermes no completo una ejecucion puntuada por fallos de compatibilidad del harness; la evaluacion se hizo con el agente Pi y debe interpretarse con esa caveat.
- La licencia es "other": no se detallan en la informacion disponible los terminos exactos para uso comercial, por lo que debe revisarse el texto de la licencia antes de produccion.
- La cuantizacion IQ3_S introduce perdida de precision respecto a BF16; el error relativo del merge (1.042e-04) es solo sobre la fusion del adaptador, no sobre la cuantizacion.
- El margen de VRAM en RTX 3090 es de ~1.0 GiB, lo que limita aumentar la concurrencia o el contexto mas alla de la configuracion probada.
- La tabla n-gram/PLE BF16 ocupa ~40.96 GB y debe servirse desde RAM del host; sin ella el comportamiento del modelo puede degradarse.
- Los idiomas soportados no estan documentados en la informacion disponible.
- No se documentan sesgos conocidos ni tasas de alucinacion.
- El modelo es una reproduccion de la comunidad (amynporb) sobre el base Qwen4-35B-A3B, no un lanzamiento oficial de Qwen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/amynporb/Qwen4-35B-A3B-Hermes
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador Hermes: https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted-xhigh-preview
- Imatrix utilizada: https://huggingface.co/roman220220/Qwen4-35B-A3B-GGUF-jang-imatrix
- Torre de vision (mmproj): https://huggingface.co/ponzles/Qwen4-35B-A3B-mmproj-GGUF
- Tabla n-gram/PLE: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all
- Scripts de reproduccion: https://github.com/aporb/qwen4-hermes-merge

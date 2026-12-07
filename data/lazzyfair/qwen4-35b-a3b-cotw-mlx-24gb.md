# lazzyfair/Qwen4-35B-A3B-COTW-MLX-24GB

## Resumen

Qwen4-35B-A3B-COTW-MLX-24GB es una cuantizacion comunitaria del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario lazzyfair bajo el paraguas del proyecto "Code of the West". Su objetivo es hacer viable la inferencia local de un modelo MoE multimodal de gran tamano en Macs con Apple Silicon y 24 GB de memoria unificada, un umbral historicamente insuficiente para modelos de esta clase. El paquete incluye pesos cuantizados, un runtime MLX propio y sidecars de vision y decodificacion especulativa.

La estrategia de cuantizacion, denominada B1_Hot64, mantiene los 152 routers MoE, gates y normas en BF16, el nucleo denso en Q6, las hyper-connections en Q8, los 64 expertos "calientes" en Q3 y los 192 expertos "frios" en Q2 con transformada de Walsh-Hadamard mas OptClip. Ademas, la tabla N-gram de capa 2 (Engram/PLE) de 20,48B parametros se transmite desde NVMe mediante `F_NOCACHE` en lugar de mapearse en memoria, evitando inflar la cache de ficheros del sistema.

El resultado declarado es un consumo de GPU Metal de 13,8-14,5 GB, con picos de 15,78 GB en prefill frio de 12,5K tokens, y velocidades de decodificacion de 40-54 tok/s en un M4 Pro. La licencia Apache 2.0 del modelo base se conserva. Es relevante porque demuestra que tecnicas agresivas de cuantizacion mixta por experto, combinadas con streaming desde disco, permiten ejecutar modelos MoE multimodales de decenas de miles de millones de parametros en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer con mezcla de expertos, torre de vision ViT de 0,45B y decodificacion especulativa MTP) |
| Parametros totales | 35.037.607.040 (35,04B) segun safetensors; la model card cita 56,82B para el modelo base sin cuantizar |
| Parametros activos | no disponible (el identificador A3B sugiere ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | ~61K tokens BF16 seguros en 24 GB; 12,5K validados en prefill frio |
| Tipos de cuantizacion | Mixta: BF16 (routers, gates, normas), Q8 (hyper-connections), Q6 (nucleo denso), Q3 (64 expertos calientes), Q2 con FWHT+OptClip (192 expertos frios); etiquetado global 3-bit |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de tipo multimodal image-text-to-text, con una torre de vision ViT de aproximadamente 0,45B parametros y capacidad de decodificacion especulativa mediante Multi-Token Prediction (MTP) con K=3. La model card menciona tambien "hyper-connections" (mHC) y una tabla N-gram de capa 2 tipo Engram/PLE de 20,48B parametros, que actua como memoria asociativa de secuencias. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

La innovacion de esta publicacion no esta en el entrenamiento sino en la cuantizacion y el runtime. La estrategia B1_Hot64 separa los expertos en "calientes" (los 64 mas usados, en Q3) y "frios" (192 en Q2 con FWHT mas OptClip, un ajuste por grupos con refit de minimos cuadrados en dos pasos que reduce el error de reconstruccion). Los routers se mantienen en BF16 para preservar el enrutamiento. La tabla PLE se sirve por streaming desde NVMe con lecturas alineadas de 4 KiB y `F_NOCACHE`, con una cache CPU fija de 64,4 MB y una tasa de acierto del 87,5%. El runtime incluye ademas una cache de prefijos en SSD y descarga automatica del modelo tras 20 minutos de inactividad.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento controlable mediante el parametro `reasoning_effort`.
- Procesamiento de imagenes (image-text-to-text): la torre de vision codifica en 247,6 ms y supera comprobaciones de OCR y formas geometricas.
- Generacion de codigo, incluyendo streaming SSE validado con Python.
- Razonamiento matematico (evaluado en Think-Math con 7/8 aciertos).
- Tool calling y function calling a traves de la API compatible con OpenAI.
- Capacidad de agente y razonamiento multi-turno, con recuperacion de aguja en contexto de 4.749 tokens (4/4 PASS).
- Decodificacion especulativa MTP con K=3, que acelera la generacion.
- Capacidades multilingues limitadas: la model card solo declara ingles.

## Casos de uso

- Asistente de codigo local en Mac: el modelo se integra en clientes como Cline o Cursor mediante la API OpenAI-compatible en `http://127.0.0.1:8080/v1`, con 53,6 tok/s en modo greedy y soporte de tool calling para editar ficheros y ejecutar comandos.
- Analisis de documentos con imagenes: la torre de vision permite extraer texto de capturas y diagramas (OCR validado) en un flujo local sin enviar datos a la nube, util para equipos con requisitos de privacidad.
- Razonamiento sobre contextos largos: con ~61K tokens seguros y recuperacion de aguja validada, sirve para resumir repositorios, contratos o transcripciones extensas en una sola pasada.
- Automatizacion de agentes multi-paso: el soporte de tool calling y el modo de razonamiento permiten construir pipelines que encadenan busquedas, calculos y escritura de codigo, con la ventaja de que todo el estado permanece en local.
- Prototipado e investigacion en cuantizacion: el paquete incluye un runtime propio y scripts de evaluacion (`evals/`), lo que lo convierte en una base para experimentar con tecnicas de cuantizacion mixta y streaming desde disco.
- Inferencia por lotes en estaciones de trabajo Apple: el bajo consumo de GPU Metal (13,8-14,5 GB) deja margen para ejecutar otras tareas graficas o un segundo proceso mientras el servidor atiende peticiones.
- Educacion y demostraciones offline: al funcionar sin conexion y con arranque rapido tras suspension (5,76 s), es adecuado para talleres y demos en portatiles.

## Benchmarks y rendimiento

Fidelidad de cuantizacion frente al profesor BF16 sin cuantizar:

| Metrica | Baseline sin datos (C1) | Profesor BF16 | B1_Hot64 (esta build) |
|---|---:|---:|---:|
| KL en token 0 (nats, menor es mejor) | 1,0232 | 0,0000 | 0,6766 (-33,9%) |
| KL en cadena larga de pensamiento (500 tok) | 0,1149 | 0,0000 | 0,0747 |
| Recuerdo factual Trivia-24 | 23/24 | 23/24 | 24/24 (100%) |
| Think-Math (n=8) | 7/8 | 7/8 | 7/8 |
| Aguja en 4.749 tok / multi-turno | PASS, 4/4 | PASS, 4/4 | PASS, 4/4 |

Velocidad y memoria en Apple M4 Pro (24 GB, 273 GB/s):

| Metrica | Runtime baseline | Runtime incluido |
|---|---:|---:|
| RAM GPU Metal activa | 14,7-14,8 GB | 13,8-14,5 GB |
| Pico de RAM Metal (prefill frio 12,5K) | 16,66 GB | 15,78 GB |
| Prefill frio de 12.515 tok | 289,9 tok/s (43,17 s) | 493,6 tok/s (25,36 s) |
| Codigo Python en streaming (SSE) | no disponible | 57,7 tok/s (69,7% acierto MTP) |
| Decodificacion codigo / greedy 12,5K / casual | 48,0 / 39,0 / 35,9 tok/s | 53,6 / 43,7 / 40,3 tok/s |
| Codificacion de vision (ViT 0,45B) | no disponible | 247,6 ms |
| Contexto BF16 seguro / sueno y despertar | 50,4K tok | ~61K tok; 0,254 GB y 5,76 s |

## Requisitos de hardware

- VRAM (memoria unificada) estimada: 13,8-14,5 GB en uso activo, con pico de 15,78 GB en prefill frio de 12,5K tokens; requiere un Mac con al menos 24 GB de RAM unificada.
- GPU recomendadas: Apple Silicon M-series con 24 GB o mas (validado en M4 Pro de 24 GB con 273 GB/s); no aplica a GPU NVIDIA o AMD por el formato MLX.
- Cabe en GPU de consumo: si, en Macs de 24 GB; no esta pensado para RTX 4090 ni similares.
- Opciones de despliegue: runtime MLX propio incluido (`./run.sh`), servidor compatible con OpenAI en el puerto 8080; la model card advierte de no usar LM Studio, Ollama ni `mlx_lm.server` estandar porque no manejan el layout hot/cold ni el streaming `F_NOCACHE`.
- Latencia y throughput: 40-54 tok/s en decodificacion (57,7 tok/s en streaming Python), 493,6 tok/s en prefill frio de 12,5K y 247,6 ms por codificacion de imagen.
- Almacenamiento: ~24,6 GB (23 GiB) en disco; se recomienda SSD NVMe por el streaming de la tabla PLE.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-COTW-MLX-24GB (este) | 35,04B (base 56,82B) | ~61K BF16 | Apache 2.0 | MLX, Apple Silicon 24 GB | Cuantizacion mixta B1_Hot64 con streaming PLE |
| Qwen/Qwen4-35B-A3B (base) | 56,82B | no disponible | Apache 2.0 | Pesos completos BF16 | Requiere hardware de gama alta; referencia de calidad |
| Alternativas MLX de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se han publicado en la informacion disponible comparaciones directas con otros modelos cuantizados de la misma categoria.

## Limitaciones y advertencias

- Solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta validado y puede degradarse.
- La cuantizacion introduce desviacion respecto al BF16: KL de 0,6766 en token 0 y 0,0747 en cadenas largas de razonamiento, lo que puede afectar a tareas de alta precision.
- El contexto seguro de ~61K tokens es menor que el del modelo base sin cuantizar; superarlo puede provocar fallos de memoria en Macs de 24 GB.
- Requiere el runtime propio: usar cargadores estandar (Ollama, LM Studio, `mlx_lm.server`) no funciona correctamente con este layout.
- Dependencia de SSD NVMe para el streaming de la tabla PLE; un disco lento degradara el throughput.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la cuantizacion Q2 en los expertos frios.
- La model card menciona un LoRA BF16 opcional de 26,57 MB adjunto en algunas evaluaciones, lo que anade una variable no documentada en detalle.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B para uso comercial.
- El proyecto es una publicacion comunitaria con 57 descargas y 2 likes; no hay garantias de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lazzyfair/Qwen4-35B-A3B-COTW-MLX-24GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release overview y benchmarks (Dispatch 01): https://research.cotw-comp.com/posts/qwen4-35b-a3b-mlx-24gb/
- Informe tecnico completo (Dispatch 02): https://research.cotw-comp.com/posts/qwen4-56b-on-24gb-macbook/
- Historia del proyecto (Dispatch 03): https://research.cotw-comp.com/posts/i-never-meant-to-build-a-local-model/
- Evaluaciones: ./evals/ (dentro del repositorio)
- Sitio del proyecto: https://thecodeofthewest.us
- Instagram: https://www.instagram.com/thecodeofthewest

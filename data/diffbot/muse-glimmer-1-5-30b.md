# diffbot/Muse-Glimmer-1.5-30B

## Resumen
Diffbot publica un stack de servicio (no unos pesos nuevos) para Muse Glimmer 1.5 30B, el modelo multimodal de Meta de 30.000 millones de parámetros orientado a agentes de programación. El repositorio contiene un drafter de decodificación especulativa ajustado por Diffbot, recetas de servicio en Docker con vLLM y scripts listos para ejecutar sobre una única RTX PRO 6000 Blackwell o sobre un DGX Spark (GB10). El objetivo es acelerar sesiones multi-turno con prompts de hasta 226.000 tokens y respuestas cortas de llamadas a herramientas.

Sobre las mismas ponderaciones oficiales de Meta, el stack logra tiempos de pared 3,07 veces menores en RTX PRO 6000 (126 s frente a 386 s para 104 peticiones) y 2,34 veces menores en DGX Spark (596 s frente a 1.395 s), con divergencia KL frente al modelo BF16 de 0,0438 y 94,3 % de coincidencia en el top-1, ligeramente mejor que el release NVFP4 de Meta. La licencia Apache 2.0 y la integración con la API OpenAI lo hacen relevante para equipos que quieren ejecutar un agente de código de forma local con una sola GPU.

El repositorio pesa 1,9 GB porque solo redistribuye el drafter cuantizado y el código de servicio; las ponderaciones base se descargan aparte desde `meta-models/Muse-Glimmer-1.5-30B` y `meta-models/Muse-Glimmer-1.5-30B-NVFP4` (unos 73 GB en total).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con decodificacion especulativa sobre drafter DFlash-2 en 4 bits |
| Parametros totales | 30B (segun la denominacion del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 226K tokens observados en prompts de sesion; calidad medida hasta 128K |
| Tipos de cuantizacion | NVFP4 (feed-forward y atencion de 4 bits), proyecciones de atencion FP8, ponderaciones 4 bits con activaciones de 16 bits en tokens generados, KV cache en BF16; BF16 como referencia |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio base y NVFP4); libreria vllm |

## Arquitectura y entrenamiento
El adaptador Diffbot no entrena el modelo base: reutiliza las ponderaciones de Muse Glimmer 1.5 30B de Meta y las ejecuta en la imagen oficial de vLLM. La aceleracion proviene de combinar varios nucleos (kernels) en precisiones distintas (NVFP4 en feed-forward y atencion, FP8 en proyecciones de atencion, BF16 en la KV cache), de nucleos de atencion optimizados para prompts crecientes y de la omision de partes de prompt con poco peso en la RTX PRO 6000. El drafter es una version en 4 bits del DFlash-2 de Meta, ajustada por Diffbot para proponer 23 tokens por paso con arboles de borrador.

No hay informacion sobre el entrenamiento original de Muse Glimmer 1.5 30B (tokens, composicion del dataset, uso de RLHF o DPO). Los datos publicados por Diffbot se centran en la fidelidad de cuantizacion y la aceleracion, no en el proceso de preentrenamiento.

## Capacidades
- Generacion de texto y vision (entrada de imagen y texto), segun el pipeline image-text-to-text del modelo base.
- Programacion agente multi-turno: el drafter esta ajustado especificamente para sesiones de agente de codigo con llamadas a herramientas.
- Llamada a herramientas y razonamiento, expuestos mediante la API compatible con OpenAI que levanta el servidor en `127.0.0.1:8000` con el nombre de modelo `muse-glimmer-1.5-30b`.
- Decodificacion especulativa con arboles de borrador para reducir el coste de predicciones incorrectas.
- Turnos de lectura y escritura intercalados en la RTX PRO 6000 para servir varias sesiones simultaneas.
- Cache de prompts y tokenizacion optimizadas para agentes, de modo que cada turno nuevo solo procesa lo nuevo.
- Capacidades multilingues: no disponible.

## Casos de uso
- Agente de programacion en local: ejecutar sesiones multi-turno con herramientas sobre una unica RTX PRO 6000 o un DGX Spark, aprovechando la cache de prompts para que cada turno pague solo los tokens nuevos.
- Revisión de repositorios largos: la ventana de 226K tokens permite pasar archivos y trazas completos y medir calidad hasta 128K con divergencia KL estable (0,0350-0,0422).
- Servicio multi-sesion: con cuatro sesiones concurrentes el stack pasa de 283 s a 104 s en RTX PRO 6000 frente a la receta de Meta, adecuado para equipos pequenos que comparten una GPU.
- Integracion con clientes compatibles con OpenAI: el servidor escucha en `127.0.0.1:8000` con tool calling, por lo que encaja en orquestadores que ya hablan ese protocolo.
- Despliegue en infraestructura de un solo nodo: la receta de DGX Spark (GB10) permite ejecutar el agente en un dispositivo de escritorio para entornos sin centro de datos.
- Evaluacion y benchmarking de cuantizacion: los datos de KL y coincidencia top-1 permiten comparar configuraciones NVFP4 frente a BF16 antes de pasar a produccion.
- Prototipado de agentes con entrada de imagen: el modelo base es image-text-to-text, util para agentes que interpretan capturas de pantalla junto con codigo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Los datos disponibles son de velocidad y fidelidad de cuantizacion:

| Metrica | RTX PRO 6000, este release | RTX PRO 6000, receta de Meta | DGX Spark, este release | DGX Spark, receta de Meta |
|---|---|---|---|---|
| Tiempo de pared, 104 peticiones, 1 sesion | 126 s | 386 s | 596 s | 1.395 s |
| Tiempo de pared, 104 peticiones, 4 sesiones | 104 s | 283 s | 515 s | 1.209 s |
| Tiempo medio al primer token | 0,84 s | 2,49 s | 3,98 s | 10,06 s |
| Prefill en agentes, tokens/s | 17.250 | 8.040 | 3.650 | 1.830 |
| Decode en agentes, tokens/s | 501 | 149 | 97,4 | 51,5 |
| Prefill con prompt de 32K, tokens/s | 19.140 | 11.230 | 4.210 | 2.550 |
| Decode tras prompt de 32K, tokens/s | 269 | 133 | 48 | 34 |

| Calidad | Este release (RTX PRO 6000 / DGX Spark) | Release NVFP4 de Meta (RTX PRO 6000 / DGX Spark) |
|---|---|---|
| KL en todos los conjuntos | 0,0438 / 0,0436 | 0,0459 / 0,0467 |
| Coincidencia top-1 en todos los conjuntos | 94,3 % / 94,5 % | 94,3 % / 94,2 % |
| KL en texto general | 0,0471 / 0,0459 | 0,0506 / 0,0509 |
| KL en codigo | 0,0472 / 0,0481 | 0,0485 / 0,0499 |
| KL en tokens de agente de codigo | 0,0103 / 0,0101 | 0,0100 / 0,0101 |
| KL a 128K de contexto | 0,0359 / 0,0350 | 0,0355 / 0,0362 |

## Requisitos de hardware
- GPU soportadas: una RTX PRO 6000 Blackwell o un DGX Spark (GB10). No se documenta soporte en otras GPU.
- Memoria: no se indica VRAM exacta; si se detalla que la KV cache permanece en BF16 con 30B de parametros en NVFP4/FP8 y prompts de hasta 226K tokens.
- Infraestructura: Docker con NVIDIA container toolkit, driver NVIDIA para CUDA 13 (580 o superior).
- Disco: unos 73 GB para los dos repositorios de Meta, 2 GB para este repositorio y unos 36 GB para la imagen de vLLM (descargada en el primer arranque).
- Despliegue: vLLM sobre la imagen oficial, con scripts `recipe/rtx-pro-6000/serve.sh` y `recipe/dgx-spark/serve.sh`; servidor OpenAI en `127.0.0.1:8000` con clave generada mediante `openssl rand -hex 16`.
- Throughput y latencia: ver tabla de benchmarks; decode de 501 tokens/s frente a 149 en RTX PRO 6000 en sesiones de agente.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Diffbot Muse-Glimmer-1.5-30B (este stack) | 30B | Hasta 226K observados | Apache 2.0 | 3,07x mas rapido que la receta de Meta (126 s vs 386 s) | Hugging Face, libreria vllm |
| Meta Muse-Glimmer-1.5-30B (BF16) | 30B | No disponible | No disponible en la informacion | Referencia de calidad; sin cifras de latencia publicadas aqui | meta-models/Muse-Glimmer-1.5-30B |
| Meta Muse-Glimmer-1.5-30B-NVFP4 | 30B | No disponible | No disponible en la informacion | KL 0,0459 / 0,0467, top-1 94,3 % / 94,2 %; 386 s / 1.395 s | meta-models/Muse-Glimmer-1.5-30B-NVFP4 |
| Otros modelos de igual tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Solo hay recetas validadas para una RTX PRO 6000 Blackwell y un DGX Spark; no se documenta compatibilidad con GPU Ampere, Ada ni con GPU de consumo tipo RTX 4090.
- Requiere driver NVIDIA 580 o superior con CUDA 13 y la imagen de vLLM del repositorio, no una instalacion generica de vLLM.
- Los pesos base no estan en este repositorio: hay que descargar dos repositorios de Meta con revisiones fijadas, lo que supone unos 73 GB de disco.
- El drafter esta ajustado para agentes de codigo; no hay datos de su efecto sobre tareas de texto general, vision u otros idiomas.
- La KV cache en BF16 con prompts de 226K tokens puede consumir memoria considerablemente mayor que las ponderaciones cuantizadas.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- No hay datos de sesgos ni de tasas de alucinacion en la informacion disponible.
- La licencia Apache 2.0 figura en los metadatos de este repositorio; no se indica la licencia de los pesos base de Meta, por lo que conviene verificarla antes de un uso comercial.
- Las ganancias de velocidad se miden sobre una reproduccion fija de 13 sesiones y 104 peticiones; el rendimiento real puede variar con otros patrones de uso.

## Enlaces
- Repositorio Diffbot: https://huggingface.co/diffbot/Muse-Glimmer-1.5-30B
- Modelo base BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Modelo base NVFP4 assistant: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Paper, blog o demo: no disponible en la informacion proporcionada.

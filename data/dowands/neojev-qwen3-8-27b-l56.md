# dowands/NeoJev-Qwen3.8-27B-L56

## Resumen

NeoJev-Qwen3.8-27B-L56 es un modelo derivado de Qwen/Qwen3.8-27B-FP8, publicado por el usuario dowands, que reformula la inferencia de un LLM como un problema de clasificación tipada en un único forward pass. En lugar de generar texto libre y parsearlo, el modelo recibe un estado (texto y, opcionalmente, una imagen) junto con un conjunto de preguntas con esquema cerrado (elección entre opciones, puntuación ordinal o probabilidad de un enunciado) y devuelve directamente la opción elegida, la distribución de probabilidad sobre las alternativas y una confianza. Al ser una salida restringida al esquema, es imposible por construcción obtener una respuesta fuera del mismo.

El proyecto se inspira en la idea de "System One model" popularizada por Jev, de TypeSafe AI, y se presenta explícitamente como un trabajo independiente no afiliado a dicha empresa. El repositorio corresponde a la build CUDA: el checkpoint oficial FP8 recortado a sus primeras 56 capas de decoder (unos 27 GB), más una cabeza de lectura (`decider_head.npz`) y el código de inferencia. Existe una variante para Apple Silicon (MLX, 4 bits) publicada en dowands/neojev-mlx.

La relevancia actual reside en que ofrece decisiones probabilísticas calibradas y con latencia muy baja (mediana de 107 ms en una L20) sin generación autorregresiva, lo que encaja en pipelines de enrutamiento, clasificación y agentes donde la latencia y la validez estructural de la salida son críticas. La licencia es Apache 2.0 y el pipeline declarado en Hugging Face es text-classification.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso (derivado de Qwen3.8), recortado a 56 capas, con cabeza de lectura tipada para clasificación |
| Parametros totales | 24.312.578.992 (~24,3 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP8 (build CUDA); 4 bits en la variante MLX |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 27,4 GB); cabeza de lectura en `decider_head.npz` |

## Arquitectura y entrenamiento

El modelo parte del checkpoint denso Qwen/Qwen3.8-27B-FP8 en formato FP8 y se recorta a las primeras 56 capas de decoder. Sobre esa base se añade una cabeza de lectura (`decider_head.npz`) que transforma los estados ocultos en distribuciones de probabilidad sobre las opciones del esquema, sin generar tokens. La misma cabeza se transfirió desde la variante MLX de 4 bits a la build CUDA FP8 sin reentrenamiento, lo que sugiere que la cabeza es independiente de la cuantización del backbone.

El autor documenta dos problemas de compatibilidad con transformers 5.16 que el código `decider_cuda.py` corrige: el cuantizador FP8 falla en modelos densos porque consulta una configuración de expertos MoE, y, más grave, el campo `modules_to_not_convert` del checkpoint oficial lista nombres de router MoE (`...mlp.gate`) que hacen prefijo sobre `mlp.gate_proj` en el modelo denso, cargando las proyecciones gate como bytes FP8 sin escalas y produciendo salidas basura sin error. El `config.json` del repositorio ya elimina esas entradas. No se proporcionan datos sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Decisión tipada en un único forward pass: devuelve la opción elegida, probabilidad por opción y confianza, sin generación ni parseo.
- Tipos de pregunta soportados: `choice` (entre 2 y 16 opciones), `score` (niveles ordenados con `expected_index`) y `noul` (probabilidad de que un enunciado sea verdadero).
- Entrada multimodal: acepta una captura de pantalla o imagen por llamada, escalada a `image_max_side` (576 por defecto) en su lado largo.
- Calibración probabilística: las salidas incluyen distribución completa sobre las alternativas, apta para umbrales y abstención.
- Servidor compatible con la API de TypeSafe (`POST /v1/systemone`), de modo que clientes existentes y el `TypeSafeAdapter` de JevBench funcionan sin cambios.
- Caché de esquemas por LRU (64 esquemas) con `--layout schema_first` para acelerar llamadas repetidas con las mismas preguntas.
- No se documentan capacidades de tool calling, razonamiento multi-paso ni generación de código, al no ser un modelo generativo en este uso.

## Casos de uso

- Enrutamiento de tickets de soporte: el ejemplo de la model card clasifica un correo en colas como facturación, soporte técnico o ventas, con probabilidad por cola y un score de urgencia y de riesgo de abandono en la misma llamada.
- Triaje de urgencia en atención al cliente: el tipo `score` con niveles ordenados permite priorizar colas sin postprocesar texto, usando `expected_index` como señal continua.
- Detección de riesgo de churn: el tipo `noul` devuelve la probabilidad de que un enunciado como "el cliente probablemente se irá" sea cierto, integrable en un umbral de negocio.
- Clasificación de pantallas en pruebas de interfaz: con una captura como entrada y opciones como "menú principal", "ajustes" o "en juego", encaja en pipelines de QA automatizado de aplicaciones.
- Moderación y etiquetado de contenido: decisiones cerradas con probabilidad permiten fijar umbrales de revisión humana y registrar la confianza de cada etiqueta.
- Agentes con decisiones acotadas: sustituye llamadas generativas por decisiones tipadas en pasos donde el espacio de acciones es finito, reduciendo latencia y eliminando fallos de formato.
- Servicio local con API compatible: `server.py` expone `/v1/systemone` para integrar el modelo en backends existentes escritos para la API de TypeSafe.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre los 231 ítems públicos de JevBench, medidos con su propio `TypeSafeAdapter` (no es la puntuación oficial). Las latencias de los pares provienen de ejecuciones en otro hardware, mayoritariamente por internet, por lo que solo son comparables en orden de magnitud.

| Backend | Pesos | Hardware | Precisión media | Latencia mediana / p99 |
|---|---|---|---|---|
| Apple Silicon (MLX) | 4 bits, 56 capas | M5 Pro 64 GB | 0,727 | 310 / 571 ms |
| NVIDIA GPU (PyTorch) | FP8, 56 capas | L20 48 GB | 0,724 | 107 / 133 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 26 GB para la build CUDA FP8, según indica el autor.
- GPU necesaria: FP8-capaz, es decir, Ada, Hopper o posterior; el autor midió sobre una NVIDIA L20 de 48 GB.
- No cabe en GPUs de consumo habituales de 24 GB o menos en FP8; la alternativa para equipos Apple es la variante MLX de 4 bits, medida en un M5 Pro de 64 GB.
- Despliegue: `decider_cuda.py` con PyTorch 2.11.0, transformers 5.16.1, `kernels` 0.16.0, `flash-linear-attention`, `causal-conv1d` 1.7.0, accelerate y pillow 12.3.0; servidor propio con `server.py` (API `/v1/systemone`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida: mediana de 107 ms y p99 de 133 ms en L20; 310 ms de mediana y 571 ms de p99 en M5 Pro.
- Concurrencia: el servidor atiende una petición a la vez.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeoJev-Qwen3.8-27B-L56 | ~24,3 mil millones | No disponible | Decisiones tipadas en un forward pass, FP8, 56 capas | Apache 2.0 | Hugging Face (dowands) |
| neojev-mlx | No disponible | No disponible | Misma idea, 4 bits, 56 capas, Apple Silicon | No disponible | Hugging Face (dowands) |
| Qwen/Qwen3.8-27B-FP8 | No disponible | No disponible | LLM generativo base, FP8 | No disponible | Hugging Face (Qwen) |
| Modelos abiertos estilo Jev en JevBench | No disponible | No disponible | Decisiones tipadas | No disponible | Referenciados en JevBench |

La model card menciona comparaciones de latencia frente a otros modelos abiertos de estilo Jev en JevBench, pero no se detallan sus nombres, tamaños ni licencias en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo en este uso: no produce texto libre ni razonamiento multi-paso; solo responde a esquemas cerrados.
- El recorte a 56 capas altera el comportamiento respecto al checkpoint base completo; los resultados no son extrapolables a Qwen3.8-27B sin recortar.
- El checkpoint oficial FP8 tiene un fallo de configuración (`modules_to_not_convert` con nombres de router MoE) que provoca salidas incorrectas sin error; hay que usar el `config.json` corregido del repositorio o replicar la corrección.
- El servidor atiende una sola petición a la vez, lo que limita el throughput en producción.
- El layout por defecto (`state_first`) no cachea nada; el rendimiento con preguntas repetidas depende de activar `schema_first`.
- Las cifras de JevBench son del adaptador propio del autor y no la puntuación oficial; las latencias de los pares no son directamente comparables por diferencias de hardware y red.
- No se documentan idiomas soportados ni sesgos conocidos; conviene validar el comportamiento en castellano antes de desplegar.
- Riesgo de alucinación acotado por el esquema, pero la calibración de probabilidades debe verificarse en el dominio de aplicación.
- Licencia Apache 2.0, que permite uso comercial con las obligaciones habituales de atribución y aviso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dowands/NeoJev-Qwen3.8-27B-L56
- Variante CUDA: https://huggingface.co/dowands/neojev
- Variante Apple Silicon (MLX): https://huggingface.co/dowands/neojev-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- JevBench (referenciado en la model card): no disponible
- TypeSafe AI / Jev (referenciado en la model card): no disponible

# nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-bf16

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B-bf16 es una conversion al framework MLX del modelo NVIDIA Nemotron Labs Dory 2.0 4B, publicada por la comunidad nativ-community. Su proposito es habilitar la generacion de texto en ingles sobre Apple silicon (Macs con chip M) mediante la libreria MLX y una build especifica de MLX-VLM con soporte nativo para la arquitectura Dory 2.0.

El modelo original de NVIDIA cuenta con 4.116.202.816 parametros en precision BF16 y emplea una arquitectura hibrida poco comun: capas compartidas Gated DeltaProduct combinadas con atencion de consultas agrupadas (GQA) y activacion ReLU al cuadrado. Su rasgo distintivo es la reutilizacion de un bloque de 24 capas entre una y cuatro veces por token, lo que permite intercambiar computo por calidad de forma dinamica. NVIDIA especifica una ventana de contexto de hasta 262.144 tokens.

La relevancia de esta ficha radica en que ofrece una via de ejecucion local en hardware Apple para un modelo de 4B con arquitectura recurrente y contexto muy largo, algo poco frecuente en el ecosistema open source. La exportacion conserva los 774 tensores en BF16 original y pasa comprobaciones de carga estricta e inferencia con cache, aunque el propio autor advierte que no se han evaluado benchmarks ni la precision en contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaProduct recurrente, atencion de consultas agrupadas (GQA) y ReLU al cuadrado, con 24 capas compartidas reutilizables de 1 a 4 veces por token |
| Parametros totales | 4.116.202.816 (4,12 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 262.144 tokens segun NVIDIA; las comprobaciones locales usaron prompts cortos |
| Tipos de cuantizacion | BF16 (pesos completos); no se publican otras variantes en esta exportacion |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW 1.1 (modelo y tokenizador originales de NVIDIA); implementacion MLX bajo licencia MIT |
| Formato de pesos | safetensors en BF16, 774 tensores, 8,233 GB |

## Arquitectura y entrenamiento

La arquitectura de Dory 2.0 combina mecanismos recurrentes del tipo Gated DeltaProduct con atencion de consultas agrupadas y activacion ReLU al cuadrado. En lugar de apilar un numero fijo de capas, reutiliza un mismo bloque de 24 capas compartidas entre una y cuatro veces por token; el valor por defecto es cuatro. Este diseno permite reducir el computo bajando el numero de iteraciones (por ejemplo, fijando `n_recurrent_loops = 1`) a cambio de menor profundidad efectiva. La implementacion MLX mantiene estados de atencion y recurrentes separados para cada iteracion, y no incluye comparticion de KV de la ultima iteracion ni decodificacion autoespeculativa.

No se dispone de informacion detallada sobre los datos de entrenamiento del modelo original de NVIDIA: no se indican el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La conversion MLX se realizo directamente desde el checkpoint BF16 de NVIDIA en el commit `d6a003a0790b0bf3b9b03a3b3f9e452b4b50d5be`, conservando los valores BF16 originales de los 774 tensores y reordenando los canales de los pesos de convolucion depthwise al orden de MLX. La exportacion supero comprobaciones de carga estricta, inferencia de prompt completo y con cache para uno a cuatro loops, ademas de prompts cortos codiciosos de geografia y aritmetica con uno y cuatro loops.

## Capacidades

- Generacion de texto en ingles orientada a razonamiento, programacion y respuesta a preguntas.
- Modo de razonamiento con etiquetas think controlable mediante `enable_thinking` en la plantilla de chat.
- Ajuste dinamico del coste computacional variando el numero de loops recurrentes entre 1 y 4 por token.
- Conversacion multi-turno mediante plantilla de chat, con contexto nominal de hasta 262.144 tokens.
- No se documentan capacidades de vision, audio, tool calling ni de agentes en la informacion disponible.

## Casos de uso

- Razonamiento local en Mac: ejecutar tareas de pregunta-respuesta y razonamiento de multiples pasos directamente en Apple silicon, aprovechando el modo de razonamiento activable con `enable_thinking` sin depender de la nube.
- Asistencia de programacion en local: generar o explicar fragmentos de codigo en ingles desde un entorno de desarrollo en Mac, ajustando `n_recurrent_loops` segun la exigencia de la tarea.
- Procesamiento de documentos largos (con cautela): el contexto nominal de 262.144 tokens lo hace apto para resumir o consultar documentos extensos, si bien el autor no ha verificado la precision en contexto largo.
- Ajuste de calidad frente a latencia: en escenarios interactivos se puede fijar un solo loop para respuestas rapidas y cambiar a cuatro loops para tareas mas complejas, con caches separadas.
- Prototipado de investigacion sobre arquitecturas hibridas: util para estudiar el comportamiento de modelos con capas recurrentes compartidas y reutilizacion de bloques en hardware consumer.
- Pruebas de inferencia en entornos sin GPU dedicada: desplegar servicios de generacion de texto en equipos Mac donde no hay acceso a aceleradores NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor de la conversion indica explicitamente que la precision en contexto largo y el rendimiento en benchmarks no fueron evaluados.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 8,23 GB solo para los pesos BF16; con cache KV y contexto prolongado puede superar los 10-12 GB, aunque no se ha publicado una medicion concreta.
- GPU recomendadas: no disponible. La exportacion esta pensada exclusivamente para Apple silicon (MLX), no para GPUs NVIDIA A100, H100 o RTX.
- Compatibilidad consumer: orientada a Macs con chip Apple M; no cabe ejecutarse directamente con CUDA.
- Opciones de despliegue: libreria MLX con la build especifica de MLX-VLM con soporte nativo Dory 2.0 (`Neywa-Labs/mlx-vlm` PR 3042), `mlx==0.33.0` y `transformers==5.27.1`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el unico dato cualitativo es que reducir `n_recurrent_loops` a 1 ofrece un recorrido mas rapido.

## Comparativa con modelos similares

No disponible. En la informacion proporcionada no se incluyen datos de benchmarks ni comparativas con otros modelos de aproximadamente 4B parametros, por lo que no se puede construir una tabla cuantitativa fiable.

## Limitaciones y advertencias

- Solo soporta ingles segun el campo `language: en`; no se documentan capacidades multilingues.
- No se han evaluado la precision en contexto largo ni los benchmarks, pese al contexto nominal de 262.144 tokens; el propio autor lo advierte.
- La implementacion MLX no soporta comparticion de KV de la ultima iteracion ni decodificacion autoespeculativa, lo que limita el rendimiento frente a implementaciones optimizadas.
- Al cambiar el numero de loops (`n_recurrent_loops`) es obligatorio usar una cache nueva para evitar estados inconsistentes.
- La licencia es OpenMDW 1.1 (no MIT) para los pesos y tokenizador originales de NVIDIA; conviene revisar sus terminos antes de un uso comercial. La implementacion MLX se distribuye bajo MIT.
- Es una conversion comunitaria (`nativ-community`), no oficial de NVIDIA; su calidad y mantenimiento dependen del autor de la exportacion.
- La libreria y versiones requeridas (`mlx==0.33.0`, `transformers==5.27.1` y una build no publicada en PyPI de MLX-VLM) pueden generar problemas de reproducibilidad.
- Riesgo de alucinacion no cuantificado; no hay datos sobre sesgos del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-bf16
- Modelo base original: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Checkpoint de origen exacto: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16/tree/d6a003a0790b0bf3b9b03a3b3f9e452b4b50d5be
- Pull request de MLX-VLM con soporte Dory 2.0: https://github.com/Neywa-Labs/mlx-vlm/pull/3042
- Build empaquetada de MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm/archive/ec306b6dc43b2671f1ebe6a5c3aa9ee7de2e1dd6.zip
- Sitio de Nativ: https://runnativ.ai/

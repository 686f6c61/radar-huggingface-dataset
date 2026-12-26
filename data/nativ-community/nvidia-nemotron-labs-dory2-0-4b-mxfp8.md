# nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-mxfp8

## Resumen

NVIDIA Nemotron Labs Dory 2.0 4B MXFP8 es una conversion cuantizada en formato MXFP8 del checkpoint BF16 original de NVIDIA (nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16), publicada por la comunidad nativ-community. El modelo, con 4.120 millones de parametros, esta disenado para generacion de texto en ingles y utiliza una arquitectura denominada Gated DeltaProduct que combina atencion grouped-query con mecanismos recurrentes y activacion ReLU al cuadrado.

La innovacion principal radica en que sus 24 capas compartidas pueden ejecutarse entre una y cuatro veces por token, lo que permite intercambiar calidad de razonamiento por velocidad de inferencia mediante lo que el autor denomina loop controller. Este controlador y sus adaptadores permanecen en BF16, mientras que las matrices de atencion, embeddings y feed-forward estan cuantizadas en MXFP8 con tamano de grupo 32.

Es relevante porque NVIDIA especifica una ventana de contexto de hasta 262.144 tokens, convirtiendolo en una opcion de contexto muy largo ejecutable en Apple Silicon mediante MLX. Sin embargo, la publicacion es reciente (23 de diciembre de 2026) y las comprobaciones realizadas por el autor se limitan a prompts cortos, sin evaluacion de precision en contexto largo ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gated DeltaProduct (atencion grouped-query + mecanismo recurrente, ReLU al cuadrado, 24 capas compartidas con bucle configurable 1-4) |
| Parametros totales | 4,12 mil millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 262.144 tokens segun NVIDIA (comprobaciones locales solo con prompts cortos) |
| Tipos de cuantizacion | MXFP8, tamano de grupo 32; cuantizacion solo de pesos (controlador de bucle, adaptadores, actualizacion de estado, decaimiento GDP, proyecciones de puerta, convoluciones, sesgos y normas en BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW 1.1 (modelo original); implementacion MLX bajo licencia MIT |
| Formato de pesos | safetensors (formato MXFP8); libreria MLX |

## Arquitectura y entrenamientos

Dory 2.0 4B emplea la arquitectura Gated DeltaProduct, que integra atencion grouped-query con un mecanismo recurrente y activaciones ReLU al cuadrado. Un rasgo distintivo es que dispone de 24 capas compartidas que pueden recorrerse de una a cuatro veces por token generado: menos iteraciones reducen computo y el valor por defecto es cuatro. La implementacion MLX mantiene estados de atencion y recurrentes separados por cada bucle, y no ofrece compartir KV del ultimo bucle ni decodificacion auto-especulativa.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La conversion se realizo directamente desde el checkpoint BF16 de NVIDIA y paso comprobaciones de carga estricta, inferencia con prompt completo y con cache para uno a cuatro bucles, ademas de prompts cortos de geografia y aritmetica con decodificacion greedy. El modelo incorpora una plantilla de chat que permite activar o desactivar un modo de razonamiento (enable_thinking) mediante etiquetas think.

## Capacidades

- Generacion de texto en ingles para tareas de razonamiento, programacion y respuesta a preguntas.
- Modo de razonamiento configurable mediante la plantilla de chat (enable_thinking=True/False).
- Control del coste computacional mediante el numero de bucles por token (n_recurrent_loops de 1 a 4).
- Soporte de conversaciones multi-turno a traves de chat template.
- Ventana de contexto nominal de hasta 262.144 tokens, aunque no validada mas alla de prompts cortos.
- Capacidad opcional de vision por la etiqueta mlx-vlm, si bien la pipeline declarada es text-generation.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Comportamiento como agente multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de texto en Mac con Apple Silicon: el modelo puede ejecutarse localmente mediante MLX-VLM con un peso de 4,643 GB, adecuado para desarrollo y pruebas en portatiles o equipos de escritorio Apple sin GPU dedicada.
- Prototipado rapido de asistentes conversacionales en ingles: la plantilla de chat y la posibilidad de desactivar el modo de razonamiento permiten respuestas rapidas para tareas simples como preguntas de conocimiento general.
- Respuesta a preguntas sobre documentos muy extensos (con reservas): su ventana nominal de 262.144 tokens lo hace atractivo para summarizacion o busqueda semantica en corpus largos, aunque la precision en contexto largo no fue evaluada por el autor y debe validarse.
- Generacion y explicacion de codigo en entornos locales: el autor lo presenta como util para coding, aunque no hay benchmarks publicados de codigo que respalden el rendimiento.
- Evaluacion comparativa de cuantizacion MXFP8 frente a BF16: investigadores pueden medir el impacto de MXFP8 con cuantizacion solo de pesos frente al checkpoint base manteniendo controlador y adaptadores en BF16.
- Ajuste del equilibrio velocidad/calidad: mediante la variable n_recurrent_loops se puede usar una pasada (loops=1) para tareas de baja latencia y cuatro pasadas para razonamiento, dentro de un mismo despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la precision en contexto largo y el rendimiento en benchmarks no fueron evaluados.

## Requisitos de hardware

- VRAM/almacenamiento: los pesos ocupan 4,643 GB en formato MXFP8, tamano del repositorio 4,7 GB. La memoria adicional para cache KV y estados recurrentes depende de la longitud de contexto y de los bucles activos; no se dispone de cifras estimadas concretas.
- Entorno objetivo principal: Apple Silicon mediante MLX, con MLX 0.33.0, MLX-VLM (build especifica con soporte nativo de Dory 2.0) y transformers 5.27.1.
- GPU NVIDIA: no disponible en la informacion proporcionada (el formato MXFP8 esta pensado para hardware con soporte FP8, como H100/Blackwell, pero el autor solo describe ejecucion en Apple silicon).
- GPU de consumo: cabe en Apple Silicon con al menos ~5 GB de memoria unificada; compatibilidad con RTX consumer no esta documentada.
- Opciones de despliegue: MLX-VLM (probado); vLLM, llama.cpp, Ollama o TGI no estan documentados para este formato y libreria.
- Latencia y throughput: no disponible; el autor recomienda n_recurrent_loops=1 para una pasada mas rapida.
- Limitacion tecnica: no hay KV sharing del ultimo bucle ni decodificacion auto-especulativa en la implementacion MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NVIDIA Nemotron Labs Dory 2.0 4B BF16 (nvidia) | 4,12 mil millones | hasta 262.144 | OpenMDW 1.1 | Hugging Face | Checkpoint original en BF16; pesos mayores (~8 GB) y mayor precision |
| nativ-community Dory 2.0 4B MXFP8 | 4,12 mil millones | hasta 262.144 | OpenMDW 1.1 (MLX bajo MIT) | Hugging Face | Cuantizado para MLX/Apple silicon, ~4,643 GB |
| Otros modelos 4B comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de benchmarks para comparar |

Los datos de rendimiento del modelo original frente a la version MXFP8 no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha documentado rendimiento multilingue.
- Riesgo de alucinacion no cuantificado; no hay benchmarks de fiabilidad.
- La precision en contextos largos (hasta 262.144 tokens) no fue evaluada; las pruebas solo cubrieron prompts cortos.
- La cuantizacion MXFP8 introduce perdida frente al checkpoint BF16 original, sin medicion publicada del impacto.
- La implementacion MLX no ofrece KV sharing del ultimo bucle ni decodificacion auto-especulativa.
- El modelo requiere una version especifica de MLX-VLM (PR #3042) y versiones fijadas de MLX y transformers.
- Licencia OpenMDW 1.1 para el modelo y MIT para la implementacion MLX; el usuario debe revisar las condiciones del modelo original de NVIDIA para uso comercial.
- Modelo publicado hace pocos dias (2026-12-23) con muy baja traccion (202 descargas, 1 like): falta validacion independiente.
- Cambiar el numero de bucles requiere una cache nueva; de lo contrario puede producir resultados inconsistentes.
- La etiqueta mlx-vlm sugiere capacidades multimodales, pero la pipeline declarada es text-generation y no hay documentacion de vision.

## Enlaces

- [Hugging Face: nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-mxfp8](https://huggingface.co/nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-mxfp8)
- [Modelo base: nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16)
- [Revision concreta del checkpoint BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16/tree/d6a003a0790b0bf3b9b03a3b3f9e452b4b50d5be)
- [PR de MLX-VLM con soporte nativo de Dory 2.0](https://github.com/Neywa-Labs/mlx-vlm/pull/3042)
- [Build probada de MLX-VLM](https://github.com/Neywa-Labs/mlx-vlm/archive/ec306b6dc43b2671f1ebe6a5c3aa9ee7de2e1dd6.zip)
- [Nativ (ejecucion en Mac)](https://runnativ.ai/)

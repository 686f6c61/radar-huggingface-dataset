# nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-mxfp4

## Resumen

Dory 2.0 4B es un modelo de generacion de texto en ingles desarrollado originalmente por NVIDIA Labs y distribuido en Hugging Face en formato BF16. Esta ficha cubre la conversion a MXFP4 para Apple Silicon realizada por la comunidad `nativ-community`, publicada el 23 de diciembre de 2026 y pensada para ejecutarse en Mac mediante la libreria MLX y el fork de MLX-VLM con soporte nativo para Dory 2.0.

El modelo emplea una arquitectura hibrida basada en Gated DeltaProduct con atencion de query agrupada (GQA) y activaciones ReLU al cuadrado, con la particularidad de que sus 24 capas compartidas pueden aplicarse entre una y cuatro veces por token, lo que permite ajustar el coste computacional en tiempo de inferencia. NVIDIA especifica una ventana de contexto de hasta 262.144 tokens y el modelo tiene 4,12 mil millones de parametros.

Es relevante para desarrolladores que quieran desplegar modelos de razonamiento y generacion de codigo localmente en hardware Apple con un peso de solo 2,79 GB en cuantizacion MXFP4 (grupo de 32) y una licencia permisiva OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gated DeltaProduct con atencion de query agrupada (GQA) y ReLU al cuadrado |
| Parametros totales | 4,12 mil millones |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 262.144 tokens (segun NVIDIA); validaciones locales solo con prompts cortos |
| Tipos de cuantizacion | MXFP4, grupo de 32, weight-only (capas de embedding, head, proyecciones de atencion y matrices feed-forward) |
| Idiomas soportados | ingles (en) |
| Licencia | OpenMDW 1.1 para el modelo original; MIT para la implementacion MLX |
| Formato de pesos | safetensors (MLX), 2,790 GB en el repo (tamano del repo: 2,8 GB) |

## Arquitectura y entrenamiento

La arquitectura es de tipo Gated DeltaProduct combinada con atencion de query agrupada y activaciones ReLU al cuadrado. El detalle tecnico mas relevante es que las 24 capas compartidas pueden ejecutarse de una a cuatro veces por token, con cuatro como valor por defecto. Se trata de una suerte de modelo recurrente donde el controlador de bucle, los adaptadores, la actualizacion de estado, el decaimiento GDP y las proyecciones de compuerta (`a_proj`, `b_proj`, `z_proj`), junto con convoluciones, sesgos y normalizaciones, permanecen en BF16 en esta conversion, mientras que los pesos de mayor volumen (embeddings, head, proyecciones y feed-forward) estan cuantizados en MXFP4 con grupo de 32.

La conversion se realizo directamente desde el checkpoint BF16 de NVIDIA usando el port original de MLX-VLM. El export paso comprobaciones de carga estricta, inferencia con prompt completo y con cache, en ciclos de uno a cuatro, y pruebas codiciosas cortas de geografia y aritmetica. No se han publicado detalles sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO en la informacion disponible. En esta implementacion no estan disponibles el compartido de KV del ultimo bucle ni la decodificacion auto-especulativa.

## Capacidades

- Generacion de texto en ingles y respuestas conversacionales.
- Razonamiento con modo de pensamiento activable mediante `enable_thinking=True` (etiquetas think internas del tokenizador).
- Generacion de codigo y respuesta a preguntas.
- Ajuste dinamico del coste de computo mediante el numero de ciclos (1 a 4) por token.
- Ejecucion en Apple Silicon a traves de MLX y MLX-VLM.
- Ventana de contexto nominal de 262.144 tokens segun NVIDIA.
- No consta soporte de tool calling, function calling, vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente local en macOS: el modelo se carga con `mlx_vlm.load` y `generate` en un entorno Python sobre Apple Silicon, permitiendo consultas privadas sin salida a red gracias a su pesos de 2,79 GB.
- Generacion de codigo en local para editores tipo VS Code: se ejecuta con el modo de un solo ciclo (`n_recurrent_loops = 1`) para reducir latencia en autocompletado, y con cuatro ciclos cuando se requiere razonamiento.
- Preguntas y respuestas sobre documentos tecnicos en ingles: la ventana nominal de 262.144 tokens permite ingerir documentacion extensa, aunque la model card advierte que las pruebas locales solo cubrieron prompts cortos.
- Ensenanza de programacion basica: el modo thinking permite explicar paso a paso la resolucion de problemas matematicos o de codigo en un entorno sin conexion.
- Prototipado de razonamiento en investigacion sobre modelos recurrentes con bucle: las pruebas a 1 y 4 ciclos permiten comparar comportamiento y coste computacional del controlador de bucle.
- Despliegue embebido en portatiles Mac para asistentes de producto internos: los 2,79 GB de pesos permiten ejecutarlo en maquinas con memoria unificada modesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la precision en contexto largo y el rendimiento en benchmarks no fueron evaluados.

## Requisitos de hardware

- VRAM o memoria unificada estimada: alrededor de 2,8 GB de pesos en MXFP4 mas overhead de ejecucion (concretamente la model card reporta 2,790 GB de archivos de pesos); el entorno de ejecucion es Apple Silicon con memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con MLX 0.33.0; no es un formato pensado para CUDA.
- Compatible con consumer GPU: si, en todas las generaciones de chips Apple Silicon con memoria unificada suficiente; no aplica para GPUs NVIDIA o AMD con CUDA/ROCm en este formato.
- Opciones de despliegue: MLX-VLM (fork de Neywa-Labs con soporte nativo Dory 2.0), MLX 0.33.0 y Transformers 5.27.1 como dependencias. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Se recomienda `n_recurrent_loops = 1` para reducir latencia a cambio de menor profundidad efectiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato de pesos |
|---|---|---|---|---|---|
| NVIDIA Nemotron Labs Dory 2.0 4B (BF16) | 4,12 mil millones | 262.144 tokens | en | OpenMDW 1.1 | safetensors BF16 |
| Dory 2.0 4B MXFP4 (esta ficha) | 4,12 mil millones | 262.144 tokens | en | OpenMDW 1.1 + MIT (MLX) | safetensors MXFP4 (grupo 32) |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa detallada con otras familias de modelos de tamano similar no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se garantiza calidad en castellano ni otros idiomas.
- La model card advierte que la precision en contexto largo no fue evaluada, aunque la ventana nominal sea de 262.144 tokens; en la practica solo se validaron prompts cortos.
- No se han publicado benchmarks, por lo que no existen numeros comparables de MMLU, HumanEval ni GSM8K.
- No soporta tool calling, function calling, ni decodificacion auto-especulativa en esta implementacion.
- El compartido de KV del ultimo bucle no esta implementado; para cambiar el numero de ciclos debe usarse una cache nueva.
- La cuantizacion MXFP4, aunque orientada a reducir memoria, puede degradar precision en tareas de razonamiento largo o aritmetica compleja; las unicas pruebas reportadas fueron codiciosas y muy cortas.
- Licencia dual: OpenMDW 1.1 para el modelo original de NVIDIA y MIT para la implementacion MLX; verificar los terminos exactos antes de uso comercial.
- La libreria es MLX exclusivamente; no hay rutas de despliegue estandar para servidores Linux con GPU NVIDIA.
- Riesgo de alucinacion habitual en modelos de este tamano; no se han publicado tasas de alucinacion medidas.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-mxfp4
- Modelo base de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Revision concreta del checkpoint BF16 usada en la conversion: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16/tree/d6a003a0790b0bf3b9b03a3b3f9e452b4b50d5be
- Fork de MLX-VLM con soporte nativo Dory 2.0: https://github.com/Neywa-Labs/mlx-vlm/pull/3042
- Sitio de Nativ (entorno recomendado): https://runnativ.ai/

# mlboydaisuke/NVIDIA-Nemotron-Nano-9B-v2-MLX-w4h8

## Resumen

NVIDIA-Nemotron-Nano-9B-v2-MLX-w4h8 es una cuantización en formato MLX del modelo nvidia/NVIDIA-Nemotron-Nano-9B-v2, publicada por el usuario mlboydaisuke. Su propósito principal es servir como referencia reproducible para el benchmark edge-llm-bench, que compara runtimes solo cuando cada uno almacena el cuerpo, los embeddings y la cabeza de salida con los mismos anchos de cuantización. En concreto, replica la configuración de NVIDIA-Nemotron-Nano-9B-v2_int4.litertlm de litert-community para permitir comparaciones justas entre MLX y LiteRT.

El modelo base es un transformer de la familia Nemotron H de NVIDIA con 9.000 millones de parámetros nominales (según el nombre del modelo; el recuento de parámetros del repo no está verificado). Esta versión cuantizada ocupa 6,2 GB en disco y usa cuantización afín de 4 bits para todas las capas lineales del cuerpo, 8 bits para el token embedding y la cabeza de salida, y bfloat16 para 219 tensores pequeños como las normas.

Es relevante para desarrolladores que trabajan en Apple Silicon y necesitan ejecutar un modelo de 9B en local con mlx-lm, así como para quienes evalúan runtimes de inferencia en el borde comparando configuraciones de cuantización equivalentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (transformer, segun tag `nemotron_h` del repo) |
| Parametros totales | 9B nominales (segun nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Afin de 4 bits (cuerpo, group_size 32), 8 bits (embeddings y lm_head, group_size 32), bfloat16 (219 tensores pequenos) |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License Agreement (modificada el 24 de octubre de 2025) |
| Formato de pesos | safetensors (formato MLX) |
| Libreria | mlx (mlx-lm 0.32.2) |
| Tamano del repo | 6,2 GB |
| Modelo base | nvidia/NVIDIA-Nemotron-Nano-9B-v2 (revision 6533e8de2c68e4536bf7c411d7a3ce5734111476) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base nvidia/NVIDIA-Nemotron-Nano-9B-v2, etiquetado como `nemotron_h` en el repo. No se dispone en la información proporcionada de detalles sobre el número de capas, cabezas de atención, mecanismos de atención (lineal, híbrida, etc.) ni datos de entrenamiento del modelo original (tokens, composición del dataset, RLHF/DPO). Tampoco se documentan innovaciones técnicas del modelo base en la model card de esta cuantización.

El proceso de cuantización sí está documentado: se generó con mlx-lm 0.32.2 mediante cuantización afín y una regla `quant_predicate` que asigna 8 bits y group_size 32 a `backbone.embeddings` y `lm_head`, y 4 bits y group_size 32 al resto de módulos con método `to_quantized`. Los tensores pequeños (219, como las normas) permanecen en bfloat16. Esta configuración replica exactamente los anchos de cuantización de la versión LiteRT int4 del mismo modelo base, lo que permite comparar runtimes sin sesgo por diferencias de precisión.

## Capacidades

- Generación de texto en modo conversacional (pipeline `text-generation`, tag `conversational`).
- Ejecución local en Apple Silicon mediante mlx-lm.
- Verificación funcional básica: el autor reporta que respondió correctamente a cuatro preguntas cortas usando mlx-lm 0.32.2 en CPU Linux x86_64.
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes o multilingüismo: no disponibles en la información proporcionada (dependen del modelo base, cuya model card no se incluye aquí).

## Casos de uso

- Benchmark de runtimes en el borde: usar este repo junto con edge-llm-bench para comparar MLX frente a LiteRT con anchos de cuantización idénticos (4 bits cuerpo, 8 bits embeddings/head), eliminando la variable de precisión en la comparación.
- Inferencia local en Mac con Apple Silicon: ejecutar el modelo con `mlx_lm.generate` para prototipar asistentes conversacionales sin depender de la nube, aprovechando los 6,2 GB de peso.
- Validación de pipelines de cuantización: servir como referencia reproducible del script de conversión con `quant_predicate`, útil para verificar que otras cuantizaciones propias siguen la misma regla.
- Pruebas de regresión funcional: el chequeo de cuatro preguntas cortas documentado por el autor puede replicarse como smoke test tras actualizar mlx-lm.
- Evaluación en CPU Linux: el autor confirma funcionamiento en CPU x86_64 con mlx-lm 0.32.2, lo que permite usar el modelo en entornos sin GPU para pruebas de integración.
- Comparación de huella de memoria: al fijar los bits por grupo, el repo sirve para medir el impacto real de la cuantización 4/8 bits frente al modelo base en memoria y velocidad en un mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona una verificación funcional cualitativa (cuatro preguntas cortas respondidas correctamente en CPU Linux x86_64 con mlx-lm 0.32.2) y que el repo está pensado para el benchmark edge-llm-bench, sin cifras publicadas en la información proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada: el repo ocupa 6,2 GB en disco; en memoria se espera un consumo del mismo orden más overhead de mlx-lm (no cuantificado en la información disponible).
- GPU recomendadas: Apple Silicon (M-series) con mlx-lm, que es el objetivo declarado; también funciona en CPU Linux x86_64 según el autor.
- GPU NVIDIA: no disponible en la información proporcionada (el formato MLX no está orientado a CUDA).
- Despliegue: mlx-lm 0.32.2 con `mlx_lm.generate --model mlboydaisuke/NVIDIA-Nemotron-Nano-9B-v2-MLX-w4h8 --prompt "Hello" --max-tokens 1024`.
- Otros runtimes (vLLM, llama.cpp, Ollama, TGI): no disponibles para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| mlboydaisuke/NVIDIA-Nemotron-Nano-9B-v2-MLX-w4h8 | 9B nominales | 4 bits cuerpo, 8 bits embeddings/head | MLX safetensors | NVIDIA Open Model License | Objetivo: edge-llm-bench en Apple Silicon |
| litert-community/NVIDIA-Nemotron-Nano-9B-v2 (int4.litertlm) | 9B nominales | 4 bits cuerpo, 8 bits embeddings/head (equivalente) | LiteRT | NVIDIA Open Model License | Misma configuración de bits, runtime distinto |
| nvidia/NVIDIA-Nemotron-Nano-9B-v2 | 9B nominales | Sin cuantizar (original) | safetensors | NVIDIA Open Model License | Modelo base de referencia |

## Limitaciones y advertencias

- Es una cuantización de terceros (mlboydaisuke), no una publicación oficial de NVIDIA; el autor indica que la carpeta difiere del modelo fuente únicamente en la cuantización descrita.
- El recuento de parámetros del repo no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- La cuantización de 4 bits puede degradar la calidad frente al modelo base; no se han publicado evaluaciones cuantitativas que lo midan.
- Licencia NVIDIA Open Model License: los redistribuidores deben entregar una copia del acuerdo; si se elude, desactiva o reduce la eficacia de limitaciones técnicas, guardrails de seguridad, cifrado o mecanismos de autenticación sin un guardrail equivalente, los derechos bajo el acuerdo terminan automáticamente. El uso debe ser coherente con los términos Trustworthy AI de NVIDIA.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto en la información proporcionada.
- El formato MLX limita su uso a entornos Apple Silicon o mlx-lm; no es directamente desplegable en vLLM, TGI u Ollama.
- Solo se documenta una verificación funcional muy básica (cuatro preguntas); no hay evidencia publicada de robustez en producción.

## Enlaces

- Repo Hugging Face: https://huggingface.co/mlboydaisuke/NVIDIA-Nemotron-Nano-9B-v2-MLX-w4h8
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Nano-9B-v2
- Modelo base (revisión usada): https://huggingface.co/nvidia/NVIDIA-Nemotron-Nano-9B-v2/blob/6533e8de2c68e4536bf7c411d7a3ce5734111476/README.md
- Benchmark edge-llm-bench: https://github.com/john-rocky/edge-llm-bench
- Versión LiteRT comparable: https://huggingface.co/litert-community/NVIDIA-Nemotron-Nano-9B-v2
- Términos Trustworthy AI de NVIDIA: https://www.nvidia.com/en-us/agreements/trustworthy-ai/terms/

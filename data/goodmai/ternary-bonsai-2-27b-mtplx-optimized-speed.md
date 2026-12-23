# goodmai/Ternary-Bonsai-2-27B-MTPLX-Optimized-Speed

## Resumen

Ternary-Bonsai-2-27B-MTPLX-Optimized-Speed es un empaquetado para MTPLX de Ternary Bonsai 2 27B, un modelo de Prism ML que reconstruye Qwen 3.8 27B con pesos ternarios (−1, 0, +1) y una escala por grupo. El resultado es un modelo de 27B de parametros que ocupa 7,67 GB en pesos (8,85 GB de descarga) y que, segun Prism ML, conserva el 98,2 % del promedio de benchmarks del modelo completo. Esta version anade el head de multi-token prediction (MTP) de Qwen 3.8 27B para decodificacion especulativa nativa en Apple Silicon.

La relevancia practica es que permite ejecutar un modelo de 27B con vision en Macs con 16 GB de memoria unificada, algo inviable con el Qwen 3.8 27B en 4 bits (23,9 GB de pico medido). En MTPLX 2.12.0 sobre un M5 Max con 128 GB, el modelo decodifica a 64,4 tok/s tras un prompt de 4.061 tokens, frente a 52,6 tok/s del 27B en 4 bits, con un pico de memoria de 11,4 GB frente a 23,9 GB. La ficha corresponde a un repositorio derivado del upstream de Youssofal, con 174 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen 3.8 27B) con pesos ternarios y head de multi-token prediction (MTP) |
| Parametros totales | 27B (segun nombre del modelo y model card; recuento no verificado) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | Hasta 262.144 tokens; en la practica 8.192 en 16 GB, 20.480 en 18 GB, 94.208 en 24 GB |
| Tipos de cuantizacion | Ternaria (2-bit, valores −1/0/+1 con una escala por grupo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 8,8 GB; libreria mtplx) |

## Arquitectura y entrenamiento

El modelo parte de Qwen 3.8 27B (Apache 2.0) y lo reconstruye con pesos ternarios mediante la herramienta Bonsai de Prism ML: cada peso del modelo de lenguaje se almacena como −1, 0 o +1 con una escala por grupo, lo que reduce el modelo de lenguaje a 7,67 GB. Esta version anade el head de multi-token prediction de Qwen 3.8 27B, que genera borradores que el modelo completo verifica en una sola pasada. MTPLX implementa kernels de GPU especificos para la rotacion de Prism ML y para la multiplicacion de matrices ternaria, y acepta borradores con la regla de razon de probabilidades mas remuestreo residual, de modo que la salida sigue la distribucion del modelo a cualquier temperatura. La torre de vision de Qwen 3.8 27B esta incluida.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. El contrato de servicio se distribuye en `mtplx_runtime.json`, que MTPLX lee al cargar el modelo. La profundidad de MTP es 1 y el esfuerzo de razonamiento es medio por defecto, con opcion xhigh.

## Capacidades

- Generacion de texto y razonamiento conversacional en modo image-text-to-text.
- Capacidad de vision: procesa imagenes junto con texto gracias a la torre de vision de Qwen 3.8 27B.
- Generacion de codigo, orientada a clientes de agentes como OpenCode y Claude Code segun las etiquetas del repositorio.
- Decodificacion especulativa con multi-token prediction (MTP) para acelerar la inferencia en Apple Silicon.
- Modo de razonamiento configurable (medio por defecto, xhigh disponible).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: implicito en las etiquetas (opencode, claude-code), sin detalle tecnico en la model card.

## Casos de uso

- Asistente de codigo local en MacBook: con 16 GB de memoria unificada se puede servir el modelo con un contexto de 8.192 tokens y usarlo desde clientes de agentes (OpenCode, Claude Code) sin salir del equipo, aprovechando la decodificacion especulativa para reducir la latencia por token.
- Analisis de imagenes y documentos en local: la torre de vision permite describir capturas, diagramas o capturas de pantalla en flujos de trabajo privados, con un pico de memoria de 11,4 GB a 4K de prompt.
- Prototipado de agentes con contexto largo: en Macs de 24 GB el contexto sube a 94.208 tokens, suficiente para tareas de agente que acumulan historial de herramientas y ficheros.
- Servidor local compatible con OpenAI y Anthropic: MTPLX expone una API local que permite integrar el modelo en pipelines existentes sin cambiar el codigo cliente.
- Evaluacion de modelos ternarios: util para investigadores que quieren medir la perdida de calidad de la cuantizacion ternaria frente al Qwen 3.8 27B en 4 bits en tareas concretas.
- Generacion de codigo en entornos con restricciones de memoria: el modelo cabe donde el 27B en 4 bits no cabe (16–31 GB), a costa de una cuantizacion mas agresiva.
- Inferencia offline en portatiles: al no requerir GPU dedicada, permite trabajar sin conexion en MacBook Air, MacBook Pro o Mac mini con Apple Silicon.

## Benchmarks y rendimiento

Datos medidos en MTPLX 2.12.0 (22 de septiembre de 2026) sobre MacBook Pro M5 Max con 128 GB, temperatura 1.0, top-p 0.95, top-k 20, thinking desactivado, 512 tokens generados, un modelo cargado a la vez:

| Prompt | Bonsai 2 27B Optimized Speed | Qwen 3.8 27B Optimized Speed | Pico de memoria (Bonsai / 27B) |
|---|---:|---:|---:|
| 4.061 tokens | 64,4 tok/s | 52,6 tok/s | 11,4 GB / 23,9 GB |
| 16.350 tokens | 57,1 tok/s | 51,0 tok/s | 14,6 GB / 27,0 GB |

Prism ML reporta 46,8 tok/s para Bonsai 2 27B en un M5 Max con MLX, y que el modelo conserva el 98,2 % del promedio de benchmarks del Qwen 3.8 27B completo. No se han publicado en la informacion disponible resultados detallados de benchmarks como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/memoria unificada: 8,85 GB de descarga; pico de 11,4 GB con prompt de 4K y 14,6 GB con prompt de 16K.
- Macs recomendados: Apple Silicon con 16 GB o mas de memoria unificada (18 GB o mas para clientes de agentes como OpenCode).
- Contexto segun memoria: 8.192 tokens en 16 GB, 20.480 en 18 GB, 94.208 en 24 GB, hasta 262.144.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el modelo esta orientado a Apple Silicon via MLX/MTPLX.
- Opciones de despliegue: MTPLX 2.12.0 o posterior (app de macOS o CLI con `pip install mtplx`), y Basalt v0.11.0 o posterior (Swift 6.4 / MLX) con servidor local compatible con OpenAI, Anthropic y MCP.
- Latencia y throughput: 64,4 tok/s a 4K de prompt y 57,1 tok/s a 16K en M5 Max con MTPLX 2.12.0; 46,8 tok/s con MLX segun Prism ML.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2-27B-MTPLX-Optimized-Speed | 27B (ternario 2-bit) | Hasta 262.144 (limitado por memoria) | 64,4 tok/s en M5 Max (MTPLX) | Apache 2.0 | Hugging Face, MTPLX, Basalt |
| Qwen 3.8 27B Optimized Speed (4-bit) | 27B (4-bit) | No disponible en la informacion | 52,6 tok/s en M5 Max (MTPLX) | Apache 2.0 | Hugging Face (Youssofal) |
| prism-ml/Ternary-Bonsai-2-27B-mlx-2bit | 27B (ternario) | No disponible | 46,8 tok/s en M5 Max (MLX) | Apache 2.0 | Hugging Face (Prism ML) |
| MiMo V2.6 Qwen 9B Optimized Speed | 9B | No disponible | No disponible | No disponible | Hugging Face (Youssofal) |

## Limitaciones y advertencias

- La cuantizacion ternaria reduce la calidad frente al modelo completo; Prism ML cifra la retencion en el 98,2 % del promedio de benchmarks, pero no hay desglose por tarea en la informacion disponible.
- El contexto maximo depende de la memoria disponible: en 16 GB queda en 8.192 tokens, muy por debajo de los 262.144 teoricos.
- El modelo esta orientado a Apple Silicon (MLX/MTPLX); no se documenta soporte para CUDA, vLLM, llama.cpp u Ollama.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; no se puede confirmar el rendimiento en castellano.
- El repositorio es un derivado de terceros (goodmai) del upstream de Youssofal; conviene verificar la integridad de los pesos antes de usarlo en produccion.
- El alcance del recuento de parametros no esta verificado; el tamano de 27B proviene del nombre y la model card.
- Licencia Apache 2.0 permite uso comercial, pero cada repositorio de modelo puede tener su propia licencia de pesos segun la documentacion de Basalt.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/Ternary-Bonsai-2-27B-MTPLX-Optimized-Speed
- Upstream: https://huggingface.co/Youssofal/Ternary-Bonsai-2-27B-MTPLX-Optimized-Speed
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-mlx-2bit
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Hermano 4-bit: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Optimized-Speed
- Hermano 9B: https://huggingface.co/Youssofal/MiMo-V2.6-Qwen-9B-MTPLX-Optimized-Speed
- MTPLX: https://mtplx.com
- Basalt (GitHub): https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Basalt v0.23.0: https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Web de Basalt: https://bas-alt.vercel.app
- Demo Basalt: https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2FTernary-Bonsai-2-27B-MTPLX-Optimized-Speed&role=mtp

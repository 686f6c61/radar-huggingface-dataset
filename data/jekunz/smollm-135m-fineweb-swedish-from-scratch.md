# jekunz/smollm-135m-fineweb-swedish-from-scratch

## Resumen

`jekunz/smollm-135m-fineweb-swedish-from-scratch` es un modelo de lenguaje de 134,5 millones de parametros desarrollado por Jenny Kunz como artefacto de investigacion para el articulo "Preferences for Idiomatic Language are Acquired Slowly — and Forgotten Quickly: A Case Study on Swedish" (TACL 2026). Replica la arquitectura y configuracion de SmolLM2-135M (transformer tipo Llama) pero se entrena desde cero sobre la porcion en sueco de FineWeb-2, sin inicializacion desde pesos multilingues.

El modelo se creo para estudiar la dinamica de preentrenamiento y la adquisicion de preferencias por lenguaje idiomatico en sueco, no como herramienta de produccion. El autor advierte explicitamente que no lo recomienda para uso practico. Su interes radica en ser un punto de referencia controlado para investigacion sobre entrenamiento monolingue de modelos pequenos.

Con 134,5 M de parametros, contexto maximo de 8192 tokens durante el entrenamiento y licencia Apache 2.0, es un modelo pequeno y ligero, pero su naturaleza de investigacion y la ausencia total de alineacion limitan su aplicabilidad fuera de experimentos academicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (misma arquitectura y configuracion que SmolLM2-135M) |
| Parametros totales | 134.515.008 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (longitud maxima durante el entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/otras no disponibles) |
| Idiomas soportados | Sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo emplea la misma arquitectura y configuracion que SmolLM2-135M, un transformer decoder-only de tipo Llama con 134,5 M de parametros. Se entrena desde cero (from scratch) sobre la porcion en sueco del corpus FineWeb-2, sin inicializacion desde un modelo multilingue previo, lo que permite aislar el efecto de un preentrenamiento puramente monolingue.

Los hiperparametros de entrenamiento publicados son: 1 epoca, tasa de aprendizaje 5e-4, scheduler coseno, ratio de warmup 0,05, batch size 1, 4 GPU A100 de 40 GB, 64 pasos de acumulacion de gradiente y batch size efectivo de 256. La longitud maxima de contexto durante el entrenamiento fue de 8192 tokens. No se aplico ningun tipo de alineacion (ni RLHF, ni DPO, ni SFT), por lo que el modelo es un checkpoint puro de preentrenamiento. No se especifica el numero total de tokens vistos ni la composicion detallada del dataset en la informacion disponible.

## Capacidades

- Generacion de texto en sueco, heredada del preentrenamiento sobre FineWeb-2 en ese idioma.
- Modelado de lenguaje autoregresivo basico; no hay capacidades de razonamiento avanzado, codigo ni matematicas documentadas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al sueco; no hay evidencia de transferencia a otros idiomas.
- No se documentan capacidades especiales (modo thinking, vision, audio, etc.).
- El tag "conversational" aparece en los metadatos del Hub, pero la model card no describe ningun formato de chat ni plantilla conversacional.

## Casos de uso

- Investigacion sobre preentrenamiento monolingue: usar el modelo como punto de control para estudiar como un modelo pequeno adquiere representaciones del sueco cuando se entrena desde cero, comparandolo con variantes multilingues.
- Estudio de la adquisicion de lenguaje idiomatico: el propio articulo para el que se creo el modelo analiza la evolucion de preferencias por expresiones idiomaticas en sueco a lo largo del entrenamiento.
- Experimentos de ablacion controlados: al compartir arquitectura con SmolLM2-135M, permite comparar el efecto de entrenar solo en sueco frente a un preentrenamiento multilingue con los mismos hiperparametros.
- Evaluacion de sesgos y alucinacion en modelos sin alinear: util como caso base para medir que ocurre cuando no se aplica ninguna alineacion.
- Generacion de texto en sueco para tareas exploratorias de bajo riesgo donde se acepta ruido y alucinacion, como prototipos academicos.
- Benchmark de eficiencia de inferencia en modelos de ~135 M: sirve para medir latencia y throughput en hardware modesto con arquitectura Llama conocida.
- Analisis de corpus y linguistica computacional en sueco: generacion de continuaciones para inspeccionar el comportamiento del modelo sobre fenomenos linguisticos concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 540 MB solo para pesos (134,5 M x 4 bytes), mas overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 270 MB para pesos, mas overhead.
- VRAM estimada en int8: aproximadamente 135 MB; en int4, alrededor de 70 MB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; A100 o H100 no son necesarias para inferencia.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, incluso GPUs integradas con suficiente memoria compartida).
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag presente), endpoints compatibles; llama.cpp/Ollama no estan confirmados pero serian viables convirtiendo a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| jekunz/smollm-135m-fineweb-swedish-from-scratch | 134,5 M | 8192 | Sueco | Apache 2.0 | Investigacion, sin alinear |
| SmolLM2-135M | 135 M | 8192 (arquitectura) | Multilingue | Apache 2.0 | Base multilingue con alineacion |
| Otros modelos suecos pequenos | No disponible | No disponible | Sueco | No disponible | No se dispone de datos comparables |

La comparativa directa mas relevante es con SmolLM2-135M, del que hereda arquitectura y configuracion exactas; la diferencia clave es el corpus de entrenamiento (solo sueco frente a multilingue) y la ausencia de alineacion. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: el autor indica explicitamente que no lo recomienda para ningun proposito practico.
- Sin alineacion: no se aplico RLHF, DPO ni SFT, por lo que el modelo refleja los sesgos del corpus web y produce numerosas alucinaciones.
- Sesgos del corpus: entrenado sobre FineWeb-2 en sueco, hereda los sesgos y ruido de datos web.
- Solo sueco: no hay soporte documentado para otros idiomas.
- Sin formato conversacional: aunque el tag "conversational" figura en el Hub, no se describe plantilla de chat.
- Riesgo de alucinacion elevado por la ausencia de alineacion y el tamano reducido.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor desaconseja su uso en produccion por motivos tecnicos.
- No hay benchmarks publicados que permitan estimar su calidad objetiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/smollm-135m-fineweb-swedish-from-scratch
- Articulo en TACL (ACL Anthology): https://aclanthology.org/2026.tacl-1.57/
- Preprint en arXiv: https://arxiv.org/abs/2602.03484
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2

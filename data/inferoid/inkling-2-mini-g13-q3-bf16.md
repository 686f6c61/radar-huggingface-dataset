# Inferoid/Inkling-2-Mini-g13-q3-bf16

## Resumen

Inkling-2-Mini-g13-q3-bf16 es una conversión al formato MLX del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario Inferoid como espejo de la build original de yonlyyone. Está pensada para ejecutarse en GPUs de Apple Silicon (familias M4 y M5) mediante el motor g13, con pesos en BF16 nativo y un esquema de cuantización interna de 3 bits (etiquetado q3-bf16). El repositorio pesa 13 GB y contiene 26.388.641.280 parámetros según los safetensors reales.

El modelo conserva el codificador de visión y el proyector multimodales completos (422 tensores bajo `vision_tower.*`), aunque el motor g13 los desactiva por defecto en Macs de 16 a 24 GB para ahorrar unos 620 MiB de VRAM. La licencia es Apache-2.0, aunque el uso queda sujeto a la política de uso aceptable de Thinking Machines.

Es relevante porque ofrece una vía práctica de desplegar un modelo multimodal de unos 26.000 millones de parámetros en hardware de consumo Apple sin depender de CUDA, algo poco habitual en ese rango de tamaño. La información pública sobre el modelo base y sus capacidades es escasa en la documentación disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el tag `inkling2_loop` sugiere una variante con bucles recurrentes; sin confirmar) |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | build q3-bf16 (cuantizacion de 3 bits con pesos BF16); el repo se etiqueta como 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (sujeta a la politica de uso aceptable de Thinking Machines) |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base. El tag `inkling2_loop` apunta a una posible estructura con capas recurrentes o bucles de cómputo, pero la model card no lo confirma. El modelo es multimodal: incluye codificador de visión y proyector (`vision_tower.*`, 422 tensores) además del tronco de lenguaje.

Tampoco hay información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La conversión a MLX se ha realizado con la herramienta `g13 convert` del motor g13-engine, orientada a GPUs M4/M5 con soporte nativo de BF16.

## Capacidades

- Generación de texto y razonamiento de propósito general (inferido del tamaño y del pipeline, sin confirmación documental).
- Procesamiento de imágenes mediante el codificador de visión incluido (activable con `g13 serve --vision on`).
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (thinking): no disponible.

## Casos de uso

- Inferencia local en Macs con Apple Silicon: el modelo se ejecuta con el motor g13 en equipos M4/M5, lo que permite disponer de un modelo de 26.000 millones de parámetros sin GPU dedicada. Adecuado para prototipado y desarrollo en local.
- Análisis de imágenes en escritorio: con la visión activada, puede emplearse para describir, clasificar o extraer información de capturas e imágenes dentro de flujos de trabajo locales.
- Asistentes personales offline: al ejecutarse íntegramente en el equipo, resulta apto para escenarios donde los datos no deben salir de la máquina.
- Evaluación comparativa de cuantizaciones: sirve para medir la pérdida de calidad de una build q3-bf16 frente al modelo base en tareas concretas del usuario.
- Pruebas de pipelines MLX: útil para validar integraciones con la librería MLX y el motor g13 antes de pasar a producción.
- Distribución empaquetada en aplicaciones: el espejo mantiene una revisión fija (`7a7c673`) para que la descarga de una app cliente permanezca estable, lo que facilita el despliegue controlado de la versión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 13 GB; en Macs de 16 a 24 GB la visión se desactiva por defecto para ahorrar unos 620 MiB.
- GPU recomendadas: Apple Silicon M4 y M5 (soporte nativo BF16 según la model card).
- Cabe en GPU de consumo: sí, en Macs con memoria unificada de 16 GB o superior; no está orientado a GPUs NVIDIA.
- Opciones de despliegue: motor g13 (`g13 serve --model ...`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La cuantización q3-bf16 puede degradar la calidad frente al modelo base; no se documenta la magnitud de la pérdida.
- La visión está desactivada por defecto en Macs de 16 a 24 GB; hay que habilitarla explícitamente.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento multilingüe del modelo base.
- La licencia Apache-2.0 convive con la política de uso aceptable de Thinking Machines, que puede imponer restricciones adicionales al uso comercial.
- Es un espejo no oficial: los pesos no los mantiene el autor original, aunque la revisión está fijada.
- No se documentan requisitos de contexto ni límites de longitud de entrada.

## Enlaces

- Repositorio: https://huggingface.co/Inferoid/Inkling-2-Mini-g13-q3-bf16
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build original espejada: https://huggingface.co/yonlyyone/Inkling-2-Mini-g13-q3-bf16
- Motor g13: https://gitlab.com/karulab/g13-engine

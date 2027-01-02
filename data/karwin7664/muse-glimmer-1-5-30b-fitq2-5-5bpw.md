# karwin7664/Muse-Glimmer-1.5-30B-FITQ2-5.5bpw

## Resumen

Muse-Glimmer-1.5-30B-FITQ2-5.5bpw es una versión cuantizada mediante FITQ 2.0 de Muse-Glimmer-1.5-30B, un modelo multimodal base de meta-models orientado a tareas de imagen-texto a texto. La publicación corresponde al usuario karwin7664 y emplea el formato trellis de FITQ 2.0 con un presupuesto de 5,50 bits por peso, lo que reduce el modelo de 30.000 millones de parámetros nominales a un repositorio de 21,1 GB que puede ejecutarse en GPUs de 24 GB o más.

El checkpoint conserva la licencia Apache 2.0 del modelo original y mantiene el pipeline image-text-to-text, por lo que sirve para aplicaciones que combinan texto y visión: descripción de imágenes, lectura de documentos, razonamiento visual y conversación multimodal. La cuantización específica FITQ 2.0 incorpora redondeo trellis de dos lados (`H_out`) y mantiene 13 tensores de atención de máxima sensibilidad en precisión plain8 y 562 tensores en formato fq6, de modo que el resultado se presenta como una cuantización cercana a la pérdida nula ("near-lossless") orientada a GPUs de 24 GB.

El interés inmediato del modelo reside en que permite desplegar un modelo de 30B con visión en hardware de gama alta de consumo o de estación de trabajo (la VRAM estimada es de 19,67 GiB de pesos en GPU, incluidos 1,35 GiB de visión fq6, y 18,32 GiB en modo solo texto), frente a los aproximadamente 60 GB que ocuparía un BF16 equivalente. La fecha de creación del repositorio es el 26 de diciembre de 2026 y la última actualización el 30 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `muse_glimmer` (transformer multimodal, según tag de la model card); arquitectura interna no detallada en la información disponible |
| Parametros totales | 30.000 millones nominales (base Muse-Glimmer-1.5-30B); 6.556.744.592 parámetros en los metadatos de pesos completos del Hub |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ 2.0 (`v2.0.1`), formato trellis, 5,50 bpw; componentes en plain8 (13 tensores de atención) y fq6 (562 tensores); cuantización de dos lados `H_out` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `trellis`) |

## Arquitectura y entrenamiento

La model card del checkpoint indica que el modelo se basa en Muse-Glimmer-1.5-30B de `meta-models` y aplica una cuantización FITQ 2.0 (versión `v2.0.1`) de tipo trellis, con redondeo de dos lados `H_out`. El presupuesto de cuantización es de 5,50 bits por peso (nivel denominado "5.50 bpw flagship" por el autor), con un total de 19,67 GiB de pesos en GPU incluyendo 1,35 GiB correspondientes a la parte de visión en formato fq6; en modo solo texto, la ocupación es de 18,32 GiB.

Un detalle técnico relevante es que la cuantización preserva 13 tensores de atención de mayor sensibilidad en precisión plain8 y 562 tensores en fq6, lo que reduce el impacto de la cuantización en las capas críticas. El checkpoint se ha evaluado frente al modelo original en BF16 mediante la herramienta `fitq eval`, y la model card indica que el resultado se mantiene en un nivel cercano a la pérdida nula para el presupuesto de 5,50 bpw.

No se detallan en la información disponible la composición del dataset de entrenamiento, el número de tokens, ni si el modelo base empleó RLHF o DPO. La model card tampoco describe innovaciones de decodificación o atención lineal.

## Capacidades

- Generación de texto y respuestas conversacionales multi-turno (pipeline `image-text-to-text`, tag `conversational`).
- Comprensión de imágenes y razonamiento imagen-texto: la parte visual del modelo se mantiene cuantizada en fq6 (1,35 GiB).
- Capacidad de funcionar en modo solo texto con un requisito de memoria reducido (18,32 GiB en GPU).
- Cuantización orientada a inferencia rápida en Tensor Core nativo mediante la herramienta CUDAXceed, con soporte en versiones específicas por arquitectura de GPU (Volta `sm_70`, Turing `sm_75`, Ampere `sm_80/86`, Ada `sm_89`, Hopper `sm_90a`, Blackwell `sm_100a/103a/120a/121a`).
- No se detallan en la información disponible capacidades específicas de tool calling, razonamiento multi-paso, matemáticas, código, audio o modo "thinking".
- Idiomas soportados no disponibles en la model card.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones con texto e imágenes (por ejemplo, capturas de errores o productos) gracias al pipeline `image-text-to-text` y a la ventana de contexto del modelo base, que no está detallada en la model card.
- Análisis de documentos escaneados en producción: la parte de visión en fq6 permite extraer información de facturas, formularios o tickets mediante inferencia en una GPU de 24 GB, integrando el modelo en pipelines de ingesta documental.
- Asistentes de accesibilidad: generación de descripciones textuales de imágenes para usuarios con discapacidad visual, ejecutando el modelo en una RTX 4090 o GPU equivalente de 24 GB.
- Búsqueda visual y moderación de contenido: clasificación y etiquetado de imágenes con texto asociado, adecuado para revisiones a escala en servidores con A100 o H100 donde se puede aprovechar el stack CUDAXceed en Ampere o Hopper.
- Prototipado de agentes de visión en estaciones de trabajo: la cuantización a 5,50 bpw permite iterar sobre el modelo en una única GPU consumer de 24 GB sin necesidad de infraestructura de clúster.
- Despliegue edge/on-premise en entornos con requisitos de privacidad: el repositorio de 21,1 GB y la licencia Apache 2.0 permiten ejecutar el modelo en hardware propio sin dependencias de servicios en la nube.
- Investigación en cuantización: el checkpoint y la herramienta `fitq` permiten reproducir evaluaciones frente al BF16 original y comparar presupuestos de bits (5,50 bpw, plain8, fq6) en tareas multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la existencia de una evaluación frente al modelo BF16 mediante `fitq eval`, pero no incluye cifras ni tablas comparativas en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: 19,67 GiB de pesos en GPU incluyendo la parte de visión en fq6 (1,35 GiB); 18,32 GiB en modo solo texto. A estos valores hay que añadir el espacio de activaciones y caché KV, no cuantificado en la información disponible.
- GPUs recomendadas: cualquiera con al menos 24 GB de VRAM para el modo multimodal completo. La model card enumera soporte en CUDAXceed para Volta (V100), Turing (Quadro RTX 6000/8000, 2080 Ti, T4), Ampere (A100, RTX 30), Ada (RTX 40, L40S, RTX 6000 Ada), Hopper (H100, H200, GH200) y Blackwell (B200, B300, RTX PRO 6000, RTX 50, DGX Spark).
- Cabe en GPU consumer: sí, en RTX 4090 o RTX 5090 (24 GB o más) para el modo completo, y en GPUs de 20-24 GB en modo solo texto, siempre que se reserve memoria para activaciones.
- Opciones de despliegue: la model card indica que la inferencia nativa FITQ 2.0 se soporta en CUDAXceed y sus forks por arquitectura (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La model card afirma que la ejecución con CUDAXceed se realiza a velocidad nativa de Tensor Core, pero no incluye mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-FITQ2-5.5bpw | 30B nominales (6.556.744.592 en metadatos del Hub) | No disponible | FITQ 2.0 trellis 5,50 bpw | Apache 2.0 | Hugging Face, inferencia vía CUDAXceed |
| Muse-Glimmer-1.5-30B (base) | 30B nominales | No disponible | BF16 | Apache 2.0 | Hugging Face |
| Otros modelos multimodales de ~30B de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de modelos comparables adicionales en la información proporcionada, por lo que la comparación con alternativas de la misma categoría queda marcada como no disponible.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos conocidos en la información disponible; al ser un modelo multimodal, caben los sesgos habituales en datos imagen-texto, pero no hay datos concretos.
- Riesgo de alucinación: no hay evaluación ni advertencias específicas en la model card.
- Cuantización: aunque el autor describe el checkpoint como "near-lossless", se trata de una cuantización a 5,50 bpw; en tareas de precisión (texto en imágenes, OCR fino, razonamiento numérico) la degradación frente al BF16 no se ha cuantificado en la información disponible.
- Idiomas: no se especifican los idiomas soportados, lo que impide garantizar el rendimiento en castellano o en otros idiomas distintos del inglés sin evaluación previa.
- Contexto: la longitud de contexto del modelo no está documentada en la información disponible.
- Dependencia de herramienta: la ejecución de la inferencia FITQ 2.0 requiere CUDAXceed (o sus forks) en versión `v1.1`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- EL repositorio incluye enlaces de afiliado y plantillas de despliegue en la nube (Vast.ai, RunPod) en la model card; conviene revisarlos antes de usarlos.
- Licencia Apache 2.0: permite uso comercial, pero es obligatorio conservar el archivo `LICENSE` y las atribuciones correspondientes al modelo base de `meta-models`.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-FITQ2-5.5bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Herramienta de cuantización FITQ: https://github.com/Morrowmake/fitq
- Hub de inferencia CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Forks por arquitectura: https://github.com/wjsghk7664/VoltaXceed-Dense, https://github.com/wjsghk7664/TuringXceed-Dense, https://github.com/wjsghk7664/AmpereXceed-Dense, https://github.com/wjsghk7664/AdaXceed-Dense, https://github.com/wjsghk7664/HopperXceed-Dense, https://github.com/wjsghk7664/BlackwellXceed-Dense
- Simulador y configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Despliegue en la nube: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FMuse-Glimmer-1.5-30B-FITQ2-5.5bpw, https://runpod.io?ref=f5b5tjov, https://github.com/wjsghk7664/cudaxceed-cloud

# forge18/coalesce-models

## Resumen

`forge18/coalesce-models` es un repositorio de paquetes de publicación verificados ("release packs") para el proyecto Coalesce, publicado por el usuario forge18. No es un modelo único, sino un contenedor de dos paquetes diferenciados: un juez visual embebido (`decider/v5`) basado en Valen-Decision-1.5-0.8B en formato ONNX cuantizado a 8 bits, y un complemento opcional de generación de imágenes y turnarounds ortográficos basado en FLUX.3 Image Klein con adaptadores LoRA.

El paquete principal, `decider/v5`, resuelve la evaluación visual de baja latencia en CPU y en plataformas cruzadas (macOS, Windows y Linux) mediante ONNX Runtime, con un tamaño de 996,8 MiB y sin pesos de 4 bits. El paquete `turnaround/klein-q8_0-qwen3vl4b-q4km-ae` añade generación local de imágenes y vistas ortográficas de tres y cuatro paneles, pensadas para flujos de diseño de conceptos 3D/2D.

Su relevancia actual radica en la combinación de un pipeline multimodal completamente local, con cuantización agresiva (Q8, Q4_K_M), formatos portables (ONNX y GGUF) y verificación por sumas SHA-256, orientado a despliegues en dispositivos sin GPU dedicada. El repositorio ocupa 10,1 GB y declara 5.548.681.984 parámetros en los metadatos del Hub.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone transformer multimodal con MixerHead (paquete decider); pipeline de difusión + encoder de visión Qwen3-VL (paquete turnaround). Detalle interno no disponible |
| Parámetros totales | 5.548.681.984 (metadatos del Hub, agregado del repositorio) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | ONNX Q8 (MatMulNBits y embedding int8 simétrico por fila), FP32 para decoders y cabeza; GGUF Q8_0 y Q4_K_M; LoRA en F8_E4M3 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (+ `.data`), GGUF, safetensors, binario int8 de embeddings, JSON de configuración, `checksums.sha256` |

Detalle de los paquetes:

| Paquete | Contenido | Tamaño |
|---|---|---|
| `decider/v5` | `decision-q8-all.onnx`, `vision-q8-mha.onnx`, `grounding.onnx`, `embedding_q8.bin`, política de calibración y tokenizer | 996,8 MiB (14 ficheros) |
| `turnaround/klein-q8_0-qwen3vl4b-q4km-ae` | `diffusion.gguf` (Q8_0), `qwen3-vl-4b.gguf` (Q4_K_M), `ae.safetensors`, tres LoRA F8_E4M3, metadatos | 8,38 GiB (7 ficheros) |

## Arquitectura y entrenamiento

El paquete `decider/v5` se apoya en el modelo base Valen-Decision-1.5-0.8B (`stage_v5`) y se exporta a ONNX Runtime con un backbone Q8 cuantizado mediante MatMulNBits y una cabeza MixerHead en FP32. El codificador visual (`vision-q8-mha.onnx`) incorpora una atención multi-cabeza fusionada del dominio `com.microsoft`, también en Q8, mientras que el decoder de grounding se mantiene en FP32. La tabla de embeddings se almacena como int8 simétrico por fila y se carga en streaming bajo demanda, lo que reduce el pico de memoria durante la inferencia. El paquete incluye una política de calibración de segunda etapa (`stage2_calibration_policy.json`), pero no se han publicado detalles de composición del dataset ni de si hubo ajuste por RLHF o DPO.

El paquete `turnaround` combina un modelo de difusión FLUX.3 Image Klein en GGUF Q8_0 con un encoder Qwen3-VL-4B en Q4_K_M y un autoencoder en safetensors, ejecutado mediante `stable-diffusion.cpp` a través de un helper privado `coalesce-sd` con backend Metal en macOS y Vulkan en Windows y Linux. Se añaden tres adaptadores LoRA de rango 8 en F8_E4M3 (17,8-20,1 MB) entrenados para generar vistas ortográficas: `turnaround_lora` (front | right side | 180° back, escala 0,85, K=8), `tileset_lora` (front | right side | 90° top-down | isometric, escala 0,80, K=8) y `ref_edit_lora` (referencia de concepto a turnaround de tres paneles, escala 0,75, K=8). El autor reporta tasas de éxito de 98,2 %, 100,0 % y 100,0 % en evaluaciones con tres semillas, respectivamente.

## Capacidades

- Evaluación visual (visual question answering) de baja latencia sobre CPU mediante ONNX Runtime.
- Decodificación de grounding espacial a través de un decoder FP32 dedicado.
- Inferencia multiplataforma en macOS, Windows y Linux sin dependencia de GPU dedicada para el paquete decider.
- Generación local de imágenes con FLUX.3 Image Klein y encoder de visión Qwen3-VL-4B.
- Generación de turnarounds ortográficos de tres paneles (front, lateral derecho, trasera a 180°) y de cuatro paneles (front, lateral derecho, cenital a 90°, isométrica).
- Conversión de una referencia visual de concepto (3D o 2D) a un turnaround ortográfico de tres paneles.
- Generación de tilesets ortográficos consistentes entre vistas.
- Verificación de integridad de los paquetes mediante `checksums.sha256`.
- Carga en streaming de la tabla de embeddings int8 para limitar el consumo de memoria.
- Soporte de tool calling, agentes, razonamiento multietapa o modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Diseño de conceptos 3D en estudios pequeños: usar `ref_edit_lora` para convertir una única vista de referencia en un turnaround de tres paneles que sirva de base a modeladores, reduciendo el tiempo de bloqueo inicial sin depender de servicios en la nube.
- Generación de tilesets para videojuegos: `tileset_lora` produce vistas ortográficas consistentes (front, lateral, cenital, isométrica) del mismo objeto, adecuadas para documentación de assets o guías de estilo.
- Clasificación y juicio visual en dispositivos periféricos: el paquete `decider/v5` funciona en CPU con 996,8 MiB, por lo que puede integrarse en aplicaciones de escritorio macOS, Windows o Linux para verificar imágenes de entrada sin GPU.
- Control de calidad en pipelines de assets: el decoder de grounding en FP32 permite comprobar correspondencia entre etiquetas y regiones de una imagen antes de publicar un lote de recursos gráficos.
- Prototipado local de flujos multimodales: investigadores pueden combinar el juez visual y el generador en una misma máquina con backend Metal o Vulkan, sin servicios externos, para experimentar con bucles de generación y evaluación.
- Distribución verificable en entornos con requisitos de reproducibilidad: los paquetes incluyen sumas SHA-256 y ficheros de configuración, lo que permite fijar versiones exactas de pesos y política de calibración en despliegues internos.
- Evaluación de modelos pequeños en entornos educativos: el decider ONNX ofrece un caso práctico de cuantización Q8 y despliegue con ONNX Runtime para formación en optimización de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta tasas de éxito de los LoRA en evaluaciones con tres semillas: 98,2 % para `turnaround_lora`, 100,0 % para `tileset_lora` y 100,0 % para `ref_edit_lora`.

## Requisitos de hardware

- Paquete `decider/v5`: aproximadamente 1 GiB de espacio en disco y consumo de memoria en el orden de 1-2 GB en CPU, según los ficheros Q8 y el streaming de embeddings. No requiere GPU.
- Paquete `turnaround`: 8,38 GiB en disco. La inferencia de difusión con `diffusion.gguf` Q8_0 y encoder Qwen3-VL-4B Q4_K_M requiere VRAM o memoria unificada en el orden de 8-12 GB, aunque el autor no publica cifras exactas.
- GPU recomendadas: no disponibles. El paquete turnaround emplea Metal en macOS y Vulkan en Windows y Linux, lo que permite GPUs integradas y dedicadas compatibles con esos backends.
- Compatibilidad con GPU de consumo: el decider no necesita GPU; el paquete turnaround puede ejecutarse en GPUs de consumo con suficiente VRAM o memoria unificada, pero el autor no especifica modelos concretos.
- Opciones de despliegue: ONNX Runtime para el paquete decider; `stable-diffusion.cpp` mediante el helper privado `coalesce-sd` para el paquete turnaround.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| forge18/coalesce-models | 5.548.681.984 (agregado del repo) | No disponible | Apache 2.0 | ONNX, GGUF, safetensors | Hugging Face |
| Valen-Team/Valen-Decision-1.5-0.8B (modelo base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Qwen3-VL-4B (usado como encoder en el paquete turnaround) | 4B | No disponible | No disponible | GGUF Q4_K_M en este repo | Hugging Face |
| FLUX.3 Image Klein (usado como difusión) | No disponible | No disponible | No disponible | GGUF Q8_0 en este repo | Hugging Face |

La comparativa directa con alternativas equivalentes no está disponible, ya que el repositorio agrega varios componentes de distinta naturaleza y el autor no documenta modelos comparables.

## Limitaciones y advertencias

- Es un repositorio agregado con dos paquetes de propósito distinto; no debe tratarse como un modelo único con una arquitectura homogénea.
- No se publican datos de idiomas soportados, contexto, composición del dataset ni proceso de alineación, lo que impide evaluar sesgos y cobertura lingüística.
- El paquete `turnaround` depende de un helper privado `coalesce-sd`, lo que puede limitar la reproducibilidad y el soporte comunitario.
- Las tasas de éxito de los LoRA se basan en evaluaciones con tres semillas y no sustituyen una validación amplia en producción.
- Riesgo de alucinación en la evaluación visual del decider: no se han publicado métricas de calibración ni de precisión en tareas de VQA.
- La licencia Apache 2.0 permite uso comercial, pero los modelos base y componentes de terceros (Valen-Decision, Qwen3-VL, FLUX.3) pueden tener condiciones propias que deben verificarse antes de un despliegue comercial.
- El tamaño del repositorio (10,1 GB) y la presencia de pesos GGUF y ONNX implican requisitos de almacenamiento considerables para entornos con cuotas.
- No se especifican requisitos mínimos de VRAM ni cifras de latencia, por lo que el dimensionamiento debe hacerse empíricamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/forge18/coalesce-models
- Modelo base: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B

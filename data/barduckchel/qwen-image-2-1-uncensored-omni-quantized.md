# BarduckChel/Qwen-Image-2.1-Uncensored-Omni-Quantized

## Resumen
BarduckChel/Qwen-Image-2.1-Uncensored-Omni-Quantized es una compilación de pesos cuantizados del modelo de difusión Qwen-Image-2.1 en su variante "Uncensored Omni", pensada para generación de texto-a-imagen y edición de imágenes. El repositorio no contiene un modelo completo, sino únicamente los pesos del transformer cuantizados con distintos esquemas (GGUF de BF16 a Q4_0, FP8, INT8 ConvRot, NVFP4, NF4, INT8 bitsandbytes), después de fusionar un adapter LoRA (rank 128, según la model card) sobre el modelo base Qwen/Qwen-Image-2.1.

El objetivo es permitir la ejecución local en ComfyUI y Diffusers con requisitos de memoria reducidos respecto al modelo base en BF16, manteniendo las capacidades de generación y edición de imagen. La versión Omni v0.2, publicada el 2026-12-20, añade mejoras en anatomía y adherencia a los motivos del prompt, además de LoRA Turbo de 4 y 8 pasos y flujos de trabajo de ComfyUI. La inclusión de builds "uncensored" y de adaptadores LoRA de pocos pasos lo hace relevante para desarrolladores que quieran desplegar generación de imagen en GPU de consumo con un control ajustado del estilo y de la latencia.

La arquitectura concreta del transformer subyacente no se detalla en la información disponible; la model card indica que se apoya en la librería diffusers y que el pipeline es text-to-image, pero no especifica el número de parámetros ni el tamaño de contexto visual.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (diffusion transformer según la model card, sin detalle técnico) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF (BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M y otros hasta Q4_0), FP8, INT8 ConvRot, NVFP4, NF4, INT8 (bitsandbytes) |
| Idiomas soportados | No disponible (pipeline de imagen; no se indican idiomas de prompt) |
| Licencia | other / qwen-research (según tags y model card) |
| Formato de pesos | safetensors y GGUF |
| Tamaño del repositorio | 187,0 GB |
| Librería | diffusers |
| Pipeline | text-to-image |
| Modelo base | Qwen/Qwen-Image-2.1 |
| Relación con el base | quantized (adapter rank-128 fusionado a fuerza 1.0) |

## Arquitectura y entrenamiento
El repositorio entrega exclusivamente los pesos del transformer. Según la model card, se construye mergiendo un adapter LoRA de rango 128 ("Omni") sobre Qwen/Qwen-Image-2.1 a intensidad 1.0 y, posteriormente, aplicando cuantización en varios esquemas. No se incluyen el text encoder, el processor ni el VAE, que deben tomarse del repositorio del modelo base. La actualización Omni v0.2, fechada el 2026-12-20, mejora la anatomía y la adherencia a palabras clave del prompt e iguala los LoRA Turbo de 4 y 8 pasos.

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO para el modelo base o para el adapter; la model card únicamente menciona la infraestructura de GPU proporcionada por Chatr AI. En la parte operativa se documentan LoRA Turbo que reducen la generación a 8 pasos (CFG 1.0) o 4 pasos (CFG 1.0) frente a los 35 pasos con CFG 5.0 estándar, con una aceleración declarada de unas 6-7 veces para el modo de 8 pasos respecto al de 35 pasos.

## Capacidades
- Generación de imágenes a partir de texto (text-to-image).
- Edición de imágenes (image editing), según la model card.
- Peso total de los builds GGUF con layout de 297 capas (según la tabla de descargas).
- Ejecución con LoRA Turbo de 8 pasos (CFG 1.0) y 4 pasos (CFG 1.0) para reducir latencia.
- Compatibilidad con ComfyUI (flujos para Turbo 8 pasos y 35 pasos, con sampler `er_sde` y scheduler `simple` en v0.2) y con Diffusers (carpetas BF16 y builds FP8, NF4, INT8 bitsandbytes).
- Versión "uncensored" que, según el nombre del repositorio, atenúa las restricciones de contenido del modelo base; no se detalla en la model card el alcance exacto de ese desbloqueado.
- Soporte de benchmarks reproducibles: evaluación de General SFW, GEdit-Bench y puntuaciones de identidad, con código publicado en github.com/chatrlabs/omni-eval.
- No se indican capacidades de tool calling, agentes, razonamiento multi-paso, visión o audio; el pipeline es exclusivamente de imagen.

## Casos de uso
- Despliegue local en GPU de consumo: usar los builds GGUF Q4_K_M/Q5_K_M (5-6 GB) junto al text encoder y VAE del modelo base para generar imágenes en una RTX con 12-16 GB de VRAM sin recurrir a servicios en la nube.
- Generación rápida de variaciones de producto en e-commerce: con el LoRA Turbo de 8 pasos y CFG 1.0 se obtienen imágenes en una fracción de los 35 pasos estándar, adecuado para previsualizaciones de catálogo en lote.
- Edición de imágenes en flujos ComfyUI: aplicar el modelo para tareas de edición (cambios de fondo, retoques localizados) dentro de un pipeline visual que ya use ComfyUI, aprovechando los workflows aportados en el repositorio.
- Integración en servicios Python con Diffusers: cargar los builds FP8/NF4/INT8 bitsandbytes y el modelo base desde el Hub para servir un endpoint de text-to-image con cuantización a la medida del hardware disponible.
- Reproducción de evaluación y control de calidad: usar el código abierto omni-eval y el estándar publicado para puntuar General SFW, GEdit-Bench y consistencia de identidad con prompts propios antes de poner el modelo en producción.
- Investigación sobre modelos "uncensored": experimentar con prompts que el modelo base rechaza o filtra, comparando el comportamiento del adapter frente al original y midiendo deriva de estilo o pérdida de fidelidad.
- Generación con identidad consistente (personajes): aprovechar las puntuaciones de identidad reportadas y los LoRA disponibles para mantener el mismo sujeto entre generaciones, útil en prototipado de cómics o storyboards.

## Benchmarks y rendimiento
La model card menciona resultados de benchmark para los pasos de entrenamiento 32.000 y 90.000, un leaderboard frente a otros modelos abiertos que hacen text-to-image y edición, y un método de evaluación documentado (BENCHMARK_METHOD.md). Sin embargo, en la información proporcionada no se incluyen las cifras concretas de esas tablas, por lo que no se reproducen valores.

No se han publicado resultados numéricos de benchmarks en la información disponible. Cualquier comparación cuantitativa (General SFW, GEdit-Bench, identidad) debe consultarse en las secciones referenciadas del repositorio y del repositorio omni-eval.

## Requisitos de hardware
- VRAM estimada para inferencia: no se publica un dato directo. A título orientativo, los builds GGUF oscilan entre 14,23 GB (BF16) y 5,21 GB (Q5_K_M), como referencia de peso del transformer; el total en VRAM debe añadir text encoder, VAE, activaciones y overhead del runtime.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño de pesos, los builds Q4_K_M/Q5_K_M (~5-6 GB) son los candidatos para GPU de consumo, y los FP8/INT8/NVFP4 para aceleradores con soporte de precisión reducida.
- Cabe en GPU de consumo: sí, previsiblemente con los builds GGUF Q4_K_M/Q5_K_M y Q6_K, siempre que se sume la memoria del text encoder y VAE del modelo base; no se especifica un modelo de GPU concreto.
- Opciones de despliegue: ComfyUI (flujos aportados, sampler `er_sde` y scheduler `simple` en v0.2), Diffusers (carpetas BF16, FP8 torchao, NF4 e INT8 bitsandbytes), GGUF compatible con llama.cpp/ComfyUI.
- Latencia y throughput: no disponible en números absolutos; la model card indica que el LoRA Turbo de 8 pasos con CFG 1.0 es unas 6-7 veces más rápido que 35 pasos con CFG 5.0, y el LoRA Turbo de 4 pasos reduce aún más los pasos (4, CFG 1.0).

## Comparativa con modelos similares
No se dispone de datos numéricos suficientes en la información proporcionada para construir una comparativa cuantitativa fiable. A modo estructural, el modelo se puede contrastar con:

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BarduckChel/Qwen-Image-2.1-Uncensored-Omni-Quantized | Diffusion transformer cuantizado, image-to-image | No disponible | No disponible | other / qwen-research | Hub HF |
| Qwen/Qwen-Image-2.1 (base) | Modelo de difusión original | No disponible | No disponible | No indicada en esta ficha | Hub HF |
| chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1 | Adapter LoRA (rank 128) | No disponible | No disponible | No indicada | Hub HF (compañero) |

Para una comparación cuantitativa con otros modelos abiertos que hagan text-to-image y edición se debe consultar el leaderboard publicado en LEADERBOARD.md del repositorio.

## Limitaciones y advertencias
- No se incluyen text encoder, processor ni VAE: es obligatorio descargarlos del modelo base Qwen/Qwen-Image-2.1 para que el pipeline funcione.
- La licencia es "other" con nombre "qwen-research"; la model card enlaza a LICENSE pero no detalla condiciones de uso comercial, por lo que hay que revisar el archivo antes de un despliegue comercial.
- La etiqueta "uncensored" implica que el modelo no aplica las salvaguardas del base; el uso en producción exige moderación adicional por parte del operador.
- No se dispone de información sobre sesgos, alucinaciones visuales, cobertura de idiomas de prompt ni limitaciones de resolución.
- El tamaño del repositorio es de 187,0 GB, lo que complica la descarga y el almacenamiento local; conviene descargar solo el build y la precisión necesarios.
- La model card indica que los valores de paso, CFG y sampler (`er_sde`/`simple`) son particulares de los LoRA Turbo y de los workflows de v0.2; usar configuraciones distintas puede degradar la calidad.
- No hay resultados numéricos de benchmark en la información disponible; las comparaciones con otros modelos deben hacerse con el material del repositorio omni-eval.

## Enlaces
- Repositorio HF: https://huggingface.co/BarduckChel/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Repositorio compañero (LoRA): https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/tree/main/omni_v0.2
- Playground de Chatr AI: https://thechatr.ai/playground
- Chatr AI (soporte a la investigación): https://thechatr.ai
- Código de evaluación y estándar: https://github.com/chatrlabs/omni-eval
- Estándar de benchmark: https://github.com/chatrlabs/omni-eval/blob/main/STANDARD.md
- Leaderboard (referenciado en la model card): LEADERBOARD.md
- Método de benchmark (referenciado en la model card): BENCHMARK_METHOD.md
- LoRA Turbo 8 pasos: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/blob/main/chatrlabs-omni-turbo-8step-fp32.safetensors
- LoRA Turbo 4 pasos (v0.2): https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized/resolve/main/omni_v0.2/chatrlabs-omni-turbo-v0.2-4step-fp32.safetensors
- LoRA Turbo 8 pasos (v0.2): https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized/resolve/main/omni_v0.2/chatrlabs-omni-turbo-v0.2-8step-fp32.safetensors
- Carpeta de builds Omni v0.2: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized/tree/main/omni_v0.2

# itslenoid/flux2-klein-4b-comic-fused-1.5x

## Resumen

flux2-klein-4b-comic-fused-1.5x es un checkpoint completo y autónomo de generación de imágenes texto-a-imagen derivado de FLUX.2-klein-4B de Black Forest Labs, publicado por el usuario itslenoid. Se trata de un modelo base con un LoRA de ilustración de cómic fusionado directamente en los pesos, amplificado a una escala de 1,5x, de modo que el estilo de novela gráfica en blanco y negro queda integrado de forma permanente sin necesidad de cargar adaptadores adicionales en tiempo de inferencia.

El modelo resuelve el problema de reproducir de forma consistente una estética concreta de tinta y plumilla: contornos de tinta más gruesos, tramado volumétrico pronunciado y esquemas técnicos incrustados en los fondos. Al estar fusionado, elimina la fricción de gestionar LoRAs separados y garantiza que el estilo se aplique siempre con la misma intensidad, lo que simplifica los pipelines de producción.

Con aproximadamente 4 000 millones de parámetros, formato safetensors y licencia Apache 2.0, es relevante para quienes necesitan un generador de ilustración monocroma especializado y desplegable tanto en Apple Silicon mediante mflux como en Linux/CUDA mediante diffusers. El repo ocupa 8,6 GB y se publicó el 30 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (FLUX.2-klein-4B), text-to-image |
| Parametros totales | ~4B (modelo completo fusionado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; no aplica contexto de texto) |
| Tipos de cuantizacion | no disponible en la model card; se distribuye en safetensors (bfloat16 recomendado en diffusers) |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint completo, ~8,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de FLUX.2-klein-4B, un transformer de difusion para generación de imágenes condicionada por texto. Sobre esa base se aplicó un LoRA de ilustración de cómic entrenado con el dataset itslenoid/comic-illustration-dataset, y posteriormente se fusionó en los pesos del modelo con una amplificación de escala de 1,5x. La fusión se realizó con la herramienta Imaginator, y el flujo de entrenamiento está asociado a Apple Silicon (etiquetas mlx, mflux, apple-silicon-training).

La escala 1,5x es un compromiso deliberado entre fidelidad al prompt y saturación de estilo: modera la tendencia fotorrealista del modelo base y sesga la generación hacia el renderizado a pluma y tinta, con transiciones de sombreado mediante trazos multidireccionales en lugar de grises planos, y con elementos de circuitería y esquemas que se integran en los fondos sin necesidad de instrucciones extensas. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de imágenes texto-a-imagen con estética de cómic en blanco y negro.
- Ilustración con contornos de tinta gruesos y tramado (crosshatching) volumétrico.
- Integración de esquemas técnicos, planos y elementos de interfaz en los fondos.
- Estilo de línea artística y arte técnico (line-art, technical-art, schematics).
- Variantes de intensidad de estilo: 1,0x (fidelidad alta al prompt), 1,5x (equilibrada) y 2,0x (saturación agresiva tipo xilografía).
- Soporte de ejecución en Apple Silicon mediante mflux y en Linux/CUDA mediante diffusers.
- No se documentan capacidades de tool calling, agentes, visión de entrada, audio ni modo thinking (no aplica a un modelo de imagen).

## Casos de uso

- Ilustración de novelas gráficas: el modelo produce páginas con estética de tinta coherente y tramado resuelto, adecuado para bocetos y arte final monocromo.
- Diseño de personajes: permite iterar variaciones de personajes manteniendo un estilo de línea consistente gracias al estilo fusionado.
- Ilustración de entornos de desarrollo y espacios de hacker: los ejemplos de la model card apuntan a escenas de servidores, cableado y planos de circuitos, útiles para blogs técnicos y documentación.
- Arte conceptual para videojuegos con dirección artística noir: la escala 1,5x ofrece contraste y densidad de tinta sin perder claridad del sujeto.
- Infografías y esquemas técnicos: con la variante 1,0x se obtiene mayor adherencia al prompt para diagramas y escenas detalladas.
- Material editorial y fanzines: generación de ilustraciones monocromas listas para impresión en publicaciones de bajo coste.
- Prototipado rápido en Mac: mediante mflux con `--low-ram` se puede generar en equipos Apple Silicon sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe cualitativamente el perfil de compromiso de la escala 1,5x (equilibrio fidelidad/estilo, tramado mejorado, acentos técnicos), sin métricas numéricas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; un checkpoint de ~4B en bfloat16 requiere del orden de 8-10 GB para los pesos, más memoria para activaciones según resolución.
- GPU recomendadas: no especificadas en la model card; por tamaño, cabría en GPUs con 12-16 GB o más (RTX 4090, A100, H100).
- Apple Silicon: soportado mediante mflux, con opción `--low-ram` para equipos con memoria unificada limitada.
- Despliegue: diffusers (PyTorch/CUDA) y mflux (MLX). No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a difusión de imágenes en este formato).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Escala de estilo | Licencia | Enfoque |
|---|---|---|---|---|---|
| flux2-klein-4b-comic-fused-1.5x (este) | ~4B | Safetensors completo | 1,5x fusionado | Apache 2.0 | Equilibrio estilo/fidelidad |
| flux2-klein-4b-comic-fused-1x | ~4B | Safetensors completo | 1,0x fusionado | Apache 2.0 | Alta fidelidad al prompt |
| flux2-klein-4b-comic-fused-2x | ~4B | Safetensors completo | 2,0x fusionado | Apache 2.0 | Saturación de estilo máxima |
| flux2-klein-4b-comic-lora | ~99 MB (LoRA) | LoRA Safetensors | Configurable 0,0x-2,0x | Apache 2.0 | Flexibilidad y apilado de LoRAs |

Las tres variantes fusionadas y el adaptador LoRA comparten modelo base y licencia; la diferencia principal es la intensidad de estilo incorporada y el espacio en disco (8,6 GB frente a ~99 MB del LoRA).

## Limitaciones y advertencias

- El estilo fusionado a 1,5x puede reducir la adherencia estricta a instrucciones compositivas complejas en comparación con la variante 1,0x.
- Riesgo de alucinación visual: los esquemas técnicos generados pueden contener elementos plausibles pero incorrectos; no deben usarse como documentación técnica real sin revisión.
- Especializado en blanco y negro y estética de cómic; no está pensado para fotorrealismo ni color.
- No se documentan sesgos específicos del dataset de entrenamiento; al derivar de un modelo base, puede heredar sesgos de representación del mismo.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base FLUX.2-klein-4B y del dataset utilizado.
- Los prompts de ejemplo están en inglés; el soporte multilingüe no está documentado.
- Parámetros de inferencia sensibles: se recomiendan 25-35 pasos y guidance de 1,0 en mflux o 3,0-3,5 en diffusers; valores fuera de rango degradan la calidad del tramado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/itslenoid/flux2-klein-4b-comic-fused-1.5x
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Dataset: https://huggingface.co/datasets/itslenoid/comic-illustration-dataset
- Variante 1,0x: https://huggingface.co/itslenoid/flux2-klein-4b-comic-fused-1x
- Variante 2,0x: https://huggingface.co/itslenoid/flux2-klein-4b-comic-fused-2x
- Adaptador LoRA: https://huggingface.co/itslenoid/flux2-klein-4b-comic-lora
- Herramienta Imaginator: https://github.com/project-kingmaker/imaginator
- mflux: https://github.com/neurochipe/mflux

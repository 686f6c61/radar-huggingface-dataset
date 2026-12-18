# dryson/redmask-1-flash

## Resumen

redmask-1-flash es un modelo de lenguaje de ~9.653 millones de parámetros publicado por el usuario dryson en Hugging Face, presentado como la versión fusionada (merged) del adaptador de ajuste fino `dryson/redmask-coder`. Está construido sobre el modelo base `Qwen/Qwopus3.5-9B-Coder-Flash-v2` y se distribuye en safetensors BF16 repartidos en 4 shards, con un tamaño de repositorio de 19,3 GB. Su pipeline declarado es `text-generation`, aunque las etiquetas del Hub incluyen `image-text-to-text` y la arquitectura declarada es `qwen3_5`.

El modelo se orienta a generación de código y contenido interactivo, con etiquetas específicas de `coding` y `threejs`, y se entrenó mediante QLoRA (rango 32, alpha 64, 100 pasos, LR 5e-5) sobre una mezcla de fuentes de instrucciones públicas e internas cuyos nombres el autor no detalla. La pérdida final de entrenamiento reportada es de ~1,43.

Su relevancia actual es limitada pero concreta: es un ajuste ligero y de bajo coste de entrenamiento sobre una línea de modelos coder de ~9B, con resultados publicados en benchmarks de conocimiento general (ARC-e, HellaSwag, PIQA, WinoGrande, OBQA, TruthfulQA, LAMBADA) que superan a las variantes previas de la misma familia `redmask`. No obstante, el propio autor advierte de que no hay evaluaciones de código a gran escala ni claims de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia `qwen3_5`, según metadatos del Hub) |
| Parámetros totales | 9.653.104.368 (~9,65B) |
| Parámetros activos | No aplica (modelo denso; el autor descarta la variante MoE de 35B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en BF16; no se listan GGUF ni otras) |
| Idiomas soportados | No disponible |
| Licencia | MIT (con licencias upstream aplicables) |
| Formato de pesos | safetensors (BF16, 4 shards) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de ~9,65B parámetros, derivado de `Qwen/Qwopus3.5-9B-Coder-Flash-v2`. El autor indica que la variante MoE de 35B que se había planificado no llegó a entrenarse, por lo que esta release reutiliza la línea coder de 9B ya ajustada. La arquitectura se etiqueta como `qwen3_5` en los metadatos del Hub, pero la model card no detalla capas, dimensiones ocultas, cabezas de atención ni mecanismos de atención (lineal, GQA, etc.).

El ajuste se realizó con QLoRA: rango 32, alpha 64, 100 pasos, tasa de aprendizaje 5e-5, con una pérdida final de entrenamiento de aproximadamente 1,43. Los datos de entrenamiento provienen de una mezcla de fuentes de instrucciones públicas e internas cuyos nombres el autor omite deliberadamente. No se menciona RLHF, DPO ni otras fases de alineación, ni el número total de tokens de entrenamiento. La release es el resultado de fusionar el adaptador `dryson/redmask-coder` en los pesos base, de modo que no requiere cargar adaptadores en inferencia.

## Capacidades

- Generación de texto conversacional con plantilla de chat (`apply_chat_template`), orientada a instrucciones.
- Generación de código, con especial énfasis declarado en Three.js y gráficos interactivos en el navegador (etiquetas `coding` y `threejs`).
- Razonamiento de conocimiento general medido en benchmarks de sentido común y comprensión lectora (ARC-e, HellaSwag, PIQA, WinoGrande, OBQA, TruthfulQA, LAMBADA).
- Capacidad multimodal potencial: la etiqueta `image-text-to-text` aparece en el Hub, aunque la model card no documenta uso de visión ni ejemplos con imágenes.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; no se listan idiomas.
- Modo de razonamiento (thinking): no documentado.

## Casos de uso

- Generación de escenas Three.js: el modelo está etiquetado explícitamente para `threejs` y la model card incluye un ejemplo de creación de una escena con un cubo rotatorio; es adecuado para prototipado rápido de visualizaciones 3D en el navegador.
- Asistente de programación en editor: con ~9,65B parámetros y pesos BF16, puede servirse con `transformers` o vLLM en una única GPU de gama alta, integrándose en asistentes de autocompletado y generación de fragmentos de código.
- Prototipado de front-end interactivo: la combinación de código y foco en Three.js lo hace útil para generar demos de canvas, WebGL y animaciones, siempre con revisión humana del resultado.
- Evaluación comparativa de ajustes QLoRA: al publicar resultados con `lm-evaluation-harness` y el dataset `dryson/model-benchmarks`, sirve como referencia para medir el efecto de ajustes ligeros sobre una base coder de 9B.
- Generación de texto instructivo general: los resultados en ARC-e (0,80), PIQA (0,84) y LAMBADA (0,62) indican utilidad para tareas de comprensión y respuesta corta, aunque con muestras pequeñas.
- Base para ajustes posteriores: al ser una release fusionada con licencia MIT, puede reutilizarse como punto de partida para nuevos fine-tunes, respetando las licencias upstream del modelo base y de los datasets.

## Benchmarks y rendimiento

Evaluados con `lm-evaluation-harness` (0.4.14.dev0) en una única NVIDIA T4, con los mismos ajustes para todos los modelos comparados.

Tareas principales (n=100 por tarea, `acc_norm`):

| Modelo | ARC-e | HellaSwag | PIQA |
|---|---:|---:|---:|
| zet-1 | 0,61 | 0,50 | 0,68 |
| zet-1-granite-v4 | 0,77 | 0,58 | 0,73 |
| zet-1.1-flash | 0,78 | 0,65 | 0,73 |
| zet-1.3-flash | 0,47 | 0,57 | 0,73 |
| redmask-1.0 | 0,29 | 0,28 | 0,50 |
| redmask-1.0-chat | 0,29 | 0,25 | 0,46 |
| redmask-1-flash | 0,80 | 0,68 | 0,84 |
| redmask-coder-superflash | 0,65 | 0,52 | 0,65 |

Tareas ampliadas (n=50 por tarea):

| Modelo | WinoGrande | OBQA | TruthfulQA | LAMBADA acc | LAMBADA ppl ↓ |
|---|---:|---:|---:|---:|---:|
| zet-1 | 0,48 | 0,30 | 0,51 | 0,24 | 78,73 |
| zet-1-granite-v4 | 0,74 | 0,38 | 0,62 | 0,44 | 10,10 |
| zet-1.1-flash | 0,72 | 0,50 | 0,56 | 0,44 | 11,66 |
| zet-1.3-flash | 0,66 | 0,32 | 0,38 | 0,34 | 25,43 |
| redmask-1.0 | 0,50 | 0,26 | 0,46 | 0,00 | 4,41e6 |
| redmask-1.0-chat | 0,52 | 0,28 | 0,43 | 0,00 | 5,59e7 |
| redmask-1-flash | 0,72 | 0,38 | 0,60 | 0,62 | 4,87 |
| redmask-coder-superflash | 0,64 | 0,34 | 0,46 | 0,08 | 378,35 |

Notas del autor: el error estándar con estas muestras es de aproximadamente 0,04–0,07, por lo que diferencias inferiores a ~0,05 no son significativas. No se ejecutaron TerminalBench, DeepSWE, GSM8K ni HumanEval, y no se reclaman puntuaciones con muestra completa. Los resultados en bruto están en `dryson/model-benchmarks`.

## Requisitos de hardware

- VRAM estimada en BF16: ~19,3 GB de pesos, por lo que se necesitan al menos 24 GB de VRAM para inferencia con margen para el contexto y el estado de la caché KV.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB, ajustada en BF16). En GPUs de 16 GB sería necesario cuantizar (no se publican pesos cuantizados).
- Cabe en GPU de consumo: sí, en RTX 4090/3090 de 24 GB en BF16; en GPUs de 16 GB solo con cuantización propia (no distribuida).
- Opciones de despliegue: `transformers` con `device_map="auto"`; vLLM y TGI son compatibles con safetensors de arquitectura Qwen, aunque no están documentados por el autor. llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles. El autor solo indica que la evaluación se hizo en una única NVIDIA T4, sin métricas de rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ARC-e | HellaSwag | PIQA | LAMBADA acc | Licencia |
|---|---:|---|---:|---:|---:|---:|---|
| redmask-1-flash | ~9,65B | No disponible | 0,80 | 0,68 | 0,84 | 0,62 | MIT |
| redmask-coder-superflash | No disponible | No disponible | 0,65 | 0,52 | 0,65 | 0,08 | No disponible |
| zet-1.1-flash | No disponible | No disponible | 0,78 | 0,65 | 0,73 | 0,44 | No disponible |
| zet-1-granite-v4 | No disponible | No disponible | 0,77 | 0,58 | 0,73 | 0,44 | No disponible |

La comparativa se limita a los modelos de la misma familia evaluados con el mismo harness; no se dispone de datos de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Evaluado solo con prompts cortos y muestras pequeñas (n=50–100); el error estándar estimado es de 0,04–0,07 y las diferencias menores de ~0,05 no son significativas.
- No hay resultados de HumanEval, GSM8K, TerminalBench ni DeepSWE, por lo que no existen claims de rendimiento en código o agentes a escala completa.
- El autor advierte explícitamente de que no se reclama rendimiento de producción en programación y recomienda verificar todo el código y los comandos generados.
- Riesgo de alucinación: sin datos específicos, pero el propio aviso de verificación del código sugiere cautela en producción.
- Sesgos conocidos: no documentados.
- Longitud de contexto e idiomas soportados: no disponibles, lo que impide garantizar comportamiento multilingüe o ventanas largas.
- Licencia MIT, pero con licencias upstream aplicables del modelo base y de los datasets de entrenamiento, cuyos nombres no se detallan; conviene revisar los términos de `Qwen/Qwopus3.5-9B-Coder-Flash-v2` antes de uso comercial.
- La variante MoE de 35B planificada no se entrenó; esta release depende de la línea coder de 9B.
- La etiqueta `image-text-to-text` del Hub no está respaldada por documentación de uso multimodal en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dryson/redmask-1-flash
- Dataset de benchmarks: https://huggingface.co/datasets/dryson/model-benchmarks
- Modelo base: https://huggingface.co/Qwen/Qwopus3.5-9B-Coder-Flash-v2
- Adaptador de origen: https://huggingface.co/dryson/redmask-coder
- Harness de evaluación: https://github.com/EleutherAI/lm-evaluation-harness

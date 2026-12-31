# mesmertech/MAGI-2-W4A8-ConvRot

## Resumen
MAGI-2-W4A8-ConvRot es una versión cuantizada en formato W4A8 (pesos a 4 bits, activaciones a 8 bits) del modelo de generación de vídeo y audio MAGI-2 desarrollado por Sand AI (SANDAI PTE. LIMITED). La cuantización, publicada por el usuario mesmertech, reduce el peso en disco del transformer a 274,98 GB (256,09 GiB) frente a los 272.077.783.456 parámetros del modelo original. El modelo resuelve la generación de vídeo a partir de texto (text-to-video) y de imagen (image-to-video), con audio estéreo generado de forma conjunta.

La relevancia de esta versión radica en que hace viable la ejecución de un modelo de vídeo de escala masiva en hardware de gama alta pero accesible, como una RTX PRO 6000 Blackwell de 96 GB, donde las demos publicadas generan clips de 5,2 a 10 segundos a 848 × 480 y 12,5 fps en 16 pasos de denoising, con tiempos totales de entre 8 y 10 minutos. Se trata además de una cuantización «no oficial» respecto al modelo base, por lo que el autor advierte explícitamente de que no existe respaldo de Sand AI.

La arquitectura declarada en los metadatos es de mezcla de expertos (mixture-of-experts), aunque no se detallan el número de expertos ni los parámetros activos. La licencia es la MAGI Model Community License v1.0, restringida a uso no comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (según etiquetas del Hub); detalles de capas no disponibles |
| Parámetros totales | 272.077.783.456 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | W4A8 (pesos 4 bits, activaciones 8 bits), cuantización ConvRot |
| Idiomas soportados | no disponible |
| Licencia | MAGI Model Community License Agreement v1.0 (uso no comercial) |
| Formato de pesos | safetensors (shards cuantizados con escalas); índices de pesos convertidos |

Otros datos de interés: el repositorio ocupa 275,0 GB y el transformer pesa 274,98 GB (256,09 GiB) en disco. El pipeline declarado es `text-to-video`. El modelo base es `sand-ai/MAGI-2` (relación: quantized). El text encoder empleado en las demos es Qwen3.5-27B, en BF16 o en la variante GGUF Q4_K_M de 16,74 GB.

## Arquitectura y entrenamiento
La model card identifica el modelo como de generación de vídeo y audio con arquitectura de mezcla de expertos, cuantizada en W4A8 mediante una transformación denominada ConvRot. Los shards convertidos contienen los pesos cuantizados junto con sus escalas, y los índices de pesos describen los tensores resultantes de la conversión. El autor no publica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

No se documentan innovaciones técnicas adicionales más allá del esquema de cuantización W4A8 ConvRot. En las comparativas de la propia card se mencionan otras variantes de cuantización del mismo modelo base: NVFP4 e INT4 ConvRot, lo que sugiere un trabajo de cuantización experimental comparado sobre MAGI-2. La generación se ejecuta en ComfyUI mediante el nodo `ComfyUI-MAGI2Wrapper`, que permite seleccionar el text encoder (por ejemplo, `--text-encoder q4_k_m` para descargar la variante Q4_K_M).

## Capacidades
- Generación de vídeo a partir de texto (text-to-video) con resolución 848 × 480 y 12,5 fps en las demos publicadas.
- Generación de vídeo a partir de imagen (image-to-video), con flujos de trabajo específicos en el wrapper de ComfyUI.
- Generación de audio estéreo junto con el vídeo (audio-generation en las etiquetas).
- Denoising en 16 pasos, con clips de 5,2 a 10,0 segundos de duración.
- Control de semilla (seed) para reproducibilidad, documentada en cada ejemplo (por ejemplo, seed 1823, 91472, 73145, 2310).
- Integración con ComfyUI mediante streaming loader y flujos de trabajo JSON de ejemplo.
- No se documentan capacidades de tool calling, agentes, razonamiento multilingüe ni modos de pensamiento.

## Casos de uso
- Prototipado de vídeo publicitario: generar clips cortos de 5 segundos a partir de prompts de texto con audio estéreo integrado, usando la semilla para iterar variaciones sin volver a entrenar.
- Animación de imágenes fijas (image-to-video): convertir ilustraciones o fotos en clips animados con el flujo de trabajo i2v del wrapper de ComfyUI, útil para storyboards y previsualizaciones.
- Investigación en cuantización de modelos generativos: comparar los resultados de W4A8 ConvRot frente a NVFP4 e INT4 ConvRot del mismo modelo base con los flujos de trabajo y semillas publicados.
- Evaluación de calidad de vídeo generado en laboratorio: reproducir los ejemplos de la card (duel, tango, escape, leviathan) con los JSON de workflow y las semillas documentadas para medir fidelidad y estabilidad temporal.
- Creación de contenido audiovisual de bajo presupuesto en entornos académicos o sin ánimo de lucro, donde la licencia no comercial permite el uso de las salidas.
- Benchmarking de hardware: medir tiempos de denoising y totales en GPUs de 96 GB (RTX PRO 6000 Blackwell) y en tarjetas de consumo según los benchmarks de escritorio publicados para RTX 4090 y RTX 5090.
- Docencia sobre pipelines de difusión para vídeo: ejecutar un modelo de 272.000 millones de parámetros en una sola GPU mediante cuantización W4A8, con un text encoder GGUF Q4_K_M de 16,74 GB.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son tiempos de generación medidos en una RTX PRO 6000 Blackwell de 96 GB:

| Ejemplo | Cuantización | Duración | Resolución y fps | Pasos | Tiempo total | Denoising | Text encoder | Seed |
|---|---|---|---|---|---|---|---|---|
| Rain courtyard duel | W4A8 ConvRot | 5,2 s | 848 × 480 · 12,5 fps | 16 | 8 m 53 s | 8 m 24 s | Qwen Q4_K_M | 1823 |
| Tango | W4A8 ConvRot | 5,2 s | 848 × 480 · 12,5 fps | 16 | 10 m 17 s | 9 m 53 s | Qwen Q4_K_M | 91472 |
| Museum escape | NVFP4 | 10,0 s | 848 × 480 · 12,5 fps | 16 | 13 m 29 s | 12 m 49 s | Qwen BF16 | 73145 |
| Leviathan | INT4 ConvRot | 5,2 s | 848 × 480 · 12,5 fps | 16 | 11 m 57 s | 10 m 12 s | Qwen BF16 | 2310 |

## Requisitos de hardware
- VRAM estimada para inferencia: el transformer ocupa 274,98 GB en disco; las demos se ejecutan en una GPU de 96 GB (RTX PRO 6000 Blackwell), lo que implica descarga de pesos por streaming desde el host. El text encoder Qwen3.5-27B añade 16,74 GB en Q4_K_M o más en BF16.
- GPU recomendadas: RTX PRO 6000 Blackwell 96 GB para los tiempos publicados; la card referencia benchmarks de escritorio para RTX 4090 y RTX 5090 con ajustes de caché menores.
- ¿Cabe en GPU de consumo?: no de forma completa. Con streaming y cachés reducidas puede ejecutarse en RTX 4090 y RTX 5090, según los benchmarks enlazados, aunque no se detallan tiempos en la información disponible.
- Opciones de despliegue: ComfyUI con el nodo ComfyUI-MAGI2Wrapper (streaming loader, flujos t2v e i2v); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: entre 8 m 24 s y 9 m 53 s de denoising para clips de 5,2 s a 848 × 480 y 12,5 fps en RTX PRO 6000 Blackwell 96 GB; totales de 8 m 53 s a 10 m 17 s excluyendo la cola.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2-W4A8-ConvRot | 272.077.783.456 (MoE) | no disponible | 8 m 53 s – 10 m 17 s para 5,2 s @ 848×480, 12,5 fps, 16 pasos (RTX PRO 6000 96 GB) | MAGI Model Community License v1.0 (no comercial) | Hugging Face (mesmertech) |
| MAGI-2-NVFP4 | no disponible en la información | no disponible | 13 m 29 s para 10,0 s @ 848×480, 12,5 fps, 16 pasos | MAGI Model Community License v1.0 | Hugging Face (mesmertech) |
| MAGI-2-INT4-ConvRot | no disponible en la información | no disponible | 11 m 57 s para 5,2 s @ 848×480, 12,5 fps, 16 pasos | MAGI Model Community License v1.0 | Hugging Face (mesmertech) |
| MAGI-2 (base, BF16) | 272.077.783.456 | no disponible | no disponible | MAGI Model Community License v1.0 | Hugging Face (sand-ai) |

## Limitaciones y advertencias
- Licencia no comercial: la MAGI Model Community License v1.0 prohíbe el uso comercial del modelo o de sus resultados, incluido el uso por parte de organizaciones con ánimo de lucro y la prestación de inferencia alojada a terceros, incluso de forma gratuita. Requiere licencia escrita de Sand AI (opensource@sand.ai).
- La sección V.2 prohíbe usar el modelo o sus resultados para desarrollar o mejorar otros modelos de IA sin autorización previa por escrito; solo se exceptúan derivados no comerciales basados en los pesos de MAGI-2.
- Redistribución: solo según la sección IV, conservando la licencia, el aviso (NOTICE) y la atribución, identificando las modificaciones e informando a los destinatarios de las mismas restricciones.
- Cuantización no oficial: los checkpoints son una modificación no oficial de MAGI-2 de Sand AI; las referencias a Sand AI no implican respaldo. Puede haber degradación de calidad respecto al modelo base en BF16, no cuantificada en la información disponible.
- Riesgo de alucinación y artefactos: no se documentan evaluaciones de fidelidad temporal, coherencia de movimiento ni calidad de audio; los únicos datos disponibles son tiempos de ejecución.
- Idiomas soportados no disponibles: no se puede garantizar el comportamiento de los prompts en castellano ni en otros idiomas.
- Requisitos de memoria muy altos: 274,98 GB de transformer en disco y 96 GB de VRAM en las ejecuciones de referencia; la inferencia en GPU de consumo exige streaming y cachés reducidas con tiempos no especificados.
- Datos de entrenamiento y sesgos no disponibles: la card no describe el dataset, por lo que no es posible evaluar sesgos conocidos.
- Los tiempos publicados excluyen el tiempo de cola y dependen del text encoder (Q4_K_M frente a BF16).

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mesmertech/MAGI-2-W4A8-ConvRot
- Modelo base (Sand AI MAGI-2): https://huggingface.co/sand-ai/MAGI-2
- Revisión concreta del modelo base citada: https://huggingface.co/sand-ai/MAGI-2/tree/43a3c128df8df62625dde2742306ce401c3cef34
- Blog con ejemplos de vídeo: https://mesmer.tools/blog/magi-2
- Clip «Rain courtyard duel» (W4A8 ConvRot): https://mesmer.tools/blog/magi-2#clip-duel
- Wrapper de ComfyUI: https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper
- Flujo de trabajo text-to-video: https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper/blob/main/examples/t2v.json
- Flujo de trabajo image-to-video: https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper/blob/main/examples/i2v.json
- Benchmarks de escritorio RTX 4090 y RTX 5090: https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper/blob/main/BENCHMARKS.md
- Text encoder Qwen3.5-27B Q4_K_M GGUF: https://huggingface.co/unsloth/Qwen3.5-27B-GGUF/blob/main/Qwen3.5-27B-Q4_K_M.gguf
- Variante NVFP4: https://huggingface.co/mesmertech/MAGI-2-NVFP4
- Variante INT4 ConvRot: https://huggingface.co/mesmertech/MAGI-2-INT4-ConvRot
- Workflow del ejemplo «duel»: https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper/blob/main/examples/media/duel-workflow.json
- Workflow del ejemplo «tango»: https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper/blob/main/examples/media/tango-workflow.json
- Workflow del ejemplo «escape»: https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper/blob/main/examples/media/escape-workflow.json
- Workflow del ejemplo «leviathan»: https://github.com/mesmerlord/ComfyUI-MAGI2Wrapper/blob/main/examples/media/leviathan-workflow.json
- Vídeo de ejemplo «duel»: https://huggingface.co/mesmertech/MAGI-2-W4A8-ConvRot/resolve/main/examples/duel.mp4
- Vídeo de ejemplo «tango»: https://huggingface.co/mesmertech/MAGI-2-W4A8-ConvRot/resolve/main/examples/tango.mp4
- Vídeo de ejemplo «escape»: https://huggingface.co/mesmertech/MAGI-2-W4A8-ConvRot/resolve/main/examples/escape.mp4
- Vídeo de ejemplo «leviathan»: https://huggingface.co/mesmertech/MAGI-2-W4A8-ConvRot/resolve/main/examples/leviathan.mp4

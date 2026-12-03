# mlx-community/SenseNova-U1.6-8B-MoT-8step-4bit

## Resumen

SenseNova-U1.6-8B-MoT es un modelo multimodal nativo desarrollado por SenseTime (equipo SenseNova) que unifica generación de imágenes a partir de texto, edición de imágenes por instrucciones y respuesta visual a preguntas (VQA) en una sola arquitectura. Se basa en NEO-unify Mixture-of-Transformers (MoT) con rectified flow en espacio de píxeles y sin VAE, y la versión U1.6 es un reentrenamiento sobre la arquitectura U1.5 orientado a mejorar la estética y la precisión del texto renderizado en las imágenes.

El artefacto aquí descrito es la conversión oficial para Apple Silicon mediante MLX, publicada por la comunidad mlx-community. Integra la LoRA de destilación a 8 pasos del autor original (SenseNova-U1.6-8B-MoT-LoRA-8step-v1.0) fusionada en el flujo de generación y aplica cuantización de 4 bits con grupo 64 sobre las proyecciones lineales, lo que reduce el peso en disco a 11,8 GB y permite ejecución en memoria unificada de equipos Mac con chip de la familia M.

Su relevancia práctica reside en que ofrece generación de imágenes de 1024² en 3,2 segundos y de 2048² en 13,7 segundos en un M5 Max, con un pico de memoria de 11,9 GB y 12,4 GB respectivamente, manteniendo capacidades de edición y VQA en el mismo artefacto. Está pensado para desarrolladores que quieran ejecutar un modelo any-to-any local en hardware de consumo Apple sin depender de GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NEO-unify Mixture-of-Transformers (MoT), rectified flow en espacio de píxeles, sin VAE |
| Parametros totales | 17.532.854.464 (según safetensors); el nombre comercial indica 8B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits con grupo 64 (bloque `quantization` en `config.json`); el modelo base upstream se distribuye en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, con layout de claves del runtime: convoluciones NHWC y lineales cuantizadas como `weight`/`scales`/`biases`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Transformers que separa un flujo de generación (difusión por rectified flow en espacio de píxeles, sin VAE intermedio) y un flujo de comprensión para VQA. La variante U1.6 es un reentrenamiento sobre la arquitectura U1.5 centrado en calidad estética y exactitud del texto, según indica la model card. El artefacto distribuido por mlx-community incorpora la LoRA oficial de destilación a 8 pasos fusionada en fp32 como W += (α/r)·BA sobre las 294 proyecciones del flujo de generación, seguida de conversión a bf16 y cuantización de 4 bits con grupo 64.

La destilación a 8 pasos permite inferencia con cfg 1.0, es decir, sin clasificador libre de guía, lo que reduce el coste computacional por imagen. El adaptador modifica únicamente el flujo de generación, de modo que el flujo de comprensión de VQA permanece idéntico al del modelo base U1.6. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la documentación proporcionada.

## Capacidades

- Generación de imágenes texto-a-imagen en resoluciones de 1024² y 2048².
- Edición de imágenes guiada por instrucciones (`--edit-image` en el runtime de referencia).
- Respuesta visual a preguntas (VQA) sobre imágenes (`--vqa` en el runtime).
- Modelo any-to-any y multimodal nativo: texto, imagen y combinaciones de ambos.
- Modo think disponible en la capa base del modelo U1.6 (no exclusivo de este artefacto).
- Generación de texto denso en imágenes: la model card reporta mejoras en infografías con múltiples etiquetas frente a U1.5.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso orientado a agentes.

## Casos de uso

- Generación de ilustraciones para prototipos de producto: el modelo produce imágenes de 1024² en 3,2 s en un M5 Max, lo que permite iterar prompts de estilo, composición e iluminación en un bucle rápido sobre un portátil Apple.
- Creación de carteles e infografías con texto legible: U1.6 imprime cada etiqueta una sola vez en infografías de cuatro pasos, según la model card, lo que lo hace adecuado para material promocional con rótulos densos.
- Edición de imágenes por instrucciones: el runtime admite `--edit-image`, útil para retoques guiados por lenguaje natural en flujos de diseño sin necesidad de máscaras manuales.
- VQA en aplicaciones de accesibilidad: el flujo de comprensión de U1.6 responde preguntas sobre imágenes, aprovechable para describir contenido visual a usuarios con discapacidad visual en dispositivos Apple.
- Generación de imágenes de alta resolución en local: a 2048² en 13,7 s y 12,4 GB de pico, encaja en flujos de trabajo de impresión o fondos de pantalla sin salir del equipo.
- Automatización de assets para documentación técnica: combinación de generación y edición para producir diagramas o figuras ilustrativas dentro de pipelines de documentación ejecutados en Mac.
- Evaluación e investigación de modelos any-to-any: al ser un artefacto MLX con pesos abiertos y licencia Apache-2.0, sirve para experimentar con cuantización de 4 bits y destilación a 8 pasos en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card aporta métricas internas de fidelidad y velocidad:

| Metrica | Valor |
|---|---|
| Memoria en disco | 11,8 GB |
| Memoria residente tras carga | 11,22 GB |
| Pico de memoria a 1024² | 11,9 GB |
| Pico de memoria a 2048² | 12,4 GB |
| Latencia a 1024² (M5 Max) | 3,2 s (≈0,43 s por paso) |
| Latencia a 2048² (M5 Max) | 13,7 s (≈1,74 s por paso) |
| Similitud coseno 4-bit vs bf16 (paisaje) | 0,985 / 26,1 dB |
| Similitud coseno 4-bit vs bf16 (retrato) | 0,991 / 27,8 dB |
| Similitud coseno 4-bit vs bf16 (prompts con texto denso) | 0,42–0,95 |

## Requisitos de hardware

- Memoria unificada: mínimo práctico de 16 GB en el Mac; el pico medido es de 11,9 GB a 1024² y 12,4 GB a 2048², por lo que se recomienda 16 GB o más para dejar margen al sistema.
- GPU: el artefacto está compilado para Apple Silicon con MLX; las mediciones de referencia se tomaron en un M5 Max. No se documenta soporte para GPUs NVIDIA (A100, H100, RTX 4090) en este artefacto concreto.
- Cabe en hardware de consumo Apple (familia M); no se proporcionan datos para GPUs de consumo x86.
- Despliegue: runtime `sensenova-u1-swift` (MLX-Swift) ≥ 0.8.0, variante `u1.6-8step-4bit` (`SenseNovaVariant.u16Fast4`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: 3,2 s por imagen a 1024² y 13,7 s a 2048² en M5 Max, con cfg 1.0 y 8 pasos.
- La salida del CLI es un tensor `.npy` en el espacio normalizado del modelo (`x·0.5 + 0.5` para obtener RGB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-U1.6-8B-MoT-8step-4bit (este) | 17,53 B (safetensors) | no disponible | Texto-a-imagen, edición y VQA unificados; MLX 4-bit | Apache-2.0 | Hugging Face, runtime MLX-Swift |
| SenseNova-U1.6-8B-MoT (base) | 8B (nominal) | no disponible | Mismo modelo en bf16, sin destilar ni cuantizar | Apache-2.0 | Hugging Face |
| SenseNova-U1.5 8step-v2 | no disponible | no disponible | Generación y edición; sin VQA de U1.6 ni tiers TailSteer/pose | Apache-2.0 | Hugging Face |

La model card señala que U1.6 mejora a U1.5 en infografías con múltiples etiquetas (U1.5 duplicaba cada etiqueta y U1.6 las imprime una vez), pero empeora en carteles minimalistas con título, donde añade marcas sueltas o tipografía pequeña corrupta. No se dispone de comparación con modelos de otras familias (por ejemplo, FLUX o SDXL) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización de 4 bits produce una muestra distinta pero válida del merge bf16; en prompts con texto denso la fidelidad cae a coseno 0,42–0,95 frente al render bf16, aunque las etiquetas de la infografía se escriben correctamente en todas las precisiones.
- En carteles minimalistas con título, U1.6 añade marcas sueltas o tipografía pequeña corrupta; el problema está en el adaptador y aparece también en el merge bf16.
- El adaptador solo modifica las 294 proyecciones del flujo de generación; el flujo de comprensión de VQA es el de U1.6 y no el de U1.5, por lo que las respuestas difieren de los tiers U1.5.
- No están disponibles en U1.6 el tier multi-turno TailSteer, los tiers de pose ni la ventana de relleno de 16 GB, que son exclusivos de U1.5.
- El modo think es una característica de la capa base, no de este artefacto cuantizado.
- No se documentan sesgos conocidos, tasas de alucinación ni idiomas soportados; la ausencia de esta información impide evaluar su comportamiento multilingüe.
- La licencia Apache-2.0 permite uso comercial, pero el artefacto redistribuye pesos derivados del checkpoint upstream de SenseTime con modificaciones (fusión de LoRA, bf16 y cuantización) que deben conservarse en los avisos.
- El runtime es específico de Apple Silicon (MLX-Swift); no hay soporte documentado para CUDA ni para servidores de inferencia estándar, lo que limita su uso en producción fuera del ecosistema Mac.
- El número de descargas (95) y de likes (0) es bajo, por lo que la validación comunitaria del artefacto es todavía escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlx-community/SenseNova-U1.6-8B-MoT-8step-4bit
- Modelo base upstream: https://huggingface.co/sensenova/SenseNova-U1.6-8B-MoT
- Commit del checkpoint base: https://huggingface.co/sensenova/SenseNova-U1.6-8B-MoT/commit/8f582699bac7f1e5362df2a776397d0e1a963b6c
- LoRAs oficiales: https://huggingface.co/sensenova/SenseNova-U1.6-8B-MoT-LoRAs
- Espejo de LoRAs: https://huggingface.co/xocialize/SenseNova-U1.6-8B-MoT-LoRAs
- Runtime MLX-Swift: https://github.com/xocialize/sensenova-u1-swift
- Implementación de referencia: https://github.com/OpenSenseNova/SenseNova-U1
- Paper U1.5: https://arxiv.org/abs/2609.11929
- Paper U1: https://arxiv.org/abs/2605.12500

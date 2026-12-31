# MrRomzak/Qwen-Image-2.1-Uncensored-Omni-Quantized

## Resumen
ChatR Labs Uncensored Omni es un derivado cuantizado de Qwen-Image-2.1 orientado a generación de texto a imagen y edición de imágenes. El repositorio publicado bajo la cuenta MrRomzak es un espejo de los builds de ChatR Labs: no contiene un modelo entrenado desde cero, sino un adaptador Omni de rango 128 fusionado sobre Qwen/Qwen-Image-2.1 con fuerza de LoRA 1,0 y posteriormente cuantizado. Por tanto, la arquitectura subyacente, el codificador de texto y el VAE son los del modelo base de Qwen.

El interés técnico está en el empaquetado: ofrece 13 variantes fusionadas y cuantizadas (GGUF desde BF16 hasta Q4_0, FP8, INT8 ConvRot y NVFP4 para ComfyUI; FP8 con torchao, NF4 e INT8 con bitsandbytes para Diffusers), junto con LoRAs Turbo de 4 y 8 pasos con CFG 1,0 que permiten sustituir la generación estándar de 35 pasos con CFG 5,0 por una inferencia entre 6 y 7 veces más rápida. El rasgo distintivo declarado es la eliminación de rechazos (modelo "uncensored") en un modelo multimodal de imagen, con una licencia de investigación heredada del base que restringe el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para texto a imagen y edición sobre Qwen-Image-2.1 (arquitectura detallada no disponible) |
| Parámetros totales | No disponible (recuento sin verificar; no se debe inferir el tamaño a partir de él) |
| Parámetros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF (BF16 a Q4_0), FP8, INT8 ConvRot, NVFP4, FP8 (torchao), NF4, INT8 (bitsandbytes) |
| Idiomas soportados | No disponible (los prompts son texto libre, pero no se declara cobertura por idioma) |
| Licencia | qwen-research (`license: other`) |
| Formato de pesos | safetensors y GGUF; biblioteca diffusers; compatible con ComfyUI |
| Modelo base | Qwen/Qwen-Image-2.1 (relación: quantized) |
| Tamaño del repositorio | 187,0 GB |
| Variante de adaptador | LoRA Omni de rango 128 fusionado a fuerza 1,0 |
| Componentes incluidos | Solo pesos del transformer cuantizados; el text encoder, el processor y el VAE se toman del repositorio base |

## Arquitectura y entrenamiento
El modelo es un pipeline de difusión para texto a imagen y edición de imágenes. Su componente entrenable es un adaptador Omni de rango 128 sobre Qwen/Qwen-Image-2.1, fusionado a fuerza de LoRA 1,0 antes de la cuantización; los pesos resultantes del transformer son lo único que distribuye este repositorio. No se dispone de información sobre el número de pasos de entrenamiento, la composición del dataset, los tokens vistos, ni sobre si se empleó RLHF o DPO en el adaptador.

Las innovaciones documentadas son de despliegue, no de arquitectura de red: LoRAs Turbo de 8 pasos (publicada el 2026-11-22) y de 4 pasos (2026-11-30), ambas con CFG 1,0 y latencia declarada de entre 6 y 7 veces inferior a los 35 pasos con CFG 5,0; una variante BF16 para Diffusers y ComfyUI; y el actualización Omni v0.2 (2026-12-20) que, según el autor, mejora la anatomía natural y la adherencia a las palabras clave del prompt. El benchmark publicado el 2026-11-13 corresponde a los pasos de entrenamiento 32.000 y 90.000.

## Capacidades
- Generación de texto a imagen (pipeline `text-to-image`).
- Edición de imágenes sin necesidad de cambiar de modelo.
- Gestión de prompts en texto libre, con énfasis declarado en la adherencia a palabras clave (Omni v0.2).
- Generación acelerada mediante LoRAs Turbo de 8 y 4 pasos con CFG 1,0.
- Inferencia en ComfyUI (flujos de trabajo incluidos para Turbo de 8 pasos, y de 35 pasos para texto a imagen y edición) y en Diffusers.
- Compatibilidad con cuantizaciones de baja precisión: GGUF Q4_0, FP8, INT8, NVFP4 y NF4.
- Comportamiento "uncensored" (eliminación de rechazos) declarado por el autor.
- No se documentan capacidades de vídeo, audio, tool calling, agentes ni razonamiento multi-paso; `idiomas soportados` no está disponible.

## Casos de uso
- Exploración de edición de imagen local: cargar el transformer cuantizado en Diffusers con el VAE y el text encoder del repositorio base para realizar ediciones iterativas sobre imágenes propias sin depender de una API externa.
- Prototipado rápido en ComfyUI: usar los flujos de trabajo incluidos con el Turbo LoRA de 8 pasos y CFG 1,0 para iterar sobre prompts en minutos en lugar de ejecutar 35 pasos con CFG 5,0.
- Despliegue en GPU de consumo mediante GGUF Q4_0 o NF4: las variantes de menor precisión reducen la huella de memoria del transformer y permiten generar en tarjetas de 16 o 24 GB junto con el codificador y el VAE del base.
- Investigación sobre alineación y rechazos: el modelo permite estudiar cómo se comporta un generador de imágenes sin filtros de seguridad y comparar ediciones con y sin rechazo.
- Generación en servidores con aceleradores Blackwell: la variante NVFP4 está pensada específicamente para ese formato de 4 bits nativo.
- Prompts asistidos por LLM local: el propio autor distribuye modelos GGUF (Qwen4-35B-A3B y Muse-Glimmer-1.5-30B) para redactar o expandir prompts destinados a este pipeline.
- Evaluación reproducible: con el código y el estándar publicados en github.com/chatrlabs/omni-eval se pueden replicar las puntuaciones General SFW, GEdit-Bench e identidad sobre prompts propios.

## Benchmarks y rendimiento
El autor publica un leaderboard comparando su modelo de 8 pasos con otros modelos abiertos que hacen texto a imagen y edición (LEADERBOARD.md), un método de benchmark (BENCHMARK_METHOD.md) y un estándar reproducible (STANDARD.md). Sin embargo, los valores numéricos concretos de esas métricas no aparecen en la información disponible en este repositorio, por lo que no se reproducen cifras.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware
- El tamaño del repositorio (187,0 GB) corresponde al conjunto de variantes, no a una única descarga; deben seleccionarse los ficheros de una sola cuantización.
- El recuento de parámetros no está verificado y no debe usarse para estimar VRAM; no se dispone de cifras de memoria por variante.
- Las variantes GGUF Q4_0, NF4, INT8 y FP8 reducen la huella frente al BF16 y son las candidatas para GPU de consumo de 16 a 24 GB, aunque combinadas con el codificador de texto y el VAE del base.
- NVFP4 solo tiene sentido en aceleradores con soporte nativo de ese formato (familia Blackwell de NVIDIA).
- Opciones de despliegue: Diffusers (FP8 torchao, NF4 e INT8 bitsandbytes), ComfyUI (GGUF, FP8, INT8 ConvRot, NVFP4) y llama.cpp para los modelos de texto complementarios; no se mencionan vLLM, Ollama ni TGI para este pipeline.
- Rendimiento: el autor declara que el Turbo LoRA de 8 pasos es aproximadamente 6 a 7 veces más rápido que el esquema estándar de 35 pasos con CFG 5,0; no se publican tiempos absolutos ni throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MrRomzak / ChatR Labs Qwen-Image-2.1-Uncensored-Omni-Quantized | Texto a imagen y edición, cuantizado | No disponible | No disponible | Solo cualitativo (sin cifras en la ficha) | qwen-research | Hugging Face, GGUF/Diffusers/ComfyUI |
| Qwen/Qwen-Image-2.1 (base) | Texto a imagen y edición | No disponible | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| ChatR Labs Qwen4-35B-A3B Uncensored GGUF | LLM multimodal, 35B totales / A3B activos (MoE) | 35B totales, A3B activos | No disponible | No disponible | No disponible en esta ficha | GGUF Q4_K_M de 36,0 GB + 0,90 GB de proyector de visión |
| ChatR Labs Muse-Glimmer-1.5-30B Uncensored GGUF | LLM solo texto | 30B | No disponible | No disponible | No disponible en esta ficha | GGUF Q4_K_M de 16,9 GB |

## Limitaciones y advertencias
- Licencia `qwen-research` heredada del modelo base: el uso comercial no está permitido sin consultar los términos concretos del fichero LICENSE; es un caveat crítico para producción.
- El repositorio no incluye codificador de texto, processor ni VAE; sin descargarlos del base Qwen/Qwen-Image-2.1 el pipeline no es funcional.
- Espejo de terceros: el autor declarado en Hugging Face es MrRomzak, mientras que la model card atribuye el desarrollo a ChatR Labs; conviene verificar la procedencia antes de desplegarlo.
- La variante está marcada como "uncensored", lo que implica ausencia de filtros de contenido; la responsabilidad legal y editorial recae sobre quien lo despliega, y puede generar material no apto para entornos productivos o públicos.
- Riesgo de alucinación visual inherente a los modelos de difusión (artefactos de anatomía o texto en imágenes); Omni v0.2 afirma mejoras en anatomía y adherencia al prompt, pero no hay métricas publicadas en esta ficha para verificarlo.
- No se dispone de información sobre sesgos, cobertura de idiomas ni límites de longitud de prompt.
- El recuento de parámetros es no verificado y no debe usarse para dimensionar infraestructura.
- Existen dos versiones activas (v0.1 en la raíz y Omni v0.2 en subcarpeta) con resultados distintos; mezclar ficheros de ambas produce fallos de carga.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/MrRomzak/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Carpeta Omni v0.2: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized/tree/main/omni_v0.2
- Repositorio del LoRA complementario: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/tree/main/omni_v0.2
- Playground: https://thechatr.ai/playground
- Sitio de Chatr AI: https://thechatr.ai
- Código de evaluación: https://github.com/chatrlabs/omni-eval
- Estándar de benchmark: https://github.com/chatrlabs/omni-eval/blob/main/STANDARD.md
- Qwen4-35B-A3B Uncensored GGUF: https://huggingface.co/chatrlabs/Qwen4-35B-A3B-Uncensored-GGUF
- Muse-Glimmer-1.5-30B Uncensored GGUF: https://huggingface.co/chatrlabs/Muse-Glimmer-1.5-30B-Uncensored-GGUF

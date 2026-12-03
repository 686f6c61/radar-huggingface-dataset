# chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized

## Resumen

Qwen-Image-2.1-Uncensored-Omni-Quantized es una compilación de pesos cuantizados del modelo de difusión Qwen-Image-2.1 de Alibaba Qwen, publicada por ChatR Labs (chatrlabs) bajo el identificador `chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized`. Se trata de un adaptador LoRA de rango 128 (denominado "Omni") fusionado sobre el modelo base a fuerza 1.0 y posteriormente cuantizado en múltiples formatos (GGUF, FP8, INT8, NF4, NVFP4), pensado para generación texto-a-imagen y edición de imágenes. El repositorio solo incluye los pesos del transformer cuantizados; el text encoder, el procesador y el VAE deben tomarse del repositorio base.

El modelo resuelve el problema de desplegar un generador de imágenes de 7.115 millones de parámetros en hardware con VRAM limitada, ofreciendo variantes desde 3,67 GB (NF4) hasta 14,23 GB (BF16). La etiqueta "uncensored" indica que el ajuste LoRA elimina parte de los filtros de contenido del modelo original, lo que tiene implicaciones legales y de política de uso relevantes.

Es relevante ahora por su adopción (777.535 descargas y 924 likes en el momento de la consulta) y porque incluye LoRAs Turbo de 8 y 4 pasos que reducen el coste de inferencia entre 6 y 7 veces frente a los 35 pasos estándar con CFG 5.0, además de flujos de trabajo listos para ComfyUI y Diffusers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (transformer) basado en Qwen-Image-2.1; adaptador LoRA rango 128 fusionado |
| Parámetros totales | 7.115.124.736 (7,12 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF (BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0), FP8 E4M3, INT8 ConvRot, NVFP4, FP8 (torchao), NF4 (bitsandbytes), INT8 (bitsandbytes), BF16 |
| Idiomas soportados | No disponible |
| Licencia | qwen-research (etiquetada como "other") |
| Formato de pesos | safetensors y GGUF |
| Tamaño del repositorio | 93,2 GB |
| Pipeline | text-to-image |
| Librería | diffusers |
| Modelo base | Qwen/Qwen-Image-2.1 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo de difusión Qwen-Image-2.1, un transformer de 7,12 mil millones de parámetros para generación y edición de imágenes. Sobre él, ChatR Labs entrena un adaptador LoRA de rango 128 ("Omni") que se fusiona a fuerza 1.0 y luego se cuantiza. El checkpoint publicado corresponde al paso 90.000 de entrenamiento (los archivos se denominan `step90000`), y la model card menciona resultados de benchmark para los pasos 32.000 y 90.000.

No se detalla en la información disponible el número de tokens, la composición del dataset de entrenamiento ni si se emplearon técnicas de RLHF o DPO; al tratarse de un modelo de difusión, esos conceptos no aplican de la misma forma que en LLM. La innovación técnica destacable es la disponibilidad de LoRAs Turbo: uno de 8 pasos (CFG 1.0, aproximadamente 6–7 veces más rápido que 35 pasos con CFG 5.0) y otro de 4 pasos (CFG 1.0), que se aplican sobre los builds cuantizados para acelerar la inferencia. También se publican flujos de trabajo de ComfyUI y un método de benchmark documentado.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) con el pipeline de difusión de Qwen-Image-2.1.
- Edición de imágenes (image-editing) mediante el mismo transformer ajustado.
- Generación acelerada con LoRA Turbo de 8 pasos (CFG 1.0) y de 4 pasos (CFG 1.0), frente a los 35 pasos estándar con CFG 5.0.
- Despliegue en ComfyUI mediante archivos GGUF, FP8, INT8 ConvRot y NVFP4; en Diffusers mediante FP8 (torchao), NF4 (bitsandbytes), INT8 (bitsandbytes) y BF16.
- Carga de archivos GGUF en Diffusers mediante `from_single_file`.
- Variante "uncensored": el ajuste LoRA reduce las restricciones de contenido del modelo base (ver limitaciones).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, agentes o razonamiento multi-paso: no aplica (modelo de imagen, no de lenguaje).

## Casos de uso

- Generación de ilustraciones para prototipado rápido: con el build GGUF Q4_0 (4,20 GB) o NF4 (3,67 GB) se puede iterar en una GPU de consumo, usando el LoRA Turbo de 8 pasos para obtener borradores en segundos.
- Edición de imágenes en producción con ComfyUI: el flujo de 35 pasos con CFG 5.0 o el de 8 pasos permite retocar imágenes existentes; el build FP8 E4M3 (7,12 GB) equilibra calidad y VRAM.
- Despliegue en servidores con VRAM limitada: la variante NF4 (3,67 GB) o GGUF Q4_K_M (4,47 GB) permite servir el modelo en GPUs de 8–12 GB, adecuado para APIs internas de generación de imágenes.
- Creación de contenido visual para marketing: el modelo base Qwen-Image-2.1 tiene buena calidad en texto-a-imagen; combinado con el LoRA Turbo de 4 pasos se pueden generar lotes grandes con bajo coste computacional.
- Investigación sobre cuantización de modelos de difusión: el repositorio ofrece el mismo checkpoint en ocho formatos distintos (GGUF, FP8, INT8, NF4, NVFP4), lo que permite comparar fidelidad y latencia entre cuantizaciones con un protocolo documentado en `BENCHMARK_METHOD.md`.
- Integración en pipelines de Diffusers: los builds FP8 (torchao) y NF4 (bitsandbytes) se cargan directamente en scripts Python, útiles para automatizar la generación de imágenes en CI/CD o en servicios backend.
- Experimentación con modelos sin filtros de contenido: para investigadores que estudian sesgos y seguridad en modelos generativos, la variante "uncensored" permite analizar el comportamiento sin las restricciones del modelo original (con las advertencias legales correspondientes).

## Benchmarks y rendimiento

La model card indica que se publicó un leaderboard (`LEADERBOARD.md`) el 2026-12-02 comparando el modelo de 8 pasos con otros modelos abiertos que hacen texto-a-imagen y edición de imágenes, y que se publicaron resultados de benchmark para los pasos 32.000 y 90.000 el 2026-11-13. Sin embargo, los valores numéricos concretos no están incluidos en la información proporcionada.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo transformer; hay que sumar text encoder y VAE del modelo base):
  - BF16: 14,23 GB de pesos, aproximadamente 16–20 GB de VRAM.
  - FP8 E4M3 / FP8 torchao / INT8: 7,12–7,26 GB de pesos, aproximadamente 10–14 GB de VRAM.
  - GGUF Q8_0: 7,69 GB; Q6_K: 6,00 GB; Q5_K_M: 5,21 GB; Q4_K_M: 4,47 GB; Q4_0: 4,20 GB.
  - NF4 (bitsandbytes): 3,67 GB.
  - NVFP4: 4,20 GB (calidad claramente inferior según la model card).
- GPU recomendadas: A100 o H100 para BF16 y para servir varias peticiones; RTX 4090 (24 GB) para BF16 o FP8; RTX 4080/4070 Ti (16 GB) para FP8 o GGUF Q8_0; RTX 4060 Ti (16 GB) o RTX 3060 (12 GB) para GGUF Q4_K_M o NF4.
- Cabe en GPU de consumo: sí, con los builds GGUF Q4_0/Q4_K_M, NF4 o NVFP4 (4–5 GB de pesos más el resto del pipeline).
- Opciones de despliegue: ComfyUI (GGUF, FP8, INT8 ConvRot, NVFP4), Diffusers (FP8 torchao, NF4/INT8 bitsandbytes, BF16, GGUF vía `from_single_file`).
- Latencia y throughput: no se proporcionan cifras absolutas; la model card indica que el LoRA Turbo de 8 pasos es aproximadamente 6–7 veces más rápido que 35 pasos con CFG 5.0, y que el de 4 pasos reduce aún más el coste.

## Comparativa con modelos similares

No se dispone de datos numéricos de modelos comparables en la información proporcionada. La model card menciona un leaderboard propio (`LEADERBOARD.md`) que compara este modelo de 8 pasos con otros modelos abiertos que realizan texto-a-imagen y edición de imágenes, pero los resultados no están incluidos en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-Omni-Quantized | 7,12 mil millones | no disponible | qwen-research | Hugging Face (chatrlabs) |
| Qwen/Qwen-Image-2.1 (base) | no disponible en la información | no disponible | qwen-research | Hugging Face (Qwen) |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia es "qwen-research" (etiquetada como "other"): es probable que restrinja el uso comercial; hay que revisar el archivo `LICENSE` del repositorio antes de cualquier despliegue en producción.
- La variante "uncensored" elimina parte de los filtros de contenido del modelo base; esto puede generar contenido no apto y conlleva riesgos legales y de reputación según la jurisdicción.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar imágenes incoherentes, texto malformado o detalles anatómicos incorrectos, especialmente en cuantizaciones agresivas.
- El build NVFP4 tiene calidad "claramente inferior" según la model card; el build INT8 (bitsandbytes) solo es válido para edición de imágenes, no para texto-a-imagen.
- El repositorio solo contiene los pesos del transformer; es obligatorio descargar el text encoder, el procesador y el VAE del modelo base Qwen/Qwen-Image-2.1, lo que aumenta el consumo de VRAM y disco.
- No se dispone de información sobre idiomas soportados ni sobre sesgos demográficos o culturales del ajuste LoRA.
- El tamaño total del repositorio (93,2 GB) implica un coste de almacenamiento considerable si se descargan todas las variantes.
- No hay datos publicados en la información disponible sobre latencia absoluta, throughput ni métricas de calidad numéricas (FID, CLIP score, etc.).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Leaderboard: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized/blob/main/LEADERBOARD.md
- Método de benchmark: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized/blob/main/BENCHMARK_METHOD.md
- LoRA Turbo de 8 pasos: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/blob/main/chatrlabs-omni-turbo-8step-fp32.safetensors
- LoRA Turbo de 4 pasos: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized/blob/main/chatrlabs-omni-turbo-4step-fp32.safetensors
- Flujos de trabajo de ComfyUI: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized/tree/main/ComfyUI_workflows
- Playground de ChatR: https://thechatr.ai/playground
- ChatR AI: https://thechatr.ai

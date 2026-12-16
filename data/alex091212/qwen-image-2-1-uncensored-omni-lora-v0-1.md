# Alex091212/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1

## Resumen

Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1 es un adaptador LoRA de rango 128 desarrollado por ChatR Labs (publicado en Hugging Face bajo el usuario Alex091212) sobre el modelo base Qwen/Qwen-Image-2.1. Su objetivo es unificar en un único adaptador la generación de imágenes a partir de texto y la edición de imágenes mediante instrucciones en lenguaje natural, eliminando además las restricciones de contenido del modelo original (de ahí la etiqueta "uncensored").

El adaptador se distribuye únicamente como pesos LoRA en formato safetensors (671 MB por fichero, con variantes BF16 y FP32), y requiere descargar por separado el transformer, el codificador de texto, el procesador y el VAE del repositorio base. El repositorio incluye además dos LoRA "Turbo" complementarios que reducen la inferencia de 35 pasos con CFG 5.0 a 8 o 4 pasos con CFG 1.0, lo que supone aproximadamente una aceleración de 6 a 7 veces.

Es relevante porque propone un flujo de trabajo "omni" (texto-a-imagen y edición con un solo adaptador) con evaluación reproducible publicada en GitHub, aunque el proyecto es experimental (v0.1), tiene un número muy bajo de descargas y su licencia Qwen Research restringe el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el transformer de difusión Qwen-Image-2.1 |
| Parámetros totales | No disponible (rango 128; fichero de 671 MB en BF16) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 y FP32 en el adaptador; builds cuantizados del modelo fusionado en GGUF, FP8, INT8, NVFP4 y NF4 (repositorio separado) |
| Idiomas soportados | No disponible (prompts en lenguaje natural; el modelo base no declara lista de idiomas) |
| Licencia | Qwen Research (`qwen-research`, etiqueta `other`) |
| Formato de pesos | safetensors (claves Diffusers/PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 128 entrenado sobre el transformer de Qwen-Image-2.1, un modelo de difusión para generación y edición de imágenes. No se sustituye el modelo base: los pesos del transformer, el text encoder, el processor y el VAE se cargan desde Qwen/Qwen-Image-2.1 y el LoRA se aplica encima con fuerza 1.0. El checkpoint publicado corresponde al paso 32.000 de entrenamiento (actualización del 15 de octubre de 2026); la model card menciona también resultados de evaluación en los pasos 32.000 y 90.000.

El entrenamiento cubre dos flujos con un mismo adaptador: generación texto-a-imagen y edición de imágenes con instrucciones en lenguaje natural (la interfaz de playground acepta de una a tres imágenes de referencia). Se acompaña de dos LoRA Turbo independientes, uno de 8 pasos y otro de 4 pasos, ambos con CFG 1.0, que se usan junto al LoRA v0.1 para acelerar la inferencia. No se detallan en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de imágenes a partir de texto (pipeline text-to-image).
- Edición de imágenes mediante instrucciones en lenguaje natural, con una a tres imágenes de referencia.
- Generación de poses (etiqueta `pose-generation`).
- Inferencia en pocos pasos mediante los LoRA Turbo: 8 pasos o 4 pasos con CFG 1.0, frente a 35 pasos con CFG 5.0.
- Modo "uncensored": el adaptador está entrenado para reducir las restricciones de contenido del modelo base.
- Compatibilidad con la librería Diffusers y con scripts de inferencia por línea de comandos (`inference.py`).
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo explícito.

## Casos de uso

- Generación de ilustraciones y concept art: el adaptador produce imágenes de aproximadamente 1 megapíxel (por ejemplo, 1024 × 1024) en 35 pasos con CFG 5.0, o en 8/4 pasos con los LoRA Turbo, lo que permite iterar rápido en fases de exploración visual.
- Edición de imágenes en producción creativa: con una a tres imágenes de referencia y una instrucción en lenguaje natural se pueden aplicar transformaciones sobre una imagen existente sin cambiar de modelo, simplificando el pipeline.
- Generación de poses para animación o previsualización: la etiqueta `pose-generation` indica que el adaptador está ajustado para producir figuras en poses controladas, útil en storyboards y referencias para animadores.
- Prototipado de interfaces de edición: el playground público (thechatr.ai/playground) permite probar texto-a-imagen y edición sin cuenta, adecuado para validar prompts antes de integrar el modelo en un producto.
- Investigación sobre modelos sin filtros de contenido: el adaptador sirve para estudiar el comportamiento de modelos de difusión con restricciones relajadas, con la advertencia de la licencia Qwen Research.
- Evaluación reproducible de modelos omni: el código de evaluación y el estándar de benchmark publicados en github.com/chatrlabs/omni-eval permiten reproducir las puntuaciones General SFW, GEdit-Bench e identidad, o aplicar los mismos jueces a prompts propios.
- Despliegue con cuantización: los builds fusionados en GGUF, FP8, INT8, NVFP4 y NF4 del repositorio Qwen-Image-2.1-Uncensored-Omni-Quantized facilitan ejecutar el modelo en hardware con VRAM limitada.

## Benchmarks y rendimiento

La model card menciona resultados publicados para los pasos 32.000 y 90.000, una tabla comparativa (LEADERBOARD.md) frente a otros modelos abiertos que hacen texto-a-imagen y edición, y métricas General SFW, GEdit-Bench e identidad. Sin embargo, los valores numéricos no aparecen en la información proporcionada.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El adaptador pesa 671 MB por fichero (BF16 o FP32), pero la VRAM total depende del modelo base Qwen-Image-2.1 (transformer, text encoder y VAE), cuyos requisitos no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; los builds cuantizados (GGUF, FP8, INT8, NVFP4, NF4) del repositorio fusionado están pensados para reducir el requisito de VRAM.
- Opciones de despliegue: Diffusers (flujo principal documentado), script `inference.py` por línea de comandos, y builds GGUF/FP8/INT8/NVFP4/NF4 en el repositorio Qwen-Image-2.1-Uncensored-Omni-Quantized. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card indica que los LoRA Turbo de 8 pasos son aproximadamente 6 a 7 veces más rápidos que 35 pasos con CFG 5.0; no se ofrecen tiempos absolutos.

## Comparativa con modelos similares

No se dispone de datos numéricos de los modelos comparados en la información proporcionada. La model card referencia un leaderboard propio (LEADERBOARD.md) que compara el modelo de 8 pasos con otros modelos abiertos que hacen texto-a-imagen y edición, pero los valores no están incluidos.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1 | LoRA rango 128 sobre Qwen-Image-2.1 | No disponible | No disponible | Qwen Research | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen-Image-2.1 (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas omni abiertas del leaderboard | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo experimental v0.1 con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- Licencia Qwen Research: restringe el uso comercial; es necesario revisar el fichero LICENSE antes de cualquier despliegue empresarial.
- El adaptador "uncensored" relaja los filtros de contenido del modelo base, lo que implica riesgos legales y de reputación si se usa en productos públicos.
- Solo es compatible con Qwen-Image-2.1; Qwen-Image, Qwen-Image-2512 y Qwen-Image-Edit-2511 tienen arquitecturas distintas y no sirven como base.
- El repositorio contiene únicamente pesos LoRA; hay que descargar el modelo base completo por separado.
- En el pipeline de Diffusers probado, un prompt negativo vacío u omitido desactiva el true CFG aunque `true_cfg_scale` sea mayor que 1; se recomienda usar un espacio como prompt negativo.
- Riesgo de alucinación visual y de artefactos propio de los modelos de difusión; no se documentan sesgos específicos.
- No se declaran idiomas soportados ni límites de contexto; la calidad con prompts en castellano no está verificada.
- Los LoRA Turbo son ficheros separados y deben combinarse con el LoRA v0.1; no sustituyen al adaptador principal.

## Enlaces

- Hugging Face: https://huggingface.co/Alex091212/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Repositorio cuantizado: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Playground: https://thechatr.ai/playground/
- Código de evaluación: https://github.com/chatrlabs/omni-eval
- Estándar de benchmark: https://github.com/chatrlabs/omni-eval/blob/main/STANDARD.md
- Leaderboard: LEADERBOARD.md (en el repositorio del modelo)
- Método de benchmark: BENCHMARK_METHOD.md (en el repositorio del modelo)
- Pesos LoRA BF16: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/resolve/main/chatrlabs-omni-lora-v0.1-bf16.safetensors?download=true
- LoRA Turbo 8 pasos: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/resolve/main/chatrlabs-omni-turbo-8step-fp32.safetensors?download=true
- LoRA Turbo 4 pasos: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/resolve/main/chatrlabs-omni-turbo-4step-fp32.safetensors?download=true

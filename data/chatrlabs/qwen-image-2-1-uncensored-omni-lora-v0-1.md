# chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1

## Resumen

ChatR Labs Uncensored Omni LoRA v0.1 es un adaptador LoRA de rango 128 desarrollado por chatrlabs, entrenado sobre el modelo base Qwen/Qwen-Image-2.1. Su propósito es doble: generar imágenes a partir de texto (text-to-image) y editar imágenes existentes mediante instrucciones en lenguaje natural, todo con un único adaptador. No es un modelo completo: el repositorio contiene únicamente los pesos LoRA, y el transformer, el codificador de texto, el procesador y el VAE deben descargarse por separado desde el repositorio del modelo base.

El adaptador se distribuye en formato safetensors con claves compatibles con Diffusers/PEFT, con un tamaño de checkpoint de 671 MB en BF16. Incluye variantes Turbo (LoRA adicionales de 4 y 8 pasos con CFG 1.0) que reducen el número de pasos de inferencia frente a los 35 pasos con CFG 5.0 del modo estándar, con una aceleración declarada de aproximadamente 6-7x. La versión v0.1 fue actualizada a un checkpoint de paso 32.000, y posteriormente se publicó una versión v0.2 con un adaptador BF16 nuevo y Turbo LoRAs de 4 y 8 pasos correspondientes.

Su relevancia actual radica en que combina generación y edición en un solo adaptador, ofrece variantes de pocos pasos para reducir coste de inferencia y publica código de evaluación y un estándar de benchmark abiertos. La etiqueta "uncensored" indica que el adaptador está orientado a reducir las restricciones de contenido del modelo base, lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Qwen/Qwen-Image-2.1; rango 128 |
| Parametros totales | No disponible (el repositorio contiene solo pesos LoRA; el tamaño del checkpoint BF16 es de 671 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se distribuye en BF16 y FP32; existen builds fusionados y cuantizados del modelo en el repositorio complementario (GGUF, FP8, INT8, NVFP4, NF4) |
| Idiomas soportados | No disponible |
| Licencia | qwen-research (etiqueta license: other, license_name: qwen-research) |
| Formato de pesos | safetensors (claves Diffusers/PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 128 entrenado sobre Qwen/Qwen-Image-2.1, un modelo de difusión para generación y edición de imágenes. El LoRA se aplica sobre el transformer del modelo base, que se carga por separado junto con el codificador de texto, el procesador y el VAE. El checkpoint principal corresponde al paso 32.000 de entrenamiento. No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineación como RLHF o DPO.

La innovación técnica destacable son las variantes Turbo LoRA: adaptadores adicionales que permiten generar en 8 pasos o 4 pasos con CFG 1.0, en lugar de 35 pasos con CFG 5.0. Según la model card, el modo de 8 pasos es aproximadamente 6-7 veces más rápido que el modo estándar. En la versión v0.2, los flujos de trabajo de ComfyUI usan el sampler `er_sde` con el scheduler `simple`. El autor también publicó código de evaluación y un estándar de benchmark abiertos para reproducir las métricas.

## Capacidades

- Generación de texto a imagen (text-to-image) a partir de prompts en lenguaje natural.
- Edición de imágenes existentes mediante instrucciones en lenguaje natural.
- Generación de poses (pose-generation), según las etiquetas del repositorio.
- Un único adaptador cubre tanto generación como edición.
- Variantes Turbo de pocos pasos: 8 pasos y 4 pasos con CFG 1.0.
- Interfaz de edición con una a tres imágenes de referencia en el playground.
- Compatibilidad con Diffusers y con flujos de trabajo de ComfyUI.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni audio.

## Casos de uso

- Generación rápida de imágenes en producción: con el Turbo LoRA de 8 pasos y CFG 1.0 se reduce el coste de inferencia frente a los 35 pasos estándar, lo que lo hace adecuado para pipelines con alto volumen de peticiones donde la latencia importa.
- Edición de imágenes por instrucción: el mismo adaptador permite transformar imágenes existentes con prompts en lenguaje natural, útil en herramientas de retoque o variaciones de producto sin cambiar de modelo.
- Integración en ComfyUI: los flujos de trabajo publicados con el sampler `er_sde` y el scheduler `simple` permiten a estudios y equipos de diseño montar nodos de generación y edición sin escribir código.
- Prototipado en Diffusers: al distribuirse con claves PEFT, se puede cargar sobre el modelo base en scripts de Python para experimentar con prompts y pasos de inferencia.
- Generación de poses para referencia visual: la capacidad de pose-generation permite crear referencias de postura para ilustración o animación.
- Evaluación reproducible: el código y el estándar de benchmark abiertos permiten a investigadores reproducir las métricas General SFW, GEdit-Bench e identidad y comparar con otros modelos abiertos.
- Despliegue en entornos con VRAM limitada: los builds cuantizados del repositorio complementario (GGUF, FP8, INT8, NVFP4, NF4) facilitan ejecutar el modelo fusionado en hardware más modesto.

## Benchmarks y rendimiento

La model card menciona resultados de benchmark publicados para los pasos 32.000 y 90.000, para el Turbo LoRA de 8 pasos y para el de 4 pasos, así como una tabla comparativa (leaderboard) frente a otros modelos abiertos que hacen text-to-image y edición de imágenes. Sin embargo, las cifras concretas no están incluidas en la información proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Depende del modelo base Qwen-Image-2.1 (transformer, codificador de texto y VAE), no solo del LoRA de 671 MB.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible; los builds cuantizados (GGUF, FP8, INT8, NVFP4, NF4) del repositorio complementario están orientados a reducir requisitos, pero no se especifican cifras.
- Opciones de despliegue: Diffusers (librería declarada), ComfyUI (flujos de trabajo publicados), script `inference.py` de línea de comandos, y builds cuantizados en el repositorio Qwen-Image-2.1-Uncensored-Omni-Quantized.
- Latencia y throughput: el Turbo LoRA de 8 pasos se declara aproximadamente 6-7 veces más rápido que 35 pasos con CFG 5.0; no se dan tiempos absolutos.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos | Licencia | Disponibilidad |
|---|---|---|---|---|
| ChatR Labs Uncensored Omni LoRA v0.1 | LoRA sobre Qwen-Image-2.1 | 35 (estándar), 8 o 4 (Turbo) | qwen-research | Hugging Face, playground |
| Qwen/Qwen-Image-2.1 | Modelo base | No disponible | No disponible | Hugging Face |
| Otros modelos abiertos de text-to-image y edición | No disponible | No disponible | No disponible | Leaderboard del autor |

La model card indica que existe un leaderboard que compara el modelo de 8 pasos con otros modelos abiertos que hacen text-to-image y edición de imágenes, pero no se incluyen los nombres ni las cifras en la información disponible.

## Limitaciones y advertencias

- El adaptador está etiquetado como "uncensored", lo que implica que reduce las restricciones de contenido del modelo base; esto supone un riesgo relevante para uso en producción y para cumplimiento normativo.
- La licencia es qwen-research (license: other), lo que puede restringir el uso comercial; debe revisarse el archivo LICENSE antes de desplegar.
- El repositorio contiene solo pesos LoRA: es obligatorio cargar el modelo base Qwen-Image-2.1 y sus componentes (transformer, codificador de texto, procesador, VAE) por separado.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgo de alucinación visual.
- El modo estándar requiere 35 pasos con CFG 5.0; sin los Turbo LoRA el coste de inferencia es notablemente mayor.
- La versión v0.1 convive con v0.2 en el mismo repositorio; hay que seleccionar los archivos correctos de la carpeta correspondiente para evitar mezclar adaptadores.
- No se han publicado cifras de benchmarks en la información disponible, por lo que las comparativas de rendimiento no se pueden verificar aquí.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Repositorio complementario cuantizado: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Playground: https://thechatr.ai/playground
- Código de evaluación: https://github.com/chatrlabs/omni-eval
- Estándar de benchmark: https://github.com/chatrlabs/omni-eval/blob/main/STANDARD.md
- Leaderboard: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/blob/main/LEADERBOARD.md
- Método de benchmark: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/blob/main/BENCHMARK_METHOD.md
- Script de inferencia: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/blob/main/inference.py

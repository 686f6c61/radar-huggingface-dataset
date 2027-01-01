# Alxej/Qwen-Image-2.1-Uncensored-Omni

## Resumen

Qwen-Image-2.1-Uncensored-Omni es una adaptacion del modelo de difusion Qwen/Qwen-Image-2.1 orientada a generacion texto-a-imagen y edicion de imagenes, publicada por Alxej en Hugging Face bajo el identificador Alxej/Qwen-Image-2.1-Uncensored-Omni. Se trata de un derivado cuantizado con un adaptador LoRA de rango 128 fusionado a fuerza 1.0 sobre el modelo base y posteriormente cuantizado en multiples formatos (GGUF, FP8, INT8, NVFP4, NF4). El objetivo del proyecto es ofrecer una variante sin las restricciones de contenido del modelo original, publicada por ChatR Labs dentro de la familia "Uncensored Omni".

El repositorio contiene exclusivamente los pesos del transformer cuantizados; el text encoder, el processor y el VAE no estan incluidos y deben tomarse del repositorio base de Qwen. Esto implica que el despliegue requiere combinar dos repositorios y esta pensado para ejecutarse en ComfyUI o en Diffusers. La relevancia actual del modelo radica en que permite ejecutar un modelo de difusion de gran tamano en GPU de consumo mediante cuantizaciones agresivas y LoRAs Turbo de 4 y 8 pasos con CFG 1.0, lo que reduce drásticamente el numero de pasos de inferencia (frente a 35 pasos con CFG 5.0).

El tamano del repositorio (114,4 GB) refleja que incluye multiples builds cuantizados y adaptadores, no un unico conjunto de pesos. El numero de parametros del transformer no se ha publicado de forma verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (pipeline text-to-image / image-editing) basado en Qwen/Qwen-Image-2.1 |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | GGUF (BF16, Q8_0, Q6_K, Q5_K_M, Q4_0), FP8 (torchao/ComfyUI), INT8 ConvRot y bitsandbytes, NVFP4, NF4 |
| Idiomas soportados | No disponibles |
| Licencia | Other (qwen-research) |
| Formato de pesos | GGUF, safetensors, Diffusers |

Notas adicionales de especificaciones:

| Aspecto | Valor |
|---|---|
| Repositorio | Alxej/Qwen-Image-2.1-Uncensored-Omni |
| Modelo base | Qwen/Qwen-Image-2.1 |
| Relacion con el base | Quantized (LoRA rank 128 fusionado a fuerza 1.0) |
| Tamano del repo | 114,4 GB |
| Libreria | diffusers |
| Pipeline | text-to-image |
| Pasos de inferencia | 35 (estandar) / 8 (Turbo LoRA) / 4 (Turbo LoRA) |
| Sampler recomendado | er_sde con scheduler simple (workflows ComfyUI v0.2) |
| Fecha de creacion | 2026-12-29 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen-Image-2.1, del que no se detallan en la informacion disponible la arquitectura interna (tipo de difusion, variantes del UNet o transformer de difusion, dimensiones) ni los datos de entrenamiento originales (numero de tokens, composicion del dataset, uso de RLHF/DPO). Sobre esa base se aplica un adaptador LoRA de rango 128 perteneciente a la familia ChatR Labs Uncensored Omni, que se fusiona en el transformer a fuerza 1.0 y se cuantiza para distintos runtimes.

La informacion de la model card indica una actualizacion "Omni v0.2" (2026-12-20) centrada en anatomia mas natural y mayor adherencia a palabras clave del prompt. Se ofrecen 13 builds fusionados y cuantizados, junto con LoRAs Turbo de 4 y 8 pasos. El modelo no fue entrenado desde cero en este repositorio: es un derivado cuantizado del base con un LoRA aplicado, por lo que su rendimiento depende directamente del modelo base y del adaptador original.

## Capacidades

- Generacion de imagenes texto-a-imagen.
- Edicion de imagenes (image-editing) mediante el mismo pipeline.
- Compatibilidad con workflows de ComfyUI y con Diffusers.
- Carga en varios formatos cuantizados para distintos runtimes (GGUF, FP8, INT8, NVFP4, NF4).
- Uso con LoRAs Turbo que reducen la inferencia a 8 pasos (CFG 1.0) o 4 pasos (CFG 1.0).
- Variante "uncensored" sin las restricciones de contenido del modelo base original.
- No se ha documentado en la informacion disponible soporte de tool calling, agentes, modos "thinking", vision, audio ni capacidades multilingues mas alla de lo que herede del modelo base.

## Casos de uso

- Generacion de ilustraciones en entornos creativos: el modelo puede producir imagenes a partir de prompts de texto en 4 u 8 pasos usando los LoRAs Turbo, lo que permite iterar rapidamente en produccion artistica o editorial.
- Edicion de imagenes en flujos de trabajo con ComfyUI: el pipeline soporta image-editing, de modo que se pueden aplicar cambios localizados sobre imagenes existentes dentro de grafos de ComfyUI ya existentes.
- Prototipado de conceptos en diseno de producto: la variante "uncensored" permite explorar conceptos visuales sin restricciones de contenido en fases de ideacion controladas.
- Investigacion sobre cuantizacion y despliegue en GPU de consumo: al incluir multiples formatos (GGUF Q4_0 a BF16, FP8, INT8, NVFP4, NF4), sirve como banco de pruebas comparativo de calidad frente a VRAM.
- Automatizacion de generacion masiva (batch) en pipelines de Diffusers: la carga en FP8/NF4 con bitsandbytes o torchao permite integrar el modelo en scripts de generacion por lotes con memoria de GPU limitada.
- Desarrollo de aplicaciones creativas en la web: la existencia de un playground de referencia y de workflows de ComfyUI facilita el despliegue en servicios de generacion de imagenes.
- Evaluacion comparativa de modelos open source de texto-a-imagen: el proyecto publica codigo de evaluacion y un leaderboard, lo que permite reproducir puntuaciones en prompts propios.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible para este repositorio concreto. La model card menciona que el proyecto ha publicado un leaderboard que compara sul modelo de 8 pasos con otros modelos abiertos que realizan texto-a-imagen y edicion de imagenes, y codigo de evaluacion reproducible (General SFW, GEdit-Bench editing y puntuaciones de identidad), asi como resultados para los pasos de entrenamiento 32.000 y 90.000, pero las cifras concretas no aparecen en la informacion suministrada.

| Benchmark | Resultado | Comparativa |
|---|---|---|
| No disponible | No disponible | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia del transformer: segun la cuantizacion, aproximadamente 14,23 GB en BF16 (GGUF), 7,69 GB en Q8_0, 6,00 GB en Q6_K y 5,21 GB en Q5_K_M (tamanos de archivo indicados en la model card para v0.1). El repositorio no desglosa el tamano de los builds v0.2 ni de FP8/INT8/NVFP4/NF4. Hay que sumar aparte el text encoder, processor y VAE tomados del modelo base.
- GPU recomendadas: no disponibles explicitamente. Por las cifras de pesos, un transformer en BF16 requiere GPU de gama profesional (A100, H100) o de gran VRAM; las builds Q4/Q5/Q6 y las cuantizaciones FP8/NVFP4/NF4 son aptas para GPUs de consumo de gama alta (RTX 4090, RTX 3090) siempre que la VRAM total cubra transformer mas componentes del base.
- Cabe en GPU de consumo: si, con cuantizaciones Q4/Q5/Q6 o FP8/NVFP4 en GPUs con 16-24 GB de VRAM, considerando el modelo base completo.
- Opciones de despliegue: ComfyUI (GGUF, FP8, INT8 ConvRot, NVFP4) y Diffusers (FP8 torchao, NF4 e INT8 bitsandbytes). Se recomienda sampler er_sde con scheduler simple en los workflows v0.2.
- Latencia y throughput: no disponibles numericamente. La model card indica que los LoRAs Turbo de 8 pasos son aproximadamente 6-7 veces mas rapidos que la generacion estandar de 35 pasos con CFG 5.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alxej/Qwen-Image-2.1-Uncensored-Omni | No disponible | No aplica | No disponible | Other (qwen-research) | Hugging Face, 2 descargas |
| Qwen/Qwen-Image-2.1 | No disponible | No aplica | No disponible | No disponible en la informacion | Hugging Face (modelo base) |
| chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized | No disponible | No aplica | Leaderboard publicado (cifras no disponibles) | No disponible | Hugging Face (repo original de ChatR Labs) |
| chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1 | No disponible | No aplica | No disponible | No disponible | Hugging Face (repo companion) |

La informacion disponible no permite una comparativa cuantitativa detallada con otras alternativas de la misma tarea; los modelos comparables mencionados en la model card son el propio base y los repositorios de ChatR Labs.

## Limitaciones y advertencias

- El repositorio contiene solo el transformer cuantizado; es obligatorio descargar text encoder, processor y VAE del modelo base Qwen/Qwen-Image-2.1, lo que anade complejidad de despliegue y espacio en disco.
- La licencia es "other" con nombre "qwen-research"; deben revisarse las restricciones del modelo base para uso comercial, ya que la licencia qwen-research suele limitar el uso comercial.
- El modelo es una variante "uncensored": no aplica las restricciones de contenido del base, por lo que el operador asume la responsabilidad legal y etica sobre los resultados generados.
- Riesgo de alucinacion visual y de adherencia imperfecta al prompt; la model card reconoce que la version v0.2 se centra precisamente en mejorar la anatomia y el seguimiento de palabras clave.
- Los datos de parametros totales, contexto y rendimiento numerico no estan disponibles, lo que dificulta la comparacion cuantitativa con otros modelos.
- Los tamaños de VRAM indicados corresponden a los archivos de la release v0.1; para v0.2 no se detallan tamanos por build.
- Repositorio con muy poca traccion (2 descargas, 0 likes) y reciente (creado el 2026-12-29): no hay evidencia de comunidad, mantenimiento ni pruebas independientes.
- No se documentan idiomas soportados ni capacidad multilingue especifica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Alxej/Qwen-Image-2.1-Uncensored-Omni
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Repositorio quantizado de ChatR Labs: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Repositorio LoRA companion: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1
- Playground: https://thechatr.ai/playground
- Web de ChatR AI: https://thechatr.ai
- Codigo de evaluacion: https://github.com/chatrlabs/omni-eval
- Estandar de benchmark: https://github.com/chatrlabs/omni-eval/blob/main/STANDARD.md
- Leaderboard (en el repo de ChatR Labs): LEADERBOARD.md
- Metodo de benchmark (en el repo de ChatR Labs): BENCHMARK_METHOD.md
- Workflows de ComfyUI (en el repo de ChatR Labs): ComfyUI_workflows

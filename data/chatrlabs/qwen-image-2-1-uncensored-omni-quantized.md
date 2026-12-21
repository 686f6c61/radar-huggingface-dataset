# chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized

## Resumen

Qwen-Image-2.1-Uncensored-Omni-Quantized es un paquete de pesos cuantizados del modelo de difusion Qwen/Qwen-Image-2.1, publicado por chatrlabs, en el que se ha fusionado un adaptador LoRA de rango 128 (denominado Omni) a fuerza 1.0 y se ha cuantizado en multiples formatos. El resultado es un modelo de generacion de imagen a partir de texto y de edicion de imagen con un ajuste orientado a eliminar las restricciones de contenido del modelo base (etiqueta "uncensored").

El repositorio no incluye el text encoder, el processor ni el VAE: solo distribuye los pesos del transformer cuantizados, por lo que el usuario debe obtener esos componentes del repositorio base Qwen/Qwen-Image-2.1. Se ofrecen variantes para ComfyUI (GGUF desde BF16 hasta Q4_0, FP8, INT8 ConvRot y NVFP4) y para Diffusers (FP8 con torchao, NF4 e INT8 con bitsandbytes), ademas de carpetas BF16 y una version Omni v0.2 con LoRAs Turbo de 4 y 8 pasos.

Su relevancia actual radica en el volumen de adopcion (mas de 1,7 millones de descargas y 2.078 likes), en la disponibilidad de compilaciones cuantizadas que reducen el peso del transformer de 14,23 GB en BF16 a aproximadamente 5 GB en Q4_K_M, y en la publicacion de codigo de evaluacion y metodologia de benchmark por parte del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (pipeline text-to-image de Qwen-Image-2.1; pesos del transformer unicamente) |
| Parametros totales | No disponible (el recuento de parametros del repo esta sin verificar; el autor indica no inferir tamano de los pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, hasta Q4_0), FP8 (torchao y ComfyUI), INT8 ConvRot, NVFP4, NF4 (bitsandbytes), INT8 (bitsandbytes), BF16 |
| Idiomas soportados | No disponibles |
| Licencia | qwen-research (campo `license: other` con `license_name: qwen-research`) |
| Formato de pesos | safetensors y GGUF |

Datos adicionales del repositorio: tamano total de 187,0 GB, libreria `diffusers`, pipeline `text-to-image`, modelo base Qwen/Qwen-Image-2.1, creado el 2026-11-03 y actualizado el 2026-12-21.

## Arquitectura y entrenamiento

El modelo es una variante del modelo de difusion Qwen-Image-2.1. Sobre el modelo base se ha fusionado un adaptador LoRA de rango 128 (Omni) con fuerza 1.0, y el transformer resultante se ha cuantizado en los formatos listados. No se distribuyen el text encoder, el processor ni el VAE, que deben tomarse del repositorio Qwen/Qwen-Image-2.1.

El autor publica dos versiones del adaptador: v0.1 (en la raiz del repositorio) y Omni v0.2 (carpeta `omni_v0.2`), esta ultima con 13 compilaciones fusionadas y cuantizadas y con LoRAs Turbo de 4 y 8 pasos incluidos en la misma carpeta. Segun la model card, v0.2 se centra en una anatomia mas natural y en una mayor adherencia a las palabras clave del prompt. Se mencionan resultados de benchmark para los pasos de entrenamiento 32.000 y 90.000. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

Como innovaciones operativas, el repositorio incluye LoRAs Turbo que permiten generar en 8 pasos con CFG 1.0 (aproximadamente 6-7 veces mas rapido que 35 pasos con CFG 5.0) o en 4 pasos con CFG 1.0. Los flujos de ComfyUI de v0.2 emplean el sampler `er_sde` con el scheduler `simple`.

## Capacidades

- Generacion de texto a imagen (text-to-image) mediante pipeline de difusion.
- Edicion de imagen (image-editing), segun las etiquetas y los flujos de ComfyUI publicados.
- Generacion en pocos pasos mediante LoRAs Turbo: 8 pasos con CFG 1.0 o 4 pasos con CFG 1.0, frente a los 35 pasos con CFG 5.0 del modo estandar.
- Ajuste "uncensored" orientado a reducir las restricciones de contenido del modelo base.
- Compatibilidad con ComfyUI (flujos para Turbo de 8 pasos y para text-to-image y edicion de 35 pasos) y con Diffusers.
- Multiples niveles de cuantizacion para ajustar el consumo de memoria a la GPU disponible.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada ni audio.

## Casos de uso

- Generacion de ilustraciones y conceptos visuales en estaciones de trabajo con GPU de consumo: usando la variante GGUF Q4_K_M (5,21 GB) o Q5_K_M (5,21 GB) el transformer cabe en GPUs de 8-12 GB de VRAM, lo que permite iterar sobre prompts sin infraestructura de datacenter.
- Edicion de imagen en flujos de trabajo de ComfyUI: el repositorio incluye flujos especificos de edicion de 35 pasos y de Turbo de 8 pasos, lo que facilita integrar el modelo en pipelines de retoque o variacion de imagenes existentes.
- Prototipado rapido con LoRA Turbo de 4 pasos y CFG 1.0: al eliminar la necesidad de classifier-free guidance y reducir a 4 pasos, el coste por imagen baja lo suficiente para explorar decenas de variaciones de prompt en una sola sesion.
- Produccion de imagen a escala con cuantizacion FP8 o NVFP4 en GPUs de nueva generacion: estas variantes reducen el peso del transformer respecto a BF16 (14,23 GB) y aprovechan unidades de calculo de baja precision para aumentar el throughput.
- Evaluacion y comparacion de modelos de difusion: el autor ha publicado codigo de evaluacion y un estandar de benchmark en github.com/chatrlabs/omni-eval, de modo que el modelo puede usarse como referencia reproducible en pruebas de generacion y edicion.
- Despliegue en entornos con VRAM limitada mediante NF4 o INT8 de bitsandbytes en Diffusers, cuando no se dispone de ComfyUI o de soporte GGUF.
- Investigacion sobre ajuste de contenido y mitigacion de filtros en modelos de difusion, dado el caracter "uncensored" del adaptador.

## Benchmarks y rendimiento

El autor indica que ha publicado resultados de benchmark para los pasos de entrenamiento 32.000 y 90.000, una tabla comparativa (LEADERBOARD.md) frente a otros modelos abiertos que hacen text-to-image y edicion de imagen, y una descripcion del metodo (BENCHMARK_METHOD.md), ademas de codigo de evaluacion para las puntuaciones General SFW, GEdit-Bench de edicion e identidad. Sin embargo, las cifras concretas no aparecen en la informacion proporcionada.

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el autor advierte explicitamente de que no se infiera el tamano de pesos ni la VRAM a partir del recuento de parametros sin verificar. Como referencia de peso del transformer, el repositorio lista 14,23 GB en GGUF BF16, 7,69 GB en Q8_0, 6,00 GB en Q6_K y 5,21 GB en Q5_K_M y Q4_K_M. A estos hay que sumar el text encoder, el processor y el VAE, que no se incluyen y deben descargarse del modelo base.
- GPU recomendadas: no disponible en la informacion proporcionada. Las variantes NVFP4 y FP8 estan pensadas para GPUs con soporte de esos formatos, y las GGUF para ComfyUI o Diffusers en GPUs de consumo.
- Cabe en GPU de consumo: si, en funcion de la cuantizacion elegida; las variantes GGUF Q4_K_M y Q5_K_M (5,21 GB) son las mas ligeras listadas para el transformer.
- Opciones de despliegue: ComfyUI (flujos incluidos en `ComfyUI_workflows` y en `omni_v0.2/ComfyUI_workflows`), Diffusers (FP8 con torchao, NF4 e INT8 con bitsandbytes), y GGUF mediante los runtimes compatibles con ComfyUI y Diffusers.
- Latencia y throughput estimados: el autor indica que el LoRA Turbo de 8 pasos con CFG 1.0 es aproximadamente 6-7 veces mas rapido que 35 pasos con CFG 5.0. No se proporcionan cifras absolutas de latencia ni de imagenes por segundo.

## Comparativa con modelos similares

La model card menciona una tabla comparativa propia (LEADERBOARD.md) frente a otros modelos abiertos que realizan text-to-image y edicion de imagen, pero los datos de esa comparativa no estan incluidos en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-Omni-Quantized (chatrlabs) | No disponible | No disponible | No disponible (benchmark publicado por el autor, cifras no incluidas) | qwen-research | Hugging Face, 1.710.430 descargas, 2078 likes |
| Qwen/Qwen-Image-2.1 (modelo base) | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada | Hugging Face |
| Alternativas de text-to-image y edicion de imagen | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El repositorio contiene unicamente los pesos cuantizados del transformer; sin el text encoder, el processor y el VAE del modelo base Qwen/Qwen-Image-2.1 el modelo no es funcional.
- La licencia es `qwen-research` (campo `license: other`), lo que implica restricciones de uso; debe revisarse el archivo LICENSE antes de cualquier uso comercial.
- El ajuste "uncensored" reduce las restricciones de contenido del modelo base, lo que traslada al operador la responsabilidad sobre el contenido generado y puede incumplir politicas de plataformas o normativa aplicable.
- No hay informacion sobre sesgos conocidos, tasa de alucinacion visual ni idiomas soportados; el campo de idiomas figura como no disponible.
- El autor advierte de que el recuento de parametros del repositorio esta sin verificar y no debe usarse para inferir el tamano de los pesos ni la VRAM necesaria.
- El repositorio ocupa 187,0 GB en total, por lo que la descarga completa es costosa; conviene descargar solo la variante de cuantizacion necesaria.
- Los flujos de ComfyUI de v0.2 dependen del sampler `er_sde` con scheduler `simple`; usar otros ajustes puede alterar los resultados respecto a los publicados.
- No se documentan capacidades de tool calling, agentes ni entrada multimodal, por lo que no debe asumirse su uso en pipelines de ese tipo.
- Las cifras de rendimiento del modo Turbo (6-7 veces mas rapido) son relativas y no se acompanan de latencias absolutas ni de evaluaciones de calidad comparativas en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Carpeta Omni v0.2: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized/tree/main/omni_v0.2
- Repositorio complementario de LoRA: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/tree/main/omni_v0.2
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Playground: https://thechatr.ai/playground
- Sitio del patrocinador: https://thechatr.ai
- Codigo de evaluacion: https://github.com/chatrlabs/omni-eval
- Estandar de benchmark: https://github.com/chatrlabs/omni-eval/blob/main/STANDARD.md
- Leaderboard (referenciado en la model card): LEADERBOARD.md
- Metodo de benchmark (referenciado en la model card): BENCHMARK_METHOD.md
- LoRA Turbo de 8 pasos: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/blob/main/chatrlabs-omni-turbo-8step-fp32.safetensors
- LoRA Turbo v0.2 de 4 pasos: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized/resolve/main/omni_v0.2/chatrlabs-omni-turbo-v0.2-4step-fp32.safetensors
- LoRA Turbo v0.2 de 8 pasos: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized/resolve/main/omni_v0.2/chatrlabs-omni-turbo-v0.2-8step-fp32.safetensors

# donera/Qwen-Image-2.1-Uncensored-Omni-Quantized

## Resumen

`donera/Qwen-Image-2.1-Uncensored-Omni-Quantized` es un conjunto de pesos cuantizados del transformador de un modelo de difusion para generacion de imagenes a partir de texto y edicion de imagenes, derivado de `Qwen/Qwen-Image-2.1`. El autor publicado en el repositorio es donera, aunque la model card describe el trabajo como "ChatR Labs Uncensored Omni" y enlaza al repositorio companion `chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1`. La variante consiste en un adaptador LoRA de rango 128 fusionado sobre el modelo base a fuerza 1.0 y posteriormente cuantizado.

El repositorio distribuye unicamente los pesos del transformador; el text encoder, el processor y el VAE no estan incluidos y deben tomarse del repositorio base `Qwen/Qwen-Image-2.1`. Se ofrecen builds en GGUF (de BF16 a Q4_0), FP8, INT8 ConvRot y NVFP4 para ComfyUI, y FP8 (torchao), NF4 e INT8 (bitsandbytes) para Diffusers, ademas de carpetas BF16 en Diffusers. El tamano total del repositorio es de 187.0 GB.

La relevancia actual del modelo radica en que combina generacion texto-a-imagen y edicion de imagenes en un mismo transformador cuantizado, con LoRAs Turbo opcionales que reducen la inferencia de 35 pasos con CFG 5.0 a 8 o 4 pasos con CFG 1.0, lo que facilita su despliegue en GPU de consumo mediante ComfyUI. La model card indica que la version Omni v0.2 mejora la anatomia y la adherencia a las palabras clave del prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para texto-a-imagen y edicion de imagenes (transformador cuantizado, pipeline `text-to-image`) |
| Parametros totales | No disponible (el recuento de parametros del repositorio no esta verificado y no se debe inferir el tamano de los pesos a partir de el) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M y hasta Q4_0), FP8, INT8 ConvRot, NVFP4, FP8 (torchao), NF4, INT8 (bitsandbytes) |
| Idiomas soportados | No disponible |
| Licencia | `other` / `qwen-research` (enlace a LICENSE en el repositorio) |
| Formato de pesos | safetensors y GGUF |
| Libreria | diffusers |
| Modelo base | Qwen/Qwen-Image-2.1 (relacion: quantized) |
| Tamano del repositorio | 187.0 GB |
| Fecha de creacion | 2026-12-23 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura del transformador de difusion de `Qwen/Qwen-Image-2.1`, sobre el que se ha fusionado un adaptador LoRA de rango 128 ("Omni") a fuerza 1.0. Los pesos resultantes se han cuantizado en multiples formatos para distintos runtimes: GGUF para ComfyUI y Diffusers, y FP8, INT8 y NVFP4 para ComfyUI, ademas de FP8 (torchao), NF4 e INT8 (bitsandbytes) para Diffusers. El repositorio no incluye text encoder, processor ni VAE, que deben cargarse desde el modelo base.

La model card menciona dos versiones del adaptador: v0.1 en la raiz del repositorio y Omni v0.2 en la carpeta `omni_v0.2`, con 13 builds fusionados y cuantizados. La v0.2 se centra en una anatomia mas natural y en una mayor adherencia a las palabras clave del prompt. Se publican LoRAs Turbo de 4 y 8 pasos con CFG 1.0, que sustituyen a la configuracion estandar de 35 pasos con CFG 5.0 y que, segun la model card, son aproximadamente 6-7 veces mas rapidas en el caso de 8 pasos. Los flujos de ComfyUI de v0.2 usan el sampler `er_sde` con el scheduler `simple`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) mediante pipeline de diffusers.
- Edicion de imagenes (image-editing) con el mismo transformador.
- Inferencia acelerada con LoRAs Turbo de 8 pasos y 4 pasos, ambos con CFG 1.0.
- Ejecucion en ComfyUI mediante workflows proporcionados (texto-a-imagen, edicion y Turbo) y en Diffusers.
- Variante "uncensored" del adaptador Omni, orientada a reducir las restricciones de contenido del modelo base.
- Multiples formatos de cuantizacion para adaptarse a distintos presupuestos de VRAM.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingue explicito.

## Casos de uso

- Generacion de ilustraciones y concept art en flujos de ComfyUI: el transformador cuantizado en GGUF Q8_0 o Q6_K permite iterar prompts en GPU de consumo con el workflow de texto-a-imagen incluido en el repositorio.
- Edicion de imagenes en produccion creativa: el modelo soporta edicion sobre una imagen de entrada, lo que permite retoques, cambios de estilo o sustitucion de elementos sin salir del mismo pipeline.
- Prototipado rapido con LoRA Turbo de 8 pasos: al reducir de 35 pasos con CFG 5.0 a 8 pasos con CFG 1.0, resulta adecuado para exploracion de prompts y generacion de variantes en lote.
- Generacion en tiempo casi real con LoRA Turbo de 4 pasos: util para demos interactivas o playgrounds donde la latencia por imagen es critica.
- Despliegue en entornos con VRAM limitada: las builds Q4_K_M y Q5_K_M de GGUF reducen el peso del transformador a 5.21 GB y 5.21-6.00 GB respectivamente, lo que permite ejecutar el modelo en tarjetas de gama media.
- Investigacion sobre edicion de imagenes y evaluacion reproducible: el autor publica codigo de evaluacion y un estandar de benchmark en `github.com/chatrlabs/omni-eval`, lo que facilita comparar resultados con otros modelos abiertos.
- Integracion en pipelines de Diffusers: las builds FP8 (torchao), NF4 e INT8 (bitsandbytes) permiten cargar el transformador directamente con la libreria diffusers en servicios backend.

## Benchmarks y rendimiento

La model card menciona resultados de benchmark publicados para los pasos de entrenamiento 32.000 y 90.000, asi como un leaderboard que compara el modelo de 8 pasos con otros modelos abiertos que hacen texto-a-imagen y edicion de imagenes. Sin embargo, los valores numericos concretos no aparecen en la informacion proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia, los pesos del transformador en GGUF ocupan entre 14.23 GB (BF16), 7.69 GB (Q8_0), 6.00 GB (Q6_K), 5.21 GB (Q5_K_M) y valores inferiores en Q4_K_M y Q4_0; a ello hay que sumar la VRAM del text encoder, el VAE y las activaciones, que no se incluyen en este repositorio.
- GPU recomendadas: no se especifican en la informacion disponible. Por el tamano de los pesos, las builds Q4 y Q5 son las candidatas para GPU de consumo; las builds BF16 y FP8 requieren GPU de mayor VRAM.
- Cabe en GPU de consumo: si, en principio con las cuantizaciones GGUF Q4_K_M, Q5_K_M y Q6_K, siempre que se anada la memoria del text encoder y del VAE del modelo base.
- Opciones de despliegue: ComfyUI (workflows incluidos), Diffusers (builds FP8 torchao, NF4 e INT8 bitsandbytes) y GGUF.
- Latencia y throughput: la model card indica que el LoRA Turbo de 8 pasos con CFG 1.0 es aproximadamente 6-7 veces mas rapido que la configuracion de 35 pasos con CFG 5.0. No se proporcionan valores absolutos de latencia ni de imagenes por segundo.

## Comparativa con modelos similares

La model card menciona un leaderboard propio que compara el modelo de 8 pasos con otros modelos abiertos capaces de texto-a-imagen y edicion de imagenes, pero los nombres y resultados de esos modelos no aparecen en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| donera/Qwen-Image-2.1-Uncensored-Omni-Quantized | No disponible | No disponible | Benchmarks no disponibles en la informacion | qwen-research (other) | Hugging Face, ComfyUI, Diffusers |
| Qwen/Qwen-Image-2.1 (modelo base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio solo contiene los pesos cuantizados del transformador; sin el text encoder, el processor y el VAE del modelo base el modelo no es funcional.
- La licencia es `qwen-research` (etiquetada como `other`), por lo que el uso comercial puede estar restringido; es necesario revisar el archivo LICENSE del repositorio antes de desplegarlo en produccion.
- La variante "uncensored" reduce las restricciones de contenido del modelo base, lo que implica riesgos legales y de cumplimiento si se usa en productos publicos o en jurisdicciones con normativa sobre contenido generado.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM necesaria.
- No hay informacion sobre sesgos, riesgo de alucinacion visual, idiomas soportados ni limitaciones de contexto en la documentacion disponible.
- Las builds cuantizadas (Q4, Q5, INT8, NF4) pueden degradar la fidelidad de la imagen respecto a BF16; conviene validar la calidad en el caso de uso concreto.
- La model card indica que los workflows de ComfyUI de v0.2 requieren el sampler `er_sde` con el scheduler `simple`; usar otra configuracion puede alterar los resultados.
- El autor del repositorio (donera) no coincide con el nombre que aparece en la model card (ChatR Labs); conviene verificar la procedencia de los pesos antes de usarlos en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/donera/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Repositorio companion (LoRA): https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/tree/main/omni_v0.2
- Repositorio original citado en la model card: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized/tree/main/omni_v0.2
- Playground: https://thechatr.ai/playground
- Chatr AI: https://thechatr.ai
- Codigo de evaluacion: https://github.com/chatrlabs/omni-eval
- Estandar de benchmark: https://github.com/chatrlabs/omni-eval/blob/main/STANDARD.md
- Leaderboard (referenciado en la model card): LEADERBOARD.md
- Metodo de benchmark (referenciado en la model card): BENCHMARK_METHOD.md

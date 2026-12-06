# chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized

## Resumen

Qwen-Image-2.1-Uncensored-Omni-Quantized es un conjunto de pesos cuantizados del modelo de difusion Qwen-Image-2.1 de Alibaba Qwen, publicados por ChatR Labs (chatrlabs). No es un modelo entrenado desde cero: se trata de un adaptador LoRA de rango 128, denominado Omni, fusionado sobre el modelo base a fuerza 1.0 y posteriormente cuantizado en multiples formatos. El resultado es un modelo de generacion de imagenes texto-a-imagen y edicion de imagenes con el filtrado de seguridad del modelo original atenuado, de ahi la etiqueta "uncensored".

El interes practico del repositorio reside en su bateria de cuantizaciones: GGUF desde BF16 hasta Q4_0, FP8 E4M3, INT8 ConvRot, NVFP4, NF4 e INT8 de bitsandbytes, ademas de pesos BF16 en safetensors. Esto permite ejecutar un modelo de 7.115 millones de parametros en GPUs de consumo y en flujos de ComfyUI o Diffusers, con tamanos de fichero que van de 3,67 GB (NF4) a 14,23 GB (BF16). El repositorio incluye ademas LoRAs Turbo de 8 y 4 pasos para acelerar la inferencia.

La relevancia actual del modelo esta en su doble naturaleza texto-a-imagen y edicion, su ecosistema de despliegue amplio (ComfyUI y Diffusers) y la publicacion de codigo de evaluacion y un leaderboard abierto por parte del autor. La licencia es qwen-research, heredada del modelo base, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion basado en transformer (Qwen-Image-2.1), adaptador LoRA rango 128 fusionado |
| Parametros totales | 7.115.124.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a difusion) |
| Tipos de cuantizacion | GGUF BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0; FP8 E4M3; INT8 ConvRot; NVFP4; FP8 torchao; NF4 bitsandbytes; INT8 bitsandbytes; BF16 safetensors |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (etiquetada como "other") |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen-Image-2.1 es un modelo de difusion para generacion y edicion de imagenes. Sobre el se aplico un adaptador LoRA de rango 128, entrenado por ChatR Labs, que se fusiono a fuerza 1.0 en los pesos del transformer antes de cuantizar. El repositorio distribuye unicamente los pesos del transformer cuantizados; el text encoder, el procesador y el VAE no estan incluidos y deben tomarse del repositorio base Qwen/Qwen-Image-2.1.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO para el adaptador. El autor publica resultados de evaluacion para los pasos de entrenamiento 32.000 y 90.000, lo que sugiere un entrenamiento por pasos, pero no detalla la receta. La innovacion tecnica destacable del repositorio es la amplitud de formatos de cuantizacion y la inclusion de LoRAs Turbo que reducen la generacion de 35 pasos con CFG 5.0 a 8 pasos o 4 pasos con CFG 1.0, con una aceleracion declarada de aproximadamente 6-7x en el caso de 8 pasos.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con el pipeline de Diffusers.
- Edicion de imagenes (image-editing), incluyendo tareas evaluadas en GEdit-Bench.
- Preservacion de identidad en edicion, segun las metricas de identidad que el autor publica.
- Ejecucion acelerada mediante LoRA Turbo de 8 pasos (CFG 1.0) y de 4 pasos (CFG 1.0).
- Despliegue en ComfyUI con workflows incluidos para 8 pasos Turbo y 35 pasos.
- Despliegue en Diffusers con pesos FP8 (torchao), NF4 e INT8 (bitsandbytes) y BF16.
- Variante "uncensored": el adaptador atenua el filtrado de seguridad del modelo base.
- No se documentan capacidades de tool calling, agentes, audio ni modo de razonamiento, por tratarse de un modelo de difusion.

## Casos de uso

- Generacion de imagenes en produccion con ComfyUI: se puede cargar un unico fichero GGUF (por ejemplo Q8_0 de 7,69 GB) y usar tanto el flujo texto-a-imagen como el de edicion, lo que simplifica el despliegue en un solo nodo.
- Edicion de imagenes por lotes en Diffusers: los pesos NF4 (3,67 GB) permiten ejecutar el pipeline en GPUs con poca VRAM para retocar o transformar imagenes existentes en pipelines automatizados.
- Prototipado rapido en GPU de consumo: con la cuantizacion Q4_K_M (4,47 GB) o NVFP4 (4,20 GB) el modelo cabe en tarjetas de gama media, adecuado para iterar en prompts y estilos.
- Generacion de alta fidelidad en servidores: los pesos BF16 (14,23 GB) o FP8 (7,12 GB) ofrecen la maxima calidad para produccion de material grafico donde la cuantizacion agresiva degradaria el resultado.
- Creacion de contenido artistico sin restricciones de filtrado: la variante uncensored esta pensada para flujos creativos donde el filtro del modelo base bloquea prompts legitimos, siempre dentro del marco legal aplicable.
- Aceleracion de inferencia en servicios interactivos: con el LoRA Turbo de 8 pasos y CFG 1.0 se reduce el coste por imagen aproximadamente 6-7x frente a 35 pasos con CFG 5.0, lo que baja la latencia en aplicaciones de cara al usuario.
- Evaluacion y benchmarking reproducible: el codigo de evaluacion y el estandar publicados en github.com/chatrlabs/omni-eval permiten reproducir las puntuaciones General SFW, GEdit-Bench e identidad sobre prompts propios.

## Benchmarks y rendimiento

El autor publica un leaderboard y resultados para los pasos de entrenamiento 32.000 y 90.000, asi como un estandar de evaluacion abierto, pero en la informacion disponible no se incluyen las cifras numericas concretas de MMLU, HumanEval, GSM8K ni de las metricas de imagen (General SFW, GEdit-Bench, identidad). Por tanto:

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB con GGUF Q4_0/Q4_K_M o NVFP4; unos 6-8 GB con Q6_K, Q8_0, FP8 o INT8; unos 14-16 GB con BF16, a los que hay que sumar la memoria del text encoder y el VAE del modelo base.
- GPU recomendadas: A100 o H100 para BF16 y produccion de alta calidad; RTX 4090 para FP8/BF16 con comodidad; RTX 3090, 4080 o 4070 Ti para cuantizaciones intermedias.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con cuantizaciones Q4/Q5/Q6/NVFP4; en 6 GB solo con las variantes mas agresivas y contando con el resto de componentes.
- Opciones de despliegue: ComfyUI (GGUF, FP8 E4M3, INT8 ConvRot, NVFP4, BF16) y Diffusers (FP8 torchao, NF4 e INT8 de bitsandbytes, BF16).
- Latencia y throughput: el autor declara una aceleracion de aproximadamente 6-7x con el LoRA Turbo de 8 pasos frente a 35 pasos con CFG 5.0; no se facilitan cifras absolutas de latencia ni de imagenes por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Edicion de imagen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-Omni-Quantized | 7.115 M | no aplica | si | qwen-research | Hugging Face, ComfyUI, Diffusers |
| Qwen/Qwen-Image-2.1 (base) | no disponible | no aplica | si | qwen-research | Hugging Face |
| Otros modelos open de texto-a-imagen y edicion del leaderboard del autor | no disponible | no aplica | si | no disponible | no disponible |

El autor mantiene un leaderboard comparativo con otros modelos abiertos que hacen texto-a-imagen y edicion, pero las cifras y los nombres concretos no se incluyen en la informacion disponible.

## Limitaciones y advertencias

- La licencia qwen-research heredada del modelo base restringe el uso comercial; conviene revisar el fichero LICENSE antes de desplegar en produccion.
- La variante "uncensored" elimina o atenua el filtrado de seguridad, lo que puede generar contenido inapropiado o ilicito; el responsable del despliegue asume la obligacion de moderar entradas y salidas.
- Las cuantizaciones agresivas degradan la calidad: el autor advierte que NVFP4 tiene menor calidad y que INT8 de bitsandbytes solo es valido para edicion de imagenes.
- El repositorio contiene solo los pesos del transformer; hay que descargar text encoder, procesador y VAE del modelo base, lo que aumenta el consumo de VRAM y disco respecto a lo que sugiere el tamano del fichero.
- Riesgo de alucinacion visual: como todo modelo generativo, puede producir detalles incoherentes, texto mal renderizado o artefactos en caras y manos.
- No hay informacion sobre sesgos demograficos ni sobre la composicion del dataset de entrenamiento del adaptador.
- No se documentan idiomas soportados para los prompts; el comportamiento multilingue depende del text encoder del modelo base.
- El modelo esta fechado en 2026 y su ecosistema (ComfyUI, Diffusers, torchao, bitsandbytes) evoluciona rapido; verificar la compatibilidad de versiones antes de fijar un despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- LoRA Turbo de 8 pasos: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/blob/main/chatrlabs-omni-turbo-8step-fp32.safetensors
- Codigo de evaluacion y estandar: https://github.com/chatrlabs/omni-eval
- Estandar de benchmark: https://github.com/chatrlabs/omni-eval/blob/main/STANDARD.md
- Playground: https://thechatr.ai/playground
- Chatr AI: https://thechatr.ai

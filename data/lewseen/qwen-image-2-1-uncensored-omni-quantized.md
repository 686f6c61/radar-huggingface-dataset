# LewSeen/Qwen-Image-2.1-Uncensored-Omni-Quantized

## Resumen

Qwen-Image-2.1-Uncensored-Omni-Quantized es una coleccion de pesos cuantizados del modelo de difusion Qwen-Image-2.1 de Alibaba Qwen, sobre el que el autor (LewSeen, bajo la marca ChatR Labs) ha fusionado un adaptador LoRA de rango 128 denominado Omni a fuerza 1.0. El resultado es un modelo de generacion texto-a-imagen y edicion de imagen sin los filtros de contenido habituales del modelo base, distribuido en multiples formatos de cuantizacion para facilitar su ejecucion en hardware de consumo. El repositorio contiene unicamente los pesos del transformer cuantizados; el text encoder, el procesador y el VAE deben tomarse del repositorio base Qwen/Qwen-Image-2.1.

El modelo resuelve el problema de desplegar un generador de imagenes de gran tamano en GPU asequibles: ofrece variantes GGUF desde BF16 (14,23 GB) hasta Q4_0 (4,20 GB), asi como FP8, INT8, NVFP4 y NF4, con workflows especificos para ComfyUI y Diffusers. Incluye ademas LoRAs Turbo de 8 y 4 pasos que reducen el coste de inferencia frente a los 35 pasos con CFG 5.0 estandar, lo que lo hace relevante para pipelines de generacion de imagenes en produccion con requisitos de latencia ajustados.

El modelo base Qwen-Image-2.1 cuenta con aproximadamente 7.115 millones de parametros en el transformer segun los metadatos del Hub, y el repositorio completo ocupa 93,2 GB debido a la multiplicidad de formatos. La licencia es qwen-research, lo que restringe el uso comercial segun los terminos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (transformer) para texto-a-imagen y edicion de imagen, basado en Qwen-Image-2.1 con adaptador LoRA Omni rango 128 fusionado |
| Parametros totales | 7.115.124.736 (transformer) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0), FP8 E4M3, INT8 ConvRot, NVFP4, FP8 torchao, NF4 bitsandbytes, INT8 bitsandbytes, BF16 safetensors |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (other) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer de difusion para generacion y edicion de imagenes derivado de Qwen-Image-2.1. Sobre el modelo base se ha fusionado un adaptador LoRA de rango 128 (Omni) a fuerza 1.0, y el resultado se ha cuantizado en multiples precisiones. El repositorio no incluye el text encoder, el procesador ni el VAE, que deben cargarse desde el repositorio base. Los pesos estan organizados en 297 tensores para los formatos GGUF, FP8 torchao, NF4, INT8 bitsandbytes y BF16, y en 265 tensores para los formatos especificos de ComfyUI (FP8 E4M3, INT8 ConvRot, NVFP4).

El autor publica dos checkpoints de entrenamiento, correspondientes a los pasos 32.000 y 90.000, siendo el de 90.000 el que se distribuye en la mayoria de formatos. No se detalla en la informacion disponible la composicion del dataset de entrenamiento del adaptador, el numero de tokens ni si se emplearon tecnicas de RLHF o DPO. La innovacion principal es la disponibilidad de LoRAs Turbo de 8 pasos (CFG 1.0, aproximadamente 6-7 veces mas rapido que 35 pasos con CFG 5.0) y de 4 pasos (CFG 1.0), que reducen drasticamente el coste de inferencia. El autor tambien ha publicado codigo de evaluacion y un estandar de benchmark en github.com/chatrlabs/omni-eval.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales (text-to-image) con el modelo base Qwen-Image-2.1.
- Edicion de imagenes (image-editing) mediante prompts, segun los tags y workflows del repositorio.
- Generacion sin filtros de contenido (uncensored) gracias a la fusion del adaptador Omni.
- Inferencia acelerada mediante LoRAs Turbo de 8 pasos y 4 pasos con CFG 1.0.
- Compatibilidad con ComfyUI mediante workflows incluidos para 8 pasos Turbo, 35 pasos texto-a-imagen y edicion.
- Compatibilidad con Diffusers en formatos FP8 torchao, NF4 e INT8 bitsandbytes, ademas de BF16.
- Soporte de multiples niveles de cuantizacion para ajustar calidad y consumo de VRAM.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de imagenes en produccion con latencia ajustada: usando el LoRA Turbo de 4 u 8 pasos con CFG 1.0 se reduce el coste por imagen entre 6 y 7 veces respecto a 35 pasos, adecuado para APIs de generacion de imagenes a gran escala.
- Edicion de imagenes asistida por prompt en herramientas creativas: el modelo soporta image-editing, lo que permite modificar imagenes existentes mediante instrucciones textuales en flujos de diseno grafico.
- Despliegue en GPU de consumo: la variante Q4_0 GGUF (4,20 GB) o NF4 (3,67 GB) permite ejecutar el modelo en tarjetas con 8-12 GB de VRAM, democratizando la generacion de imagenes de alta calidad.
- Integracion en ComfyUI para artistas y estudios: los workflows incluidos para 8 pasos Turbo y 35 pasos permiten incorporar el modelo en pipelines visuales sin escribir codigo.
- Generacion de contenido sin restricciones de filtros: el adaptador Omni elimina los filtros de contenido del modelo base, util para investigacion sobre sesgos y seguridad en modelos generativos, o para contenido creativo adulto dentro del marco legal aplicable.
- Prototipado rapido en Diffusers: las variantes FP8 torchao y NF4 bitsandbytes permiten cargar el modelo en scripts Python con cuantizacion en memoria, agilizando experimentos de investigacion.
- Evaluacion comparativa de modelos de difusion: el autor publica un leaderboard y un estandar de benchmark reproducible, util para investigadores que comparan modelos abiertos de texto-a-imagen y edicion.

## Benchmarks y rendimiento

El autor publica un leaderboard (LEADERBOARD.md) y un estandar de benchmark (github.com/chatrlabs/omni-eval) con puntuaciones de General SFW, GEdit-Bench editing e identidad, pero los valores numericos concretos no se incluyen en la informacion proporcionada. No se han publicado resultados numericos detallados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo transformer, sin text encoder ni VAE):
  - BF16: aproximadamente 14,23 GB para el transformer; con text encoder y VAE el total supera los 20 GB.
  - FP8 / INT8: aproximadamente 7,1-7,3 GB para el transformer.
  - GGUF Q8_0: 7,69 GB; Q6_K: 6,00 GB; Q5_K_M: 5,21 GB; Q4_K_M: 4,47 GB; Q4_0: 4,20 GB.
  - NF4: 3,67 GB; NVFP4: 4,20 GB.
- GPU recomendadas: A100 o H100 para BF16 sin cuantizar; RTX 4090 (24 GB) para BF16 o FP8; RTX 4080/4070 Ti (12-16 GB) para FP8 o GGUF Q8_0; RTX 3060/4060 (8-12 GB) para GGUF Q4_K_M o NF4.
- Cabe en GPU de consumo: si, en todas las variantes cuantizadas de 4-8 bits; la variante BF16 requiere al menos 16 GB de VRAM solo para el transformer.
- Opciones de despliegue: ComfyUI (GGUF, FP8 E4M3, INT8 ConvRot, NVFP4), Diffusers (FP8 torchao, NF4, INT8 bitsandbytes, BF16), llama.cpp para los GGUF.
- Latencia y throughput: no disponible; el autor indica que los LoRAs Turbo de 8 pasos son aproximadamente 6-7 veces mas rapidos que 35 pasos con CFG 5.0, pero no se proporcionan valores absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formatos | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-Omni-Quantized | 7.115 M (transformer) | no disponible | GGUF, FP8, INT8, NVFP4, NF4, BF16 | qwen-research | Sin filtros, LoRAs Turbo 4/8 pasos |
| Qwen/Qwen-Image-2.1 (base) | 7.115 M (transformer) | no disponible | safetensors BF16 | qwen-research | Con filtros de contenido, sin LoRA Omni |
| Otros modelos abiertos de texto-a-imagen y edicion | no disponible | no disponible | no disponible | no disponible | El autor mantiene un leaderboard comparativo en LEADERBOARD.md |

No se dispone de datos numericos de benchmarks para establecer una comparativa cuantitativa con alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador Omni elimina los filtros de contenido del modelo base; el contenido generado puede ser inapropiado y su uso debe ajustarse a la legislacion aplicable en cada jurisdiccion.
- La licencia qwen-research restringe el uso comercial; es necesario revisar los terminos del modelo base Qwen/Qwen-Image-2.1 antes de cualquier despliegue productivo.
- El repositorio solo contiene los pesos del transformer; es obligatorio descargar el text encoder, el procesador y el VAE del repositorio base, lo que anade complejidad al despliegue.
- La variante NVFP4 presenta menor calidad segun las notas del autor; la variante INT8 bitsandbytes solo es valida para edicion de imagen, no para generacion texto-a-imagen.
- Riesgo de alucinacion visual y de artefactos en imagenes generadas, inherente a los modelos de difusion; no se han publicado evaluaciones independientes de fidelidad.
- No se dispone de informacion sobre sesgos demograficos, culturales o de otro tipo en los datos de entrenamiento del adaptador.
- El modelo no incluye capacidades de texto, codigo, razonamiento ni tool calling; es exclusivamente generativo de imagenes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validacion por parte de la comunidad.
- La fecha de creacion (2026-12-14) y la ausencia de datos de benchmarks numericos en la informacion disponible impiden verificar el rendimiento real frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LewSeen/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Playground del autor: https://thechatr.ai/playground
- Sitio del autor: https://thechatr.ai
- Codigo de evaluacion y estandar de benchmark: https://github.com/chatrlabs/omni-eval
- Estandar de benchmark: https://github.com/chatrlabs/omni-eval/blob/main/STANDARD.md
- LoRA Turbo 8 pasos: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/blob/main/chatrlabs-omni-turbo-8step-fp32.safetensors
- Leaderboard: LEADERBOARD.md (en el repositorio)
- Metodo de benchmark: BENCHMARK_METHOD.md (en el repositorio)
- Workflows ComfyUI: carpeta ComfyUI_workflows (en el repositorio)
- Sumas de verificacion: SHA256SUMS (en el repositorio)

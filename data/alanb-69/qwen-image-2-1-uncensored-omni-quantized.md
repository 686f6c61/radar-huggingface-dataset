# AlanB-69/Qwen-Image-2.1-Uncensored-Omni-Quantized

## Resumen

Qwen-Image-2.1-Uncensored-Omni-Quantized es un paquete de pesos cuantizados del transformer de un modelo de difusion para generacion y edicion de imagenes, derivado de Qwen/Qwen-Image-2.1. Lo publica el usuario AlanB-69 en Hugging Face, y la model card atribuye el trabajo a ChatR Labs, que indica haber fusionado un adaptador LoRA de rango 128 ("Omni") sobre el modelo base a fuerza 1.0 y haber cuantizado despues los pesos resultantes. El repositorio no contiene el text encoder, el processor ni el VAE: esos componentes deben tomarse del repositorio base.

El interes practico del modelo es que ofrece el mismo transformer en un abanico amplio de formatos y niveles de compresion, desde BF16 safetensors de 14,23 GB hasta NF4 de 3,67 GB, pasando por GGUF (BF16 a Q4_0), FP8, INT8 y NVFP4, con soporte declarado para ComfyUI y Diffusers. Ademas incluye LoRA de aceleracion ("Turbo") de 8 y 4 pasos con CFG 1.0, lo que reduce el coste de inferencia frente a los 35 pasos con CFG 5.0 del flujo estandar.

El modelo base tiene 7.115.124.736 parametros segun los metadatos del Hub y el repositorio ocupa 93,2 GB en total. La licencia declarada es `qwen-research` (etiqueta `license: other`), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (arquitectura exacta no disponible; derivado de Qwen-Image-2.1) |
| Parametros totales | 7.115.124.736 (metadatos del Hub) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image, no de lenguaje) |
| Tipos de cuantizacion | GGUF (BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0), FP8 E4M3, INT8 ConvRot, NVFP4, FP8 (torchao), NF4 (bitsandbytes), INT8 (bitsandbytes), BF16 |
| Idiomas soportados | No disponibles |
| Licencia | `qwen-research` (etiqueta `license: other`) |
| Formato de pesos | safetensors y GGUF |
| Pipeline | text-to-image (con soporte declarado de image editing) |
| Libreria | diffusers |
| Tamano del repo | 93,2 GB |
| Modelo base | Qwen/Qwen-Image-2.1 |
| LoRA incluidos | Turbo 8 pasos y Turbo 4 pasos (FP32, 671 MB el de 4 pasos) |

## Arquitectura y entrenamiento

El repositorio distribuye unicamente los pesos del transformer cuantizados. Segun la model card, el punto de partida es un adaptador "Omni" de rango 128 fusionado sobre Qwen/Qwen-Image-2.1 a fuerza LoRA 1.0; a partir de esa fusion se generan las distintas variantes cuantizadas. El text encoder, el processor y el VAE no se incluyen y deben cargarse desde el repositorio del modelo base.

La model card menciona resultados de evaluacion para los pasos de entrenamiento 32.000 y 90.000, y los ficheros publicados llevan el sufijo `step90000`, lo que sugiere que las builds finales corresponden al checkpoint de 90.000 pasos. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo tecnicas de alineacion como RLHF o DPO. Como innovaciones practicas destacan los LoRA Turbo de 8 pasos y 4 pasos con CFG 1.0, que reducen el numero de pasos de muestreo de 35 a 8 o 4 (la model card cifra la aceleracion del LoRA de 8 pasos en unas 6-7 veces respecto a 35 pasos con CFG 5.0).

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) en una unica pasada de difusion.
- Edicion de imagenes (image editing) segun la model card y las etiquetas del repositorio.
- Ejecucion con dos flujos de muestreo: 35 pasos con CFG 5.0 (calidad de referencia) o 8/4 pasos con CFG 1.0 mediante los LoRA Turbo incluidos.
- Compatibilidad con ComfyUI (workflows publicados para 8 pasos Turbo y 35 pasos) y con Diffusers.
- Variante "uncensored": la model card la etiqueta como tal, sin detallar el procedimiento de entrenamiento ni el alcance de la relajacion de filtros.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de audio; es un modelo de imagen, no de lenguaje.
- Idiomas soportados: no disponibles (el prompt textual depende del text encoder del modelo base).

## Casos de uso

- Generacion de ilustraciones y concept art en local: con la build GGUF Q4_K_M (4,47 GB) o Q5_K_M (5,21 GB) el transformer cabe en GPUs de consumo, y el LoRA Turbo de 8 pasos permite iterar rapidamente sobre prompts sin depender de servicios en la nube.
- Edicion de imagenes en flujos de retoque: la model card declara soporte de image editing; en ComfyUI se puede encadenar el transformer cuantizado con el VAE del modelo base para modificar imagenes existentes manteniendo coherencia de identidad, con puntuaciones de identidad publicadas por el autor.
- Prototipado de pipelines de difusion en Diffusers: las builds FP8 (torchao), NF4 e INT8 (bitsandbytes) se cargan directamente en Diffusers, utiles para investigacion sobre cuantizacion y para comparar calidad frente a BF16 en el mismo codigo.
- Despliegue en estaciones de trabajo con VRAM limitada: la build NF4 de 3,67 GB o la GGUF Q4_0 de 4,20 GB permiten ejecutar el transformer en GPUs de 8-12 GB junto con el text encoder y el VAE del modelo base.
- Evaluacion reproducible de cuantizaciones: el autor publica codigo de evaluacion y un estandar de benchmark en github.com/chatrlabs/omni-eval, lo que permite medir el impacto de cada formato (GGUF, FP8, INT8, NVFP4, NF4) sobre las mismas prompts.
- Generacion por lotes en ComfyUI: los workflows de 8 pasos Turbo con CFG 1.0 reducen el coste por imagen unas 6-7 veces frente a 35 pasos con CFG 5.0, adecuado para producir variaciones masivas de un mismo concepto.
- Investigacion sobre modelos sin censura: la variante "uncensored" puede servir para estudiar el comportamiento de filtros de seguridad en modelos de difusion, siempre dentro de los limites de la licencia `qwen-research`.

## Benchmarks y rendimiento

La model card menciona resultados de benchmark para los pasos 32.000 y 90.000, un leaderboard comparativo con otros modelos abiertos que hacen text-to-image e image editing, y un metodo de benchmark documentado (BENCHMARK_METHOD.md), pero las cifras concretas no estan incluidas en la informacion proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el transformer segun build: BF16 14,23 GB; FP8/INT8 7,12-7,26 GB; GGUF Q8_0 7,69 GB; Q6_K 6,00 GB; Q5_K_M 5,21 GB; Q4_K_M 4,47 GB; Q4_0 4,20 GB; NVFP4 4,20 GB; NF4 3,67 GB. A esto hay que sumar la VRAM del text encoder, el VAE y las activaciones, que no se cuantizan en este repo y deben tomarse del modelo base.
- GPU recomendadas: H100 o A100 para BF16 y lotes grandes; RTX 4090 o L40S para FP8/INT8 y GGUF Q8_0; RTX 3090/4080/4090 para GGUF Q4-Q6; GPUs de 8-12 GB (por ejemplo RTX 3060 12 GB, RTX 4070) para NF4 o Q4_0, con margen ajustado.
- Cabe en GPU de consumo con las builds GGUF Q4/Q5/Q6, NVFP4 y NF4, siempre que el text encoder y el VAE se carguen en el mismo dispositivo o se descarguen a CPU.
- Opciones de despliegue: ComfyUI (GGUF, FP8 E4M3, INT8 ConvRot, NVFP4 y BF16 con workflow especifico) y Diffusers (FP8 torchao, NF4, INT8 bitsandbytes y BF16). No se mencionan vLLM, TGI ni Ollama, que no aplican a un modelo de difusion de este tipo.
- Latencia y throughput: la model card indica que el LoRA Turbo de 8 pasos es unas 6-7 veces mas rapido que 35 pasos con CFG 5.0; no se proporcionan tiempos absolutos ni imagenes por segundo.

## Comparativa con modelos similares

La model card referencia un leaderboard propio frente a otros modelos abiertos que hacen text-to-image e image editing, pero no se incluyen en la informacion disponible los nombres ni las cifras de esos competidores.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-Omni-Quantized | 7.115.124.736 | No aplica (difusion) | Benchmarks no disponibles en la informacion | `qwen-research` | Hugging Face, builds GGUF/safetensors |
| Qwen/Qwen-Image-2.1 (base) | No disponible | No aplica (difusion) | No disponible | No disponible | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia `qwen-research` (etiqueta `license: other`): restringe el uso comercial; es imprescindible revisar el fichero LICENSE antes de cualquier despliegue en produccion.
- El repositorio solo contiene el transformer: sin el text encoder, el processor y el VAE del modelo base no es funcional. Hay que descargar Qwen/Qwen-Image-2.1 y verificar compatibilidad de versiones.
- La variante "uncensored" implica que el modelo puede generar contenido que los filtros del modelo base rechazarian; el autor no documenta el alcance de esa relajacion ni los riesgos asociados. En produccion exige filtros y moderacion propios.
- La build NVFP4 tiene calidad inferior segun la nota del autor, y la build INT8 (bitsandbytes) solo es valida para edicion de imagenes, no para text-to-image.
- Las builds FP8 E4M3, INT8 ConvRot y NVFP4 son exclusivas de ComfyUI; las de torchao y bitsandbytes, exclusivas de Diffusers. Elegir mal el formato impide cargar el modelo.
- Riesgo de alucinacion visual y de artefactos propios de la difusion, especialmente en prompts complejos o con muchas entidades; no hay datos publicados sobre tasas de fallo.
- El modelo no tiene capacidades de lenguaje, tool calling ni agentes; no debe confundirse con un LLM pese al nombre "Qwen".
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado y actualizado el mismo dia (2026-12-17): no hay evidencia comunitaria de estabilidad ni de reproducibilidad independiente.
- No se declaran idiomas soportados; el comportamiento multilingue depende del text encoder del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AlanB-69/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Playground de Chatr AI: https://thechatr.ai/playground
- Sitio de Chatr AI: https://thechatr.ai
- Codigo de evaluacion y estandar de benchmark: https://github.com/chatrlabs/omni-eval
- Estandar de benchmark: https://github.com/chatrlabs/omni-eval/blob/main/STANDARD.md
- LoRA Turbo de 8 pasos: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/blob/main/chatrlabs-omni-turbo-8step-fp32.safetensors

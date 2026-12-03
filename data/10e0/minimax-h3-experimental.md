# 10e0/MiniMax-H3-experimental

## Resumen

MiniMax-H3-experimental es un repositorio publicado por el usuario 10e0 en Hugging Face que contiene un conjunto de pesos cuantizados y LoRAs derivados del modelo MiniMax-H3, orientados a su uso dentro de ComfyUI. No se trata de un modelo base original, sino de una coleccion de artefactos experimentales: variantes cuantizadas del modelo principal (w4a8 y w6a8), un VAE cuantizado en int8 con la tecnica convrot, extracciones de LoRAs (PDMD, DMAD, Singularity) y un refinador. El repositorio ocupa 115,9 GB y fue creado el 3 de diciembre de 2026.

La relevancia de este repositorio es practica: ofrece formatos de cuantizacion que reducen el coste de inferencia de MiniMax-H3 en ComfyUI, junto con un VAE optimizado que acelera la decodificacion aproximadamente 2x. Esta pensado para usuarios que ya trabajan con el ecosistema ComfyUI y quieren ejecutar variantes del modelo con menos requisitos de memoria o mayor velocidad, no para quienes buscan un modelo listo para produccion con documentacion formal.

La informacion disponible es muy limitada: la model card es una coleccion de notas tecnicas breves, sin especificaciones formales de arquitectura, parametros, contexto o licencia. Todo lo que sigue se basa estrictamente en esas notas y en los metadatos del repositorio, indicando explicitamente cuando un dato no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de MiniMax-H3; detalles no especificados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | w4a8 (pesos 4-bit, activaciones int8-convrot); w6a8 (pesos 6-bit, activaciones int8-convrot, en desarrollo); int8-convrot para VAE |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base MiniMax-H3 en la documentacion proporcionada. El repositorio contiene artefactos derivados: una variante podada y cuantizada en w6a8 (`minimax_h3_ref2va_pruned_w6a8_g32.safetensor`), un VAE ligero podado cuantizado en int8-convrot, y varias LoRAs convertidas y reducidas de rango a partir de fuentes externas (PDMD 2NFE y 4NFE, DMAD, y una extraccion de Singularity v2 con rango 351 en bf16).

La innovacion tecnica destacable es el uso de activaciones int8-convrot, que segun el autor acelera la decodificacion del VAE aproximadamente 2x con ComfyUI 0.36.0, y alrededor de 1,3x en la variante de VAE ligero podado. Tambien se menciona un VAE alternativo (MT VAE) de potencial mayor calidad, algo mas borroso pero mas limpio. No hay datos sobre tokens de entrenamiento, composicion del dataset ni procesos de RLHF o DPO.

## Capacidades

- Ejecucion de variantes cuantizadas de MiniMax-H3 dentro de ComfyUI (requiere ComfyUI 0.31.0 para w4a8).
- Decodificacion de VAE acelerada mediante cuantizacion int8-convrot (ComfyUI 0.36.0 para maximo beneficio).
- Aplicacion de LoRAs de aceleracion por pasos (PDMD 2NFE y 4NFE) para reducir el numero de evaluaciones de funcion.
- Uso de LoRA DMAD y extraccion de Singularity para modificaciones de estilo o comportamiento.
- Refinador independiente (`minimax_h3_open_regenerate_2k_refiner`) sin los componentes LMS ni lightx2v turbo.
- Capacidades multimodales o de generacion especificas: no disponibles en la documentacion.

## Casos de uso

- Inferencia de MiniMax-H3 en equipos con VRAM limitada: la variante w4a8 reduce los pesos a 4 bits, permitiendo cargar el modelo en GPUs donde la version completa no cabria.
- Aceleracion de pipelines de generacion en ComfyUI: el VAE int8-convrot reduce a la mitad el tiempo de decodificacion, util en flujos iterativos de prueba y error.
- Generacion rapida con pocas evaluaciones: las LoRAs PDMD 2NFE y 4NFE permiten obtener resultados con 2 o 4 pasos, adecuadas para prototipado visual.
- Experimentacion con estilos: la LoRA Singularity v2 (rango 351) permite aplicar ajustes de estilo sobre el modelo base, aunque solo captura un 40-50% del finetune completo.
- Refinado de resultados: el refinador `open_regenerate_2k_refiner` se puede aplicar como etapa posterior para mejorar la calidad de las salidas.
- Pruebas de calidad de VAE: el MT VAE permite comparar alternativas de decodificacion (mas limpio pero mas borroso) frente al VAE ligero cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es cualitativo y relativo: el VAE int8-convrot acelera la decodificacion aproximadamente 2x, y la variante ligera podada aproximadamente 1,3x.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 115,9 GB, pero incluye multiples artefactos; el peso individual de cada safetensors no se detalla.
- GPU recomendadas: no disponibles. La cuantizacion w4a8 sugiere orientacion a GPUs con VRAM moderada, pero no se especifican modelos.
- Compatibilidad con GPU de consumo: probable para las variantes cuantizadas, pero sin confirmacion en la documentacion.
- Despliegue: ComfyUI 0.31.0 (minimo para w4a8) y ComfyUI 0.36.0 (para maximo beneficio del VAE int8-convrot). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo se indica la mejora relativa del VAE (2x y 1,3x); no hay valores absolutos.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos que permitan establecer una comparacion con alternativas de la misma categoria.

## Limitaciones y advertencias

- Repositorio experimental: el propio autor califica la LoRA de referencia como "completamente experimental" y desconoce si tiene caso de uso.
- La variante w6a8 esta marcada como trabajo en curso.
- La extraccion de la LoRA Singularity solo captura aproximadamente un 40-50% del finetune completo, incluso con rango 351.
- Dependencia estricta de versiones de ComfyUI (0.31.0 y 0.36.0); versiones distintas pueden no funcionar o perder las mejoras de velocidad.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- Idiomas y sesgos: no disponibles.
- Riesgo de alucinacion: no evaluado en la documentacion.
- Los artefactos derivan de terceros (pdmd2026, ZhengmingYu, WarmBloodAban, lovartai, stdstu123); las condiciones de esas fuentes pueden aplicar adicionalmente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/10e0/MiniMax-H3-experimental
- Pull request comfy-kitchen: https://github.com/Comfy-Org/comfy-kitchen/pull/191
- VAE ligero de origen: https://huggingface.co/stdstu123/LynnReal-Onmi-light-vae
- LoRA PDMD 2NFE: https://huggingface.co/pdmd2026/pdmd_2NFE_lora
- LoRA PDMD 4NFE: https://huggingface.co/pdmd2026/pdmd_4NFE_lora
- LoRA DMAD: https://huggingface.co/ZhengmingYu/DMAD
- Fuente de la extraccion Singularity: https://huggingface.co/WarmBloodAban/Minimax-h3_Singularity/blob/main/Minimax-h3_Singularity_ref2va_v2_int8.safetensors
- MT VAE: https://huggingface.co/lovartai/H3-VAE-MT

# Kijai/MiniMax-H3-experimental

## Resumen

MiniMax-H3-experimental es un repositorio de pesos cuantizados y adaptadores LoRA para el modelo MiniMax-H3, publicado por el usuario Kijai en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una colección de artefactos derivados (cuantizaciones w4a8 y w6a8, VAE cuantizados en int8-convrot, LoRAs de destilación de pocos pasos como PDMD y DMAD, y extracciones LoRA de finetunes comunitarios) orientados a su ejecución en ComfyUI. El repositorio acumula 722 likes pese a no tener descargas registradas en el momento de la consulta, lo que sugiere un uso intensivo en circuitos de generación multimedia más que un consumo de pesos en crudo.

La relevancia del artefacto reside en la ingeniería de despliegue: reduce el coste de inferencia mediante cuantización de pesos a 4 y 6 bits con activaciones int8-convrot, y acelera el decodificado del VAE aproximadamente 2x con la variante int8_convrot. El tamaño del repositorio, 129,7 GB, refleja que contiene múltiples variantes de pesos y no un único checkpoint.

La información pública disponible es escasa en cuanto a arquitectura, parámetros y contexto: la model card se limita a describir formatos de cuantización, dependencias de versión de ComfyUI y el origen de cada LoRA. Cualquier dato no cubierto por esa card se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repo contiene cuantizaciones y LoRAs de MiniMax-H3; la card no describe la arquitectura del modelo base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | w4a8 (pesos 4 bits, activaciones int8-convrot), w6a8 (pesos 6 bits, activaciones int8-convrot, en desarrollo), VAE int8-convrot, bf16 en LoRAs |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura del modelo base MiniMax-H3 ni sus datos de entrenamiento. Lo que sí describe es la naturaleza de los artefactos alojados: cuantizaciones de pesos en formato w4a8 (4 bits con activaciones int8-convrot) y w6a8 (6 bits, marcado como work in progress), junto con VAE cuantizados. El esquema int8-convrot aplica rotación de canales sobre activaciones int8, lo que según la card duplica la velocidad de decodificado del VAE y, en la variante light VAE podada, la mejora en torno a 1,3x.

El repositorio incluye además LoRAs de destilación para reducir el número de pasos de inferencia (PDMD 2NFE y 4NFE, convertidas y con rango reducido; DMAD), una extracción LoRA del finetune comunitario Singularity v2 con rango 351 en bf16, y una LoRA "ref" definida como la diferencia entre los modos fl2va y ref2va, descrita por el autor como completamente experimental y de utilidad incierta. También se incluye un refinador open_regenerate_2k (solo la parte refiner, sin LMS ni lightx2v turbo) y un VAE alternativo denominado MT, procedente de lovartai/H3-VAE-MT, que el autor describe como potencialmente de mayor calidad aunque algo más borroso. No hay información sobre tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO.

## Capacidades

- Ejecución de MiniMax-H3 en ComfyUI mediante pesos cuantizados w4a8, con requisito de ComfyUI 0.31.0 o superior.
- Decodificado de VAE acelerado con la variante int8_convrot, que requiere ComfyUI 0.36.0 para aprovechar al máximo la mejora de velocidad (~2x).
- Generación con pocos pasos de muestreo gracias a las LoRAs de destilación PDMD (2NFE y 4NFE) y DMAD.
- Variante de VAE light podado en int8-convrot, con ~1,3x de aceleración en decodificado.
- Extracción LoRA de finetunes comunitarios (Singularity v2, rango 351 en bf16), que según el autor captura aproximadamente el 40-50% de un finetune completo.
- Flujos experimentales fl2va y ref2va, con una LoRA "ref" que codifica la diferencia entre ambos.
- Refinador open_regenerate_2k para etapas de post-procesado de imagen.
- No se documentan en la card capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni soporte multilingüe del modelo base.

## Casos de uso

- Despliegue de MiniMax-H3 en ComfyUI con VRAM reducida: los pesos w4a8 permiten cargar el modelo en GPUs donde un checkpoint en bf16 no cabría, manteniendo activaciones int8-convrot para limitar la pérdida de calidad.
- Aceleración de pipelines de vídeo o imagen: el VAE int8_convrot reduce a la mitad el tiempo de decodificado, lo que se traduce directamente en menor latencia por frame en flujos de generación por lotes.
- Generación rápida con destilación: las LoRAs PDMD 2NFE y 4NFE permiten muestrear en dos o cuatro pasos, adecuadas para previsualizaciones interactivas o entornos de baja latencia.
- Ajuste fino ligero sobre el modelo base: la extracción LoRA Singularity v2 en bf16 rango 351 puede aplicarse como adaptador para aproximar el comportamiento de un finetune comunitario sin cargar el checkpoint completo.
- Experimentación con VAE alternativos: el VAE MT de lovartai permite comparar calidad y nitidez frente al VAE estándar en el mismo pipeline, útil para calibrar compromisos entre suavidad y detalle.
- Refinado de salidas a 2K: el refinador open_regenerate_2k se integra como etapa posterior para mejorar resolución en flujos de imagen.
- Investigación sobre cuantización: el par w4a8/w6a8 sirve como banco de pruebas para medir el impacto de pesos de 4 y 6 bits con activaciones int8 en modelos multimedia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta métricas relativas de velocidad: ~2x en decodificado VAE con int8_convrot (ComfyUI 0.36.0) y ~1,3x con el light VAE podado en int8-convrot.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 129,7 GB, pero ese tamaño agrega todas las variantes; cada archivo individual debe consultarse en el repo.
- GPU recomendadas: no disponibles. La card no especifica modelos de GPU compatibles.
- Compatibilidad con GPU de consumo: no confirmada. La cuantización w4a8 está pensada para reducir huella, pero sin datos de parámetros totales no puede afirmarse que quepa en una RTX 4090 u otras GPU de consumo.
- Despliegue: ComfyUI 0.31.0 o superior para w4a8; ComfyUI 0.36.0 o superior para aprovechar la aceleración completa del VAE int8_convrot. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo se documentan aceleraciones relativas (2x en VAE, 1,3x en light VAE); no hay valores absolutos.

## Comparativa con modelos similares

No disponible. La información proporcionada no identifica modelos comparables de la misma categoría ni ofrece parámetros, contexto o benchmarks del modelo base que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Repositorio experimental: el propio autor califica la LoRA "ref" como completamente experimental y de caso de uso desconocido; w6a8 está marcado como work in progress.
- Licencia no disponible: no puede confirmarse el uso comercial de los pesos ni de los LoRAs derivados; es imprescindible verificar la licencia del modelo base MiniMax-H3 antes de producción.
- Dependencia estricta de versiones de ComfyUI: usar versiones anteriores a 0.31.0 o 0.36.0 puede provocar fallos o perder las mejoras de velocidad anunciadas.
- Fidelidad limitada de las extracciones LoRA: según el autor, la extracción de Singularity v2 captura solo aproximadamente el 40-50% del finetune completo.
- Sin datos de sesgos, alucinación ni cobertura idiomática: la card no documenta evaluación de sesgos, tasas de alucinación ni idiomas soportados.
- Trazabilidad de terceros: varios artefactos derivan de repositorios externos (pdmd2026, ZhengmingYu, WarmBloodAban, lovartai, stdstu123), por lo que las condiciones de uso pueden variar entre archivos.
- Ausencia de benchmarks: no hay evidencia publicada de calidad comparada frente al modelo sin cuantizar, por lo que la pérdida por cuantización w4a8 no está cuantificada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kijai/MiniMax-H3-experimental
- Pull request de comfy-kitchen: https://github.com/Comfy-Org/comfy-kitchen/pull/191
- VAE light de origen: https://huggingface.co/stdstu123/LynnReal-Onmi-light-vae
- LoRA PDMD 2NFE: https://huggingface.co/pdmd2026/pdmd_2NFE_lora
- LoRA PDMD 4NFE: https://huggingface.co/pdmd2026/pdmd_4NFE_lora
- LoRA DMAD: https://huggingface.co/ZhengmingYu/DMAD
- Finetune Singularity: https://huggingface.co/WarmBloodAban/Minimax-h3_Singularity/blob/main/Minimax-h3_Singularity_ref2va_v2_int8.safetensors
- VAE MT: https://huggingface.co/lovartai/H3-VAE-MT

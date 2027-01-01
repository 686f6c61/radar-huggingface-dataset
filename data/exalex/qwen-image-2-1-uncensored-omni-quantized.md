# exalex/Qwen-Image-2.1-Uncensored-Omni-Quantized

## Resumen

El repositorio `exalex/Qwen-Image-2.1-Uncensored-Omni-Quantized` es una reedición de los builds cuantizados de ChatR Labs sobre el modelo de difusión Qwen-Image-2.1, orientados a generación de imágenes a partir de texto y edición de imágenes. Se trata de un adapter LoRA de rango 128 (nombrado "Omni") fusionado en el modelo base Qwen/Qwen-Image-2.1 con fuerza 1.0 y posteriormente cuantizado, con el objetivo declarado de eliminar los rechazos del modelo original ("uncensored"). El repositorio solo incluye los pesos del transformer cuantizados; el codificador de texto, el procesador y el VAE deben tomarse del repositorio base.

El paquete de cuantización es amplio: GGUF desde BF16 hasta Q4_0, FP8, INT8 ConvRot y NVFP4 para ComfyUI, y FP8 (torchao), NF4 e INT8 (bitsandbytes) para Diffusers. Incluye además una versión BF16 en Diffusers, LoRAs Turbo de 4 y 8 pasos con CFG 1.0, y flujos de trabajo de ComfyUI. La versión actual es Omni v0.2 (20 de diciembre de 2026), con mejoras en anatomía y adherencia a las palabras clave del prompt.

Su relevancia radica en que comprime un modelo de imagen de gran tamaño (repositorio de 187 GB) a formatos ejecutables en GPU de consumo y entornos de despliegue como ComfyUI o Diffusers, manteniendo tanto generación como edición, y añade aceleración mediante LoRA Turbo de pocos pasos. La licencia es `qwen-research` (etiqueta `other`), lo que condiciona su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (text-to-image e image editing) con transformer cuantizado; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | No disponible (el recuento de parametros del repositorio no esta verificado; no se infiere) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (BF16 a Q4_0), FP8, INT8 ConvRot, NVFP4, FP8 (torchao), NF4, INT8 (bitsandbytes) |
| Idiomas soportados | No disponible |
| Licencia | other / qwen-research |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

Se trata de un modelo de difusión Qwen-Image-2.1 con un adapter LoRA de rango 128, llamado "Omni", que se fusiona en el modelo base a fuerza 1.0. El resultado se cuantiza a múltiples formatos (GGUF, FP8, INT8, NF4, NVFP4), produciendo builds separados para ComfyUI y Diffusers. El repositorio no distribuye el codificador de texto, el procesador ni el VAE, que provienen del modelo base.

El autor publica resultados de entrenamiento para los pasos 32.000 y 90.000, y una versión v0.2 que se centra en una anatomía más natural y mayor adherencia a las palabras clave del prompt. La serie "uncensored" indica ablación de rechazos. Los detalles sobre composición del dataset, número de tokens y método de alineación (RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de imágenes a partir de texto (pipeline text-to-image).
- Edición de imágenes.
- Cuantización y despliegue multiplataforma: Diffusers (FP8/NF4/INT8) y ComfyUI (GGUF/FP8/INT8 ConvRot/NVFP4).
- Aceleración mediante LoRAs Turbo: generación en 8 pasos y en 4 pasos con CFG 1.0, frente a 35 pasos con CFG 5.0.
- Versión BF16 disponible para Diffusers y flujo de ComfyUI.
- Modo "uncensored" (rechazos ablacionados).

## Casos de uso

- Generacion de imagenes a partir de texto en produccion: el modelo cubre el flujo text-to-image del pipeline de difusion; con las cuantizaciones GGUF/FP8 puede ejecutarse en ComfyUI o Diffusers segun el hardware disponible.
- Edicion y retoque de imagenes: las builds soportan image editing, utiles para flujos de postprocesado donde se necesita modificar una imagen existente a partir de una instruccion.
- Prototipado rapido en bufete de investigacion: las builds FP8/NF4/INT8 para Diffusers permiten iterar en GPU unica sin requerir el modelo BF16 completo.
- Despliegue en ComfyUI: los builds GGUF (desde BF16 hasta Q4_0), FP8, INT8 ConvRot y NVFP4, junto con los workflows proporcionados, facilitan la integracion en pipelines visuales existentes.
- Generacion acelerada en entornos con presupuesto de latencia: los LoRA Turbo de 8 y 4 pasos con CFG 1.0 reducen el numero de pasos frente a los 35 estándar con CFG 5.0.
- Investigacion sobre modelos sin filtros conversacionales: el paquete se etiqueta como "uncensored", orientado a escenarios de investigacion querequieren menor tasa de rechazo.
- Evaluacion reproducible: el autor publica codigo y estándar de benchmark en `github.com/chatrlabs/omni-eval`, aplicable a prompts propios.

## Benchmarks y rendimiento

El autor indica que ha publicado resultados de benchmark para los pasos de entrenamiento 32.000 y 90.000, una tabla comparativa (LEADERBOARD.md) frente a otros modelos abiertos que hacen text-to-image y edición, y la metodología (BENCHMARK_METHOD.md). Sin embargo, en la información proporcionada no se incluyen los valores numéricos de esas tablas. Por tanto:

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificable; el repo pesa 187,0 GB (incluye múltiples cuantizaciones y builds). No se infiere el tamaño por build del recuento de parámetros no verificado.
- GPU recomendadas: no especificadas en la información. Las builds Q4_0/GGUF y NF4/INT8 apuntan a GPU de consumo, pero no hay datos concretos.
- ¿Cabe en GPU de consumo?: probablemente para las cuantizaciones más agresivas (GGUF Q4_0, NF4, INT8), pero no se confirma en la información disponible.
- Despliegue: Diffusers (FP8 torchao, NF4, INT8 bitsandbytes), ComfyUI (GGUF, FP8, INT8 ConvRot, NVFP4) y workflows incluidos.
- Latencia y throughput: no disponibles; los Turbo LoRA de 8/4 pasos frente a 35 pasos son la única referencia cualitativa.

## Comparativa con modelos similares

No se dispone de datos comparativos verificables en la información proporcionada. El autor publica una tabla comparativa en LEADERBOARD.md, pero sus cifras no están incluidas aquí. No se listan alternativas con parámetros, contexto, rendimiento ni licencia en la información disponible.

## Limitaciones y advertencias

- Licencia `qwen-research` (etiqueta `other`): fuertemente restrictiva para uso comercial; es necesario revisar el archivo LICENSE del modelo base Qwen/Qwen-Image-2.1 y del repositorio.
- El repositorio solo contiene los pesos del transformer cuantizados: el codificador de texto, el procesador y el VAE deben obtenerse del repositorio base.
- No se puede inferir el tamaño ni el requisito de VRAM a partir del recuento de parámetros del repositorio.
- La etiqueta "uncensored" y la ablación de rechazos implican menor moderación en los contenidos generados; requiere controles en producción.
- La versión v0.1 permanece en la raíz del repositorio y v0.2 en una carpeta separada; se debe elegir explícitamente la build.
- No hay información sobre sesgos, idiomas soportados ni límites de contexto.
- Las cuantizaciones INT4/NVFP4/INT8 pueden degradar calidad frente a BF16; el grado de degradación no está documentado en la información disponible.
- No hay datos verificables de latencia ni de throughput.
- El repositorio no presenta descargas ni likes en el momento de la consulta; el mantenimiento y soporte comunitario no están contrastados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exalex/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Repositorio original referenciado por la model card: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized
- LoRA compañera: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1
- LoRA Turbo 8 pasos: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/blob/main/chatrlabs-omni-turbo-8step-fp32.safetensors
- Código de evaluación y estándar de benchmark: https://github.com/chatrlabs/omni-eval
- Playground: https://thechatr.ai/playground
- Chatr AI: https://thechatr.ai
- Qwen4-35B-A3B Uncensored GGUF: https://huggingface.co/chatrlabs/Qwen4-35B-A3B-Uncensored-GGUF
- Muse-Glimmer-1.5-30B Uncensored GGUF: https://huggingface.co/chatrlabs/Muse-Glimmer-1.5-30B-Uncensored-GGUF

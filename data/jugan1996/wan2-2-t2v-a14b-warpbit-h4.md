# Jugan1996/Wan2.2-T2V-A14B-WarpBit-H4

## Resumen

Wan2.2-T2V-A14B-WarpBit-H4 es una versión cuantizada del modelo de generación de vídeo texto-a-vídeo Wan2.2-T2V-A14B, publicada por el usuario Jugan1996. El modelo original emplea una arquitectura de mezcla de expertos (MoE) con dos expertos de aproximadamente 14B parámetros cada uno, lo que da un total de unos 27B parámetros. Esta variante aplica la técnica de cuantización WarpBit en formato H4 (4,125 bits), reduciendo el peso de 53,2 GiB en BF16 a 14,38 GiB totales (7,26 GiB por experto).

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un modelo de generación de vídeo de gran tamaño en hardware de consumo. El autor reporta una prueba en vivo sobre una RTX 3060 de 12 GB con un pico de VRAM de 9,55 GiB, sin offload de bloques a CPU y con una similitud coseno de 0,99990 respecto a la versión BF16. El repositorio, sin embargo, no contiene pesos (tamaño de 0,0 GB) y no registra descargas ni interacciones en el momento de la consulta.

La licencia de los pesos es Apache-2.0, mientras que el runtime WarpBit y sus kernels CUDA se distribuyen bajo AGPL-3.0 con opción de licencia comercial dual. El modelo está orientado a la generación de vídeo a partir de texto y su integración se plantea tanto vía Diffusers como mediante ComfyUI en Windows sin compilación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con mezcla de expertos (MoE) dual |
| Parametros totales | ~27B (dos expertos de ~14B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | WarpBit-H4 (4,125 bits); referencia BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos); AGPL-3.0 + comercial dual (runtime WarpBit) |
| Formato de pesos | no disponible (repo sin pesos, 0,0 GB) |

## Arquitectura y entrenamiento

El modelo base Wan2.2-T2V-A14B emplea una arquitectura de Diffusion Transformer (DiT) con un esquema de mezcla de expertos dual: dos transformadores de difusión de aproximadamente 14B parámetros cada uno que se combinan para un total de unos 27B. La variante publicada aquí no reentrena el modelo, sino que aplica cuantización post-entrenamiento mediante WarpBit en formato H4, que codifica los pesos a 4,125 bits por parámetro.

Según la model card, la cuantización preserva la fidelidad del modelo original con una similitud coseno de 0,99990 frente a la versión BF16, y reduce el peso total de 53,2 GiB a 14,38 GiB. No se dispone de información sobre el dataset de entrenamiento del modelo original, el número de tokens utilizados ni si hubo etapas de RLHF o DPO. La innovación técnica destacable es el propio esquema de cuantización WarpBit y su runtime asociado, que permite la inferencia sin offload por bloques en GPUs de consumo.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) mediante difusión.
- Inferencia en hardware de consumo: el autor reporta ejecución en una RTX 3060 de 12 GB con 9,55 GiB de pico de VRAM.
- Compatibilidad con Diffusers mediante el runtime WarpBit.
- Integración con ComfyUI en Windows sin compilación (zero-compile).
- Cuantización de alta fidelidad: similitud coseno de 0,99990 respecto a BF16.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni multilingüismo.

## Casos de uso

- Generación de clips de vídeo para prototipado creativo: el modelo permite producir vídeo a partir de prompts de texto en una estación de trabajo con GPU de consumo, lo que facilita iteraciones rápidas sin depender de clústeres.
- Pruebas de concepto en equipos con RTX 3060 o similar: al caber en 12 GB de VRAM con 9,55 GiB de pico, permite validar pipelines de text-to-video en hardware asequible antes de escalar a GPUs de datacenter.
- Integración en flujos de ComfyUI: la compatibilidad zero-compile en Windows permite incorporar el modelo a grafos de nodos existentes para generación de vídeo por lotes.
- Investigación en cuantización: sirve como referencia para estudiar el impacto de WarpBit-H4 en la calidad de salida de modelos DiT MoE, comparando con la versión BF16.
- Generación de material audiovisual de bajo coste: útil para crear clips demostrativos o contenido preliminar en entornos donde no se dispone de A100/H100.
- Evaluación de despliegue en producción: permite medir latencia y consumo de VRAM reales en GPUs de consumo antes de decidir una infraestructura definitiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de cuantización: reducción de 53,2 GiB BF16 a 14,38 GiB totales (7,26 GiB por experto), pico de VRAM de 9,55 GiB en RTX 3060 12 GB y similitud coseno de 0,99990 frente a BF16.

## Requisitos de hardware

- VRAM estimada: 9,55 GiB de pico reportados por el autor en formato WarpBit-H4; el peso total cuantizado es de 14,38 GiB, por lo que se requiere gestión de memoria adicional o mayor VRAM según el pipeline.
- GPU recomendadas: RTX 3060 12 GB (verificada por el autor); se desconoce el comportamiento en A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, según la prueba reportada en RTX 3060 12 GB sin offload por bloques.
- Opciones de despliegue: runtime WarpBit (repositorio Lishu-Technologies/WarpBit) con Diffusers; ComfyUI en Windows sin compilación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Wan2.2-T2V-A14B-WarpBit-H4 | ~27B (MoE dual) | no disponible | Apache-2.0 (pesos) | Repo sin pesos (0,0 GB) |
| Wan2.2-T2V-A14B (BF16 original) | ~27B (MoE dual) | no disponible | no disponible | no disponible |
| Alternativas de text-to-video de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre esta variante y el modelo original ni con otras alternativas de generación de vídeo.

## Limitaciones y advertencias

- El repositorio no contiene pesos (tamaño de 0,0 GB), por lo que no es posible descargar ni ejecutar el modelo directamente desde Hugging Face en el momento de la consulta.
- No se han publicado descargas ni interacciones, lo que impide validar la reproducibilidad de las métricas reportadas por el autor.
- La cuantización a 4,125 bits puede introducir degradaciones no capturadas por la similitud coseno, especialmente en detalles temporales o de movimiento.
- El runtime WarpBit y sus kernels CUDA están bajo AGPL-3.0, lo que impone obligaciones de copyleft para uso en red; el uso comercial requiere licencia dual.
- No se documentan sesgos, riesgos de alucinación visual ni limitaciones idiomáticas del modelo original.
- No hay información sobre el dataset de entrenamiento, por lo que no se pueden evaluar sesgos de contenido.
- La licencia Apache-2.0 de los pesos no cubre el runtime necesario para ejecutarlos, lo que puede condicionar el despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Wan2.2-T2V-A14B-WarpBit-H4
- Runtime WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Contacto comercial WarpBit Vault: founder@lishudijun.com

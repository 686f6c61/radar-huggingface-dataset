# Jugan1996/HunyuanVideo-13B-WarpBit-H4

## Resumen

HunyuanVideo-13B-WarpBit-H4 es una cuantizacion del modelo de generacion de video HunyuanVideo-13B de Tencent, publicada por el usuario Jugan1996. Se trata de una version comprimida del transformer MMDiT (Multi-Modal Diffusion Transformer) de 13.000 millones de parametros que emplea la tecnica WarpBit-H4, un esquema de cuantizacion de aproximadamente 4,125 bits por peso desarrollado por Lishu-Technologies. El objetivo es reducir los requisitos de memoria del modelo original para hacerlo ejecutable en hardware de consumo.

La relevancia de esta ficha radica en la demostracion tecnica que acompania al modelo: el autor afirma haber ejecutado los 60 bloques del MMDiT en una unica GPU RTX 3060 de 12 GB de VRAM, reduciendo los pesos de 25,64 GiB en BF16 a 6,71 GiB y alcanzando un pico de 8,90 GiB de VRAM, sin offload a CPU. Esto supone pasar de un modelo que tradicionalmente requiere GPUs de centro de datos (A100/H100) a uno ejecutable en hardware de gama media.

El repositorio tiene un tamano de 0,0 GB y cero descargas en el momento de la consulta, lo que sugiere que los pesos podrian no estar completamente subidos o que la publicacion es muy reciente. La licencia de los pesos es Apache-2.0, pero el runtime WarpBit y sus kernels CUDA estan bajo AGPL-3.0 con licencia comercial dual, un detalle critico para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MMDiT (Multi-Modal Diffusion Transformer) para generacion de video |
| Parametros totales | 13.000 millones (modelo base HunyuanVideo-13B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | WarpBit-H4 (aproximadamente 4,125 bits por peso) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos); runtime WarpBit bajo AGPL-3.0 + comercial dual |
| Formato de pesos | no disponible (repo de 0,0 GB; el quickstart referencia un directorio `transformer`) |

## Arquitectura y entrenamiento

El modelo base HunyuanVideo-13B emplea una arquitectura MMDiT, un transformer de difusion que procesa conjuntamente las modalidades de texto y video. La cuantizacion WarpBit-H4 comprime los pesos del transformer a aproximadamente 4,125 bits por parametro, reduciendo el modelo de 25,64 GiB en BF16 a 6,71 GiB. Segun la model card, los 60 bloques del MMDiT se mantienen libres de valores NaN tras la cuantizacion, lo que indica que el proceso de compresion preserva la estabilidad numerica del modelo.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens utilizados ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card se centra exclusivamente en el proceso de cuantizacion y no en el entrenamiento original. La innovacion tecnica destacable es el esquema WarpBit-H4, que permite inferencia en 12 GB de VRAM sin offload a CPU, y la integracion con Diffusers y con pesos compatibles con ComfyUI en Windows sin necesidad de compilacion.

## Capacidades

- Generacion de video a partir de descripciones textuales, heredada del modelo base HunyuanVideo-13B.
- Ejecucion de los 60 bloques MMDiT en una unica GPU de 12 GB sin offload a CPU.
- Integracion con la libreria Diffusers mediante el runtime WarpBit.
- Compatibilidad con ComfyUI en Windows mediante pesos precompilados (zero-compile).
- Cuantizacion de aproximadamente 4,125 bits por peso con estabilidad numerica verificada (sin NaN en los 60 bloques).
- No se documentan capacidades de tool calling, agentes, vision adicional, audio ni modo thinking.

## Casos de uso

- Generacion de video en estaciones de trabajo con GPU de consumo: un desarrollador con una RTX 3060 de 12 GB puede generar clips de video sin depender de servicios en la nube, gracias a los 8,90 GiB de pico de VRAM y los 3,1 GiB de margen libre.
- Prototipado rapido de pipelines de video generativo: la integracion con Diffusers permite iterar sobre prompts y parametros de muestreo en local antes de escalar a produccion.
- Flujos de trabajo en ComfyUI: los pesos precompilados para Windows permiten a artistas y disenadores usar el modelo en nodos de ComfyUI sin configurar toolchains de compilacion CUDA.
- Investigacion sobre cuantizacion de modelos de difusion: el repositorio sirve como referencia para estudiar el impacto de WarpBit-H4 en la calidad de generacion de video y la estabilidad numerica del MMDiT.
- Educacion y demostraciones: permite mostrar generacion de video con un modelo de 13B en hardware asequible, util en cursos y talleres.
- Evaluacion comparativa de tecnicas de compresion: investigadores pueden contrastar WarpBit-H4 frente a otros esquemas (GPTQ, AWQ, bitsandbytes) en la misma tarea de generacion de video.
- Despliegue en entornos con restricciones de VRAM: estudios pequenos o laboratorios sin acceso a A100/H100 pueden ejecutar el modelo en una sola GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta metricas de memoria y estabilidad:

| Metrica | Valor |
|---|---|
| Pesos en BF16 (referencia) | 25,64 GiB |
| Pesos cuantizados WarpBit-H4 | 6,71 GiB |
| Pico de VRAM en RTX 3060 12 GB | 8,90 GiB |
| VRAM libre en pico | 3,1 GiB |
| Bloques MMDiT verificados sin NaN | 60 de 60 |

## Requisitos de hardware

- VRAM estimada para inferencia: 8,90 GiB de pico con WarpBit-H4 (verificado en RTX 3060 12 GB).
- GPU recomendadas: RTX 3060 12 GB como minimo verificado; se espera compatibilidad con GPUs de 12 GB o mas (RTX 4070 Ti, RTX 4080, RTX 4090, A100, H100).
- Cabe en GPU consumer: si, al menos en RTX 3060 de 12 GB sin offload a CPU.
- Opciones de despliegue: runtime WarpBit (repositorio Lishu-Technologies/WarpBit), Diffusers mediante el script `run_hunyuan13b_12gb.py`, y pesos compatibles con ComfyUI en Windows.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM tipica | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HunyuanVideo-13B-WarpBit-H4 | 13B (cuantizado a ~4,125 bits) | no disponible | 8,90 GiB pico (RTX 3060 12 GB) | Apache-2.0 (pesos) + AGPL-3.0 (runtime) | Hugging Face (repo 0,0 GB) |
| HunyuanVideo-13B (original) | 13B | no disponible | Requiere GPU de centro de datos (A100/H100) | no disponible en esta ficha | Hugging Face (Tencent) |
| Otros modelos de video abiertos (p. ej. CogVideoX, Mochi) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoria no puede completarse con datos verificados en la informacion proporcionada; se indica "no disponible" para los modelos alternativos.

## Limitaciones y advertencias

- El repositorio tiene un tamano de 0,0 GB y cero descargas, lo que sugiere que los pesos podrian no estar subidos o que la publicacion es incompleta; verificar antes de usar.
- La licencia de los pesos es Apache-2.0, pero el runtime WarpBit y sus kernels CUDA estan bajo AGPL-3.0, lo que impone obligaciones de copyleft sobre el software que los integre; existe licencia comercial dual para uso empresarial.
- El modelo base HunyuanVideo-13B puede heredar sesgos de sus datos de entrenamiento; no se documentan en la model card.
- Riesgo de alucinacion y artefactos visuales inherente a los modelos de difusion de video; no se aportan evaluaciones cualitativas.
- No se dispone de informacion sobre idiomas soportados ni sobre el comportamiento del modelo en prompts no ingleses.
- La cuantizacion a ~4,125 bits puede degradar la calidad de generacion frente al modelo en BF16; no se aportan comparativas de calidad.
- La verificacion de memoria se limita a una unica configuracion (RTX 3060 12 GB); el rendimiento en otras GPUs no esta documentado.
- No se documentan latencia, throughput ni numero de pasos de muestreo necesarios.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/HunyuanVideo-13B-WarpBit-H4
- Repositorio WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Contacto comercial WarpBit: founder@lishudijun.com
- Modelo base HunyuanVideo-13B (Tencent): no disponible en la informacion proporcionada
- Paper o blog de WarpBit: no disponible en la informacion proporcionada

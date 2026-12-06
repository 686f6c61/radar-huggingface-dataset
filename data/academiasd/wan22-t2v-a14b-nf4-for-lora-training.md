# AcademiaSD/Wan22-T2V-A14B-NF4-for-LoRA-Training

## Resumen

Wan22-T2V-A14B-NF4-for-LoRA-Training es una version cuantizada en NF4 (4 bits) del modelo de generacion de video texto-a-video Wan 2.2 T2V-A14B, publicada por el usuario AcademiaSD. No se trata de un modelo nuevo ni de un fine-tune, sino de una conversion de los pesos originales de Wan-AI a un formato de 4 bits pensado especificamente para entrenar LoRAs en GPUs de 16 GB de VRAM. El modelo base divide el proceso de denoising entre dos expertos de 14B parametros cada uno: uno de ruido alto (que define composicion y movimiento) y otro de ruido bajo (que define detalle, rostros y estilo).

La relevancia de esta publicacion es practica: el repositorio original de Wan 2.2 T2V-A14B ocupa 57 GB por experto en FP32, lo que hace inviable el entrenamiento de adaptadores en hardware de consumo. Esta version reduce cada experto a 7,7 GB manteniendo el text encoder UMT5-XXL en BF16, de modo que el trainer de AcademiaSD puede cargar un solo experto cuantizado y entrenar sobre el sin materializar nunca el modelo completo en memoria.

El formato no es un checkpoint diffusers estandar ni un checkpoint de bitsandbytes cargable con `from_pretrained`: los pesos se almacenan en shards safetensors con metadatos de cuantizacion (`QuantState`) que el trainer reconstruye manualmente. Las LoRAs resultantes se guardan con las claves originales de Wan y se cargan en los modelos Wan 2.2 T2V-A14B normales en ComfyUI, Wan2GP y diffusers; el modelo NF4 solo es necesario durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) con dos expertos (high noise / low noise), basada en Wan 2.2 T2V-A14B |
| Parametros totales | 2 expertos de 14B (28B en total), segun el modelo base |
| Parametros activos | no disponible (no es MoE en el sentido de enrutamiento por token; los expertos se reparten por rango de timesteps) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 de 4 bits (blocksize 64, estadisticas comprimidas via `bitsandbytes.functional.quantize_4bit`); BF16 para patch embedding, timestep y text embeddings y proyeccion de salida; FP32 para normas y tablas de modulacion |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en shards (`part_01.safetensors` … `part_12.safetensors` por experto) + `index.json` + `config.json`; no cargable con `from_pretrained` |

## Arquitectura y entrenamiento

El modelo base Wan 2.2 T2V-A14B es un diffusion transformer para generacion de video a partir de texto que reparte los pasos de denoising entre dos expertos de 14B parametros. El experto de ruido alto actua en los pasos con t ≥ 875 y se encarga de la composicion y el movimiento; el experto de ruido bajo se ocupa del detalle, los rostros y el estilo. Esta version cuantiza las capas `nn.Linear` de los 40 bloques del transformer de cada experto a NF4, manteniendo en BF16 las partes sensibles (patch embedding, embeddings de timestep y texto, proyeccion de salida) y en FP32 las normas y las tablas `scale_shift_table`, siguiendo la convencion `_keep_in_fp32_modules` de diffusers.

La conversion se realizo con `bitsandbytes.functional.quantize_4bit` (blocksize 64, estadisticas comprimidas, equivalente a `Params4bit.cuda()`), guardando el `QuantState` de cada capa junto a sus pesos como `<name>.weight.qs.*` a partir de `QuantState.as_dict(packed=True)`. El trainer reconstruye cada experto vacio desde su `config.json`, sustituye las capas de los bloques por `Linear4bit` y las rellena desde los shards; el modelo en BF16 nunca llega a estar en memoria. El codigo de conversion (`ensure_expert`) permite regenerar esta carpeta desde el repositorio original. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de video a partir de prompts de texto (pipeline text-to-video).
- Entrenamiento de LoRAs de video e imagen sobre Wan 2.2 en GPUs de 16 GB, cargando un solo experto a la vez.
- Produccion de LoRAs con las claves originales de Wan (`diffusion_model.blocks.N.…`), separadas por experto (`_high_noise` / `_low_noise`), compatibles con ComfyUI, Wan2GP y diffusers.
- Control diferenciado de composicion y movimiento (experto de ruido alto) frente a detalle, rostros y estilo (experto de ruido bajo) mediante el entrenamiento selectivo de cada experto.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-step: no aplicable (modelo generativo de video).
- Capacidades multilingues: no disponible.
- Capacidades especiales: cuantizacion NF4 con metadatos de cuantizacion empaquetados para reconstruccion en memoria.

## Casos de uso

- Entrenamiento de LoRAs de estilo visual en una RTX 4090 o similar con 16 GB: el trainer carga el experto de ruido bajo cuantizado (7,7 GB) y entrena el adaptador sin necesidad de instanciar los 57 GB del experto en FP32.
- Entrenamiento de LoRAs de movimiento y camara: usando el experto de ruido alto, que gobierna composicion y movimiento, se pueden crear adaptadores que reproduzcan movimientos de camara concretos sobre el modelo Wan 2.2 completo.
- Prototipado rapido de adaptadores de personaje: al entrenar solo el experto de detalle se ajustan rostros y estilo sin tocar la estructura temporal, reduciendo el coste de cada iteracion.
- Pipelines de investigacion en generacion de video: permite experimentar con tecnicas de fine-tuning (LoRA, variantes de rango, schedules) sobre un modelo de 14B en hardware de consumo.
- Produccion de contenido audiovisual con identidad de marca: un LoRA entrenado con este modelo se despliega despues sobre el Wan 2.2 T2V-A14B original en ComfyUI o Wan2GP para generar clips coherentes con el estilo entrenado.
- Reproduccion y verificacion de conversiones: el codigo `ensure_expert` permite regenerar la cuantizacion desde el repositorio original y comparar resultados, util para auditar la fidelidad del proceso.
- Formacion y docencia: sirve como ejemplo practico de cuantizacion NF4 con bitsandbytes y de carga manual de pesos cuantizados en un transformer de difusion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para entrenamiento: 16 GB, segun el autor, cargando un unico experto NF4 (7,7 GB) mas el text encoder UMT5-XXL en BF16 (11,4 GB) y el VAE; el desglose exacto de memoria por componente no esta disponible.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), A100 y H100 para entrenamientos con mayor batch o resolucion.
- Cabe en GPU de consumo: si, el objetivo declarado es entrenar en GPUs de 16 GB.
- Opciones de despliegue: el modelo NF4 es solo para entrenamiento; la inferencia se realiza con los pesos originales de Wan 2.2 T2V-A14B en ComfyUI, Wan2GP o diffusers. El trainer de referencia es AcademiaSD LoRAlab Trainer Studio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Uso |
|---|---|---|---|---|---|
| Wan22-T2V-A14B-NF4 (este) | 2 expertos de 14B | no disponible | safetensors NF4 + QuantState | Apache 2.0 | Entrenamiento de LoRAs en 16 GB |
| Wan-AI/Wan2.2-T2V-A14B-Diffusers | 2 expertos de 14B | no disponible | safetensors FP32/BF16 (57 GB por experto) | Apache 2.0 | Inferencia y entrenamiento completo |
| Versiones GGUF de Wan 2.2 | no disponible | no disponible | GGUF | Apache 2.0 (derivada) | Inferencia en llama.cpp/ComfyUI, no entrenamiento |

La diferencia principal frente al modelo base es el tamano (7,7 GB por experto frente a 57 GB) y el proposito (entrenamiento de adaptadores frente a inferencia o fine-tuning completo). No se dispone de datos de rendimiento comparado entre estas variantes.

## Limitaciones y advertencias

- No es un checkpoint diffusers estandar: `from_pretrained` no lo carga; requiere el codigo del trainer o una implementacion equivalente que reconstruya las capas `Linear4bit` desde los shards.
- Pensado exclusivamente para entrenamiento; no debe usarse para inferencia directa, ya que las LoRAs resultantes se aplican sobre los pesos originales de Wan 2.2.
- La cuantizacion NF4 introduce perdida de precision respecto al modelo en FP32/BF16; el impacto en la calidad de las LoRAs entrenadas no esta cuantificado en la informacion disponible.
- Solo se puede cargar un experto a la vez en GPUs de 16 GB, lo que limita el entrenamiento conjunto de ambos expertos en ese hardware.
- Riesgo de sesgos y alucinaciones del modelo base: no documentado en la informacion disponible.
- Idiomas soportados no declarados; el comportamiento multilingue del text encoder UMT5-XXL no se detalla.
- Licencia Apache 2.0 permite uso comercial, pero al ser un derivado de Wan 2.2 conviene verificar las condiciones del modelo base y de las LoRAs generadas.
- La fecha de creacion del repositorio (2026-11-01) y el reducido numero de descargas (90) sugieren poca validacion comunitaria; conviene reproducir la conversion con `ensure_expert` antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AcademiaSD/Wan22-T2V-A14B-NF4-for-LoRA-Training
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B-Diffusers
- Trainer de referencia: https://github.com/AcademiaSD/AcademiaSD_LoRAlab-TrainerStudio
- Documentacion de diffusers: https://huggingface.co/docs/diffusers
- Documentacion de bitsandbytes: https://huggingface.co/docs/bitsandbytes

# jmcgomes/Ming-Image-0.2-Design-fp8

## Resumen

Ming-Image-0.2-Design-fp8 es una cuantizacion en float8 del modelo de generacion de imagenes Ming-Image-0.2-Design, publicado por el usuario jmcgomes sobre los pesos originales de inclusionAI. No se trata de un modelo nuevo, sino de una redistribucion optimizada para memoria: incluye unicamente las partes de generacion (el DiT en fp8, el connector en bf16, y los modulos mlp, vae, scheduler, configs y tokenizer originales), y omite deliberadamente los pesos del MLLM porque son identicos byte a byte entre Ming-Image-0.1-Design, 0.2-Design y 0.2-Design-Layer.

El objetivo es claro: hacer que el pipeline de generacion quepa en GPUs de 24 GB, algo que la version bf16 original no permite con comodidad. Para ello, los Linears de atencion y FFN de los 30 bloques principales del DiT se almacenan en float8_e4m3fn con una escala por tensor, manteniendo en bf16 los embedders, refiners, adaLN y la capa final. El error de desquantizacion declarado es del 2,6-2,7 % relativo por tensor cuantizado.

Es relevante para desarrolladores que ya trabajan con el ecosistema Ming-Image y quieren desplegar generacion texto-a-imagen de alta calidad en hardware consumer de gama alta (RTX 4090, L40S, A6000) sin renunciar a la fidelidad del modelo base. La licencia MIT del modelo original se mantiene, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de 30 bloques principales con connector Qwen2; no es formato diffusers estandar |
| Parametros totales | no disponible (el DiT en fp8 ocupa 6,5 GiB; el connector Qwen2 tiene 1,54B parametros) |
| Parametros activos | no disponible (el modelo base se etiqueta como bailingmm_moe_v2_lite, pero la ficha no detalla el reparto de expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float8_e4m3fn con escala por tensor en atencion y FFN del DiT; bf16 en embedders, refiners, adaLN, capa final y connector |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (ming_dit_fp8.safetensors, connector/model.safetensors, mas mlp/, vae/, scheduler/) |

## Arquitectura y entrenamiento

El modelo base Ming-Image-0.2-Design es un sistema texto-a-imagen compuesto por un Diffusion Transformer (DiT) de 30 bloques principales, un connector basado en Qwen2 de 1,54B parametros que traduce las representaciones del MLLM al espacio del DiT, y modulos auxiliares (mlp, vae, scheduler). La etiqueta bailingmm_moe_v2_lite sugiere una variante MoE del backbone multimodal, aunque esta ficha no dispone del detalle de expertos ni del numero exacto de tokens de entrenamiento.

Esta revision fp8 no reentrena ni modifica la arquitectura: solo cambia el tipo de dato de los Linears de atencion y FFN de los 30 bloques del DiT a float8_e4m3fn con escala por tensor, dejando el resto en bf16. El connector se castea de fp32 a bf16, y los pesos del MLLM se excluyen porque son compartidos entre las variantes 0.1-Design, 0.2-Design y 0.2-Design-Layer. El resultado es un paquete de 35,4 GB en el repositorio que reduce el footprint de generacion a unos 9,4 GiB de pesos principales (6,5 GiB DiT + 2,9 GiB connector), sin datos publicados sobre el impacto exacto en FID o CLIP score.

## Capacidades

- Generacion de imagenes a partir de prompts de texto (pipeline text-to-image).
- Control fino del estilo de diseno gracias al connector Qwen2 y al DiT de 30 bloques.
- Compatible con los modulos mlp, vae y scheduler originales, lo que preserva el comportamiento del modelo base.
- Reutilizacion del MLLM original de Ming-Image (no incluido) para las etapas de comprension del prompt.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no aplica (modelo de generacion de imagenes).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Generacion de imagenes en estaciones de trabajo con RTX 4090 (24 GB): el DiT en fp8 y el connector en bf16 dejan margen para el VAE y el scheduler, permitiendo iterar prompts localmente sin depender de la nube.
- Prototipado de assets de diseno grafico: el modelo esta orientado a "Design", por lo que encaja en flujos de generacion de mockups, banners y composiciones visuales a partir de descripciones textuales.
- Aplicaciones de marketing y contenido editorial: generacion por lotes de variaciones visuales con un pipeline estable y licencia MIT que permite uso comercial.
- Investigacion en cuantizacion de modelos de difusion: sirve como referencia para medir el impacto del fp8 e4m3fn con escala por tensor en la calidad final de la imagen (error declarado del 2,6-2,7 % por tensor).
- Despliegue en servidores con L40S o A6000: al reducir el DiT a 6,5 GiB, se pueden servir varias instancias o aumentar el batch size en GPUs de 48 GB.
- Integracion en herramientas de diseno asistido: al mantener el tokenizer y el scheduler originales, se puede conectar a interfaces tipo ComfyUI o scripts propios usando el codigo de inferencia de inclusionAI/Ming-Image.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica que esta pensado para GPUs de 24 GB; los pesos principales suman aproximadamente 9,4 GiB (6,5 GiB DiT + 2,9 GiB connector), a lo que hay que anadir el VAE, el scheduler y las activaciones durante la inferencia.
- GPU recomendadas: RTX 4090 (24 GB), L40S (48 GB), A6000 (48 GB), A100 (40/80 GB) e H100 (80 GB).
- Cabe en GPU consumer: si, en RTX 4090 de 24 GB segun el autor; en GPUs de 16 GB no esta garantizado.
- Opciones de despliegue: diffusers con un loader que soporte Linear en fp8 (el layout del DiT no es diffusers estandar), o el codigo de inferencia original de inclusionAI/Ming-Image. No se menciona soporte de llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| jmcgomes/Ming-Image-0.2-Design-fp8 | no disponible (DiT 6,5 GiB fp8 + connector 1,54B) | no disponible | MIT | Hugging Face, diffusers | Cuantizacion fp8 para 24 GB, sin MLLM |
| inclusionAI/Ming-Image-0.2-Design | no disponible | no disponible | MIT | Hugging Face | Modelo base bf16 completo, incluye MLLM |
| inclusionAI/Ming-Image-0.1-Design | no disponible | no disponible | MIT | Hugging Face | Version anterior, comparte pesos MLLM |
| inclusionAI/Ming-Image-0.2-Design-Layer | no disponible | no disponible | MIT | Hugging Face | Variante del mismo backbone, comparte pesos MLLM |

## Limitaciones y advertencias

- No incluye los pesos del MLLM: es imprescindible descargarlos del repositorio original inclusionAI/Ming-Image-0.2-Design (shards en bf16) para que el pipeline funcione.
- El layout del DiT no es diffusers estandar; requiere un loader con soporte de Linear en fp8 y, en la practica, el codigo de inferencia de inclusionAI/Ming-Image.
- La cuantizacion introduce un error de desquantizacion del 2,6-2,7 % relativo por tensor; no hay datos publicados sobre su impacto en metricas perceptuales (FID, CLIP, etc.).
- Las revisiones anteriores a 65939401 incluyen el MLLM con expertos enrutados apilados en fp8 y el connector en fp32; conviene fijar la revision al descargar para evitar inconsistencias.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion visual; se recomienda evaluar cualitativamente antes de produccion.
- Licencia MIT heredada del modelo base: permite uso comercial, pero conviene revisar los terminos del repositorio original y de los pesos MLLM descargados por separado.
- El rendimiento y la latencia no estan documentados; el despliegue en GPUs de menos de 24 GB no esta garantizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jmcgomes/Ming-Image-0.2-Design-fp8
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design
- Codigo de inferencia original: https://github.com/inclusionAI/Ming-Image
- Revision del modelo base citada: 3538f4c311cf8f5256d631ddb7f47793f741aa2e

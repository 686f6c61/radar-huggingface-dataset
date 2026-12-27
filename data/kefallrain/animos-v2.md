# kefallrain/AniMos-v2

## Resumen
AniMos v2 es un ajuste fino de parametros completos de MOSS-Image, un modelo de difusion de tipo DiT (Diffusion Transformer) para generacion de imagenes de texto a imagen desarrollado por kefallrain a partir de OpenMOSS-Team/MOSS-Image-Base y KBlueLeaf/MOSS-Image-heal. El modelo esta especializado en ilustracion anime 2D moderna y conserva las capacidades nativas de MOSS-Image para renderizar texto en chino e ingles y resolver composiciones espaciales con varios personajes.

Se publican dos hitos de entrenamiento, v2a y v2b: v2a parte de MOSS-Image-Base y funciona con prompts cortos, mientras que v2b parte de MOSS-Image-heal y se orienta a prompts descriptivos con iluminacion mas suave y composiciones mas variadas. Ambos se distribuyen en BF16 completa (~10,16 GB) y en cuantizacion INT8 ConvRot (~5,41 GB), esta ultima pensada para tarjetas de 16 GB de VRAM.

La relevancia del modelo es practica: ofrece una base de 5,08B parametros lista para ComfyUI v0.42 o superior sin nodos personalizados, lo que facilita la generacion de ilustraciones anime de calidad en entornos locales y en flujos de trabajo de entrenamiento de LoRA o fusion de pesos gracias a los archivos BF16 completos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer), heredada de MOSS-Image |
| Parametros totales | 5,08 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion de texto a imagen) |
| Tipos de cuantizacion | BF16 completa; INT8 ConvRot (con atencion en BF16) |
| Idiomas soportados | Texto en chino e ingles (renderizado en imagen); idiomas del model card no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (archivo unico, libreria diffusion-single-file) |

## Arquitectura y entrenamiento
AniMos v2 es un ajuste fino de parametros completos sobre MOSS-Image (5,08B DiT). El modelo base proviene de OpenMOSS-Team/MOSS-Image-Base y de KBlueLeaf/MOSS-Image-heal, y mantiene la arquitectura Diffusion Transformer original sin modificaciones estructurales, lo que permite cargarlo con el nodo UNETLoader de ComfyUI y la cadena de nodos estandar para modelos MOSS-Image (ModelSamplingAuraFlow con shift=5.0, SkipLayerGuidanceDiTSimple y KSampler con euler/simple, 50 pasos y CFG 3.0).

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO; al ser un modelo de difusion, el ajuste fino se realiza mediante difusion sobre datos de imagenes anime. La innovacion destacable es la doble variante v2a y v2b a partir de dos puntos de partida distintos (Base y heal), que cubren distintos regímenes de prompting: v2a para prompts breves con prompt negativo vacio y v2b para prompts descriptivos con prompt negativo recomendado en entradas muy cortas. El repositorio incluye pesosi INT8 ConvRot con atencion en BF16 que, segun el autor, se aproximan estrechamente a la version BF16.

## Capacidades
- Generacion de imagenes de texto a imagen especializada en ilustracion anime 2D moderna con trazos nitidos (v2a) o iluminacion suave y composiciones mas variadas (v2b).
- Renderizado de texto en chino e ingles legible dentro de la imagen (letreros y carteles), capacidad nativa heredada de MOSS-Image.
- Composicion espacial y multi-personaje: el modelo maneja escenas con varios personajes y disposiciones complejas.
- Compatibilidad con ComfyUI v0.42 o superior sin nodos personalizados, y con los nodos nativos UNETLoader, ModelSamplingAuraFlow, SkipLayerGuidanceDiTSimple, KSampler y VAEDecodeTiled.
- Entrada de imagenes mediante muestreo con 50 pasos, CFG 3.0 y esquema de ruido euler/simple.
- Capacidad de ser usado como base para entrenamiento de LoRA y fusion de pesos en su formato BF16 completo.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-step ni vision o audio al ser un modelo de generacion de imagen, y no estan disponibles en la informacion proporcionada.

## Casos de uso
- Generacion de ilustraciones anime para publicacion web o editorial: v2a produce trazos nitidos y textos legibles con prompts cortos, adecuado cuando se busca una salida directa con poco ajuste de prompt.
- Diseno de carteles o portadas con texto integrado: el modelo mantiene la capacidad de renderizado de texto en chino e ingles de MOSS-Image, util para carteles, banners y cubiertas con titulos bidireccionales.
- Composicion de escenas con multiples personajes: la conservacion de la resolucion espacial de MOSS-Image permite crear ilustraciones complejas con varios personajes y fondos detallados con descriptores ricos en v2b.
- Prototipado en ComfyUI para estudio de personajes: v2a es el punto de entrada recomendado para pruebas rapidas con prompts cortos y prompt negativo vacio.
- Entrenamiento de LoRA de personaje o estilo: los archivos BF16 (~10,16 GB) sirven como base para entrenar LoRAs y fusionar pesos, mientras que los INT8 se usan para inferencia en tarjetas de 16 GB.
- Pipeline de generacion en produccion con GPU de 16 GB: la cuantizacion INT8 ConvRot (~5,41 GB) coincide estrechamente con BF16 y cabe en GPUs como la RTX 4080 o 4060 Ti de 16 GB, permitiendo servir imagenes sin equipos de 24 GB.
- Prototipado e iteracion de estilos artisticos: la variante v2b, partida de MOSS-Image-heal, acepta prompts descriptivos y con textos negativos cortos mejora fondos de escena completa y acabado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente indica que los pesos INT8 ConvRot se aproximan estrechamente a la version BF16, sin cifras de metricas como FID, CLIP score u otras.

## Requisitos de hardware
- VRAM estimada para inferencia: con INT8 ConvRot (~5,41 GB) cabe en tarjetas de 16 GB; con BF16 completa (~10,16 GB) necesita 24 GB o mas (mas los pesos del VAE y del text encoder Qwen3.5 9B).
- GPU recomendadas: RTX 4090 (24 GB), A100, H100 para BF16; RTX 4080, RTX 4060 Ti de 16 GB o RTX 3090 para INT8 ConvRot.
- Cabe en GPUs de consumidor: si, con la cuantizacion INT8 en tarjetas de 16 GB; la version BF16 encaja en tarjetas de 24 GB como la RTX 4090.
- Opciones de despliegue: ComfyUI v0.42 o superior con nodos nativos (flujo de la model card); la libreria es diffusion-single-file, con archivos safetensors individuales. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Componentes complementarios: text encoder Qwen3.5 9B BF16 o su variante w4a8 GPTQ para tarjetas de 16 GB (de Comfy-Org/MOSS-Image), VAE flux2-vae_small.safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| AniMos v2 (kefallrain) | 5,08B DiT | Texto a imagen anime, ajuste fino de MOSS-Image | Apache 2.0 | Hugging Face, Civitai, archivos BF16 e INT8 |
| AniMos v1.0 (kefallrain) | No disponible | Iteracion anterior del mismo proyecto | No disponible en la ficha | Hugging Face (kefallrain/AniMos-v1.0) |
| KBlueLeaf/MOSS-Image-heal | No disponible | Modelo base de ajuste de MOSS-Image | No disponible | Hugging Face |
| OpenMOSS-Team/MOSS-Image-Base | 5,08B DiT | Texto a imagen generico | No disponible | Hugging Face |

No hay datos de rendimiento comparativo publicados en la informacion disponible; la comparacion se limita a origen, licencia y disponibilidad. Para modelos de texto a imagen anime de otros autores no hay datos disponibles en esta ficha.

## Limitaciones y advertencias
- Es un ajuste fino de MOSS-Image, por lo que hereda sus sesgos y limitaciones; no se documentan sesgos conocidos especificos en la informacion disponible.
- Riesgo de alucinacion: en generacion de imagen, posibles artefactos, anatomia incorrecta o texto con errores ortograficos; no se aportan metricas al respecto.
- La longitud de contexto no aplica en el sentido de un LLM, pero los propios prompts de la model card son mas cortos para v2a y mas descriptivos para v2b; los prompts de 1 o 2 palabras pueden empeorar la calidad en v2b si no se usa un prompt negativo recomendado.
- Solo renderiza texto en chino e ingles; el soporte de otros idiomas no esta disponible o no esta declarado.
- Licencia Apache 2.0: no se especifican restricciones de uso comercial en la informacion proporcionada, pero conviene revisar la licencia completa del modelo base MOSS-Image.
- Requiere componentes externos (text encoder Qwen3.5 9B y VAE flux2-vae) que no forman parte del repositorio, y una version de ComfyUI v0.42 o superior.
- La cuantizacion INT8 ConvRot aproxima los pesos, por lo que puede haber diferencias menores frente a BF16, pese a que el autor indica que se aproxima de forma estrecha.
- El repositorio ocupa 31,2 GB, por lo que hay que prever espacio en disco para descargar todas las variantes y artefactos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/kefallrain/AniMos-v2
- Version anterior: https://huggingface.co/kefallrain/AniMos-v1.0
- Pagina en Civitai: https://civitai.com/models/3072903
- Modelo base OpenMOSS-Team/MOSS-Image-Base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Modelo base KBlueLeaf/MOSS-Image-heal: https://huggingface.co/KBlueLeaf/MOSS-Image-heal
- Componentes en Comfy-Org/MOSS-Image: https://huggingface.co/Comfy-Org/MOSS-Image

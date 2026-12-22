# hinablue/1111-MOSSImage-Asian-Utopian

## Resumen

1111-MOSSImage-Asian-Utopian es un fine-tune del modelo de difusion texto-a-imagen MOSS-Image de OpenMOSS-Team, desarrollado por el usuario hinablue. El modelo esta especializado en retratos de mujeres asiaticas, con ajustes especificos en anatomia, poses, expresiones faciales y estilos de retrato. Se distribuye como checkpoints completos (R4 y R4A) en BF16 e INT8 ConvRot, ademas de LoRAs independientes para los modelos base originales MOSS-Image-Base y MOSS-Image-SFT.

El proyecto combina tecnicas de fine-tuning con LoRA y fusion de pesos capa por capa (layer-wise weight merging), lo que permite ofrecer distintos puntos de partida esteticos sin perder la flexibilidad del modelo original. La version R4A incorpora ademas la fusion de dos LoRAs adicionales (Mystic XXX y Better Nudes) con pesos personalizados por bloque.

Es relevante para desarrolladores que trabajan con pipelines de generacion de imagenes en ComfyUI o diffusers y necesitan un modelo especializado en retratos asiaticos con licencia Apache 2.0, publicado en formato safetensors y con workflow de ComfyUI incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen (MOSS-Image), no disponible el detalle interno |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen, no LLM) |
| Tipos de cuantizacion | BF16 (con tensores F32 originales preservados) e INT8 ConvRot (168 capas lineales cuantizadas, 210 tensores BF16 sin cambios) |
| Idiomas soportados | no disponible (prompts en texto; el modelo no declara idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoints completos y LoRAs) |

## Arquitectura y entrenamiento

El modelo parte de la familia MOSS-Image de OpenMOSS-Team (MOSS-Image-Base y MOSS-Image-SFT) y aplica fine-tuning mediante LoRA con la herramienta KohakuMossTrainer. El entrenamiento original utilizo aproximadamente 8.000 muestras curadas (se detallan 7.780 muestras, batch size 2 y 4 epocas) orientadas a corregir anatomia, movimiento, expresiones faciales y aspectos relacionados. Posteriormente se realizo una fusion de pesos capa por capa de vuelta al modelo.

La version R4 se reentreno con un nuevo conjunto de 1.105 imagenes con descripciones faciales detalladas de cuatro paises, generando un total de 4.420 muestras de entrenamiento. El checkpoint R4 se construye segun la formula R4 = UBW bf16-fix + 0,6 x delta(fused Base/SFT R4 LoRA), con operaciones de delta de LoRA en FP32 antes de convertir a la precision original del tensor. La version R4A parte del checkpoint R4 Anology BF16 y fusiona dos LoRAs adicionales con pesos por bloque personalizados: Mystic XXX (fuerza 0,7) y Better Nudes (0,6). La cuantizacion INT8 ConvRot reduce el tamano un 46,74% respecto a su fuente BF16.

## Capacidades

- Generacion de imagenes texto-a-imagen con pipeline `text-to-image` (libreria diffusers).
- Especializacion en retratos de mujeres asiaticas: anatomia, poses, expresiones faciales y estilos de retrato.
- Fine-tuning con LoRA de rango 64 y alpha 32, cargables sobre MOSS-Image-Base y MOSS-Image-SFT originales.
- Checkpoints completos en BF16 e INT8 ConvRot listos para ComfyUI (loader CPU verificado).
- Workflow de ComfyUI incluido (MOSS Image R4 with Lora.json) con checkpoint R4 INT8 ConvRot y LoRA de aceleracion de 8 pasos (DMD).
- Compatibilidad con cuantizacion INT8 ConvRot en builds de ComfyUI que la soporten.
- No se declaran capacidades de tool calling, agentes, vision ni audio (es un modelo de difusion).

## Casos de uso

- Generacion de retratos para redes sociales y contenido editorial: el modelo produce retratos de mujeres asiaticas con control de pose y expresion, adecuado para creadores que necesitan un estilo consistente sin entrenar su propio LoRA.
- Produccion de avatares y personajes para videojuegos o narrativa visual: los checkpoints R4 y R4A ofrecen dos esteticas de partida distintas (R4A incorpora fusion de LoRAs adicionales), permitiendo elegir segun el tono del proyecto.
- Integracion en pipelines de ComfyUI: el repositorio incluye un workflow JSON listo para arrastrar, con checkpoint INT8 ConvRot y LoRA de aceleracion de 8 pasos, lo que reduce el tiempo de generacion en produccion.
- Experimentacion con LoRAs sobre modelos base: los LoRAs independientes (302,91 MiB y 302,93 MiB) permiten aplicar el ajuste de retratos sobre MOSS-Image-Base o MOSS-Image-SFT sin descargar los checkpoints completos.
- Despliegue con restricciones de memoria: la version INT8 ConvRot (5,04 GiB frente a 9,47 GiB en BF16) facilita la carga en GPUs con VRAM limitada o en entornos con loader compatible.
- Investigacion comparativa de tecnicas de fusion: el repositorio documenta la formula de merge capa por capa y los pesos por bloque de R4A, sirviendo como referencia reproducible para estudios sobre merging de LoRAs en modelos de difusion.
- Generacion de material de referencia para diseno de personajes: las descripciones faciales detalladas de cuatro paises usadas en el entrenamiento permiten obtener variaciones etnicas dentro del retrato asiatico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta datos de cuantizacion (168 capas lineales cuantizadas, 210 tensores BF16 sin cambios, reduccion del 46,74% de tamano) y la verificacion del loader CPU de ComfyUI, sin metricas de calidad de imagen ni velocidades de generacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los checkpoints ocupan 9,47 GiB (BF16) y 5,04 GiB (INT8 ConvRot), por lo que la VRAM necesaria sera al menos del orden del tamano del checkpoint mas el overhead de inferencia.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el checkpoint INT8 ConvRot (5,04 GiB) esta pensado para loaders que soporten ese formato, lo que puede facilitar su uso en GPUs con menos VRAM.
- Opciones de despliegue: ComfyUI (workflow incluido y loader CPU verificado para INT8 ConvRot), libreria diffusers (pipeline text-to-image).
- Latencia y throughput: no disponibles; el workflow incluye una LoRA de aceleracion de 8 pasos (DMD) para reducir pasos de muestreo, pero no se reportan tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1111-MOSSImage-Asian-Utopian (este) | Fine-tune de difusion texto-a-imagen | 9,47 GiB BF16 / 5,04 GiB INT8 ConvRot | no aplica | apache-2.0 | Hugging Face, Civitai |
| OpenMOSS-Team/MOSS-Image-Base | Modelo base de difusion | no disponible | no aplica | no disponible en la informacion | Hugging Face |
| OpenMOSS-Team/MOSS-Image-SFT | Modelo base SFT de difusion | no disponible | no aplica | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo esta especializado exclusivamente en retratos de mujeres asiaticas, por lo que su rendimiento fuera de ese dominio no esta garantizado.
- Riesgo de alucinacion: como modelo de difusion, puede generar artefactos anatomicos o detalles inconsistentes; el entrenamiento se oriento precisamente a corregir anatomia, pero no se reportan metricas de calidad.
- Limitaciones de idioma: no se declaran idiomas soportados para los prompts.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los modelos base MOSS-Image-Base y MOSS-Image-SFT y de las LoRAs fusionadas en R4A (Mystic XXX y Better Nudes), cuyas licencias no se detallan en la informacion disponible.
- Caveat de produccion: la version INT8 ConvRot requiere un build de ComfyUI que soporte explicitamente ese formato; el workflow incluido selecciona R4 por defecto y la LoRA de aceleracion de 8 pasos no esta integrada en R4A.
- Los LoRAs independientes no generan imagenes por si solos: deben cargarse junto con MOSS-Image-Base o MOSS-Image-SFT segun la tabla del repositorio.
- El repositorio ocupa 21,6 GB, lo que implica una descarga considerable si se quieren todos los ficheros.

## Enlaces

- Hugging Face: https://huggingface.co/hinablue/1111-MOSSImage-Asian-Utopian
- Modelo base MOSS-Image-Base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Modelo base MOSS-Image-SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Pagina original en Civitai: https://civitai.red/models/3023321/1111-moss-image-asian-utopian
- Herramienta de entrenamiento KohakuMossTrainer: https://github.com/KohakuBlueleaf/KohakuMossTrainer
- LoRA de aceleracion de 8 pasos (upstream): https://huggingface.co/lodestones/MOSS-Image-Base-8-steps-dmd/blob/main/lora.safetensors

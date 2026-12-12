# malcolmrey/moss-serenity

## Resumen

MOSS Serenity es un ajuste fino completo (full finetune) del modelo de difusion texto-a-imagen MOSS-Image Base, desarrollado por el usuario malcolmrey. Su proposito es ensenar al modelo un conjunto cerrado de personas famosas por nombre, manteniendo al mismo tiempo las capacidades generales del modelo base. La version actual, v11, se entreno durante 400.000 pasos en una unica RTX 5090 con la herramienta maltrainer, en trece etapas incrementales que anadian personas nuevas o reforzaban las mas debiles.

El modelo es un reemplazo directo (drop-in replacement) de MOSS-Image Base: comparte arquitectura, codificador de texto (Qwen3.5-9B) y VAE (FLUX.2), de modo que cualquier flujo de trabajo de MOSS-Image en ComfyUI funciona sin cambios. Se distribuye en formato bf16 (10,2 GB) y en el formato INT8 ConvRot de ComfyUI (5,4 GB), ademas de extractos LoRA de rangos 64, 128 y 256.

Es relevante para quienes necesitan generar retratos consistentes de personas concretas identificadas por nombre dentro de un pipeline de difusion, sin reentrenar el modelo base. La licencia Apache 2.0 y la compatibilidad con ComfyUI facilitan su adopcion en entornos de produccion creativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) sobre MOSS-Image Base |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen) |
| Tipos de cuantizacion | bf16, INT8 ConvRot; LoRA en rangos 64, 128 y 256 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16 e INT8 ConvRot), LoRA safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de MOSS-Image Base: un transformer de difusion (DiT) que utiliza el codificador de texto Qwen3.5-9B para procesar las indicaciones y el VAE de FLUX.2 para codificar y decodificar imagenes. El ajuste fino es completo (no LoRA) sobre los pesos del DiT, y se publica la media EMA de los pesos en el paso 400.000.

El entrenamiento se realizo en trece etapas encadenadas, cada una continuando desde el estado guardado de la anterior (pesos, optimizador y EMA), anadiendo personas nuevas o repasando las mas debiles. En total, 400.000 pasos en una sola RTX 5090 con maltrainer. No se detalla en la informacion disponible la composicion del dataset, el numero de imagenes por persona ni si se aplicaron tecnicas de RLHF o DPO (no aplicables de forma habitual en difusion). Los extractos LoRA publicados permiten aplicar el efecto del ajuste sobre el modelo base original.

## Capacidades

- Generacion de imagenes texto-a-imagen con identificacion de personas concretas por nombre (personajes de cine y television).
- Composicion de escenas con dos o tres personas simultaneamente (carpetas `pairs` y `trios` en los ejemplos).
- Generacion de retratos y escenas sin personas (paisajes, pueblos rurales) conservando el conocimiento del modelo base.
- Compatibilidad directa con flujos de trabajo de ComfyUI para MOSS-Image, incluyendo el LoRA turbo DMD para generacion en 8 pasos.
- Soporte de LoRA externos de persona mediante Power Lora Loader en los flujos de trabajo incluidos.
- Generacion a resolucion Full HD con 50 pasos en los ejemplos publicados.
- No se documentan capacidades de tool calling, agentes ni multilingues mas alla del texto de las indicaciones.

## Casos de uso

- Produccion de retratos de personajes con nombre: el modelo reconoce a las personas entrenadas y genera su rostro en escenas nuevas, lo que permite ilustrar guiones o fichas de personajes sin buscar material con derechos.
- Storyboarding y previsualizacion audiovisual: generar escenas con actores concretos para presentar una idea a un cliente o equipo antes de rodar, usando los flujos de ComfyUI de 8 pasos para iterar rapido.
- Contenido editorial y fan art: crear ilustraciones de personajes de series y peliculas identificados por nombre, con control mediante indicaciones y LoRA de estilo.
- Composicion de escenas grupales: los ejemplos de `pairs` y `trios` permiten generar interacciones entre dos o tres personajes entrenados en una misma imagen.
- Integracion en pipelines de ComfyUI existentes: al ser un reemplazo directo de MOSS-Image Base, se puede sustituir el checkpoint en produccion sin reescribir los grafos ni cambiar el codificador de texto o el VAE.
- Experimentacion con LoRA derivados: los extractos LoRA de rango 64, 128 y 256 permiten aplicar el efecto del ajuste sobre el modelo base original y combinarlo con otros LoRA en el Power Lora Loader.
- Generacion de fondos y escenarios sin personas: la carpeta `no-people` demuestra que el modelo conserva la capacidad del base para paisajes y escenas rurales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el formato INT8 ConvRot queda dentro de aproximadamente el 1 % de los pesos bf16 en calidad, sin cifras objetivas de FID, CLIP score ni comparaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el archivo bf16 del DiT ocupa 10,2 GB y el INT8 ConvRot 5,4 GB, a lo que hay que sumar el codificador de texto Qwen3.5-9B y el VAE de FLUX.2.
- GPU recomendadas: el entrenamiento se realizo en una RTX 5090; para inferencia se recomienda una GPU con al menos 24 GB de VRAM para el flujo completo en bf16, y menos si se usa INT8 ConvRot y el codificador de texto en cuantizacion.
- Cabe en GPU de consumo: si, al menos en una RTX 5090; no se confirma el comportamiento en GPUs de 16 GB o menos.
- Opciones de despliegue: ComfyUI es el entorno de referencia, con flujos de trabajo incluidos para 8 pasos con LoRA turbo DMD, 50 pasos sin turbo, y combinacion con LoRA de persona.
- Latencia y throughput: no disponibles; los ejemplos se generan en 8 pasos (turbo) o 50 pasos (Full HD).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS Serenity v11 | Full finetune de difusion texto-a-imagen | no disponible | no aplica | Apache 2.0 | Hugging Face, ComfyUI |
| MOSS-Image Base | Difusion texto-a-imagen base | no disponible | no aplica | no disponible en la informacion | Hugging Face (OpenMOSS-Team) |
| LoRA de persona sobre MOSS-Image | Ajuste parametrizado eficiente | rango 64-256 | no aplica | Apache 2.0 (extractos) | Incluido en este repositorio |

La comparacion cuantitativa con otros modelos de difusion (por ejemplo, familias tipo FLUX o SDXL) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado para un conjunto cerrado de personas; no generaliza a personas no incluidas en la tabla de personajes.
- Riesgo de alucinacion visual: puede generar rasgos inexactos o mezclar identidades en escenas con varias personas.
- Los ejemplos publicados corresponden a versiones anteriores (v7 y anteriores); no hay muestras de v11 en el repositorio, por lo que la calidad de la version actual no esta documentada visualmente.
- No se detalla la composicion del dataset de entrenamiento ni el consentimiento de las personas representadas, lo que puede plantear riesgos legales y eticos en uso comercial.
- La licencia Apache 2.0 del ajuste no exime de las obligaciones sobre los derechos de imagen de las personas entrenadas.
- No se documentan idiomas soportados ni el comportamiento del codificador de texto con indicaciones en castellano.
- El tamano del repositorio (88,6 GB) incluye todas las versiones y extractos LoRA, lo que complica su descarga completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/malcolmrey/moss-serenity
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Herramienta de entrenamiento maltrainer: https://github.com/malcolmamal/maltrainer
- Codificador de texto Qwen3.5-9B (bf16): https://huggingface.co/Comfy-Org/Qwen3.5/blob/main/text_encoders/qwen3.5_9b_bf16.safetensors

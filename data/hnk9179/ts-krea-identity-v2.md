# HNK9179/ts-krea-identity-v2

## Resumen

ts-krea-identity-v2 es un LoRA de tipo DreamBooth publicado por el usuario HNK9179 para el modelo de difusion text-to-image Krea 2. El adaptador se entrena sobre Krea 2 RAW (krea/Krea-2-Raw) y se distribuye para su uso con la libreria diffusers, con una licencia Apache 2.0. Su proposito es inyectar un concepto o identidad concreta —en este caso, la instancia identificada por el token "gaswoman"— en el espacio latente del modelo base, de modo que el generador reproduzca ese sujeto en nuevas escenas a partir de prompts textuales.

El modelo resuelve el problema de personalizacion de un modelo de difusion: en lugar de reentrenar el modelo completo, el LoRA anade un conjunto reducido de pesos adaptadores que permiten fijar una identidad visual (personaje, objeto o estilo) y reutilizarla en composiciones arbitrarias. Es relevante en el contexto actual de la generacion de imagenes open source porque permite flujos de trabajo de personalizacion economica y reutilizable sobre modelos base de gran calidad como Krea 2.

El repositorio ocupa aproximadamente 1,0 GB y no dispone de descargas ni likes en el momento de la consulta. No se dispone de informacion sobre el numero de parametros del adaptador, la composicion del dataset de entrenamiento ni el numero de pasos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image (Krea 2) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de generacion de imagenes, no de texto) |
| Tipos de cuantizacion | no disponible; se recomienda bfloat16 (torch_dtype=torch.bfloat16) segun el ejemplo de la model card |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (pesos compatibles con diffusers; el repo ocupa 1,0 GB) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA (una tecnica de ajuste fino eficiente en parametros que congela los pesos del modelo base e introduce matrices de bajo rango en capas seleccionadas) aplicado sobre el modelo de difusion Krea 2. El adaptador se entrena con un flujo de tipo DreamBooth —según la propia model card— para asociar un token de activacion ("gaswoman") a un concepto visual concreto. Se indica que el entrenamiento se realizo sobre Krea 2 RAW, y que las muestras ejemplares se generaron con este LoRA sobre Krea 2 Turbo en 8 pasos de inferencia.

No se dispone de informacion sobre el numero de imagenes del dataset, la resolucion de entrenamiento, el rango del LoRA, la tasa de aprendizaje ni si hubo tecnicas adicionales como regularizacion por inhibicion de clases. Tampoco se documenta el numero de tokens ni el procedimiento de preentrenamiento o postentrenamiento (RLHF/DPO no aplicables a un LoRA de difusion en el sentido habitual).

## Capacidades

- Generacion de imagenes text-to-image condicionada por el token de activacion "gaswoman".
- Personalizacion de identidad o concepto: reproduccion del sujeto entrenado en nuevas poses, escenarios e iluminaciones.
- Integracion con la pipeline Krea2Pipeline de diffusers.
- Compatibilidad de inferencia con el modelo base Krea 2 Turbo en modo de pocos pasos (8 pasos), segun las muestras de la model card.
- Control por prompt textual en ingles (los ejemplos de la model card estan en ingles).
- No se documentan capacidades de tool calling, agentes, vision, audio o thinking mode (no aplicables a este tipo de modelo).

## Casos de uso

- Production de retratos de personaje consistentes: el LoRA permite generar un mismo personaje en multiples escenas (interior, exterior, primer plano) usando el token "gaswoman", lo que resulta util en ilustracion, comics o storyboards.
- Prototipado de identidades para branding: equipos de diseno pueden fijar una mascota o personaje de marca con el LoRA y generar variaciones de campana sin reentrenar el modelo base.
- Creacion de conjuntos de imagenes para libros infantiles o material educativo: con una ventana de generacion fija y un token de activacion estable, se mantiene la coherencia visual entre paginas.
- Generacion de assets para videojuegos: diseno de retratos de NPC o personajes recurrentes en multiples poses y entornos con coherencia de identidad.
- Exploracion creativa de fan art o ilustracion: los autores pueden combinar el LoRA con prompts complejos para escenas tematicas manteniendo el parecido del sujeto.
- Aplicaciones de moda y merchandising: generacion de imagenes de un personaje o producto (por ejemplo, sobre una mesa de madera o en exterior) para previsualizacion de catalogo.
- Investigacion sobre personalizacion de modelos de difusion: base reproducible para estudiar tecnicas DreamBooth/LoRA, ya que el adaptador se publica bajo Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio del LoRA ocupa 1,0 GB, pero la pipeline requiere cargar ademas el modelo base Krea 2 (Krea-2-Raw o Krea-2-Turbo), cuyo consumo conjunto no se detalla.
- GPU recomendadas: no disponible; el ejemplo de la model card utiliza `torch_dtype=torch.bfloat16` y `.to("cuda")`, lo que implica GPU con soporte CUDA y bfloat16.
- Cabida en GPU consumer: no disponible en la informacion proporcionada.
- Opciones de despliegue: diffusers (Krea2Pipeline), segun el ejemplo de la model card. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un LoRA de difusion).
- Latencia y throughput estimados: no disponibles. La model card menciona generacion en 8 pasos con Krea 2 Turbo, con `guidance_scale=0.0`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| HNK9179/ts-krea-identity-v2 | LoRA DreamBooth sobre Krea 2 | no disponible | no aplica | no disponible | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| krea/Krea-2-Raw | Modelo base text-to-image | no disponible | no aplica | no disponible | no disponible en esta ficha | Hugging Face (referenciado como base) |
| krea/Krea-2-Turbo | Modelo base text-to-image | no disponible | no aplica | 8 pasos de inferencia (segun model card) | no disponible en esta ficha | Hugging Face (referenciado en la model card) |

No se dispone de otros adaptadores LoRA comparables con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un LoRA de identidad, hereda los sesgos del modelo base Krea 2.
- Riesgo de alucinacion visual: los modelos de difusion pueden producir artefactos, deformaciones anatomicas o composiciones incoherentes; no hay datos especificos sobre este adaptador.
- Limitaciones de contexto o idioma: no se documentan idiomas soportados; los prompts de ejemplo estan en ingles.
- Restricciones de licencia: Apache 2.0 en el adaptador; el uso comercial del modelo base Krea 2 depende de la licencia del modelo base, que no se detalla en la informacion proporcionada.
- Caveat importante: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria ni evidencia de calidad aparte de las muestras de la model card.
- El token de activacion "gaswoman" es obligatorio para invocar el concepto; fuera de ese token, el LoRA puede degradar la generacion.
- No se dispone de informacion sobre cuantizacion oficial ni sobre el formato exacto de los pesos (aunque diffusers espera safetensors u equivalentes, no se confirma en la ficha).
- No se ha publicado ninguna comparativa de rendimiento ni evaluacion objetiva con metricas FID, CLIP score u otras.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HNK9179/ts-krea-identity-v2
- Modelo base (referenciado): https://huggingface.co/krea/Krea-2-Raw
- Modelo de inferencia (referenciado): https://huggingface.co/krea/Krea-2-Turbo
- Libreria diffusers: https://github.com/huggingface/diffusers

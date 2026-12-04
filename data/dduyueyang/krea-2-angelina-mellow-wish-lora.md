# dduyueyang/Krea-2-Angelina-Mellow-Wish-LoRA

## Resumen

Krea 2 - Angelina the Mellow Wish (Arknights) LoRA es un adaptador de bajo rango (LoRA) para generacion de imagenes a partir de texto, entrenado sobre el modelo base `krea/Krea-2-Raw`. Lo desarrolla el usuario `dduyueyang` como parte de una coleccion de LoRAs de personajes para Krea 2, y su objetivo es reproducir de forma consistente el personaje Angelina the Mellow Wish (予愿安洁莉娜) del videojuego Arknights, un personaje que el modelo base no conoce de forma fiable.

El adaptador se entrena con `ai-toolkit` en precision `bf16` y con rango `r32/a32`, y se distribuye en formato `safetensors` con un tamano de repositorio de aproximadamente 0,5 GB. Se ofrece en dos checkpoints: uno recomendado en el paso 1000 y una alternativa en el paso 1600. Esta pensado para usarse en ComfyUI junto con el modelo base Krea 2 Raw o con fine-tunes de estilo anime de Krea 2 (probado sobre `krea2_anime_uwu_v2`).

Su relevancia es acotada pero practica: permite a ilustradores y creadores de contenido fan de Arknights generar imagenes coherentes del personaje sin reentrenar el modelo completo, manteniendo la calidad del base y anadiendo un control fino mediante la escala de peso del LoRA y un token de activacion textual. No es un modelo autonomo, sino un complemento que requiere el base Krea 2 Raw y su licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image Krea 2 Raw |
| Parametros totales | no disponible (el LoRA tiene rango 32, alfa 32; el numero exacto de parametros del adaptador no se publica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible para el LoRA; el base se entrena en bf16. El LoRA se distribuye en safetensors |
| Idiomas soportados | no disponibles (los prompts se interpretan en el idioma que soporte el base; la model card esta en ingles) |
| Licencia | krea-2-community-license (Krea 2 Community License Agreement) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alfa 32 entrenado con `ai-toolkit` sobre `krea/Krea-2-Raw` en precision `bf16`. Al ser un LoRA, no modifica la arquitectura del modelo base: inserta matrices de bajo rango en las capas del transformer de difusion para especializar la generacion hacia el personaje objetivo. El repositorio ocupa unos 0,5 GB, coherente con un adaptador de ese rango y no con un modelo completo.

No se detalla en la informacion disponible el numero de imagenes de entrenamiento, la composicion del dataset, el numero de pasos totales ni si hubo tecnicas adicionales como regularizacion o captions automaticos. La model card indica dos checkpoints (paso 1000 recomendado y paso 1600 alternativo), lo que sugiere un entrenamiento de al menos 1600 pasos. Se recomienda un peso de 0,8 a 1,0 (empezando en 0,9 o 1,0) y mantener los LoRAs de estilo fuertes en 0,2 o menos si la cara del personaje se desvia.

## Capacidades

- Generacion de imagenes text-to-image del personaje Angelina the Mellow Wish de Arknights mediante el token de activacion `Angelina the Mellow Wish from Arknights`.
- Control de la intensidad del personaje mediante la escala de peso del LoRA (rango recomendado 0,8-1,0).
- Compatibilidad con el modelo base Krea 2 Raw y con fine-tunes de estilo anime de Krea 2 (probado en `krea2_anime_uwu_v2`).
- Integracion en flujos de ComfyUI, segun las etiquetas de la model card.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio: es exclusivamente un adaptador de generacion de imagenes.
- Capacidades multilingues: no documentadas; dependen del modelo base.

## Casos de uso

- Ilustracion fan de Arknights: generar arte del personaje Angelina the Mellow Wish de forma consistente usando el token de activacion y describiendo vestuario, pose, expresion e iluminacion en el prompt.
- Creacion de variaciones de vestuario y pose: al fijar la identidad del personaje con el LoRA, el prompt puede variar ropa, angulo de camara y escenario sin perder el parecido.
- Prototipado rapido de conceptos para proyectos de fan art: iterar con pesos entre 0,8 y 1,0 para ajustar la fuerza del personaje antes de pasar a un render final.
- Integracion en pipelines de ComfyUI: encadenar el LoRA con otros nodos de upscaling, inpainting o control de estilo para produccion de imagenes en lote.
- Combinacion con LoRAs de estilo anime: usar el LoRA de personaje a peso alto y el de estilo a 0,2 o menos para mantener la cara estable, segun recomienda la model card.
- Generacion de material para comunidades y redes: crear avatares, banners o ilustraciones del personaje con coherencia visual entre piezas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; depende del modelo base Krea 2 Raw y de la precision de carga (bf16 o cuantizaciones del base), no del LoRA, que anade una sobrecarga minima.
- GPU recomendadas: no disponibles en la informacion proporcionada; al ser un LoRA sobre un modelo de difusion, se aplican los requisitos del base Krea 2 Raw.
- Cabe en GPU de consumo: no confirmado; depende del base y de la cuantizacion empleada.
- Opciones de despliegue: ComfyUI (mencionado en la model card); otras opciones no documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea 2 - Angelina the Mellow Wish LoRA | LoRA de personaje sobre Krea 2 Raw | r32/a32 (total no disponible) | no aplica | krea-2-community-license | Hugging Face (0 descargas, 0 likes) |
| Krea-2-Character-LoRAs (coleccion del mismo autor) | Coleccion de LoRAs de personajes sobre Krea 2 Raw | variable | no aplica | krea-2-community-license | Hugging Face |
| Otros LoRAs de personajes para Krea 2 | LoRA de personaje | variable | no aplica | segun autor | no disponible |

No se dispone de datos de rendimiento comparativo entre estos adaptadores en la informacion proporcionada.

## Limitaciones y advertencias

- Es un LoRA, no un modelo autonomo: requiere cargar el modelo base Krea 2 Raw o un fine-tune compatible.
- El parecido del personaje puede degradarse si se combinan LoRAs de estilo con pesos altos; la model card recomienda mantenerlos en 0,2 o menos.
- Riesgo de deriva facial y de sobreajuste al estilo del dataset de entrenamiento, no documentado.
- Sesgos conocidos: no documentados; al depender del base, hereda los sesgos de este.
- Riesgo de alucinacion visual: el modelo puede generar detalles incorrectos del personaje o del vestuario si el prompt no es preciso.
- Idiomas soportados no documentados; los prompts en idiomas distintos del ingles pueden funcionar peor.
- Licencia krea-2-community-license: el uso comercial esta sujeto a los terminos de la Krea 2 Community License Agreement; es necesario revisar el archivo LICENSE y NOTICE.txt antes de usarlo en produccion.
- Proyecto independiente no afiliado ni respaldado por Krea, segun indica la propia model card.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/dduyueyang/Krea-2-Angelina-Mellow-Wish-LoRA
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Coleccion de LoRAs de personajes del autor: https://huggingface.co/dduyueyang/Krea-2-Character-LoRAs
- Licencia Krea 2: https://krea.ai/krea-2-licensing
- Repositorio de ai-toolkit: no disponible en la informacion proporcionada

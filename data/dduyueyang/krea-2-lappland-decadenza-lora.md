# dduyueyang/Krea-2-Lappland-Decadenza-LoRA

## Resumen

Krea 2 - Lappland the Decadenza (Arknights) LoRA es un adaptador de bajo rango (LoRA) para generacion de imagenes a partir de texto, disenado para reproducir el personaje Lappland the Decadenza (荒芜拉普兰德) del videojuego movil Arknights. Lo publica el usuario dduyueyang como derivado comunitario del modelo base krea/Krea-2-Raw, un modelo de difusion text-to-image de la familia Krea 2. El adaptador se entrena con la herramienta ai-toolkit en precision bf16 y con rango/alhpa 32 (r32/a32), y se distribuye en formato safetensors con un tamano de repositorio de aproximadamente 0,5 GB.

El modelo resuelve un problema muy concreto: la consistencia de personaje en flujos de generacion de imagenes con Krea 2. En lugar de describir el personaje con prompt engineering extenso, el LoRA inyecta los rasgos visuales del personaje mediante una palabra de activacion ("Lappland the Decadenza from Arknights"). Esta pensado para integrarse en ComfyUI y en pipelines de Stable Diffusion-like con el modelo base Krea 2 Raw o fine-tunes anime de Krea 2.

Es relevante ahora porque los LoRA de personaje son el mecanismo estandar para produccion de contenido fan-art, ilustracion y assets de videojuego con modelos de difusion abiertos. Al ser un adaptador pequeno, se puede cargar junto al modelo base sin reentrenar y con un coste de VRAM adicional minimo. La ficha se basa exclusivamente en la informacion publicada en la model card; los datos no disponibles se indican explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image Krea 2 Raw |
| Parametros totales | no disponible (repo de ~0,5 GB; rango r32/a32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a difusion text-to-image) |
| Tipos de cuantizacion | no disponible; pesos entrenados en bf16 |
| Idiomas soportados | no disponible (prompts en lenguaje natural; la model card esta en ingles) |
| Licencia | krea-2-community-license (Krea 2 Community License Agreement) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alfa 32 (r32/a32) entrenado sobre krea/Krea-2-Raw con la herramienta ai-toolkit en precision bf16. No se especifica en la model card el numero de pasos totales, el tamano del dataset de imagenes del personaje, la composicion del dataset ni si se aplicaron tecnicas de regularizacion o captions automaticos. Se ofrecen dos checkpoints: el recomendado en el paso 1600 (`krea2_lappland_decadenza.safetensors`) y una alternativa en el paso 1400 (`krea2_lappland_decadenza_000001400.safetensors`).

El modelo base Krea 2 Raw es un modelo de difusion text-to-image; la model card no detalla su arquitectura interna (backbone, VAE, text encoder), por lo que esos datos se consideran no disponibles en esta ficha. El LoRA modifica los pesos del modelo base para sesgar la generacion hacia la apariencia del personaje, sin cambiar la arquitectura subyacente.

## Capacidades

- Generacion de imagenes text-to-image del personaje Lappland the Decadenza (Arknights) mediante la palabra de activacion "Lappland the Decadenza from Arknights".
- Control de outfit, pose, expresion e iluminacion mediante prompt, colocando el trigger al inicio.
- Compatible con el modelo base Krea 2 Raw y con fine-tunes anime de Krea 2 (probado en `krea2_anime_uwu_v2`).
- Ajuste de intensidad del efecto mediante peso del LoRA entre 0,8 y 1,0 (recomendado empezar en 0,9 o 1,0).
- Integracion en ComfyUI (tag `comfyui` en la model card).
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio: es un adaptador de generacion de imagen.
- Capacidades multilingues: no disponible; depende del text encoder del modelo base.

## Casos de uso

- Ilustracion fan-art de Arknights: generar imagenes del personaje con poses y escenarios variados usando el trigger y describiendo el resto de la escena en el prompt.
- Produccion de assets para mods o contenido derivado: crear retratos y sprites consistentes del personaje para proyectos comunitarios no comerciales sujetos a la licencia Krea 2.
- Iteracion de diseno de personaje: comparar variantes de outfit y expresion manteniendo la identidad visual gracias al LoRA, con peso ajustable entre 0,8 y 1,0.
- Composicion de escenas multi-personaje: combinar este LoRA con otros LoRA de personaje en ComfyUI, manteniendo los LoRA de estilo en valores bajos (<= 0,2) para evitar deriva facial.
- Generacion por lotes en pipelines de ComfyUI: automatizar la produccion de un set de imagenes del personaje con prompts parametrizados para un catalogo o galeria.
- Pruebas de estilo sobre fine-tunes anime: aplicar el LoRA sobre `krea2_anime_uwu_v2` para evaluar como se comporta el personaje bajo distintos estilos base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. El adaptador ocupa ~0,5 GB en disco; la VRAM depende del modelo base Krea 2 Raw y de la resolucion de generacion, datos no publicados.
- GPU recomendadas: no disponible. Al ser un LoRA sobre un modelo de difusion, se requiere la VRAM del modelo base completo mas el adaptador.
- Cabe en GPU consumer: no disponible; depende del modelo base Krea 2 Raw.
- Opciones de despliegue: ComfyUI (mencionado en la model card); otros entornos de difusion no confirmados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea 2 - Lappland the Decadenza LoRA (este) | LoRA de personaje sobre Krea 2 Raw | no disponible (r32/a32, ~0,5 GB) | no aplica | krea-2-community-license | Hugging Face |
| Krea 2 Raw (base) | Modelo de difusion text-to-image | no disponible | no aplica | Krea 2 Community License | Hugging Face (krea/Krea-2-Raw) |
| Otros LoRA de personaje de la coleccion dduyueyang | LoRA de personaje sobre Krea 2 Raw | no disponible | no aplica | krea-2-community-license | Hugging Face (Krea-2-Character-LoRAs) |

No se dispone de datos de benchmarks ni de otros LoRA de personaje comparables con metricas publicadas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no documentados en la model card; al entrenarse sobre imagenes de un personaje concreto, puede reproducir sesgos estilisticos del dataset no especificado.
- Alucinacion visual: posible deriva facial si se combinan LoRA de estilo con peso alto; la model card recomienda mantener los LoRA de estilo en <= 0,2.
- Limitaciones de contexto o idioma: no disponible; el rendimiento depende del text encoder del modelo base.
- Licencia: krea-2-community-license; es un derivado comunitario no afiliado ni respaldado por Krea. Verificar los terminos antes de cualquier uso comercial.
- Caveat de produccion: el autor indica que el LoRA esta probado sobre Krea 2 Raw y `krea2_anime_uwu_v2`; el comportamiento en otros fine-tunes no esta garantizado.
- Sin descargas ni likes en el momento de la consulta (0/0), lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/dduyueyang/Krea-2-Lappland-Decadenza-LoRA
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Coleccion de LoRA de personaje: https://huggingface.co/dduyueyang/Krea-2-Character-LoRAs
- Licencia Krea 2: https://krea.ai/krea-2-licensing
- Ficheros de licencia y aviso en el repo: LICENSE, NOTICE.txt

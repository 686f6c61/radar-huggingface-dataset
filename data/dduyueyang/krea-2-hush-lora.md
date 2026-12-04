# dduyueyang/Krea-2-Hush-LoRA

## Resumen

Krea 2 - Hush es un LoRA de personaje para el modelo de difusion texto-a-imagen Krea 2 Raw, desarrollado por el usuario dduyueyang. El adaptador incorpora el personaje Hush (遐思) del videojuego VALORANT al repertorio visual del modelo base, de modo que el modelo puede generar imagenes coherentes de dicho personaje a partir de descripciones textuales. Se entrena sobre krea/Krea-2-Raw en precision bf16 con un rango de adaptacion r16/a16 mediante la herramienta ai-toolkit.

El problema que resuelve es concreto: los modelos de difusion generalistas no conocen personajes de nicho como los agentes de VALORANT, y este LoRA inyecta esa identidad visual (rostro, vestuario y estilo del personaje) sin necesidad de reentrenar el modelo completo. Es relevante para creadores de contenido, ilustradores y equipos de fan art que necesitan consistencia de personaje en flujos de trabajo con ComfyUI.

El repositorio es pequeno (0,2 GB) y contiene unicamente los pesos del adaptador, no el modelo base. La licencia es la Krea 2 Community License, y el autor declara explicitamente que se trata de un derivado comunitario independiente no afiliado ni respaldado por Krea. No se han publicado datos de arquitectura interna del modelo base, numero de parametros ni longitud de contexto en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion texto-a-imagen (base: Krea 2 Raw); rango r16/a16 |
| Parametros totales | no disponible (adaptador LoRA; el modelo base no declara cifra) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion; condicionamiento por prompt de longitud variable) |
| Tipos de cuantizacion | no disponible para el LoRA; pesos en bf16 para el entrenamiento, safetensors para distribucion |
| Idiomas soportados | no disponible (el prompting se documenta en ingles) |
| Licencia | Krea 2 Community License Agreement (license: other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 16 (r16/a16) entrenado sobre el checkpoint Krea 2 Raw en bf16. Se genero con ai-toolkit, el framework de entrenamiento de adaptadores habitual en el ecosistema de difusion, y se distribuye en formato safetensors. El repositorio incluye dos checkpoints: el recomendado en el paso 800 (krea2_hush_000000800.safetensors) y una alternativa en el paso 600 (krea2_hush_000000600.safetensors).

No se especifican en la informacion disponible el numero de imagenes de entrenamiento, la composicion del dataset, el numero de pasos totales del entrenamiento ni si se aplicaron tecnicas adicionales como regularizacion o captions automaticos. El unico detalle tecnico declarado es la configuracion de rango y la herramienta empleada.

## Capacidades

- Generacion de imagenes texto-a-imagen del personaje Hush de VALORANT sobre el modelo base Krea 2.
- Inyeccion de identidad de personaje consistente (rostro, vestuario, expresion) mediante el trigger "Hush from VALORANT".
- Compatibilidad con fine-tunes de anime del modelo base, probado sobre krea2_anime_uwu_v2.
- Control de intensidad del efecto mediante peso del LoRA ajustable entre 0,8 y 1,0.
- Composicion con otros LoRAs de estilo, con recomendacion de mantener los de estilo fuerte en valores bajos (0,2 o menos) para evitar deriva facial.
- Flujo de trabajo integrable en ComfyUI.
- No soporta tool calling, razonamiento multi-paso ni capacidades de agente: es un adaptador de generacion de imagen.

## Casos de uso

- Fan art de VALORANT con consistencia de personaje: usar el trigger "Hush from VALORANT" al inicio del prompt y describir despues vestuario, pose, expresion e iluminacion para obtener imagenes coherentes del agente en distintas escenas.
- Creacion de ilustraciones para comunidades y redes: el LoRA permite generar variaciones de Hush con el peso recomendado de 0,9 a 1,0, manteniendo la identidad visual entre publicaciones de una misma serie.
- Prototipado de disenos de personaje en produccion de contenido: combinado con el modelo base Krea 2 Raw, sirve para explorar poses y encuadres antes de encargar ilustracion final.
- Integracion en pipelines de ComfyUI: al ser un safetensors de 0,2 GB, se carga como nodo LoRA en flujos existentes de texto-a-imagen sin cambiar la infraestructura.
- Combinacion con fine-tunes de anime: sobre krea2_anime_uwu_v2 se obtiene un estilo anime con el personaje integrado, util para proyectos de ilustracion de estilo japones.
- Generacion de material para mods o contenido derivado de videojuegos: permite producir arte conceptual y assets visuales del personaje para proyectos comunitarios, respetando los terminos de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa 0,2 GB en disco, pero requiere cargar el modelo base Krea 2 Raw completo para inferencia.
- VRAM estimada: no disponible para el modelo base; el LoRA anade una sobrecarga minima sobre los requisitos del checkpoint base.
- GPU recomendadas: no disponibles en la informacion proporcionada; depende del modelo base.
- Compatibilidad con GPU de consumo: no confirmada; depende de los requisitos del modelo base Krea 2 Raw.
- Opciones de despliegue: ComfyUI (documentado por el autor); otros entornos compatibles con safetensors y LoRA no se detallan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Trigger | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea 2 - Hush LoRA | LoRA de personaje | Krea 2 Raw | "Hush from VALORANT" | Krea 2 Community License | Hugging Face (dduyueyang) |
| Krea 2 Character LoRAs (coleccion del mismo autor) | Coleccion de LoRAs de personaje | Krea 2 Raw | Variable por personaje | Krea 2 Community License | Hugging Face (dduyueyang/Krea-2-Character-LoRAs) |
| Alternativas de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado con otros adaptadores de personaje para el mismo modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al tratarse de un personaje de videojuego, el LoRA puede reproducir sesgos de representacion del material de entrenamiento original.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar detalles anatomicos o de vestuario inconsistentes, especialmente con pesos altos o prompts ambiguos.
- Deriva facial: el autor advierte que el rostro puede desviarse si se combinan LoRAs de estilo fuerte; recomienda mantenerlos en 0,2 o menos.
- Limitaciones de idioma: el prompting se documenta en ingles; no hay informacion sobre calidad con prompts en castellano.
- Restricciones de licencia: se distribuye bajo la Krea 2 Community License Agreement, con terminos adicionales en NOTICE.txt y en krea.ai/krea-2-licensing; es necesario revisar las condiciones de uso comercial antes de emplearlo en produccion.
- Afiliacion: derivado comunitario independiente, no afiliado ni respaldado por Krea.
- Propiedad intelectual: el personaje Hush pertenece a Riot Games; el uso del LoRA no otorga derechos sobre el personaje.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dduyueyang/Krea-2-Hush-LoRA
- Coleccion completa de LoRAs de personaje: https://huggingface.co/dduyueyang/Krea-2-Character-LoRAs
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Licencia Krea 2: https://krea.ai/krea-2-licensing
- ai-toolkit (herramienta de entrenamiento): no disponible en la informacion proporcionada

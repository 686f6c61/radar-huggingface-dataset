# dduyueyang/Krea-2-Mitya-LoRA

## Resumen

Krea 2 - Mitya es un LoRA de personaje para el modelo de generación de imágenes Krea 2 Raw, publicado por el usuario dduyueyang en Hugging Face. Se trata de un adaptador de bajo rango (rank 16, alpha 16) entrenado con la herramienta ai-toolkit sobre el checkpoint base en bf16, cuyo objetivo es reproducir de forma fiable al personaje Mitya (米提亚) del videojuego Genshin Impact en imágenes generadas por texto.

El modelo no es un modelo fundacional autónomo: requiere cargar Krea 2 Raw o un fine-tune de anime derivado de este (el autor indica que lo probó con krea2_anime_uwu_v2) para funcionar. Su relevancia es práctica para la comunidad de creación de contenido fan art y pipelines de generación de imágenes en ComfyUI, donde los LoRA de personaje permiten fijar identidades visuales concretas sin reentrenar el modelo completo.

El repositorio ocupa 0,2 GB y contiene pesos en formato safetensors. La ficha se basa exclusivamente en la información pública disponible en la model card; no se han publicado especificaciones del modelo base ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Krea 2 Raw, modelo de difusión text-to-image |
| Parametros totales | no disponible (adaptador LoRA; el modelo base no publica cifras en la información disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; no disponible) |
| Tipos de cuantizacion | no disponible (el LoRA se distribuye en safetensors; el base se entrena en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Krea 2 Community License Agreement |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 (r16/a16) entrenado sobre krea/Krea-2-Raw en precisión bf16 mediante ai-toolkit. El entrenamiento se realizó en pasos incrementales: el repositorio ofrece dos checkpoints, el recomendado en el paso 1000 (krea2_mitya.safetensors) y una alternativa en el paso 800 (krea2_mitya_000000800.safetensors). No se detalla en la model card el número de imágenes de entrenamiento, la composición del dataset, el número de tokens vistos ni si se aplicaron técnicas de regularización o RLHF (no aplicable en este tipo de adaptadores).

La innovación técnica se limita al propio mecanismo LoRA: se inyectan matrices de bajo rango en las capas del modelo base para especializarlo en un concepto concreto (el personaje Mitya) manteniendo el resto de pesos congelados. El autor recomienda usar el trigger "Mitya from Genshin Impact" al inicio del prompt y mantener los LoRA de estilo fuertes en valores bajos (0,2 o menos) si la identidad facial del personaje se degrada.

## Capacidades

- Generación de imágenes text-to-image del personaje Mitya (Genshin Impact) a partir de descripciones textuales.
- Control de indumentaria, pose, expresión y iluminación mediante prompt, según las instrucciones del autor.
- Compatibilidad con ComfyUI y con el ecosistema de Krea 2.
- Combinación con otros LoRA (estilo, anime) con ponderaciones ajustables; el autor advierte de que los LoRA de estilo deben mantenerse en 0,2 o menos para evitar deriva facial.
- Funciona sobre el modelo base Krea 2 Raw y sobre fine-tunes de anime derivados (probado con krea2_anime_uwu_v2).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de entrada; es exclusivamente un adaptador de generación de imagen.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Creación de fan art de Genshin Impact: el LoRA permite generar ilustraciones del personaje Mitya con una identidad visual consistente, usando el trigger al inicio del prompt y ajustando la ponderación entre 0,8 y 1,0.
- Producción de contenido para comunidades de videojuegos: generación por lotes de imágenes de personaje para wikis, foros o redes sociales, manteniendo coherencia entre distintas poses y escenarios.
- Diseño de personajes derivados y variantes: combinando el LoRA con prompts de indumentaria y expresión se pueden explorar versiones alternativas del personaje sin perder el parecido facial.
- Integración en pipelines de ComfyUI: el adaptador se carga como nodo LoRA dentro de flujos de trabajo existentes de Krea 2, lo que facilita su uso en automatizaciones de generación de imágenes.
- Prototipado rápido de ilustraciones para proyectos de ficción o cómics fan: el modelo permite iterar sobre composiciones y ángulos antes de encargar arte final.
- Pruebas de concepto de personalización de modelos: sirve como ejemplo práctico de entrenamiento de LoRA de personaje con ai-toolkit a r16/a16, útil para desarrolladores que quieran replicar el flujo con otros personajes.
- Generación de material promocional o decorativo no comercial dentro de los términos de la licencia comunitaria de Krea 2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Krea 2 Raw, no del adaptador LoRA (0,2 GB de pesos).
- GPU recomendadas: no disponibles; el autor no especifica requisitos de hardware.
- Cabe en GPU de consumo: no confirmado; el adaptador en sí es ligero, pero el modelo base determina el requisito real de VRAM.
- Opciones de despliegue: ComfyUI es el entorno indicado por el autor; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea 2 - Mitya LoRA (este) | LoRA de personaje sobre Krea 2 Raw | no disponible (r16/a16) | no aplica | Krea 2 Community License | Hugging Face, 0 descargas |
| Krea-2-Character-LoRAs (colección del mismo autor) | Colección de LoRA de personajes sobre Krea 2 | no disponible | no aplica | Krea 2 Community License | Hugging Face |
| Otros LoRA de personaje para Krea 2 | Adaptadores de bajo rango | no disponible | no aplica | según autor | no disponible |

No se dispone de datos de rendimiento comparativo entre estos adaptadores en la información proporcionada.

## Limitaciones y advertencias

- Modelo dependiente: no funciona de forma autónoma; requiere Krea 2 Raw o un fine-tune compatible como base.
- Riesgo de deriva facial si se combina con LoRA de estilo con ponderaciones altas; el autor recomienda mantenerlos en 0,2 o menos.
- Sensibilidad al prompt: el trigger "Mitya from Genshin Impact" debe colocarse primero y la ponderación del LoRA ajustarse entre 0,8 y 1,0; fuera de ese rango la calidad puede degradarse.
- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinación visual: propio de los modelos de difusión; puede generar detalles inconsistentes del personaje o del atuendo.
- Restricciones de licencia: se distribuye bajo la Krea 2 Community License Agreement, que puede imponer condiciones al uso comercial; es necesario revisar LICENSE y NOTICE.txt, así como https://krea.ai/krea-2-licensing.
- El autor declara que es un derivado comunitario independiente, no afiliado ni respaldado por Krea.
- Sin métricas de calidad publicadas, sin descargas ni valoraciones que permitan validar su rendimiento en producción.
- No se especifican limitaciones de idioma ni de resolución de imagen en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dduyueyang/Krea-2-Mitya-LoRA
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Colección de LoRA de personajes del autor: https://huggingface.co/dduyueyang/Krea-2-Character-LoRAs
- Licencia Krea 2: https://krea.ai/krea-2-licensing

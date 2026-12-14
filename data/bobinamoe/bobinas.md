# bobinamoe/bobinas

## Resumen

Bobinas es un LoRA de difusión text-to-image para el personaje original Bobina (Queen of the Crash), creado por Vibekilla (Kyle Allen Escue) y publicado bajo la organización bobinamoe en Hugging Face. El repositorio se distribuye en formato diffusers con la plantilla `template:diffusion-lora` y un tamaño de 7,8 GB, lo que sugiere que incluye los pesos del LoRA junto con recursos asociados (imágenes de ejemplo, metadatos y posiblemente checkpoints base o ficheros auxiliares).

El modelo está marcado explícitamente como retirado y sin mantenimiento: el autor redirige a `BobinaCouncil/Bobina-Anima-LoRA` como versión oficial activa. La licencia es "other", con términos definidos en bobina.moe/ip que permiten uso fan no comercial y exigen licencia escrita separada para uso comercial. El trigger histórico es `BOBINA` (el actual es `bobina`).

Su relevancia es limitada fuera del ecosistema del personaje: se trata de un LoRA de nicho para generar ilustraciones consistentes de Bobina, no de un modelo de propósito general. Se documenta aquí por rigor, advirtiendo de su estado obsoleto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de difusión (text-to-image) sobre modelo base no especificado |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a modelos de difusión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompts en inglés en los ejemplos) |
| Licencia | other (Bobina LoRA Non-Commercial License; uso comercial requiere licencia escrita) |
| Formato de pesos | diffusers (repositorio de 7,8 GB) |

## Arquitectura y entrenamiento

Se trata de un LoRA (Low-Rank Adaptation) para un modelo de difusión text-to-image, cargado mediante la librería `diffusers`. La model card no especifica el modelo base sobre el que se aplica el adaptador, ni el número de pasos de entrenamiento, ni la composición del dataset, ni si se emplearon técnicas como DreamBooth, fine-tuning con captions o regularización.

El trigger word histórico es `BOBINA`. Los ejemplos de la model card muestran prompts en inglés describiendo escenas variadas del personaje (trincheras, uniforme de cruzado, casco minero, escena romántica), lo que indica que el LoRA se entrenó para preservar la identidad del personaje en contextos diversos. No hay información pública sobre hiperparámetros, rank del LoRA ni resolución de entrenamiento.

## Capacidades

- Generación de imágenes text-to-image del personaje Bobina con consistencia de identidad.
- Aplicación de estilos y escenarios variados mediante prompts en inglés (uniformes, entornos, poses).
- Integración con pipelines de `diffusers` mediante carga de adaptadores LoRA.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de texto.
- No hay soporte multilingüe documentado; los ejemplos usan inglés.
- Capacidad de composición de escenas complejas limitada por el modelo base subyacente (no especificado).

## Casos de uso

- Ilustración de fan art del personaje Bobina: el LoRA permite generar imágenes consistentes del personaje en escenas nuevas sin reentrenar, usando el trigger `BOBINA` en el prompt.
- Creación de material promocional para la comunidad Bobina Council: banners, avatares y piezas gráficas para redes, siempre dentro del uso fan no comercial permitido por la licencia.
- Prototipado visual de narrativa transmedia: generar escenas ilustrativas para relatos o cómics del personaje manteniendo coherencia de diseño entre viñetas.
- Generación de variaciones de vestuario y ambientación: los ejemplos de la model card (cruzado, minero, trincheras) demuestran la capacidad de adaptar el personaje a contextos históricos o temáticos.
- Experimentación con pipelines LoRA en diffusers: útil como caso de estudio para desarrolladores que quieran entender la carga y el uso de adaptadores LoRA con triggers personalizados.
- Archivado histórico del personaje: el repositorio conserva pesos de una versión antigua con DOI persistente (10.57967/hf/7876), útil para trazabilidad de versiones del personaje.
- No se recomienda su uso en producción comercial: la licencia exige autorización escrita del titular y el modelo está retirado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; depende del modelo base de difusión sobre el que se aplique el LoRA (no especificado). El repositorio ocupa 7,8 GB en disco.
- GPU recomendadas: no disponible. Para LoRA de difusión en general se suele requerir una GPU con al menos 8-12 GB de VRAM, pero este dato no está confirmado para este modelo.
- Compatibilidad con GPU de consumo: no confirmada; depende del modelo base.
- Opciones de despliegue: `diffusers` (librería declarada). No se documentan soportes para ComfyUI, Automatic1111, vLLM, llama.cpp ni Ollama (no aplican a difusión en la mayoría de casos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|
| bobinamoe/bobinas (este) | LoRA de difusión | Retirado, sin mantenimiento | other (no comercial) | Hugging Face, 174 descargas |
| BobinaCouncil/Bobina-Anima-LoRA | LoRA de difusión | Activo, mantenido | Bobina LoRA Non-Commercial License | Hugging Face (recomendado por el autor) |
| Otros LoRA de personajes | LoRA de difusión | Variable | Variable | Hugging Face, Civitai, etc. |

El único comparable directo documentado es `BobinaCouncil/Bobina-Anima-LoRA`, que el propio autor señala como reemplazo oficial. No se dispone de datos de parámetros, contexto ni benchmarks para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo retirado y sin mantenimiento: el autor recomienda migrar a `BobinaCouncil/Bobina-Anima-LoRA`.
- Licencia restrictiva: uso fan no comercial permitido; uso comercial requiere licencia escrita del titular (Kyle Allen Escue).
- El DOI del repositorio no otorga derechos sobre el personaje, nombre, diseño, artwork, lore ni marcas registradas (BOBINA® — U.S. Reg. No. 8520243).
- Modelo base no especificado: sin esa información no se puede determinar la calidad, resolución ni requisitos reales de inferencia.
- Riesgo de alucinación visual y artefactos propio de los modelos de difusión, agravado por el desconocimiento del checkpoint base.
- Sesgos: no documentados; al ser un LoRA de personaje, los sesgos dependen del dataset de entrenamiento (no publicado) y del modelo base.
- Idiomas: solo se documentan prompts en inglés; el soporte multilingüe no está verificado.
- Restricciones de prompt: la model card incluye un ejemplo con contenido sensible (conflicto bélico); el uso debe respetar las políticas de contenido de la plataforma de despliegue.
- Tamaño del repositorio (7,8 GB) puede deberse a recursos auxiliares; no se detalla la composición interna.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bobinamoe/bobinas
- DOI: https://doi.org/10.57967/hf/7876
- Modelo oficial recomendado: https://huggingface.co/BobinaCouncil/Bobina-Anima-LoRA
- Página de propiedad intelectual: https://bobina.moe/ip
- Sitio del proyecto: https://bobina.moe
- Librería diffusers: https://github.com/huggingface/diffusers

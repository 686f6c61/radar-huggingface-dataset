# Ihitplayzyt/asanagi-yori-anima-lora

## Resumen

Asanagi Yori Anima LoRA es un adaptador de bajo rango (LoRA) para generación de imágenes a partir de texto, publicado por el usuario Ihitplayzyt sobre el modelo base circlestone-labs/Anima. Su función es fijar el aspecto de un personaje concreto, denominado AzYori en los ejemplos de la model card: pelo negro, ojos azules y el rasgo característico de "hair intakes", junto con un estilo de ilustración anime detallada.

El repositorio ocupa 0,1 GB y se distribuye en formato compatible con la librería diffusers, con plantilla `diffusion-lora`. Es un adaptador pequeño, no un modelo completo: requiere cargar el modelo base Anima y aplicar el LoRA encima. Su relevancia práctica es acotada al campo del arte generativo y a la personalización de personajes; no es un modelo de lenguaje ni un sistema de razonamiento.

La ficha refleja únicamente los datos disponibles en la información de Hugging Face y en la model card. Los datos de arquitectura interna del modelo base, dataset de entrenamiento y benchmarks no se han publicado en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusión circlestone-labs/Anima |
| Parametros totales | no disponible (el repositorio ocupa 0,1 GB; no se detalla el número de parámetros del adaptador) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de generación de imágenes, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; las prompts de ejemplo están en inglés) |
| Licencia | GPL-3.0 |
| Formato de pesos | no disponible (repositorio de diffusers; no se especifica si hay safetensors, GGUF u otros) |

## Arquitectura y entrenamiento

El artefacto es un LoRA de difusión para text-to-image, etiquetado con `template:diffusion-lora` y base `circlestone-labs/Anima`. La arquitectura subyacente corresponde al modelo de difusión Anima, del que no se ofrecen detalles en el repositorio: ni tipo de backbone (UNet o DiT), ni número de parámetros, ni resolución nativa de entrenamiento.

No hay información sobre el dataset de entrenamiento, el número de pasos, la tasa de aprendizaje, la composición de las imágenes ni el uso de técnicas como regularización o captions específicos. La model card se limita a ejemplos de prompts con el token de activación "AzYori" y una prompt negativa reutilizada en todos los casos (`lowres, blurry, bad anatomy, ...`, entre otros).

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) mediante pipeline de diffusers.
- Aplicación de un personaje concreto mediante el token de activación "AzYori", con rasgos consistentes: pelo negro, ojos azules, "hair intakes".
- Estilo de ilustración anime detallada, con ejemplos de escenas de interior (pastelería, aula, cafetería), paisajes urbanos y vestuario variado (uniforme escolar, vestido de escenario, traje oscuro).
- Composición controlada mediante prompts descriptivos largos: planos (close-up, full body, wide shot), iluminación, paleta de color y fondo.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües declaradas ni modos especiales de pensamiento (no aplica a un LoRA de difusión).
- No hay evidencia de soporte de control de pose, depth, img2img o inpainting en la documentación disponible.

## Casos de uso

- Ilustración de personaje consistente: usar el token "AzYori" en prompts para mantener el mismo aspecto en distintas escenas (retrato, cuerpo entero, paisaje), útil para proyectos de cómic o novela visual.
- Generación de fondos temáticos con personaje: los ejemplos de la model card muestran interiores de pastelería, aulas y cafeterías; el adaptador se usa igual que el modelo base con el token añadido.
- Prototipado de portadas y arte promocional: prompts largos con control de plano e iluminación permiten iterar variantes rápidas antes de encargar arte final.
- Creación de assets para juegos o visual novels: combinar el LoRA con el modelo base Anima para generar expresiones y poses del personaje (los ejemplos incluyen caras sonrientes, pensativas y avergonzadas).
- Exploración de estilo anime en entornos ComfyUI: la model card incluye imágenes generadas en ComfyUI, por lo que el flujo de trabajo esperado es el de ese entorno con el modelo base cargado.
- Experimentación en arte generativo: como adaptador pequeño (0,1 GB), es ligero de cargar y sirve para probar el efecto del token de activación sin reentrenar el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma específica. Depende del modelo base circlestone-labs/Anima, cuyo tamaño no se detalla en el repositorio.
- Adaptador LoRA: 0,1 GB en disco; su carga añade un consumo de VRAM mínimo sobre el modelo base.
- GPU recomendadas: no disponible. Al no conocerse el tamaño del modelo base, no se puede indicar si cabe en GPU de consumo (RTX 4090, 3090, etc.) ni qué VRAM requiere.
- Opciones de despliegue: librería diffusers (declarada en el repositorio) y ComfyUI (las imágenes de ejemplo llevan el prefijo `ComfyUI_`). Otras opciones no están documentadas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, este adaptador solo es utilizable junto con su base declarada, circlestone-labs/Anima, y no se han facilitado datos de otros LoRA de personaje para comparar parámetros, contexto, rendimiento ni licencia.

## Limitaciones y advertencias

- Es un LoRA de difusión, no un modelo de lenguaje: no genera texto, código ni razonamiento; no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- Requiere el modelo base circlestone-labs/Anima; sin él, el adaptador no funciona. No se documenta compatibilidad con otras bases.
- La licencia GPL-3.0 es copyleft: el uso comercial puede verse condicionado por las obligaciones de la licencia (distribución del código fuente en obras derivadas). Conviene revisar el alcance antes de integrarlo en un producto.
- Riesgo de artefactos propios de la generación de imágenes: la prompt negativa de ejemplo incluye `lowres`, `bad anatomy`, `extra fingers`, `watermark`, etc., lo que indica que estos defectos son esperables sin filtrado.
- No hay información sobre sesgos, datos de entrenamiento ni procedencia de las imágenes; pueden existir sesgos de estilo o representación no documentados.
- Los ejemplos incluyen una prompt con contenido de desnudez parcial (`cleavage`, `see-through`); el uso en producción debe filtrarse según políticas de contenido.
- No se documenta el idioma de los prompts; todos los ejemplos están en inglés, y no se confirma el comportamiento con prompts en castellano.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ihitplayzyt/asanagi-yori-anima-lora
- Modelo base: https://huggingface.co/circlestone-labs/Anima

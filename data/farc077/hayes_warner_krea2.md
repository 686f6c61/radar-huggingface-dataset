# farc077/Hayes_Warner_KREA2

## Resumen

Hayes_Warner_KREA2 es un adaptador LoRA de generación de imagen a partir de texto (text-to-image) entrenado por el usuario farc077 sobre el modelo base krea/Krea-2-Raw. El adaptador está orientado a reproducir la apariencia de una persona concreta, identificada en la model card como la actriz Hayes Warner, y se activa mediante la palabra clave H4Y3SW. Se trata de un LoRA de tipo oneshot, generado con la herramienta oneshotlora.com a partir de un conjunto reducido de imágenes de referencia.

El repositorio es de tamaño reducido (0,2 GB), lo que es coherente con un adaptador LoRA y no con un modelo completo. No se proporcionan datos sobre arquitectura interna, número de parámetros del adaptador, resolución de entrenamiento ni parámetros de rank, más allá de la referencia al modelo base. La licencia declarada es "other", sin texto de licencia adicional en la información disponible.

Su relevancia es limitada y acotada: se publica como ejemplo de personalización rápida de un modelo de difusión mediante LoRA de un solo paso, útil para quien quiera replicar el flujo de trabajo con la herramienta citada o evaluar la fidelidad de identidad conseguida con este tipo de adaptadores. No hay descargas ni valoraciones registradas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base de difusion krea/Krea-2-Raw |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos de la model card) |
| Licencia | other |
| Formato de pesos | no disponible (repositorio de 0,2 GB; formato de safetensors no confirmado en la informacion) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del adaptador ni del modelo base en la información proporcionada. El adaptador se declara como LoRA y se asocia al modelo base krea/Krea-2-Raw, por lo que hereda la arquitectura de difusión de dicho modelo, cuyos detalles (tipo de backbone, número de parámetros, resolución nativa) no se especifican aquí.

El entrenamiento se realizó mediante la plataforma oneshotlora.com, según indica la propia model card, lo que sugiere un ajuste de un solo paso con un conjunto pequeño de imágenes de la persona objetivo. No se documentan el número de imágenes, el número de pasos, la tasa de aprendizaje, el rango del LoRA ni si hubo regularización o data augmentation.

## Capacidades

- Generación de imágenes fotorrealistas de una persona concreta (la actriz Hayes Warner) condicionada por texto mediante la palabra clave H4Y3SW.
- Control de vestuario y escenario mediante prompts descriptivos en inglés, como se aprecia en los ejemplos de la model card (camisa formal blanca con blazer negro en oficina, vestido rosa pastel con cárdigan en un campo de hierba, camiseta blanca con vaqueros ante una pared).
- Composición de escena y pose descritas en lenguaje natural (de pie, sentada, mirando a cámara).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües no confirmadas; los prompts de ejemplo están en inglés.

## Casos de uso

- Generación de retratos consistentes de personaje: usando la palabra clave H4Y3SW junto con descripciones de vestuario y entorno, se obtienen variaciones de una misma identidad para proyectos de storyboard o previsualización.
- Pruebas de vestuario virtual: el adaptador permite cambiar prendas (camisa formal, vestido, camiseta) manteniendo la identidad, útil para explorar estilismos antes de una sesión fotográfica.
- Creación de material para moodboards y referencias de dirección de arte: los prompts de la model card sirven como plantilla para generar escenas en oficina, exteriores o estudio.
- Evaluación comparativa de adaptadores oneshot: el repositorio permite medir la fidelidad de identidad y la flexibilidad de prompts de un LoRA entrenado con un flujo rápido frente a otros métodos.
- Integración en pipelines de ComfyUI: los ejemplos de la model card referencian salidas de ComfyUI, por lo que el adaptador está pensado para cargarse en ese entorno junto al modelo base Krea-2-Raw.
- Docencia y demostración de LoRA en difusión: sirve como caso práctico de personalización de un modelo text-to-image con un único token disparador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Depende del modelo base krea/Krea-2-Raw, cuyos requisitos no se detallan aquí; el adaptador en sí ocupa 0,2 GB en disco.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: la model card referencia salidas generadas en ComfyUI, por lo que ComfyUI es el entorno de uso documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un LoRA de difusión en este contexto).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia estructural, cualquier otro LoRA de identidad entrenado sobre krea/Krea-2-Raw sería comparable en categoría, pero no se han encontrado datos de alternativas concretas en la búsqueda.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hayes_Warner_KREA2 | no disponible | no aplica | no disponible | other | Hugging Face (0 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo reproduce la imagen de una persona real identificada (la actriz Hayes Warner); su uso puede vulnerar derechos de imagen o de publicidad según la jurisdicción. La model card advierte de que el usuario es responsable de cumplir las leyes locales, nacionales e internacionales aplicables.
- Licencia "other" sin texto aclaratorio en la información disponible: no se puede confirmar si se permite uso comercial.
- Entrenado con un flujo oneshot y un conjunto de imágenes presumiblemente pequeño, lo que puede provocar sobreajuste a las poses, iluminaciones o fondos de las imágenes de entrenamiento y poca variabilidad de identidad.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar anatomía incorrecta, manos deformes o artefactos en textos y objetos.
- Dependencia total del modelo base krea/Krea-2-Raw: sin él, el adaptador no es funcional; además, cambios de versión del base pueden degradar el resultado.
- No hay documentación sobre sesgos demográficos, idiomas de los prompts soportados ni resolución de entrenamiento.
- Sin descargas ni valoraciones registradas: no hay evidencia pública de calidad más allá de las tres imágenes de ejemplo de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/farc077/Hayes_Warner_KREA2
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Herramienta de entrenamiento citada: https://oneshotlora.com

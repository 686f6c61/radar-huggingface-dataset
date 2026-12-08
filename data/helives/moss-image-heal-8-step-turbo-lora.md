# Helives/MOSS-Image-heal-8-Step-Turbo-LoRA

## Resumen

MOSS-Image-heal 8-Step Turbo LoRA es un adaptador de destilación de pasos (step distillation) publicado por el usuario Helives para el modelo base de generación de imágenes KBlueLeaf/MOSS-Image-heal. Se trata de un LoRA que reduce el número de pasos de inferencia necesarios de 50 a 8 manteniendo la estructura y el detalle de la imagen, lo que rebaja drásticamente el coste computacional por generación. El adaptador está afinado específicamente sobre material de anime e ilustración, sin fotografías reales en el conjunto de entrenamiento.

El modelo es relevante porque los LoRA de destilación tipo turbo permiten desplegar generación de imágenes de alta resolución (1536²) con latencias mucho menores, y este en concreto está diseñado para interferir menos con LoRA de estilo apilados que los turbo de propósito general. El repositorio ocupa 1,2 GB y se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors compatibles con la librería diffusers.

La información disponible proviene exclusivamente de la model card del autor y de los metadatos de Hugging Face; no hay publicación de benchmarks estándar ni paper asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de destilación de pasos sobre un modelo de difusión text-to-image (base: KBlueLeaf/MOSS-Image-heal) |
| Parametros totales | no disponible (el repo pesa 1,2 GB; el número de parámetros del adaptador no se indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; resolución recomendada 1536²) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA para diffusers) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de destilación de pasos entrenado sobre el modelo de difusión KBlueLeaf/MOSS-Image-heal. La destilación se realizó sobre actualizaciones de un solo paso con el sampler Euler, de ahí que la model card recomiende explícitamente usar `euler` y advierta de que `euler_a` o `er_sde` pueden quedar fuera de la distribución de entrenamiento y producir estructuras inestables. El checkpoint publicado es `heal_8step_turbo_lora_v1_ladd600.safetensors`, y el autor indica que el entrenamiento continúa y podría publicar una v2 más fuerte.

El conjunto de entrenamiento contiene únicamente ilustraciones de anime, sin fotografías reales, lo que explica que el LoRA responda con mayor intensidad a las estadísticas de color del anime (rellenos saturados densos, separación nítida de luces y sombras, fondos planos). Los pesos del adaptador viven en el espacio latente del modelo heal; la model card advierte de que aplicarlo sobre MOSS-Image-base o MOSS-Image-sft produce un desplazamiento de color sistemático porque la distribución de energía por canales difiere entre esos modelos. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un modelo de difusión de este tipo).

## Capacidades

- Generación de imágenes text-to-image en 8 pasos con CFG 1.0, sampler `euler` y shift 5.0.
- Generación a resolución 1536² con el modelo base heal.
- Afinado para contenido de anime e ilustración: mayor densidad de color y detalle que los turbo de propósito general.
- Representación de texto: a 8 pasos mantiene la escritura correcta de texto manuscrito en inglés de varias líneas.
- Compatibilidad con LoRA de estilo apilados, con menor supresión de las características del estilo que los turbo generalistas.
- No requiere palabra de activación (trigger word).
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidades multilingües: solo inglés según los metadatos; el texto renderizado en la imagen se limita a inglés manuscrito.

## Casos de uso

- Generación rápida de ilustraciones de anime en producción: con 8 pasos y CFG 1.0 el coste por imagen cae frente a los 50 pasos del modelo base, lo que permite servir peticiones interactivas a 1536² con latencias mucho menores.
- Flujos "turbo + LoRA de estilo": al suprimir menos las características del LoRA de estilo apilado, encaja en pipelines donde se quiere preservar la identidad artística de un estilo concreto (la model card cita el estilo betanon como caso de prueba).
- Prototipado de personajes: útil para iterar composiciones y encuadres de personajes de anime antes de renderizar versiones finales con más pasos o mayor resolución.
- Generación de arte con texto integrado: al conservar la escritura manuscrita en inglés a 8 pasos, sirve para carteles, portadas o ilustraciones con rótulos.
- Creación de fondos y arte conceptual para videojuegos o cómics de estética anime, donde la densidad de color y la separación de planos importan.
- Reducción de costes en GPU: al necesitar 8 pasos en lugar de 50, permite desplegar el modelo base en hardware más modesto o aumentar el throughput por GPU en servicios de generación por lotes.
- Experimentación con destilación: como referencia de adaptador turbo sobre un modelo de difusión concreto, sirve para estudiar el impacto de la destilación en métricas de detalle y color.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de imagen. La model card incluye una comparación de métricas de imagen propia, en misma semilla y resolución 1024×1536, frente a un turbo LoRA de propósito general (Kromoss):

| Métrica | heal 50 pasos | + este LoRA 8 pasos | Conservado | base 50 pasos | + Kromoss 8 pasos | Conservado |
|---|---|---|---|---|---|---|
| Energía de croma fina | 938,2 | 1467,8 | 156% | 489,7 | 83,4 | 17% |
| Saturación global | 40,86 | 37,78 | 93% | 42,13 | 27,54 | 65% |
| Energía de estructura a media escala | 2,38 | 2,66 | 112% | 2,31 | 1,39 | 60% |
| Energía laplaciana (detalle) | 0,14 | 0,20 | 147% | 0,11 | 0,03 | 29% |
| Nitidez central | 22,1 | 20,9 | 95% | 19,3 | 10,0 | 52% |
| Nitidez periférica | 9,8 | 12,2 | 125% | 9,9 | 6,5 | 66% |

El propio autor advierte de tres caveats: los encuadres no son idénticos entre filas (cada modelo eligió su propio recorte), los valores por encima del 100% se deben principalmente a un encuadre más cerrado y no a una calidad superior, y Kromoss puntúa bajo en parte por un viñeteado de desenfoque de borde no solicitado. Por tanto, estas cifras deben tomarse como referencia aproximada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del modelo base heal y de la resolución (1536²), no solo del LoRA de 1,2 GB.
- GPU recomendadas: no especificadas en la información disponible; por el tamaño del base y la resolución de 1536², se requiere una GPU con VRAM suficiente para el modelo de difusión completo.
- ¿Cabe en GPU de consumo? No confirmado; el adaptador en sí es pequeño (1,2 GB), pero el modelo base y la resolución de 1536² determinan el requisito real.
- Opciones de despliegue: librería diffusers (formato safetensors del adaptador LoRA).
- Latencia y throughput: no disponibles; la ventaja cualitativa es pasar de 50 a 8 pasos de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos | Base | Licencia | Notas |
|---|---|---|---|---|---|
| Helives/MOSS-Image-heal-8-Step-Turbo-LoRA | LoRA turbo de destilación | 8 | MOSS-Image-heal | Apache 2.0 | Afinado en anime; menos interferencia con LoRA de estilo |
| Kromoss dmd2 (citado en la model card) | LoRA turbo de propósito general | 8 | MOSS-Image-base | no disponible | Turbo generalista; menor retención de detalle y color según las métricas del autor |
| MOSS-Image-heal (modelo base) | Modelo de difusión text-to-image | 50 (recomendado) | — | no disponible | Referencia de calidad sin destilación |

No se dispone de datos de otros adaptadores turbo comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona correctamente sobre KBlueLeaf/MOSS-Image-heal: aplicarlo a MOSS-Image-base o MOSS-Image-sft produce un desplazamiento de color sistemático por diferencias en la distribución de energía latente.
- El sampler debe ser `euler`; usar `euler_a` o `er_sde` puede generar estructuras inestables al quedar fuera de la distribución de entrenamiento.
- Afinado exclusivamente en anime e ilustración: el rendimiento en fotorrealismo no está validado y probablemente sea peor.
- Riesgo de alucinación visual (elementos o texto inventados) inherente a los modelos de difusión; no se han publicado evaluaciones al respecto.
- Sesgos de estilo y composición derivados del conjunto de entrenamiento de anime, no documentados por el autor.
- Idioma: metadatos solo en inglés; el texto renderizado en imagen se limita a inglés manuscrito.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base heal, que no se detalla en la información disponible.
- Checkpoint v1 con entrenamiento en curso: el autor anticipa una v2 potencialmente mejor, por lo que la versión actual puede quedar obsoleta.
- Las métricas de la model card no son comparables de forma estricta por diferencias de encuadre y viñeteado.

## Enlaces

- Hugging Face: https://huggingface.co/Helives/MOSS-Image-heal-8-Step-Turbo-LoRA
- Modelo base: https://huggingface.co/KBlueLeaf/MOSS-Image-heal
- Pesos v1: https://huggingface.co/Helives/MOSS-Image-heal-8-Step-Turbo-LoRA/blob/main/heal_8step_turbo_lora_v1_ladd600.safetensors
- README en chino: https://huggingface.co/Helives/MOSS-Image-heal-8-Step-Turbo-LoRA/blob/main/README_zh.md
- LoRA de estilo betanon (citado en la model card): https://civitai.red/models/3023065/betanon-or-anon-style-anon-for-moss

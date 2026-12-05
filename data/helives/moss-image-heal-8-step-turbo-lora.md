# Helives/MOSS-Image-heal-8-Step-Turbo-LoRA

## Resumen

MOSS-Image-heal 8-Step Turbo LoRA es un adaptador de destilación (LoRA) para el modelo de difusión de texto a imagen KBlueLeaf/MOSS-Image-heal, desarrollado por el usuario Helives. Su función es reducir el número de pasos de muestreo necesarios para generar una imagen, pasando de los 50 pasos habituales del modelo base a solo 8 pasos con CFG 1.0, manteniendo la fidelidad de color y detalle gracias a que los pesos del adaptador viven en el espacio latente de heal.

El adaptador está afinado exclusivamente con ilustración de estilo anime, sin fotografías reales, por lo que responde con especial fuerza a las estadísticas de color de ese dominio: rellenos saturados densos, separación nítida de luces y sombras y fondos planos. Además, hereda del modelo base una menor interferencia con LoRAs de estilo apilados, lo que lo hace adecuado para flujos de trabajo de "turbo + LoRA de estilo".

Es relevante ahora porque los modelos de difusión de alta resolución (1536²) siguen siendo costosos en inferencia, y un adaptador de 8 pasos reduce el coste computacional aproximadamente un 84 % en número de evaluaciones del modelo. No obstante, el autor indica explícitamente que los pesos aún no se han subido al repositorio, por lo que el modelo no es utilizable en producción en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de destilación sobre un modelo de difusión de texto a imagen (base: KBlueLeaf/MOSS-Image-heal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (librería diffusers; pesos aún no subidos) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de destilación por pasos (step distillation) que se aplica sobre el modelo de difusión KBlueLeaf/MOSS-Image-heal. La destilación se realizó sobre actualizaciones de un solo paso del muestreador Euler, de modo que el adaptador está calibrado para ese integrador concreto; el autor advierte que `euler_a` o `er_sde` pueden quedar fuera de la distribución de entrenamiento y producir estructuras inestables. La configuración recomendada es 8 pasos, CFG 1.0, shift 5.0, resolución 1536² y peso de LoRA 1, con el muestreador `euler`.

El conjunto de entrenamiento contiene únicamente ilustraciones de estilo anime, sin fotografías reales, lo que explica el sesgo del adaptador hacia las estadísticas de color del anime. Los pesos del LoRA residen en el espacio latente de heal; el autor señala que la distribución de energía por canales de MOSS-Image-base y MOSS-Image-sft difiere, por lo que aplicar el adaptador sobre esos modelos produce un desplazamiento sistemático de color. No se especifican el número de tokens, el volumen del dataset ni si hubo RLHF o DPO (no aplicable en difusión). El repositorio tiene un tamaño de 0.0 GB, coherente con la ausencia de pesos subidos.

## Capacidades

- Generación de imágenes de texto a imagen en 8 pasos con CFG 1.0, frente a los 50 pasos del modelo base.
- Especialización en ilustración anime: alta densidad de color, separación nítida de luces y sombras, fondos planos.
- Renderizado de texto manuscrito en inglés de varias líneas que sobrevive a la destilación a 8 pasos.
- Mantenimiento de detalle en sujetos de plano medio y fondo, que no se difuminan.
- Compatibilidad con LoRAs de estilo apilados con menor supresión de las características del estilo que los turbo LoRAs genéricos.
- No requiere palabra de activación (trigger word).
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades de audio o vídeo; es un adaptador de imagen.

## Casos de uso

- Prototipado rápido de ilustración anime: con 8 pasos y CFG 1.0 se generan borradores a 1536² en una fracción del tiempo del modelo base, lo que permite iterar sobre prompts y composiciones antes de un render final a 50 pasos.
- Producción de arte para videojuegos o cómics con estética anime: el adaptador conserva capas de luz y sombra en el pelo y colores vivos, adecuado para generar variaciones de personaje con coherencia cromática.
- Flujos "turbo + LoRA de estilo": al suprimir menos las características de un LoRA de estilo apilado (el autor documenta el caso de betanon), sirve para pipelines donde la fidelidad al estilo original es crítica.
- Generación de fondos planos y viñetas con texto manuscrito: útil para maquetación de ilustraciones que incorporan rótulos en inglés renderizados por el modelo.
- Exploración de composición a alta resolución: la resolución nativa de 1536² y el shift 5.0 permiten generar encuadres cerrados de personaje sin reescalado posterior.
- Integración en entornos con presupuesto de cómputo limitado: al reducir las evaluaciones del modelo de 50 a 8, disminuye el coste por imagen en servicios de generación bajo demanda.

## Benchmarks y rendimiento

El autor publica métricas de imagen comparando heal a 50 pasos con el adaptador a 8 pasos, y base a 50 pasos con Kromoss a 8 pasos, en una comparación con la misma semilla a 1024×1536:

| Métrica | heal 50 pasos | + este LoRA 8 pasos | Conservado | base 50 pasos | + Kromoss 8 pasos | Conservado |
|---|---|---|---|---|---|---|
| Energía de croma fina | 938.2 | 1467.8 | 156 % | 489.7 | 83.4 | 17 % |
| Saturación global | 40.86 | 37.78 | 93 % | 42.13 | 27.54 | 65 % |
| Energía de estructura a media escala | 2.38 | 2.66 | 112 % | 2.31 | 1.39 | 60 % |
| Energía laplaciana (detalle) | 0.14 | 0.20 | 147 % | 0.11 | 0.03 | 29 % |
| Nitidez central | 22.1 | 20.9 | 95 % | 19.3 | 10.0 | 52 % |
| Nitidez periférica | 9.8 | 12.2 | 125 % | 9.9 | 6.5 | 66 % |

El propio autor advierte de tres caveats: los renders a 50 pasos comparten composición pero el turbo cambia el encuadre, por lo que la fila inferior no es el mismo framing; los valores por encima del 100 % (156 %, 147 %) provienen principalmente de un encuadre más cerrado y no de una calidad superior al modelo base; y Kromoss lee bajo en parte por ser más suave y por una viñeta de desenfoque de borde no solicitada. No hay benchmarks estándar (FID, CLIP score, MMLU, HumanEval) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base MOSS-Image-heal y de la resolución de 1536², que exige más memoria que 1024².
- GPU recomendadas: no disponible en la información proporcionada; por la resolución objetivo (1536²) se requiere una GPU con memoria suficiente para el modelo base completo, no especificada por el autor.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: la librería declarada es diffusers; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusión).
- Latencia y throughput: no disponible; el adaptador reduce los pasos de 50 a 8, pero no se publican tiempos por imagen.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos | CFG | Resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Helives/MOSS-Image-heal-8-Step-Turbo-LoRA | LoRA turbo para anime | 8 | 1.0 | 1536² | apache-2.0 | Pesos no subidos |
| KBlueLeaf/MOSS-Image-heal (base) | Modelo de difusión completo | 50 | 3 | no especificado | no disponible | Disponible |
| Kromoss dmd2 (turbo genérico) | LoRA turbo de propósito general | 8 | 1.0 | no especificado | no disponible | Disponible |

La comparativa se limita a estos tres por ser los únicos mencionados en la información proporcionada; no se dispone de datos de parámetros ni de contexto para ninguno de ellos.

## Limitaciones y advertencias

- Los pesos no están subidos al repositorio; el autor indica que la optimización final del checkpoint está en curso. El modelo no es utilizable actualmente.
- Solo funciona correctamente sobre KBlueLeaf/MOSS-Image-heal; aplicado sobre MOSS-Image-base o MOSS-Image-sft produce un desplazamiento sistemático de color por diferencias en la distribución de energía por canales.
- El muestreador debe ser `euler`; `euler_a` y `er_sde` pueden producir estructuras inestables al quedar fuera de la distribución de entrenamiento.
- Entrenado solo con anime, sin fotografías reales: el sesgo hacia estadísticas de color de anime puede degradar resultados en prompts fotorrealistas.
- Idioma declarado únicamente inglés; el renderizado de texto está validado en inglés manuscrito y no hay evidencia de otros idiomas.
- Riesgo de alucinación visual: el autor documenta que el turbo cambia el encuadre respecto al modelo base, por lo que la composición no es predecible respecto a un render a 50 pasos.
- Las métricas publicadas no son comparables de forma directa por diferencias de encuadre y viñeta; deben interpretarse como referencia aproximada.
- Licencia apache-2.0 declarada, pero el uso comercial depende también de la licencia del modelo base KBlueLeaf/MOSS-Image-heal, no disponible en la información proporcionada.

## Enlaces

- [Hugging Face: Helives/MOSS-Image-heal-8-Step-Turbo-LoRA](https://huggingface.co/Helives/MOSS-Image-heal-8-Step-Turbo-LoRA)
- [Modelo base: KBlueLeaf/MOSS-Image-heal](https://huggingface.co/KBlueLeaf/MOSS-Image-heal)
- [LoRA de estilo betanon en Civitai](https://civitai.red/models/3023065/betanon-or-anon-style-anon-for-moss)
- [Obra original de referencia en Pixiv](https://www.pixiv.net/artworks/129306062)
- [Imagen de portada del adaptador](https://huggingface.co/Helives/MOSS-Image-heal-8-Step-Turbo-LoRA/resolve/main/image/cover_turbo_for_heal.jpg)

# Helives/MOSS-Image-heal-8-Step-Turbo-LoRA

## Resumen

MOSS-Image-heal-8-Step-Turbo-LoRA es un adaptador LoRA de destilación para el modelo de difusión texto-a-imagen KBlueLeaf/MOSS-Image-heal, desarrollado por el usuario Helives. Su objetivo es reducir el número de pasos de muestreo necesarios para generar una imagen de 50 pasos (CFG 3) a solo 8 pasos con CFG 1.0 y sampler Euler, manteniendo la fidelidad visual del modelo base. Está ajustado específicamente con material de anime e ilustración.

El adaptador se distingue de otros turbo LoRA generalistas por dos propiedades: preserva mejor la energía de detalle y la saturación cromática del render de 50 pasos, y reduce el impacto sobre los LoRA de estilo cuando se apilan en flujos de trabajo "turbo + style LoRA". Además, hereda del modelo base heal la capacidad de seguir renderizando texto manuscrito en inglés multilínea a 8 pasos.

Es relevante porque permite inferencia a 8 pasos (frente a 50) en el modelo base, con una reducción estimada de ~6x en coste computacional por imagen. El repositorio pesa 1,2 GB, se publica bajo licencia Apache 2.0 (compatible con uso comercial) y la versión actual es v1 (`heal_8step_turbo_lora_v1_ladd600.safetensors`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de destilación (adaptador de bajo rango) sobre un modelo de difusión texto-a-imagen; no se detalla la arquitectura del backbone en la información disponible |
| Parametros totales | no disponible (peso del repo: 1,2 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (resolución recomendada: 1536x1536) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`heal_8step_turbo_lora_v1_ladd600.safetensors`) |

## Arquitectura y entrenamiento

Se trata de un LoRA de destilación de 8 pasos ajustado sobre el modelo base KBlueLeaf/MOSS-Image-heal. Según la model card, el LoRA fue destilado sobre actualizaciones de paso único con el sampler Euler, por lo que el sampler `euler` es la opción recomendada; usar `euler_a` o `er_sde` puede salirse de la distribución de entrenamiento y producir una estructura inestable. La configuración de inferencia recomendada es: 8 pasos, CFG 1.0, shift 5.0, resolución 1536² y peso de LoRA 1. No requiere trigger word.

El conjunto de entrenamiento contiene exclusivamente ilustraciones de estilo anime, sin fotografías reales. El nombre del fichero de pesos (`ladd600`) sugiere un esquema de destilación tipo LADD, aunque la model card no proporciona detalles adicionales sobre el número de pasos de entrenamiento, el tamaño del dataset o el esquema de pérdida. Un aviso explícito del autor: los pesos viven en el espacio latente de `KBlueLeaf/MOSS-Image-heal`, y aplicarlos sobre `MOSS-Image-base` o `MOSS-Image-sft` produce un desplazamiento sistemático de color debido a diferencias en la distribución de energía por canales.

## Capacidades

- Generación texto-a-imagen en 8 pasos con CFG 1.0, sampler Euler y shift 5.0.
- Enfoque especializado en anime e ilustración: maior densidad cromática, mejor separación luz/sombra y fondos planos bien definidos.
- Renderizado de texto manuscrito en inglés multilínea a 8 pasos (capacidad heredada del modelo base heal).
- Mayor preservación de detalle y saturación frente a turbo LoRA generalistas según las métricas del autor.
- Menor interferencia sobre LoRA de estilo cuando se apilan (flujos "turbo + style LoRA").
- No se reportan capacidades de tool calling, agentes, visión, audio ni razonamiento multimodal.
- Soporte multilingüe limitado a inglés según la etiqueta de idioma.

## Casos de uso

- **Generación rápida de ilustraciones de personaje en producción**: con 8 pasos y CFG 1.0 se reduce el coste de muestreo frente a los 50 pasos del modelo base (~6x menos pasos), adecuado para pipelines con alto volumen de ilustraciones anime.
- **Flujos "turbo + LoRA de estilo"**: artistas o estudios que aplican un LoRA de estilo (por ejemplo, betanon, probado en la model card) sobre MOSS-Image-heal pueden acelerar la inferencia sin perder tanta fidelidad al estilo como ocurre con turbo LoRA generalistas.
- **Generación en 1536x1536 para impresión o wallpapers**: la resolución recomendada coincide con formatos de alta definición; útil para imágenes de portada, fondos de pantalla o素材 de merchandising.
- **Prototipado iterativo de ilustraciones**: la velocidad de 8 pasos permite pruebas de prompt y semilla rápidas antes de una iteración final con el modelo base a 50 pasos.
- **Generación de ilustraciones con texto integrado**: para portadas, carteles o viñetas de cómic que requieran texto manuscrito en inglés multilínea, el LoRA mantiene la legibilidad tras la destilación.
- **Servicios de generación bajo demanda con GPU consumer**: al requerir 8 pasos, la inferencia es viable en GPUs de consumo (dependiendo del backbone) con latencia baja para una API de generación de imágenes anime.
- **Evaluación comparativa frente a otros turbo LoRA**: útil como referencia cuando se compara el impacto de distintos adaptadores turbo en el espacio latente de MOSS-Image-heal.

## Benchmarks y rendimiento

La model card publica una comparación de métricas de imagen sobre el mismo seed a 1024x1536 entre el base heal a 50 pasos, heal + este LoRA a 8 pasos, base a 50 pasos y base + Kromoss dmd2 a 8 pasos.

| Metric | heal 50 steps | + this LoRA 8 steps | Kept | base 50 steps | + Kromoss 8 steps | Kept |
|---|---|---|---|---|---|---|
| Fine chroma energy | 938.2 | 1467.8 | 156% | 489.7 | 83.4 | 17% |
| Global saturation | 40.86 | 37.78 | 93% | 42.13 | 27.54 | 65% |
| Mid-scale structure energy | 2.38 | 2.66 | 112% | 2.31 | 1.39 | 60% |
| Laplacian energy (detail) | 0.14 | 0.20 | 147% | 0.11 | 0.03 | 29% |
| Centre sharpness | 22.1 | 20.9 | 95% | 19.3 | 10.0 | 52% |
| Periphery sharpness | 9.8 | 12.2 | 125% | 9.9 | 6.5 | 66% |

Aviso del propio autor sobre estos números: los valores superiores al 100% se deben en gran medida a un encuadre más cercano (la cara ocupa más del cuadro), no a una calidad superior al modelo base; las dos imágenes de 50 pasos comparten composición, pero cualquier turbo cambia el recorte; Kromoss puntúa bajo en parte por ser más suave y por un viñeteado de desenfoque en el borde no solicitado. El autor recomienda tratar estas cifras como referencia y juzgar visualmente.

No hay benchmarks de texto-a-imagen estándar (FID, CLIPScore, HPSv2, etc.) publicados en la información disponible.

## Requisitos de hardware

- El repositorio del LoRA ocupa 1,2 GB; el requisito real depende del backbone KBlueLeaf/MOSS-Image-heal, cuyas especificaciones no están en la información proporcionada.
- Peso recomendado: 1536² de resolución, lo que implica mayor consumo de VRAM que resoluciones como 1024x1024.
- No se indica VRAM mínima ni GPUs recomendadas en la información disponible.
- Compatibilidad con GPU consumer: no verificable con los datos disponibles; el LoRA se distribuye en formato safetensors para `diffusers`.
- Opciones de despliegue: `diffusers` (librería indicada por el autor); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de difusión).
- Latencia y throughput: no disponibles; la reducción de 50 a 8 pasos con CFG 1.0 implica aproximadamente una reducción de 6x en pasos de denoise, además de eliminar el doble pase que añade CFG > 1.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos recomendados | CFG | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helives/MOSS-Image-heal-8-Step-Turbo-LoRA | LoRA turbo sobre MOSS-Image-heal | 8 | 1.0 | Apache 2.0 | Hugging Face, safetensors |
| Kromoss dmd2 (turbo LoRA generalista para MOSS-Image-base) | LoRA turbo sobre MOSS-Image-base | 8 | 1.0 | no disponible | no disponible (mencionado en la model card) |
| KBlueLeaf/MOSS-Image-heal (base) | Modelo texto-a-imagen | 50 | 3.0 (en comparativas) | no disponible | Hugging Face |
| MOSS-Image-base / MOSS-Image-sft | Modelos base alternativos del mismo ecosistema | no disponible | no disponible | no disponible | Hugging Face |

Diferencia clave frente a Kromoss dmd2: este LoRA está destilado en el espacio latente de heal (no de MOSS-Image-base) y está ajustado a material anime; las métricas del autor muestran una preservación de saturación (93% vs 65%) y detalle Laplaciano (147% vs 29%) sensiblemente mayor, con las reservas ya anotadas sobre el encuadre.

## Limitaciones y advertencias

- **Obligatorio usar el modelo base exacto**: solo es compatible con `KBlueLeaf/MOSS-Image-heal`. Aplicarlo sobre `MOSS-Image-base` o `MOSS-Image-sft` produce un desplazamiento de color sistemático por la diferencia de distribución de energía por canales.
- **Distribución de entrenamiento restringida a anime**: no está entrenado con fotografías reales; su comportamiento en prompts fotorrealistas no está documentado.
- **Sampler restringido**: el uso de `euler_a` o `er_sde` puede salirse de la distribución de entrenamiento y generar estructura inestable.
- **Idioma**: solo inglés como etiqueta de idioma; el texto manuscrito a 8 pasos está probado en inglés. No hay datos para otros idiomas.
- **Riesgo de sesgo y alucinación visual**: como modelo de difusión, la model card no documenta sesgos demográficos ni de estilo; se heredan los del backbone.
- **Licencia Apache 2.0 en el LoRA**: no garantiza los derechos sobre el modelo base; conviene verificar la licencia de `KBlueLeaf/MOSS-Image-heal` antes de uso comercial.
- **Métricas no concluyentes**: el propio autor advierte que las cifras de preservación superan el 100% por el encuadre y no deben leerse como "mejor que el base".
- **Uso comercial de estilo**: la model card menciona una prueba con el style LoRA "betanon" en Civitai; revisar las condiciones de ese LoRA de terceros antes de producir contenido comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Helives/MOSS-Image-heal-8-Step-Turbo-LoRA
- Weight file (v1): https://huggingface.co/Helives/MOSS-Image-heal-8-Step-Turbo-LoRA/blob/main/heal_8step_turbo_lora_v1_ladd600.safetensors
- Modelo base: https://huggingface.co/KBlueLeaf/MOSS-Image-heal
- Style LoRA betanon (Civitai): https://civitai.red/models/3023065/betanon-or-anon-style-anon-for-moss

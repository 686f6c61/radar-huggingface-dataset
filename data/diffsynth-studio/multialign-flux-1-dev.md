# DiffSynth-Studio/MultiAlign-FLUX.1-dev

## Resumen

MultiAlign-FLUX.1-dev es un adaptador LoRA de alineación multiobjetivo publicado por DiffSynth-Studio para el modelo de generación de imágenes FLUX.1-dev de Black Forest Labs. El adaptador se entrena con una variante mejorada de Flow-GRPO y optimiza de forma conjunta tres dimensiones: adherencia de la instrucción (GenEval), renderizado de texto (OCR) y preferencia humana (PickScore). El repositorio ocupa 0,4 GB y se distribuye en formato safetensors con licencia "other".

No es un modelo generativo completo, sino un LoRA temporal (timestep LoRA) que se carga sobre los pesos originales de FLUX.1-dev. Los resultados publicados muestran mejoras significativas frente al modelo base y frente a otros métodos de alineación multiobjetivo como SELMA, MapReduce-LoRA o Flow-OPD, especialmente en composición espacial y fidelidad de texto.

Su relevancia radica en que aborda dos debilidades conocidas de los modelos de difusión: la corrección en la disposición espacial de objetos y la generación de texto legible en la imagen, mediante refuerzo con múltiples recompensas. La fecha de creación y actualización del repositorio es el 29 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA temporal sobre FLUX.1-dev (modelo base de difusión) |
| Parámetros totales | No disponible para el adaptador; el base FLUX.1-dev tiene 12B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (condicionamiento por prompt) |
| Tipos de cuantización | No disponible; se proporciona en bfloat16 |
| Idiomas soportados | no disponible (prompts de ejemplo en inglés) |
| Licencia | other |
| Formato de pesos | Adapter safetensors (adapter_model.safetensors); el base FLUX.1-dev en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica como LoRA temporal sobre FLUX.1-dev, un transformer de difusión con codificadores de texto T5 (t5_sequence_length configurable) y CLIP, más un autoencoder VAE. El entrenamiento se realizó con una versión mejorada de Flow-GRPO, un método de aprendizaje por refuerzo aplicado al flujo de generación que usa múltiples recompensas recompense-based: una métrica de GenEval para la adherencia instrucción-imagen, una métrica OCR para el renderizado de texto y PickScore como proxy de preferencia humana. El objetivo de RL se optimiza sin degradar la calidad general de la imagen, según la model card.

En el repositorio se incluyen ejemplos visuales de prompts con elementos espaciales complejos (disposición izquierda/derecha, signos con texto concreto como "LUNA SERENA", "CASA LUNA", "HOLIDAY TREATS" o "MOUNTAIN HONEY") que muestran mejoras respecto a FLUX.1-dev base en disposición y legibilidad del texto.

## Capacidades

- Generación de imágenes fotorrealistas y cinemáticas a partir de prompts de texto en inglés, heredadas de FLUX.1-dev.
- Mejora de la adherencia a instrucciones composicionales complejas: objetos individuales, pares de objetos, conteo, colores, posición y atributos de color.
- Renderizado de texto legible dentro de la imagen (signos de restaurantes, etiquetas de tarros, carteles de mercado), evaluado mediante OCR.
- Mejora de la preferencia humana media (PickScore) sin sacrificar la calidad estética del base.
- No es un modelo de propósito general: no es un LLM, no tiene tool calling ni capacidades de agente; su salida son imágenes.
- No se describen capacidades multilingües ni de visión por la parte del adaptador.

## Casos de uso

- Generación de carteles publicitarios y letreros: el modelo destaca en renderizar texto legible (OCR 0,962), útil para banners, carteles de tienda y packaging con texto concreto.
- Ilustraciones editoriales y de storyboard con requisitos espaciales: la mejora en posición (0,930) permite especificar objetos "a la izquierda", "detrás" o "en el centro" con mayor fidelidad.
- Creación de escenas gastronómicas y de viaje: los ejemplos de la model card muestran cocinas mediterráneas y desayunos alpinos, adecuados para marketing de restauración y turismo.
- Prototipado de etiquetado de producto: permite generar mockups con nombres de marca o etiquetas concretas, un caso que normalmente requiere Photoshop.
- Enriquecimiento de datasets sintéticos: al mejorar el conteo y la composición, sirve para generar datos de entrenamiento de modelos de visión con anotaciones más fiables.
- Integración en pipelines de generación de imágenes mediante DiffSynth-Studio: el ejemplo de código permite cargar el LoRA sobre el pipeline de FLUX para batching automatizado con seeds y steps configurables.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre GenEval (desglosado), OCR y PickScore:

| Método | Single object | Two obj. | Counting | Colors | Position | Color-Attr. | GenEval Overall | OCR | PickScore |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| FLUX.1-dev | 0.988 | 0.748 | 0.713 | 0.745 | 0.200 | 0.470 | 0.644 | 0.591 | 21.993 |
| Diffusion-Blend | 1.000 | 0.899 | 0.738 | 0.819 | 0.380 | 0.680 | 0.753 | 0.732 | 23.083 |
| SELMA | 1.000 | 0.950 | 0.838 | 0.800 | 0.530 | 0.680 | 0.799 | 0.879 | 22.947 |
| MapReduce-LoRA | 1.000 | 0.980 | 0.875 | 0.915 | 0.820 | 0.670 | 0.877 | 0.951 | 23.015 |
| Flow-OPD | 1.000 | 0.970 | 0.913 | 0.862 | 0.810 | 0.700 | 0.876 | 0.951 | 23.454 |
| MultiAlign-FLUX.1-dev | 1.000 | 0.939 | 0.925 | 0.883 | 0.930 | 0.700 | 0.896 | 0.962 | 23.576 |

El modelo obtiene el mejor GenEval Overall (0,896), el mejor OCR (0,962) y el mejor PickScore (23,576) de la tabla, a costa de un ligero descenso en "Two obj." (0,939 frente a 0,980 de MapReduce-LoRA) y en "Colors" (0,883 frente a 0,915 de MapReduce-LoRA).

## Requisitos de hardware

- El adaptador en sí ocupa 0,4 GB en safetensors, pero requiere cargar el modelo base FLUX.1-dev completo (12B parámetros en bfloat16, aproximadamente 24 GB de VRAM como mínimo para inferencia con el pipeline de DiffSynth-Studio).
- GPU recomendadas: A100 80 GB, H100 80 GB o RTX 4090 24 GB (esta última ajustada para bfloat16 con t5_sequence_length=128 y 30 pasos de inferencia).
- Cabe en GPUs de consumo de 24 GB o superiores; por debajo puede requerir cuantización del base (no documentada en la model card).
- Opciones de despliegue: DiffSynth-Studio (soporte oficial con FluxImagePipeline), y cualquier backend compatible con FLUX.1-dev y LoRA tipo timestep.
- Latencia y throughput: no disponibles en la información proporcionada. El ejemplo usa 30 pasos de inferencia y t5_sequence_length=128, lo que sugiere una generación relativamente rápida por imagen en GPU modernas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | GenEval Overall | OCR | PickScore | Licencia |
|---|---|---|---|---:|---:|---:|---|
| MultiAlign-FLUX.1-dev | LoRA temporal sobre FLUX.1-dev (12B) | No disponible (base 12B) | No disponible | 0,896 | 0,962 | 23,576 | other |
| MapReduce-LoRA | LoRA sobre FLUX.1-dev | No disponible | No disponible | 0,877 | 0,951 | 23,015 | no disponible |
| SELMA | LoRA/método de alineación sobre FLUX.1-dev | No disponible | No disponible | 0,799 | 0,879 | 22,947 | no disponible |
| Flow-OPD | LoRA sobre FLUX.1-dev | No disponible | No disponible | 0,876 | 0,951 | 23,454 | no disponible |

Todos los métodos se comparan sobre la misma base FLUX.1-dev. MultiAlign-FLUX.1-dev lidera en la mayoría de las métricas, aunque MapReduce-LoRA gana en "Two obj." y "Colors".

## Limitaciones y advertencias

- Los únicos datos de evaluación son los publicados por el propio autor en la model card; no hay validación independiente.
- El modelo está entrenado y evaluado principalmente con prompts en inglés; el comportamiento con otros idiomas no está documentado ("idiomas: no disponibles").
- La licencia es "other", no estándar: es necesario leer los términos del repositorio y la licencia de FLUX.1-dev (que no permite uso comercial en su versión dev sin autorización de Black Forest Labs).
- El adaptador es de alineación y puede introducir sesgos de preferencia humana (PickScore) que no reflejen usos creativos atípicos.
- La generación de texto en imagen, aunque mejorada, no es perfecta; se recomienda sobre todo para textos cortos.
- Riesgo de alucinación visual y degradación de la diversidad si se aplica con pesos de LoRA altos no soportados.
- El ejemplo de código depende de la API de DiffSynth-Studio, que puede cambiar.

## Enlaces

- Hugging Face: https://huggingface.co/DiffSynth-Studio/MultiAlign-FLUX.1-dev
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.1-dev
- Repositorio DiffSynth-Studio: https://github.com/modelscope/DiffSynth-Studio

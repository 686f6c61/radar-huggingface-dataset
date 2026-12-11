# Kijai/MOSS-image_experimental

## Resumen

MOSS-image_experimental es un repositorio de experimentación publicado por Kijai que recoge modelos derivados del modelo de imagen MOSS-Image, en concreto variantes LoRA y diferencias de pesos orientadas a corregir artefactos visuales del ajuste supervisado (SFT) original. El autor documenta que el modelo SFT completo produce un banding vertical claro y un aspecto sobreexpuesto característico, y propone mitigaciones mediante la aplicación de bloques posteriores con fuerza negativa o mediante LoRA de rango reducido.

El repositorio no es un modelo base entrenado desde cero, sino una colección de artefactos experimentales: un LoRA SFT de 4 pasos reducido de rango y guardado en bf16, además de la posibilidad de usar el modelo base con la diferencia del SFT completo como LoRA. El tamaño del repositorio es de 4,9 GB, lo que sugiere pesos en precisión bf16 o fp16 de un modelo de imagen de escala media.

La relevancia es acotada y práctica: sirve a quienes ya trabajan con MOSS-Image y necesitan corregir los defectos de generación del checkpoint SFT sin reentrenar. No se dispone de información sobre licencia, idiomas ni pipeline, por lo que su uso en producción requiere verificación previa por parte del integrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de generación de imagen; detalles no publicados en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 en los artefactos publicados; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (LoRA y diferencias de pesos) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo subyacente. Por el nombre y el tipo de artefactos (LoRA, diferencias de pesos, corrección de banding vertical) se trata de un modelo de difusión para generación de imágenes, pero no se aportan detalles sobre el backbone, el número de parámetros ni el tipo de autoencoder o scheduler empleado.

En cuanto al entrenamiento, el autor indica que existe un modelo SFT completo y que el LoRA publicado (`moss_image_sft_4_steps_lora_v2_600_avg_rank_72_bf16.safetensors`) es una reducción de rango (de 0,99) del LoRA original de 4 pasos, guardado en bf16, con origen en el repositorio `akhaliq/MOSS-Image-SFT-4-steps` (ruta `euler-update-600/checkpoint-update-600/lora.safetensors`). El autor advierte que los rangos reducidos no capturan por completo el entrenamiento SFT y que, como alternativa, puede usarse el modelo base con la diferencia del SFT completo aplicada como LoRA. No se documentan número de tokens, composición del dataset ni etapas de RLHF o DPO.

## Capacidades

- Generación de imágenes a partir de prompts, heredada del modelo MOSS-Image subyacente.
- Aplicación de LoRA de ajuste SFT para modificar el estilo de salida.
- Corrección de artefactos: el autor documenta que aplicar los bloques posteriores con fuerza negativa reduce el banding vertical y el aspecto sobreexpuesto del SFT.
- Composición de pesos: posibilidad de usar el modelo base con la diferencia del SFT completo como LoRA.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada ni audio.
- No se documentan capacidades multilingües específicas.

## Casos de uso

- Corrección de artefactos en pipelines de generación de imagen: cargar el LoRA SFT con fuerza negativa en los bloques finales para eliminar el banding vertical en lotes de imágenes generadas.
- Experimentación con intensidades de LoRA: el repositorio permite probar el LoRA de rango 72 a distintas escalas (por ejemplo, -0,5) para ajustar el equilibrio entre estilo SFT y limpieza de la salida.
- Comparación de estrategias de ajuste: usar el modelo base con la diferencia SFT como LoRA frente al LoRA de rango reducido para evaluar qué enfoque preserva mejor el entrenamiento original.
- Investigación sobre artefactos de difusión: el banding vertical documentado es un caso de estudio útil para analizar cómo los bloques tardíos afectan a la coherencia espacial de la imagen.
- Prototipado rápido en entornos con GPU de consumo: al publicarse en bf16 y como LoRA, puede cargarse sobre el modelo base sin necesidad de reentrenar.
- Integración en flujos de ComfyUI o Diffusers: Kijai es conocido por sus nodos y utilidades para ComfyUI, por lo que estos artefactos encajan en flujos de trabajo de nodos personalizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 4,9 GB, lo que da una cota inferior orientativa para cargar los pesos, pero el modelo base completo requiere memoria adicional no documentada.
- GPU recomendadas: no disponibles. Al tratarse de un modelo de difusión de escala media, es plausible que funcione en GPU de consumo con VRAM suficiente, pero no hay confirmación en la información proporcionada.
- ¿Cabe en GPU de consumo? No confirmado.
- Opciones de despliegue: no documentadas; por el formato safetensors y el ecosistema del autor, es compatible con flujos basados en Diffusers y ComfyUI, aunque no se indica explícitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El modelo SFT completo produce banding vertical y un aspecto sobreexpuesto; el propio autor lo califica como artefacto a corregir.
- Los LoRA de rango reducido no capturan completamente el entrenamiento SFT, según advierte el autor.
- Licencia no disponible: no puede asumirse uso comercial sin verificar la licencia del modelo base MOSS-Image y de los artefactos derivados.
- Idiomas no disponibles: no se documenta el soporte multilingüe de los prompts.
- Repositorio experimental: sin pipeline declarado, sin descargas y con documentación mínima; no apto para producción sin validación propia.
- Riesgo de alucinación visual y de artefactos no documentados más allá del banding descrito.
- Dependencia del modelo base: estos pesos no son autónomos y requieren el checkpoint MOSS-Image correspondiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kijai/MOSS-image_experimental
- Origen del LoRA SFT de 4 pasos: https://huggingface.co/akhaliq/MOSS-Image-SFT-4-steps/blob/main/euler-update-600/checkpoint-update-600/lora.safetensors
- Perfil del autor en Hugging Face: https://huggingface.co/Kijai

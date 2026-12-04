# NathanCarter/krea2-lesbian-fingering-boosted

## Resumen

krea2-lesbian-fingering-boosted es un LoRA (Low-Rank Adaptation) publicado por el usuario NathanCarter sobre el modelo base krea2. No se trata de un modelo de lenguaje ni de un modelo fundacional, sino de un adaptador de bajo rango pensado para modificar el comportamiento de generación de imágenes de krea2 en una dirección temática concreta: la representación de una pose sexual explícita entre dos mujeres (la denominada "zxz pose"). El adaptador deriva del LoRA original de klapperklaus, "Lesbian Fingering v1.0" (Civitai model 2783676, versión 3135432), y su aportación consiste en reescalar los tensores del adaptador.

La innovación técnica del repositorio es mínima pero específica: multiplica todos los tensores `lora_B` / `lora_up` por un factor de 2, dejando el resto de tensores sin tocar. El objetivo es emular una fuerza de LoRA de aproximadamente 1,3 en plataformas que solo aceptan valores de fuerza entre 0 y 1, de modo que una fuerza de 0,65 sobre la copia ampliada equivale a 1,3 sobre el original. El repositorio ocupa 0,5 GB y contiene dos ficheros safetensors.

Por su naturaleza, no dispone de parámetros totales, contexto, idiomas ni benchmarks en el sentido de un LLM. La ficha que sigue refleja esa realidad y marca como "no disponible" todo aquello que la información proporcionada no cubre.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base krea2 |
| Parametros totales | no disponible (adaptador LoRA; el repo pesa 0,5 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; se distribuye en safetensors (precisión original del adaptador) |
| Idiomas soportados | no disponible (modelo de generación de imágenes) |
| Licencia | other (licencia personalizada, ver limitaciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de dos ficheros. El primero, `lesbian_fingering_zxz_pose_1024_v1_000002600.safetensors`, es el LoRA original de klapperklaus, sin modificar (sha256 88f9b4c4…). El segundo, `lesbian_fingering_zxz_pose_x2.safetensors`, es una copia en la que todos los tensores `lora_B` / `lora_up` se han multiplicado por 2 y el resto se ha dejado intacto. No hay información sobre el dataset de entrenamiento, el número de pasos, la resolución de entrenamiento más allá de la indicada en el nombre del fichero (1024) ni sobre el proceso de ajuste.

La única decisión técnica documentada es el reescalado de los tensores de subida del adaptador para sortear el límite superior de fuerza de algunas plataformas de inferencia. La model card indica que la fuerza recomendada por el autor del LoRA original es de aproximadamente 1,3, y que en la copia ×2 ese valor se consigue con 0,65.

## Capacidades

- Modificación del estilo y del contenido generado por krea2 en la dirección temática del LoRA original.
- Emulación de una fuerza de LoRA superior a 1 en plataformas que limitan el parámetro de fuerza al rango (0, 1].
- Compatibilidad con prompts descriptivos en inglés del tipo "two girls in the zxz pose, the shot captures the naked lower body…", según la model card.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo de lenguaje.
- No tiene capacidades multilingües en el sentido textual.
- No dispone de modo thinking, visión ni audio como modelo independiente; hereda las capacidades del modelo base krea2, que no se detallan en la información disponible.

## Casos de uso

- Investigación sobre adaptadores LoRA: el par de ficheros permite comparar el efecto de reescalar los tensores `lora_B` frente a mantener el adaptador original, útil para estudiar cómo afecta el factor de escala a la fidelidad del concepto aprendido.
- Pruebas de compatibilidad de plataformas: sirve para verificar si una interfaz de inferencia impone límites de fuerza entre 0 y 1 y cómo se comporta con un adaptador preescalado.
- Reproducción de resultados: al conservarse el fichero original sin modificar, se puede replicar exactamente el comportamiento del LoRA de klapperklaus en plataformas que sí admiten fuerzas superiores a 1.
- Ajuste fino de intensidad en pipelines de generación de imagen: el fichero ×2 permite obtener el efecto de fuerza 1,3 con un valor de 0,65, lo que simplifica la configuración en herramientas con restricciones de rango.
- Auditoría de artefactos: la presencia del hash del original facilita verificar la integridad y la procedencia del adaptador en entornos de revisión.
- Docencia sobre ajuste paramétrico eficiente: como ejemplo práctico de cómo un cambio puramente aritmético en los tensores altera la intensidad de un concepto sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; depende del modelo base krea2 y de la resolución de generación, no del adaptador (0,5 GB en disco).
- GPU recomendadas: no disponible; condicionadas por los requisitos del modelo base krea2.
- ¿Cabe en GPU de consumo? No disponible; depende de krea2.
- Opciones de despliegue: cualquier plataforma que cargue LoRA en formato safetensors sobre krea2 y permita fijar la fuerza del adaptador; no se especifican herramientas concretas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| krea2-lesbian-fingering-boosted (este) | LoRA sobre krea2, con tensores `lora_B` ×2 | no disponible | no aplica | other | Hugging Face, 0 descargas |
| Lesbian Fingering v1.0 (klapperklaus) | LoRA original sobre krea2 | no disponible | no aplica | no disponible | Civitai (model 2783676, versión 3135432) |
| krea2 (modelo base) | Modelo generativo de imagen | no disponible | no aplica | no disponible | no disponible en la información |

No se dispone de datos de rendimiento comparado entre estas variantes.

## Limitaciones y advertencias

- Contenido explícito: el adaptador está diseñado para generar representaciones sexuales explícitas; no es apto para entornos sin control de edad ni para productos de uso general.
- Licencia "other": no se detallan los términos; es imprescindible revisar las condiciones del modelo base krea2 y del LoRA original antes de cualquier uso, especialmente comercial.
- Procedencia: el adaptador deriva de un LoRA de terceros alojado en Civitai; los derechos y restricciones del autor original pueden aplicar en cascada.
- Sin métricas: no hay benchmarks, evaluaciones de calidad ni estudios de sesgo disponibles.
- Riesgo de sobreajuste al concepto: el reescalado ×2 puede saturar el efecto del LoRA y degradar la coherencia de la imagen si se combina con fuerzas altas.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.
- Idiomas y contexto no aplican, pero tampoco hay información sobre prompts óptimos más allá del ejemplo de la model card.
- Fecha de creación registrada en 2026-12-02; conviene verificar la vigencia y la integridad de los ficheros antes de usarlos en producción.

## Enlaces

- Hugging Face: https://huggingface.co/NathanCarter/krea2-lesbian-fingering-boosted
- LoRA original en Civitai: model 2783676, versión 3135432 (referenciado en la model card; no se proporciona URL directa)
- Modelo base krea2: no disponible en la información proporcionada

# NathanCarter/krea2-breast-slider-alcaitiff-boosted

## Resumen

Krea 2 breast slider (alcaitiff) es un adaptador LoRA para el modelo de generación de imágenes Krea 2, publicado por el usuario NathanCarter en Hugging Face. No es un modelo de lenguaje ni un modelo fundacional: es un ajuste fino de bajo rango que modifica el comportamiento del modelo base para controlar el tamaño del pecho en las imágenes generadas, actuando como un "slider" o control continuo mediante la intensidad del LoRA. El autor original del slider es alcaitiff, y esta versión redistribuye los pesos originales junto con copias "boosted" (reforzadas) pensadas para plataformas que solo aceptan intensidades de LoRA entre 0 y 1.

El repositorio incluye dos versiones del slider (v1.0 y v2.0) y, para cada una, una copia original sin modificar y una copia boosted con factor 5 sobre los tensores `lora_B`. La v2.0 incorpora una mezcla de pares de tensores con nomenclatura `lora_A`/`lora_B` y `lora_down`/`lora_up`, y según la model card conserva mejor el rostro y permite alcanzar tamaños mayores. El rango de intensidades recomendado por el autor es de aproximadamente -3 a 3 para la v2 (natural hasta 2,5) y de -2 a 4 para la v1.

La relevancia de esta ficha es limitada en el contexto de evaluación de modelos de IA open source: se trata de un artefacto muy específico (un LoRA de edición de atributos corporales sobre un modelo de difusión), con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado y con licencia "other". No hay información pública sobre arquitectura del modelo base, datos de entrenamiento del LoRA ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base krea2; arquitectura del modelo base no disponible |
| Parametros totales | no disponible (tamano del repo: 0,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de generación de imágenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El artefacto es un LoRA, es decir, un conjunto de matrices de bajo rango que se suman a las proyecciones del modelo base para modificar su comportamiento sin reentrenar todos los pesos. La model card indica que la v2.0 mezcla pares de tensores con dos convenciones de nombres (`lora_A`/`lora_B` y `lora_down`/`lora_up`) y que ambas mitades "up" están reforzadas en las copias boosted. Las copias boosted multiplican cada tensor `lora_B` por un factor (5 en los ficheros publicados) y dejan `lora_A` y el resto sin cambios, de modo que una intensidad s en la plataforma equivale a 5 × s sobre el original. Una copia invertida (factor negativo) permitiría acceder al lado negativo del slider con una intensidad positiva.

No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento, el uso de RLHF/DPO ni innovaciones técnicas del adaptador. Tampoco se detalla la arquitectura interna del modelo base krea2 (transformer de difusión, tipo de atención, resolución nativa, etc.), por lo que estos datos deben considerarse no disponibles.

## Capacidades

- Control continuo del tamaño del pecho en imágenes generadas con Krea 2 mediante la intensidad del LoRA.
- La v2.0, según la model card, preserva mejor el rostro y permite alcanzar tamaños mayores que la v1.0.
- Rango de intensidades recomendado: aproximadamente -3 a 3 en la v2 (hasta 2,5 para resultados naturales) y -2 a 4 en la v1.
- Compatibilidad con plataformas que solo aceptan intensidades de LoRA entre 0 y 1 gracias a las copias boosted con factor 5.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un adaptador de edición de imágenes, no un modelo de lenguaje.
- Capacidades multilingües: no aplica ni disponible.
- No dispone de modo thinking, visión general ni audio; su única función es la modificación de atributos en la generación de imágenes.

## Casos de uso

- Generación de imágenes de personajes con control de proporciones: el LoRA se aplica sobre Krea 2 con una intensidad dentro del rango del autor para ajustar el tamaño del pecho de forma gradual, lo que permite explorar variaciones sin regenerar la semilla.
- Iteración de diseño de personajes en estudios de ilustración: se usa la v2 en intensidades cercanas a 2,5 para mantener el rostro coherente mientras se ajusta la silueta, reduciendo el número de generaciones necesarias.
- Integración en plataformas con límite de intensidad de LoRA: se emplean las copias boosted (factor 5) cuando la interfaz solo permite valores entre 0 y 1, consiguiendo el efecto equivalente a una intensidad de 5 × s.
- Exploración del lado negativo del slider: con una copia invertida (factor negativo) se accede a la parte negativa del control usando una intensidad positiva, útil en herramientas que no aceptan valores negativos.
- Pruebas A/B de estilos y proporciones en pipelines de generación por lotes: el LoRA se carga junto al modelo base y se varía la intensidad por prompt para comparar resultados de forma sistemática.
- Archivado y reproducibilidad de ajustes: al publicarse los pesos originales junto a los boosted con SHA256 en la model card, un equipo puede fijar la versión exacta del adaptador y reproducir resultados en producción.
- Investigación sobre control de atributos en modelos de difusión: el adaptador sirve como caso de estudio de cómo un LoRA de bajo rango modifica un atributo concreto sin reentrenar el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el LoRA de forma aislada; depende del modelo base krea2, cuyos requisitos no se detallan en la información proporcionada.
- GPU recomendadas: no disponible; condicionadas por el modelo base.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del repo (0,1 GB) sugiere que el adaptador en sí es ligero, pero la viabilidad depende del modelo base.
- Opciones de despliegue: cualquier runtime que soporte LoRA en safetensors sobre el modelo base (por ejemplo, ComfyUI, Diffusers o A1111, si krea2 está soportado); no se confirma compatibilidad explícita en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea 2 breast slider (alcaitiff) | LoRA sobre krea2 | no disponible | no aplica | other | Hugging Face, 0 descargas |
| Sliders de atributos para modelos de difusión (genéricos) | LoRA | no disponible | no aplica | variable | no disponible |
| Adaptadores LoRA de la comunidad para SDXL y similares | LoRA | no disponible | no aplica | variable | no disponible |

No se dispone de datos de rendimiento ni de alternativas comparables verificables en la información proporcionada, por lo que la comparativa cuantitativa se considera no disponible.

## Limitaciones y advertencias

- Contenido sensible: el adaptador modifica atributos corporales y su uso debe ajustarse a las políticas de contenido de la plataforma de despliegue y a la legislación aplicable.
- Licencia "other": no se especifican los términos exactos; es imprescindible revisar las condiciones antes de cualquier uso comercial o redistribución.
- Riesgo de alucinación visual: como todo LoRA de difusión, puede producir artefactos anatómicos o inconsistencias en intensidades altas; la model card recomienda rangos concretos para evitarlo.
- Dependencia del modelo base: el adaptador no funciona de forma autónoma y su calidad depende de la versión de krea2 utilizada.
- Sesgos: no hay información publicada sobre sesgos del adaptador ni del modelo base.
- Limitaciones de idioma: no aplica al ser un modelo de imagen, pero no se documenta el soporte multilingüe de los prompts.
- Madurez y soporte: cero descargas y cero likes en el momento de la consulta, sin pipeline declarado ni documentación técnica adicional; no es adecuado como dependencia crítica en producción sin validación propia.
- Mezcla de convenciones de nombres en la v2: puede requerir verificación de compatibilidad con el cargador de LoRA del runtime elegido.

## Enlaces

- Hugging Face: https://huggingface.co/NathanCarter/krea2-breast-slider-alcaitiff-boosted
- Civitai v2.0 (referencia de la model card): https://civitai.com/models/2732158 y https://civitai.com/models/3473968
- Civitai v1.0 (referencia de la model card): https://civitai.com/models/2732158 y https://civitai.com/models/3071726

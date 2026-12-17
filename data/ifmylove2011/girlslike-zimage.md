# ifmylove2011/girlslike-zimage

## Resumen

`ifmylove2011/girlslike-zimage` es un repositorio de adaptadores LoRA/LoKR para generación de imágenes texto-a-imagen, entrenados sobre los modelos Tongyi-MAI/Z-Image y Tongyi-MAI/Z-Image-Turbo en precisión BF16. El autor (ifmylove2011) lo publica como una colección de adaptadores de personajes concretos, con nomenclatura diferenciada: los sufijos `zi` corresponden a adaptadores entrenados sobre Z-Image base (utilizables tanto con base como con turbo) y `zit` a adaptadores entrenados sobre la variante turbo (solo compatibles con turbo).

El problema que resuelve es la personalización consistente de personajes en el pipeline Z-Image, un modelo de difusión de la familia Tongyi-MAI. Para Z-Image base el autor emplea LoKR de rango completo, mientras que sobre turbo emplea LoRA convencionales. La relevancia actual radica en que Z-Image es una familia reciente de modelos texto-a-imagen con soporte en `diffusers`, y estos adaptadores muestran cómo se comporta el ajuste fino de bajo rango en sus dos variantes.

El repositorio tiene 8,5 GB, acumula 43.563 descargas y 73 likes, y se distribuye bajo licencia Apache 2.0. El propio autor advierte de que se trata de material de prueba con problemas de anatomía aún sin resolver y que su uso está restringido a fines de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA / LoKR sobre modelo de difusion Z-Image (arquitectura del modelo base no disponible) |
| Parametros totales | No disponible (el repo ocupa 8,5 GB e incluye multiples adaptadores y material grafico) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo texto-a-imagen) |
| Tipos de cuantizacion | No disponible; el autor indica que los adaptadores se entrenaron sobre BF16 |
| Idiomas soportados | No disponibles (los prompts de ejemplo son en chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos para `diffusers` (formato exacto de fichero no disponible) |

## Arquitectura y entrenamiento

El repositorio contiene adaptadores de bajo rango para los modelos de difusión Tongyi-MAI/Z-Image (base) y Tongyi-MAI/Z-Image-Turbo. Segun la model card, para la variante base el autor no dispone de un esquema de entrenamiento generalista fiable y ha optado por LoKR de rango completo; para la variante turbo emplea LoRA. La nomenclatura `zi`/`zit` codifica el modelo sobre el que se entrenó cada adaptador y determina la compatibilidad: `zi` funciona con base y turbo, mientras que `zit` solo funciona con turbo.

El autor señala que los adaptadores `zi` usados sobre turbo producen una textura más cercana a turbo y mejor similitud de personaje en planos medios y lejanos, pero resultados más "planos" en primeros planos. En cuanto a los datos de entrenamiento, no se publica información sobre número de imágenes, composición del dataset ni proceso de anotación. Cada adaptador se asocia a un personaje concreto y el nombre del personaje actúa como token de activación; cuando el nombre entra en conflicto con el modelo base, se emplea un token específico que aparece en la marca de agua de las imágenes de ejemplo con el formato `girlslikezi for xxx`.

## Capacidades

- Generación de imágenes texto-a-imagen mediante adaptadores de personaje sobre Z-Image y Z-Image-Turbo.
- Personalización de identidad: reproduce el aspecto de personajes concretos mediante token de activación (nombre del personaje o token específico).
- Compatibilidad dual de los adaptadores `zi` con los modelos base y turbo; los `zit` quedan restringidos a turbo.
- Control de intensidad del adaptador: el autor recomienda pesos de 0,5 a 1,5 sobre turbo (1,0 en los ejemplos `zi`, 0,9 en los `zit`) y reducirlos sobre base.
- Generación rápida con Z-Image-Turbo: 4 pasos ya son utilizables y más de 10 no aportan ganancias apreciables.
- Opciones de muestreo documentadas: combinaciones `er_sde + sgm_uniform` o `euler + flowmatch`, cfg=1, resolución 1080x1440.
- Ajustes avanzados: doble sampler con scheduler `ddim` en el primer paso para aumentar diversidad y nodo ModelSamplingAuraFlow con shift entre 3 y 10 (shift=3 equivalente al comportamiento original).
- Prompts en chino en los ejemplos publicados.
- No dispone de soporte de tool calling, agentes, visión ni audio (es un modelo de generación de imágenes).

## Casos de uso

- Generación de retratos consistentes de un personaje: usar el adaptador correspondiente con su token de activación y un prompt en chino a 1080x1440 con 4-8 pasos sobre Z-Image-Turbo BF16, aprovechando que el token reproduce la identidad del personaje.
- Exploración de estilos fotográficos en planos medios y lejanos: los adaptadores `zi` sobre turbo conservan mejor la similitud de personaje en planos abiertos que los `zit`, por lo que son preferibles para composiciones de cuerpo entero.
- Iteración rápida de conceptos: con 4 pasos y cfg=1 sobre turbo, el coste por imagen es bajo y permite probar variaciones de prompt y peso del adaptador (0,5-1,5) en pocos minutos.
- Aumento de diversidad en una misma identidad: aplicar el doble sampler con scheduler `ddim` en el primer paso para obtener variaciones sin perder el personaje.
- Ajuste fino de la estética frente a la fidelidad: bajar cfg por debajo de 1 (0,7-1) para reforzar la textura propia de Z-Image, o subirlo entre 1 y 3 para mayor adherencia al prompt a costa de un aspecto más "IA" y mayor tiempo de generación.
- Investigación sobre adaptación de bajo rango en modelos de difusión: el repositorio documenta empíricamente el comportamiento de LoKR de rango completo sobre Z-Image base frente a LoRA sobre turbo, útil para estudiar compatibilidad entre variantes.
- Evaluación comparativa de adaptadores de personaje: el autor publica imágenes de ejemplo con el flujo de trabajo incluido y un espacio de galería que mapea abreviaturas de nombres a nombres reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 8,5 GB, pero incluye múltiples adaptadores y recursos gráficos; el tamaño de cada adaptador individual no está indicado.
- Los adaptadores se entrenaron sobre Z-Image y Z-Image-Turbo en BF16, por lo que la inferencia en BF16 requiere cargar el modelo base completo en memoria; no se especifica la VRAM del modelo base.
- No se indica VRAM estimada ni GPU recomendadas (A100, H100, RTX 4090, etc.) en la información disponible.
- No se indica si el modelo base cabe en GPU de consumo; el dato debe consultarse en la ficha de Tongyi-MAI/Z-Image.
- Despliegue mediante la librería `diffusers` (etiqueta `library_name: diffusers`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión.
- Latencia y throughput: no disponibles. El autor indica que 4 pasos son utilizables en turbo y que más de 10 no aportan ganancias, y que cfg distinto de 1 aumenta el tiempo de generación.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ifmylove2011/girlslike-zimage | Adaptadores LoRA/LoKR sobre Z-Image | No disponible (repo de 8,5 GB) | No aplica | Sin benchmarks publicados | Apache 2.0 | Hugging Face, 43.563 descargas |
| Tongyi-MAI/Z-Image (base) | Modelo de difusión texto-a-imagen | No disponible | No aplica | No disponible en esta ficha | No disponible | Hugging Face (modelo base) |
| Tongyi-MAI/Z-Image-Turbo | Modelo de difusión texto-a-imagen (variante rápida) | No disponible | No aplica | No disponible en esta ficha | No disponible | Hugging Face (modelo base) |

No se dispone de datos de benchmarks ni de especificaciones de parámetros de los modelos base en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El autor declara explícitamente que el material es de prueba y que no debe usarse para suplantación, engaño u otros fines inapropiados.
- Los adaptadores están entrenados para reproducir la apariencia de personas reales mediante su nombre como token de activación, lo que plantea riesgos legales y éticos de uso indebido de imagen.
- Problemas de anatomía: el autor advierte de que persisten de forma abundante, que ya existen en el modelo base y que afectan al entrenamiento, volviendo inestables los problemas de extremidades.
- Compatibilidad limitada: los adaptadores `zit` solo funcionan con turbo; los `zi` funcionan con ambos, pero el autor califica la compatibilidad general como "cuestionable".
- Los adaptadores entrenados sobre turbo tienen peor compatibilidad que los entrenados sobre base.
- Recomendaciones de peso: no superar 1,5 sobre turbo y reducirlo sobre base; un peso excesivo degrada el resultado.
- Idiomas: los ejemplos usan prompts en chino; no se documenta el comportamiento con prompts en otros idiomas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero sí existe riesgo de artefactos anatómicos y de deriva de identidad si el token de activación se usa incorrectamente.
- Licencia Apache 2.0 en el repositorio; deben verificarse por separado las condiciones de los modelos base Tongyi-MAI/Z-Image y Z-Image-Turbo.
- El autor indica que algunas personas reales ya están presentes en el dataset de Z-Image y que el token de activación se añade para evitar confusiones de concepto o reforzar la generación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ifmylove2011/girlslike-zimage
- Modelo base Tongyi-MAI/Z-Image: https://huggingface.co/Tongyi-MAI/Z-Image
- Modelo base Tongyi-MAI/Z-Image-Turbo: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Aplicación de galería (mapeo de abreviaturas a nombres): https://huggingface.co/spaces/ifmylove2011/girlslike_lora_gallery/blob/main/app.py
- Galería de miniaturas: https://huggingface.co/spaces/ifmylove2011/girlslike_lora_gallery
- Fuente de prompts de ejemplo en Civitai: https://civitai.com/models/2231696

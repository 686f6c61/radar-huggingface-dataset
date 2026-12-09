# ifmylove2011/girlslike-zimage

## Resumen

GirlsLike-Zimage es una colección de adaptadores LoRA/LoKR para generación de imágenes de personas concretas, entrenados sobre el modelo base Z-Image (y su variante Turbo) de Tongyi-MAI (Alibaba). El autor, ifmylove2011, publica esta serie como material de prueba personal orientado a reproducir el aspecto de figuras femeninas específicas mediante disparadores textuales; no se trata de un modelo de lenguaje ni de un modelo fundacional, sino de un conjunto de pesos auxiliares que se cargan junto al modelo difusor base en pipelines de `diffusers` u otros entornos compatibles.

El repositorio distingue dos familias según el modelo de entrenamiento: los sufijos `zi` corresponden a adaptadores entrenados sobre Z-Image Base (implementados como LoKR de rango completo) y los sufijos `zit` a los entrenados sobre Z-Image Turbo. Los `zi` son compatibles tanto con Base como con Turbo, mientras que los `zit` solo funcionan con Turbo. El autor advierte que el entrenamiento sobre la variante Base carece todavía de una receta generalizable y que la compatibilidad entre variantes es dudosa en varios aspectos.

La relevancia práctica es acotada: se trata de un recurso de personalización visual para creadores que ya trabajan con el ecosistema Z-Image, con 31.824 descargas y 72 likes en el momento de la consulta. El repositorio ocupa 8,4 GB y se distribuye bajo licencia Apache 2.0, aunque el propio autor restringe el uso a pruebas y prohíbe explícitamente su empleo para suplantación o engaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA/LoKR sobre un modelo de difusión text-to-image (Z-Image de Tongyi-MAI); la arquitectura interna del modelo base no se detalla en la información disponible |
| Parámetros totales | No disponible (el repositorio pesa 8,4 GB, pero no se especifica el número de parámetros de los adaptadores ni del base) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantización | El autor cita explícitamente BF16 para el modelo base; no se documentan otras cuantizaciones para los adaptadores |
| Idiomas soportados | No disponible (los ejemplos usan prompts en chino; el modelo base Z-Image probablemente acepta inglés, pero no se confirma) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos compatibles con `diffusers`; el formato concreto (safetensors u otro) no se detalla en la información disponible |

## Arquitectura y entrenamiento

Los adaptadores se construyen sobre Z-Image, un modelo de difusión text-to-image de Tongyi-MAI. Para la variante `zi` el autor emplea LoKR de rango completo, una descomposición tensorial de bajo rango que aproxima actualizaciones de peso completas con menos parámetros que un fine-tuning íntegro. Para la variante `zit` no se especifica la técnica exacta, aunque se deduce un esquema LoRA convencional sobre la variante Turbo. El entrenamiento se realiza en BF16 y el autor reconoce que la receta para el modelo Base «aún no tiene una solución general viable», lo que explica la experimentación con LoKR de rango completo.

No se documentan el volumen de datos de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO (no aplicables habitualmente a modelos de difusión, pero no se confirma). Tampoco se detalla la innovación técnica más allá del uso de LoKR y de la inclusión de nombres reales como disparadores, aprovechando que Z-Image Turbo ya es capaz de generar ciertas figuras conocidas directamente desde el prompt.

## Capacidades

- Generación text-to-image de retratos y figuras femeninas concretas mediante disparadores textuales (nombre real o palabra clave específica indicada en la marca de agua de las imágenes de ejemplo).
- Personalización de identidad sobre el modelo base Z-Image Base y Z-Image Turbo según la variante (`zi` o `zit`).
- Compatibilidad cruzada limitada: los adaptadores `zi` funcionan en Base y Turbo; los `zit` solo en Turbo.
- Control de intensidad del adaptador: el autor recomienda pesos entre 0,5 y 1,5, con 1,0 como valor de referencia en Turbo y valores más bajos al combinarlos con Base o fine-tunes.
- Ajuste de la generación mediante parámetros del sampler: 8 pasos en Turbo (4 pasos ya utilizables, sin ganancia clara por encima de 10), cfg entre 0,7 y 1 para realzar la textura, entre 1 y 3 para mayor fidelidad al prompt, y samplers como `er_sde` + `sgm_uniform` o `euler` + `flowmatch`.
- Soporte de doble sampler y del nodo ModelSamplingAuraFlow con valores de shift entre 3 y 10 para variar la diversidad.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multimodalidad de texto; es un adaptador puramente visual.

## Casos de uso

- Creación de retratos consistentes de un personaje concreto para ilustración editorial o proyectos de ficción: el adaptador fija la identidad visual y permite generar variaciones de encuadre y expresión con el mismo disparador.
- Producción de material de referencia para artistas y diseñadores de personajes: sirve para explorar estilos y ángulos de un mismo rostro antes de pasar a modelado o pintura final.
- Generación de avatares y assets para prototipos de aplicaciones o videojuegos en fase de preproducción, donde se necesita coherencia de personaje sin encargar arte final.
- Pruebas de concepto de personalización de modelos de difusión: útil para investigadores que estudian la transferencia de identidad con LoKR frente a LoRA y la compatibilidad entre variantes Base y Turbo.
- Creación de imágenes de acompañamiento para blogs o redes con estética fotográfica de retrato, ajustando cfg y shift para controlar el acabado.
- Experimentación con pipelines de `diffusers` y ComfyUI: los flujos de ejemplo incluidos permiten reproducir la configuración exacta (sampler, pasos, resolución 1080×1440, peso del LoRA) y comparar resultados entre Base y Turbo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no reporta métricas cuantitativas de fidelidad, FID, CLIP score ni comparaciones numéricas con otros adaptadores; solo describe cualitativamente el comportamiento (mejor similitud en planos medios y lejanos con `zi` sobre Turbo, rostros «más planos» en primer plano, problemas anatómicos persistentes).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de adaptadores sobre Z-Image en BF16, el requisito vendrá determinado por el modelo base completo, no por el LoRA (que añade una fracción pequeña de memoria).
- GPU recomendadas: no especificadas en la información disponible; el autor solo cita ejecuciones en BF16 con Z-Image Turbo.
- Compatibilidad con GPU de consumo: no confirmada; depende del peso y la cuantización del modelo base Z-Image, dato no incluido en la ficha original.
- Opciones de despliegue: `diffusers` (librería declarada) y flujos de ComfyUI, ya que las imágenes de ejemplo incluyen workflows y se mencionan nodos como ModelSamplingAuraFlow.
- Latencia y throughput: no disponibles; el autor solo indica que aumentar cfg por encima de 1 o por debajo de 0,7 incrementa el tiempo de generación, sin cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Compatibilidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GirlsLike-Zimage (este) | LoRA/LoKR de identidad | Z-Image Base y Turbo | `zi` en Base y Turbo; `zit` solo en Turbo | Apache 2.0 | Hugging Face, 31.824 descargas |
| Adaptadores LoRA de identidad para Flux | LoRA de identidad | FLUX.1 | Específica de FLUX | Varía (a menudo no comercial) | Hugging Face, Civitai |
| Adaptadores LoRA de identidad para SDXL | LoRA de identidad | Stable Diffusion XL | Solo SDXL | CreativeML OpenRAIL++-M | Hugging Face, Civitai |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada; la comparación se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- El propio autor califica el proyecto como material de prueba y prohíbe su uso para suplantación, engaño u otros fines inapropiados; la generación de personas reales identificables plantea riesgos legales y éticos en la Unión Europea (RGPD, derechos de imagen).
- Compatibilidad dudosa entre variantes: los `zit` solo funcionan en Turbo y los `zi` pierden fidelidad en primer plano; el autor admite que la receta de entrenamiento sobre Base no está resuelta.
- Persisten problemas anatómicos (extremidades, proporciones) que el autor atribuye al propio modelo base y que el entrenamiento no corrige de forma estable.
- Riesgo de confusión de identidades: muchos nombres reales ya están presentes en el dataset de Z-Image, por lo que el disparador puede mezclarse con el conocimiento previo del modelo; algunos personajes solo se generan bien en Turbo.
- La licencia Apache 2.0 cubre los adaptadores, pero el uso comercial debe evaluarse también frente a la licencia y condiciones del modelo base Z-Image y frente a los derechos de imagen de las personas representadas.
- No se documentan sesgos demográficos ni evaluaciones de seguridad; la colección se centra en figuras femeninas y prompts de retrato, con diversidad limitada.
- Los prompts de ejemplo están en chino y no se confirma el soporte multilingüe del pipeline.
- El repositorio incluye imágenes de ejemplo con marcas de agua que indican el disparador correcto; ignorarlas produce resultados inconsistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ifmylove2011/girlslike-zimage
- Aplicación de galería con abreviaturas de nombres: https://huggingface.co/spaces/ifmylove2011/girlslike_lora_gallery/blob/main/app.py
- Modelo base Z-Image: https://huggingface.co/Tongyi-MAI/Z-Image
- Modelo base Z-Image Turbo: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Fuente de prompts citada por el autor (Civitai): https://civitai.com/models/2231696

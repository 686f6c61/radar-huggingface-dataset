# ifmylove2011/girlslike-zimage

## Resumen

`ifmylove2011/girlslike-zimage` es una colección de adaptadores LoRA/LoKR para generación de texto a imagen (text-to-image) entrenados sobre el modelo base `Tongyi-MAI/Z-Image` y su variante acelerada `Tongyi-MAI/Z-Image-Turbo`, ambos en precisión BF16. El autor, `ifmylove2011`, publica el repositorio como espacio de pruebas para evaluar el entrenamiento de LoKR de rango completo sobre Z-Image Base y LoRA sobre Z-Image Turbo, orientados a la reproducción de rostros y figuras humanas concretas.

El repositorio se distribuye con licencia Apache 2.0 y la librería `diffusers`, con un tamaño de 8,6 GB y más de 45.000 descargas. Los adaptadores se identifican con los sufijos `zi` (entrenados sobre Z-Image Base) y `zit` (entrenados sobre Z-Image Turbo); los `zi` son compatibles con ambos modelos, mientras que los `zit` solo funcionan sobre Turbo. La model card indica explícitamente que el proyecto es de uso personal y experimental, y advierte de problemas de anatomía persistentes.

No se trata de un modelo de lenguaje ni de un modelo fundacional completo, sino de pesos adaptadores que modifican el comportamiento de un modelo de difusión subyacente. Por tanto, sus capacidades, requisitos de hardware y limitaciones dependen en gran medida del modelo base Z-Image sobre el que se aplican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/LoKR sobre modelo de difusion Z-Image (text-to-image) |
| Parametros totales | No disponible (pesos adaptadores; tamano de repo 8,6 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | No disponible (los ejemplos usan BF16; compatibilidad con cuantizacion no documentada) |
| Idiomas soportados | No disponible (prompts de ejemplo en chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de diffusers (safetensors, presumible; no detallado en la model card) |

## Arquitectura y entrenamiento

El repositorio contiene adaptadores de bajo rango (LoKR y LoRA) entrenados sobre los modelos Z-Image Base y Z-Image Turbo de Tongyi-MAI en precisión BF16. Según la model card, el entrenamiento sobre Z-Image Base se realizó con LoKR de rango completo, dado que no existía un esquema general viable para ese modelo base en el momento de la publicación. Los adaptadores con sufijo `zi` se entrenaron sobre Base y son compatibles tanto con Base como con Turbo; los `zit` se entrenaron sobre Turbo y solo funcionan sobre Turbo.

La model card señala que los `zi` aplicados sobre Turbo producen una textura más cercana a Turbo, con mejor similitud de identidad en planos medios y lejanos pero resultados más "planos" en primeros planos. Los `zit` presentan peor compatibilidad general. El entrenamiento añade como palabra de activación el nombre real de la persona representada, ya que Z-Image Turbo puede generar directamente algunos personajes reales a partir de su nombre; cuando el nombre ya está ocupado en el modelo base, se emplea una palabra de activación específica que aparece en la marca de agua de las imágenes de ejemplo (formato `girlslikezi for xxx`). No se documentan el número de tokens, la composición del dataset ni el uso de RLHF o DPO, que no aplican a este tipo de adaptadores.

## Capacidades

- Generación de imágenes de personas reales mediante texto a imagen, condicionada por una palabra de activación (nombre real o palabra específica).
- Compatibilidad con Z-Image Base y Z-Image Turbo (adaptadores `zi`); los `zit` solo con Turbo.
- Ajuste de intensidad del adaptador: la model card recomienda pesos de 0,5 a 1,5, con 1,0 como valor de referencia sobre Turbo y valores más bajos sobre Base.
- Generación con prompts en chino, según los ejemplos documentados.
- Control de la generación mediante parámetros de muestreo: 8 pasos en Turbo, muestreadores `er_sde + sgm_uniform` o `euler + flowmatch`, `cfg=1`, resolución 1080x1440.
- Uso de doble muestreador para aumentar la diversidad, cambiando el planificador a `ddim` en el primer paso.
- Ajuste del parámetro `shift` mediante el nodo `ModelSamplingAuraFlow` (rango 3-10; `shift=3` equivale al comportamiento original).
- No dispone de soporte de tool calling, agentes, razonamiento multilingüe ni otras capacidades de modelos de lenguaje.

## Casos de uso

- Pruebas de investigación sobre entrenamiento de LoKR de rango completo en modelos de difusión: el repositorio sirve como referencia para evaluar qué hiperparámetros y configuraciones funcionan sobre Z-Image Base, un caso que el autor describe como poco explorado.
- Generación de retratos fotorrealistas de personas concretas en proyectos personales: aplicando el adaptador con peso 1,0 sobre Z-Image Turbo y la palabra de activación correspondiente, se obtienen imágenes con la identidad de la persona representada.
- Evaluación comparativa de adaptadores `zi` frente a `zit`: permite medir diferencias de compatibilidad, similitud de identidad y calidad de textura entre adaptadores entrenados sobre Base y sobre Turbo.
- Creación de galerías de ejemplo y flujos de trabajo reproducibles: las imágenes de ejemplo incluyen el flujo de trabajo completo, lo que facilita replicar los resultados en ComfyUI u otras interfaces compatibles con nodos de diffusers.
- Experimentación con parámetros de muestreo en modelos de difusión: el repositorio documenta combinaciones de muestreadores, `cfg`, `shift` y número de pasos que pueden reutilizarse para estudiar el compromiso entre calidad, diversidad y tiempo de generación.
- Integración en pipelines de generación de imágenes con `diffusers`: al publicarse como adaptadores de la librería `diffusers`, pueden cargarse mediante las utilidades estándar de LoRA para combinarlos con el modelo base en scripts de Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica para los adaptadores. Depende del modelo base Z-Image en BF16; el repositorio ocupa 8,6 GB, lo que da una referencia del orden de magnitud de los pesos.
- GPU recomendadas: no disponible en la información proporcionada. Los ejemplos se generaron con Z-Image Turbo en BF16, lo que implica GPUs con memoria suficiente para el modelo base completo en esa precisión.
- Cabe en GPU de consumo: no disponible; no se documenta el modelo base ni sus requisitos.
- Opciones de despliegue: `diffusers` (librería declarada). La model card menciona nodos de ComfyUI (`ModelSamplingAuraFlow`), lo que indica compatibilidad con flujos de trabajo de ComfyUI.
- Latencia y throughput: no disponibles. La model card indica que 4 pasos ya son utilizables en Turbo y que más de 10 pasos no aportan mejoras significativas; valores de `cfg` entre 0,7 y 1 o entre 1 y 3 aumentan el tiempo de generación.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ifmylove2011/girlslike-zimage | LoRA/LoKR sobre Z-Image | No disponible | No aplica | No disponible | Apache 2.0 | Hugging Face, 45.875 descargas |
| Tongyi-MAI/Z-Image | Modelo base text-to-image | No disponible | No aplica | No disponible | No disponible en la información | Hugging Face |
| Tongyi-MAI/Z-Image-Turbo | Variante acelerada de Z-Image | No disponible | No aplica | No disponible | No disponible en la información | Hugging Face |

No se dispone de datos de benchmarks ni de parámetros de los modelos base en la información proporcionada, por lo que la comparativa se limita a la relación de dependencia entre el adaptador y sus modelos base.

## Limitaciones y advertencias

- La model card advierte de que los resultados son solo para pruebas y no deben usarse para suplantación, engaño u otros fines indebidos.
- Persisten problemas de anatomía en las imágenes generadas, que el autor atribuye a limitaciones del propio modelo base Z-Image y que afectan también al entrenamiento.
- La compatibilidad de los adaptadores `zit` es limitada; los `zi` son más compatibles pero pueden producir resultados más planos en primeros planos.
- El peso del adaptador debe mantenerse preferentemente por debajo de 1,5; valores superiores pueden degradar la calidad.
- La generación de personas reales plantea riesgos legales y éticos según la jurisdicción; la licencia Apache 2.0 no exime de responsabilidad sobre el uso de la imagen de terceros.
- La model card está redactada en chino y no documenta el dataset de entrenamiento, el número de imágenes ni el proceso de curación, lo que dificulta evaluar sesgos.
- No se documentan sesgos conocidos, límites de idioma ni restricciones adicionales de licencia más allá de Apache 2.0.
- El repositorio depende de modelos base externos cuyo mantenimiento y disponibilidad no controla el autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ifmylove2011/girlslike-zimage
- Aplicación de galería de la serie: https://huggingface.co/spaces/ifmylove2011/girlslike_lora_gallery/blob/main/app.py
- Modelo base Z-Image: https://huggingface.co/Tongyi-MAI/Z-Image
- Modelo base Z-Image-Turbo: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Fuente de prompts citada (Civitai): https://civitai.com/models/2231696

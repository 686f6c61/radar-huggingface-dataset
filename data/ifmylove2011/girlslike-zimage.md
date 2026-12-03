# ifmylove2011/girlslike-zimage

## Resumen

GirlsLike-ZImage es un adaptador LoRA/LoKR de bajo rango para generación de imágenes texto-a-imagen, entrenado sobre el modelo base Tongyi-MAI/Z-Image (y su variante Turbo). Lo desarrolla el usuario de Hugging Face ifmylove2011 y su propósito declarado es la reproducción de retratos de personas concretas mediante el uso de disparadores basados en nombres propios. No es un modelo fundacional, sino un conjunto de pesos de adaptación que se cargan sobre el modelo base para modificar su comportamiento generativo.

El repositorio distribuye dos variantes de adaptadores: la serie "zi", entrenada sobre Z-Image base mediante un esquema de LoKR de rango completo, y la serie "zit", entrenada sobre Z-Image Turbo. Según la model card, los adaptadores "zi" son compatibles tanto con el modelo base como con Turbo, mientras que los "zit" solo funcionan con Turbo. El tamaño del repositorio es de 8,3 GB, lo que incluye los pesos de los adaptadores y las imágenes de ejemplo con sus flujos de trabajo embebidos.

La relevancia de esta ficha es fundamentalmente práctica: documenta un adaptador de nicho con más de 33.000 descargas, publicado bajo licencia Apache 2.0, que ilustra el ecosistema de personalización de modelos de difusión. Es importante señalar desde el inicio que el propio autor restringe el uso a pruebas y prohíbe explícitamente emplearlo para suplantación o engaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/LoKR sobre modelo de difusión Z-Image (transformer de difusión) |
| Parámetros totales | No disponible (adaptador de bajo rango; el tamaño del repo, 8,3 GB, incluye pesos e imágenes) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo texto-a-imagen) |
| Tipos de cuantizacion | No disponible (los ejemplos usan BF16) |
| Idiomas soportados | No disponible (los prompts de ejemplo están en chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos compatibles con diffusers (safetensors presumiblemente, no confirmado en la información) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Z-Image, un modelo de difusión texto-a-imagen de Tongyi-MAI, en sus variantes base y Turbo. La técnica de adaptación empleada para la serie "zi" es un LoKR de rango completo, una variante de descomposición de bajo rango (Kronecker) que, según el autor, es el único esquema que ha resultado viable para el modelo base de Z-Image hasta la fecha. La serie "zit" se entrena directamente sobre Turbo y presenta, según la model card, peor compatibilidad cruzada.

No se especifican en la información disponible el número de tokens, la composición del dataset de entrenamiento ni si se aplicaron técnicas de RLHF o DPO (no aplicables a un adaptador de difusión de este tipo). El autor indica que los disparadores son los nombres propios de las personas representadas y que, cuando el nombre ya está "ocupado" en el modelo base, se recurre a disparadores específicos documentados en las marcas de agua de las imágenes de ejemplo (formato "girlslikezi for xxx"). Se menciona que muchos personajes reales ya forman parte del dataset de Z-Image con distinto peso, y que los disparadores sirven para evitar confusiones de concepto.

## Capacidades

- Generación de retratos fotorrealistas de personas concretas mediante disparadores de nombre.
- Compatibilidad de la serie "zi" con Z-Image base y Z-Image Turbo; la serie "zit" solo con Turbo.
- Control de intensidad del adaptador (pesos recomendados entre 0.5 y 1.5; el autor sugiere no superar 1.5 con Turbo y reducir el peso con el modelo base).
- Generación con prompts en chino (los ejemplos documentados usan prompts en chino).
- Ajuste de muestreo mediante doble sampler y scheduler DDIM para aumentar diversidad.
- Control de la escala de flow matching mediante el nodo ModelSamplingAuraFlow (shift entre 3 y 10).
- Ajuste de CFG: valores entre 0.7 y 1 amplifican la textura del modelo base; entre 1 y 3 mejoran la precisión a costa de un aspecto más "AI".
- No se documentan capacidades de tool calling, agentes, visión ni audio (no aplican a un modelo texto-a-imagen).

## Casos de uso

- Pruebas de investigación sobre personalización de modelos de difusión: el adaptador sirve para estudiar cómo un LoKR de rango completo sobre un modelo base se transfiere a su variante Turbo, con y sin pérdida de fidelidad.
- Generación de retratos de referencia en entornos controlados de test: útil para evaluar la estabilidad de identidad en distintos encuadres (primer plano frente a plano medio) y documentar las diferencias de calidad entre las series "zi" y "zit".
- Evaluación comparativa de técnicas de adaptación: al ser un LoKR de rango completo, permite contrastar su comportamiento frente a LoRA estándar en el mismo modelo base, midiendo compatibilidad y artefactos anatómicos.
- Reproducción de flujos de trabajo en ComfyUI: las imágenes de ejemplo incluyen los flujos embebidos, lo que facilita replicar configuraciones (8 pasos, er_sde + sgm_uniform, CFG=1, resolución 1080x1440) en pipelines de prueba.
- Estudio de la influencia de disparadores en modelos con conocimiento previo de personajes: permite analizar cómo los nombres propios ya presentes en el dataset base interactúan con los disparadores añadidos.
- Docencia y demostración de buenas prácticas de etiquetado de adaptadores: la distinción entre sufijos "zi" y "zit" y el uso de marcas de agua para documentar disparadores específicos son un ejemplo práctico de gestión de versiones en adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas cuantitativas (FID, CLIP score, similitud facial) ni comparaciones numéricas con otros adaptadores.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Al tratarse de un adaptador sobre Z-Image, los requisitos vienen determinados por el modelo base en BF16; el autor menciona explícitamente el uso de "z-image turbo bf16".
- GPU recomendadas: no disponible. No se especifican modelos de GPU en la documentación.
- Compatibilidad con GPU de consumo: no confirmada en la información; depende enteramente de los requisitos del modelo base Z-Image, que no se detallan aquí.
- Opciones de despliegue: diffusers (librería declarada) y ComfyUI (los ejemplos incluyen flujos de trabajo y nodos como ModelSamplingAuraFlow). No se mencionan vLLM, llama.cpp ni TGI, que no aplican a modelos de difusión.
- Latencia y throughput: no disponibles. El autor indica que aumentar el CFG por encima de 1 incrementa el tiempo de generación, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Licencia | Contexto/uso |
|---|---|---|---|---|
| GirlsLike-ZImage (este) | LoKR/LoRA de retratos | Z-Image / Z-Image Turbo | Apache 2.0 | Texto-a-imagen, disparadores por nombre |
| Adaptadores LoRA genéricos para Z-Image | LoRA | Z-Image | Variable según autor | No disponible en la información |
| Adaptadores LoRA para otros modelos de difusión (p. ej. SDXL) | LoRA | SDXL | Variable | No comparable directamente por distinto modelo base |

No se dispone de datos de rendimiento ni de comparativas cuantitativas con alternativas en la información proporcionada. La comparación se limita al tipo de artefacto (adaptador de bajo rango) y al modelo base.

## Limitaciones y advertencias

- El autor restringe explícitamente el uso a pruebas y prohíbe emplearlo para suplantación de identidad, engaño u otros fines inapropiados.
- La compatibilidad entre series es limitada: los adaptadores "zit" solo funcionan con Turbo, y los "zi" presentan problemas de anatomía (el autor reconoce que persisten "problemas anatómicos graves" que afectan también al entrenamiento).
- El autor califica la compatibilidad general como "dudosa" y señala que los problemas de extremidades vuelven a ser inestables y difíciles de resolver.
- Riesgo elevado de alucinación visual y de artefactos en la generación de personas, especialmente en planos cercanos, donde el autor describe el resultado como más "plano".
- La calidad depende fuertemente de parámetros de muestreo (pasos, sampler, scheduler, CFG, shift); configuraciones fuera de las recomendadas degradan el resultado.
- El uso de nombres propios de personas reales como disparadores plantea riesgos éticos y legales en jurisdicciones con protección de derechos de imagen, independientemente de la licencia Apache 2.0 del artefacto.
- La licencia Apache 2.0 cubre los pesos del adaptador, pero no exime del cumplimiento de la licencia del modelo base Z-Image ni de la normativa aplicable sobre imagen de personas.
- No se documentan sesgos demográficos ni evaluaciones de equidad; el conjunto de ejemplo está compuesto exclusivamente por retratos femeninos.
- Los prompts de ejemplo están en chino; no se confirma el rendimiento con prompts en castellano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ifmylove2011/girlslike-zimage
- Galería de la serie (código de la app): https://huggingface.co/spaces/ifmylove2011/girlslike_lora_gallery/blob/main/app.py
- Modelo base Z-Image: https://huggingface.co/Tongyi-MAI/Z-Image
- Modelo base Z-Image Turbo: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Fuente de prompts citada por el autor (Civitai): https://civitai.com/models/2231696

# ifmylove2011/girlslike-zimage

## Resumen

GirlsLike-ZImage es una coleccion de adaptadores LoKr/LoRA para generacion de imagenes texto-a-imagen, entrenada por el usuario ifmylove2011 sobre el modelo Z-Image de Tongyi-MAI. Su proposito declarado es reproducir el rostro de personas reales concretas (mayoritariamente celebridades femeninas) mediante un trigger word que puede ser el nombre propio o un identificador especifico. Los sufijos del repositorio distinguen el modelo base empleado en el entrenamiento: "zi" corresponde a Z-Image base y "zit" a Z-Image Turbo; los adaptadores zi funcionan en ambos modelos, mientras que los zit solo son compatibles con Turbo.

Resuelve un problema practico de los flujos de generacion de imagenes: la identidad facial consistente y controlable con un unico token de disparo, evitando la mezcla de conceptos cuando el modelo base ya contiene parcialmente a la persona en sus datos de entrenamiento. El repositorio acumula 64.262 descargas y 75 likes, con un peso total de 8,7 GB, y se publica bajo licencia Apache 2.0.

Es relevante ahora porque Z-Image y Z-Image Turbo son modelos difusion de ultima generacion para texto-a-imagen, y la comunidad esta explorando tecnicas de adaptacion de bajo rango (LoKr de rango completo, pesos entre 0,5 y 1,5) para anadir identidades nuevas sin reentrenar el modelo completo. El autor advierte explicitamente de que el entrenamiento sobre el modelo base carece aun de una receta general solida y de que persisten problemas anatomicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen (Z-Image) con adaptadores LoKr/LoRA acoplados |
| Parametros totales | no disponible (el repositorio pesa 8,7 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (prompts de texto; no es un modelo de lenguaje) |
| Tipos de cuantizacion | BF16 (modelo base referenciado como Z-Image Base/Turbo BF16); no disponible el detalle de cuantizaciones del adaptador |
| Idiomas soportados | no disponible (la model card indica que los prompts de ejemplo son en chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors gestionado mediante la libreria diffusers (peso del repo: 8,7 GB) |

## Arquitectura y entrenamiento

El repositorio contiene adaptadores de bajo rango (LoRA/LoKr) aplicados sobre Tongyi-MAI/Z-Image y Tongyi-MAI/Z-Image-Turbo, modelos de difusion para generacion de imagenes a partir de texto. La receta elegida para los adaptadores "zi" (entrenados sobre Z-Image base) es un LoKr de rango completo, ya que, segun el autor, no existe todavia una solucion general y estable para entrenar sobre el modelo base. Los adaptadores "zit" se entrenaron sobre la variante Turbo y presentan menor compatibilidad cuando se combinan con modelos base o con otros ajustes finos.

El entrenamiento especifico la identidad de cada sujeto anadiendo su nombre real como trigger word, o un token especifico alternativo cuando el nombre ya estaba ocupado en el modelo base (en ese caso el token aparece en la marca de agua de las imagenes de ejemplo con el patron "girlslikezi for xxx"). No se detalla en la informacion disponible el numero de imagenes, el regimen de pasos, la tasa de aprendizaje, el metodo de regularizacion ni si se empleo tecnica de captions automatica. Las personas retratadas ya estan parcialmente presentes en el dataset de Z-Image con distinto grado de peso, de ahi la necesidad de tokens de disparo para evitar confusiones de concepto.

## Capacidades

- Generacion de imagenes texto-a-imagen fotorrealistas a resoluciones como 1080x1440.
- Reproduccion de identidad facial de personas concretas mediante trigger word (nombre real o token especifico).
- Funciona en dos modos: adaptadores zi compatibles con Z-Image Base y Turbo; adaptadores zit solo con Turbo.
- Acepta prompts en chino en los ejemplos publicados (soporte multilingue no documentado formalmente).
- Control de fidelidad mediante escala del adaptador (rango recomendado 0,5-1,5, con 1,0 como valor tipico en zi y 0,9 en zit).
- Comp ATIBLE con pipelines diffusers y con flujos de ComfyUI (se mencionan nodos ModelSamplingAuraFlow para ajustar el parametro shift).
- Generacion con 8 pasos en Turbo BF16, cfg=1 y combinaciones de samplers como er_sde + sgm_uniform o euler + flowmatch.
- Soporte de doble sampler y de ddim como scheduler para aumentar diversidad.
- No se documentan capacidades de vision, audio, tool calling ni razonamiento; es exclusivamente un modelo de imagen.

## Casos de uso

- Generacion de retratos consistentes de un personaje para proyectos creativos: el adaptador fija la identidad con un trigger word y permite mantener el mismo rostro a lo largo de una serie de imagenes con 8 pasos en Turbo.
- Produccion de imagenes de estilo editorial o moda con poses y vestuario variables: se combina el adaptador de identidad con prompts detallados y resolucion vertical 1080x1440 para obtener composiciones tipo fotografia de estudio.
- Prototipado de personajes para guiones, storyboards o videojuegos antes de contar con diseno final: el LoKr permite iterar rapidamente sobre apariencia facial sin reentrenar.
- Experimentacion en investigacion sobre personalizacion de modelos difusion: comparar adaptadores LoKr de rango completo sobre base frente a Turbo para estudiar compatibilidad y degradacion de la calidad.
- Evaluacion de tecnicas de control fine-grained: ajustar la escala del adaptador (0,5-1,5) y el shift via ModelSamplingAuraFlow para analizar el compromiso entre similitud y naturalidad.
- Demostraciones y galerias interactivas: el repositorio incluye ejemplos con flujo de trabajo en cada imagen y una galeria en Hugging Face Spaces que mapea abreviaturas a nombres reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio pesa 8,7 GB y la model card recomienda ejecutar el modelo base en BF16, lo que exige tarjetas con al menos 16-24 GB de VRAM para el pipeline completo.
- GPU recomendadas: GPUs de datacenter como A100 o H100 para el modelo base BF16; en consumer GPU no se documenta compatibilidad, aunque tarjetas con 24 GB (RTX 3090/4090) son el minimo razonable para BF16 sin cuantizacion.
- Opciones de despliegue: libreria diffusers (declarada en el repositorio) y flujos de ComfyUI (se citan nodos ModelSamplingAuraFlow y configuraciones de sampler compatibles con ComfyUI).
- Latencia y throughput: no disponible. Si se documenta la recomendacion de usar 8 pasos en Turbo BF16 con cfg=1, ademas de 4 pasos como minimo practico y sin beneficios claros por encima de 10 pasos.
- Parametros de generacion recomendados: resolucion 1080x1440, LoRA 0,5-1,5, cfg en torno a 1 (con 0,7<cfg<1 se acentua la textura y con 1<cfg<3 se incrementa la adherencia al prompt a costa de un estilo mas artificial).

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GirlsLike-ZImage | Adaptadores LoKr/LoRA para Z-Image | no disponible (repo 8,7 GB) | no aplica | sin benchmarks publicados | Apache 2.0 | Hugging Face |
| Tongyi-MAI/Z-Image | Modelo difusion texto-a-imagen base | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Tongyi-MAI/Z-Image-Turbo | Variante turbo del modelo base | no disponible | no aplica | no disponible | no disponible | Hugging Face |

No se dispone en la informacion proporcionada de cifras de parametros, contexto ni benchmarks de los modelos comparados, por lo que la comparacion quantitativa queda como no disponible.

## Limitaciones y advertencias

- El propio autor advierte de que los adaptadores son experimentales, destinados solo a pruebas, y que la calidad puede ser inestable.
- Persisten problemas anatomicos significativos: el autor indica que son frecuentes incluso en el modelo base y que el entrenamiento los reactiva.
- La compatibilidad entre adaptadores es irregular; los adaptadores zit (Turbo) presentan peor compatibilidad que los zi (base).
- Riesgo elevado de uso indebido: se trata de LoRAs entrenadas sobre personas reales con trigger word de su nombre. La model card prohibe explicitamente su uso para suplantacion, enganyo u otros fines inapropiados.
- La identificacion de personas reales mediante adaptadores puede infringir derechos de imagen o legislacion de deepfakes en diversas jurisdicciones; la licencia Apache 2.0 no exime de esas obligaciones legales.
- Algunas personas ya estan parcialmente presentes en el dataset de Z-Image, lo que puede generar resultados inconsistentes si no se usa el token de disparo correcto.
- Los prompts de los ejemplos provienen de una coleccion de Civitai, por lo que el ajuste fino del prompt para obtener buenos resultados puede no ser trivial.
- No hay documentacion sobre soporte multilingue ni sobre el comportamiento fuera del dominio de retratos femeninos.
- Los ejemplos de galeria enlazan con nombres reales a traves de un Space externo, lo que anade una dependencia de mantenimiento externo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ifmylove2011/girlslike-zimage
- Modelo base Z-Image: https://huggingface.co/Tongyi-MAI/Z-Image
- Variante Turbo: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Galeria y mapeo de abreviaturas: https://huggingface.co/spaces/ifmylove2011/girlslike_lora_gallery/blob/main/app.py
- Coleccion de prompts citada: https://civitai.com/models/2231696
- Ejemplo de imagen: https://huggingface.co/ifmylove2011/girlslike-zimage/resolve/main/assets/z_image_turbo_bf16-zi-KimJiwon-showcase-0003.png
- Ejemplo de imagen: https://huggingface.co/ifmylove2011/girlslike-zimage/resolve/main/assets/z_image_turbo_bf16-zi-MomoHirai-showcase-0002.png

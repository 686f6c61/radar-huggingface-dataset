# musevt/lanz-ia

## Resumen

Lanz IA (`musevt/lanz-ia`) es un par de adaptadores LoRA para el modelo base Wan-AI/Wan2.2-I2V-A14B, orientados a la generación de vídeo a partir de imagen (image-to-video) con estética de anime y temática de lucha. Lo publica el usuario musevt en Hugging Face el 24 de diciembre de 2026 bajo licencia Apache 2.0, y se distribuye como dos ficheros safetensors que deben aplicarse de forma conjunta: uno sobre el expert de ruido alto (high-noise) del modelo base y otro sobre el de ruido bajo (low-noise).

El LoRA no introduce pesos nuevos de un transformer, sino que adapta los dos experts del modelo Wan 2.2 I2V-A14B, un modelo de difusión de vídeo con arquitectura mixture-of-experts de 14.000 millones de parámetros. El adaptador de ruido alto se entrenó con 6 clips de vídeo durante 200 pasos (loss final 0,109) y el de ruido bajo con 24 imágenes durante 600 pasos (loss final 0,000495). La palabra de activación es `vitorfight`, que debe incluirse en el prompt para disparar el estilo aprendido.

Es relevante ahora porque ejemplifica el patrón habitual de personalización de modelos de vídeo de gran tamaño mediante LoRA ligeros: el repositorio ocupa solo 0,6 GB frente a las decenas de gigabytes del modelo base, lo que permite ajustar estilos concretos (anime, lucha) sin reentrenar el modelo completo. Para desarrolladores que usan ComfyUI, musubi-tuner o Spaces personalizados de Wan 2.2, es un caso de uso directo de adaptación low-rank.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre Wan-AI/Wan2.2-I2V-A14B, modelo de difusión de vídeo con experts high-noise y low-noise |
| Parametros totales | No disponible (adaptadores LoRA; el modelo base Wan2.2-I2V-A14B tiene 14.000 millones de parámetros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los ficheros se distribuyen en safetensors; las cuantizaciones dependen del modelo base) |
| Idiomas soportados | No disponible (la tarea es image-to-video, no generación de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dos ficheros: `lanz-ia-high-video.safetensors` y `lanz-ia-low.safetensors`) |

## Arquitectura y entrenamiento

El repositorio contiene dos adaptadores LoRA que se aplican sobre los dos experts del modelo base Wan 2.2 I2V-A14B. El fichero `lanz-ia-high-video.safetensors` se entrena sobre el expert de ruido alto (high-noise) con 6 clips de vídeo, 200 pasos y una loss final de 0,109. El fichero `lanz-ia-low.safetensors` se entrena sobre el expert de ruido bajo (low-noise) con 24 imágenes, 600 pasos y una loss final de 0,000495. Ambos deben cargarse juntos, cada uno en su expert correspondiente, con fuerza 1.0 en ambos.

La palabra de activación es `vitorfight` y debe aparecer en el prompt. No se detalla en la información disponible la composición exacta del dataset de entrenamiento (más allá del número de clips e imágenes), ni si hubo etapas de refinamiento adicional, ni hiperparámetros como learning rate, rango del LoRA o resolución de entrenamiento. Tampoco se especifica si el entrenamiento se realizó íntegramente con musubi-tuner, aunque la model card indica que ese es uno de los flujos de uso compatibles.

## Capacidades

- Generación de vídeo a partir de una imagen (image-to-video) mediante el modelo base Wan 2.2 I2V-A14B.
- Adaptación de estilo anime y temática de lucha a través de la palabra de activación `vitorfight`.
- Aplicación conjunta sobre los experts high-noise y low-noise del modelo base, cada uno con su fichero específico.
- Compatibilidad con ComfyUI mediante `LoraLoaderModelOnly` en ambos experts.
- Compatibilidad con musubi-tuner mediante los parámetros `--lora_weight` y `--lora_weight_high_noise`.
- Compatibilidad con Spaces personalizados de Wan 2.2, indicando las rutas de cada fichero en los slots High y Low.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo, al tratarse de un adaptador de generación de vídeo.

## Casos de uso

- Producción de clips cortos de anime con estética de lucha: se carga la imagen inicial y se incluye `vitorfight` en el prompt para obtener vídeo con el estilo entrenado, usando los dos LoRA a fuerza 1.0 en ComfyUI.
- Pipelines de generación de vídeo en ComfyUI: integrar los dos `LoraLoaderModelOnly` en un grafo existente de Wan 2.2 para sustituir el estilo por defecto por el estilo anime del adaptador.
- Entrenamiento y ajuste con musubi-tuner: usar el par de LoRA como referencia de un flujo de entrenamiento dividido por experts (vídeo para high-noise, imágenes para low-noise).
- Demostraciones en Spaces de Hugging Face: apuntar los slots High y Low a las rutas `musevt/lanz-ia/lanz-ia-high-video.safetensors` y `musevt/lanz-ia/lanz-ia-low.safetensors` para servir el modelo con su comportamiento entrenado.
- Prototipado de contenido de animación o vídeo social: generar tomas cortas a partir de ilustraciones con un coste de almacenamiento de 0,6 GB para los adaptadores, sin duplicar el modelo base.
- Investigación sobre adaptación low-rank en modelos de difusión de vídeo MoE: comparar el efecto de entrenar por separado los experts de ruido alto y bajo con datos de distinta naturaleza (vídeo frente a imagen).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador en sí; depende íntegramente del modelo base Wan 2.2 I2V-A14B (14.000 millones de parámetros), para el que la model card no aporta cifras concretas de VRAM.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en consumer GPU: no disponible; no se especifica en la model card.
- Opciones de despliegue: ComfyUI (con `LoraLoaderModelOnly` en high-noise y low-noise), musubi-tuner (`--lora_weight` y `--lora_weight_high_noise`) y Spaces personalizados de Wan 2.2 con slots High y Low.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio de adaptadores ocupa 0,6 GB.

## Comparativa con modelos similares

No disponible: no se han encontrado en la información proporcionada modelos comparables de LoRA para Wan 2.2 u otros adaptadores de image-to-video de la misma categoría.

## Limitaciones y advertencias

- El widget de Inference Providers de la página de Hugging Face es un mapeo genérico y no carga el par high/low; debe usarse ComfyUI, musubi-tuner o un Space personalizado para que el modelo funcione como fue entrenado.
- Los dos ficheros deben usarse juntos y en su expert correspondiente; cargar solo uno o intercambiarlos altera el comportamiento esperado.
- Es necesario incluir la palabra de activación `vitorfight` en el prompt para activar el estilo aprendido.
- El adaptador high-noise se entrenó con solo 6 clips de vídeo y 200 pasos, y el low-noise con 24 imágenes y 600 pasos: el conjunto de datos es muy reducido, lo que puede limitar la generalización a escenas, personajes o movimientos no vistos.
- No se dispone de información sobre sesgos, riesgo de alucinación visual, idiomas o restricciones adicionales de uso comercial más allá de la licencia Apache 2.0 declarada.
- El modelo no tiene descargas ni likes en el momento de la consulta (0 descargas, 0 likes) y fue creado el 24 de diciembre de 2026: no hay evidencia pública de validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/musevt/lanz-ia
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B

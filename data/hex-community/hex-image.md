# hex-community/hex-image

## Resumen

hex-image es una conversión del modelo de generación de imágenes Qwen-Image-2.1-Turbo al formato HNF v10, pensada para ejecutarse con el motor Héctor (inferencia local en C++/CUDA). Lo publica el usuario hex-community y su propósito es permitir text-to-image en hardware de consumo, con un enfoque claro en la eficiencia: genera imágenes de 1024×1024 en tan solo 8 pasos de muestreo y con capacidad de renderizar texto legible dentro de la imagen.

El modelo hereda la arquitectura y los pesos de Qwen-Image-2.1-Turbo, un modelo base de Qwen (Alibaba) del que no se detallan especificaciones en la información disponible. La aportación de esta ficha es el empaquetado en HNF v10, un formato propietario del motor Héctor que combina bloques de cuantización mixta (HQ44 y HQ8) para reducir el uso de VRAM sin degradar la calidad visual de forma perceptible.

Es relevante ahora porque demuestra una vía de despliegue local de modelos de difusión de gran tamaño en GPUs de 12 GB, algo poco habitual en modelos de esta categoría, y porque incluye el text encoder y el transformer cuantizados de forma agresiva manteniendo el VAE y el vision tower en FP16. La licencia es estrictamente no comercial (Qwen Research License), lo que condiciona su uso a investigación y evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión text-to-image (base Qwen-Image-2.1-Turbo), empaquetado en HNF v10 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | HQ44 (text encoder y transformer en HQ44, resto en HQ8, vision tower y VAE en FP16); HQ8 (text encoder y transformer en HQ8, vision tower y VAE en FP16) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Research License Agreement (qwen-research), solo uso no comercial |
| Formato de pesos | HNF v10 (dos variantes: `hex-image-2.1-turbo-hq44.v10.hnf` de 10,6 GB y `hex-image-2.1-turbo-hq8.v10.hnf` de 17,5 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen-Image-2.1-Turbo, un modelo de difusión para generación de imágenes a partir de texto. La información disponible no detalla la arquitectura interna (tipo de backbone, número de parámetros, composición del dataset de entrenamiento ni si hubo RLHF o ajuste por preferencias). Lo que sí se documenta es el proceso de conversión: los pesos originales se han reempaquetado en HNF v10, un formato del motor Héctor que separa los componentes del pipeline (text encoder, transformer, vision tower y VAE) y les aplica cuantizaciones distintas.

La innovación técnica principal es la cuantización mixta. En la variante HQ44, el text encoder y los bloques del transformer se almacenan en HQ44 y el resto en HQ8, mientras que el vision tower y el VAE se mantienen en FP16. En la variante HQ8, el text encoder y el transformer bajan a HQ8. El motor Héctor está escrito en C++/CUDA y permite la ejecución local sin dependencias de Python. El modelo genera en 8 pasos de muestreo, lo que reduce la latencia frente a pipelines de difusión convencionales de 20-50 pasos. No se especifica el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de imágenes a partir de descripciones textuales (text-to-image) en resolución de 1024×1024.
- Renderizado de texto legible dentro de la imagen generada, según la model card.
- Generación en 8 pasos de muestreo, lo que reduce el coste computacional por imagen.
- Dos variantes de cuantización para adaptarse a distintos presupuestos de VRAM (12 GB y 24 GB).
- El vision tower está incluido en los archivos, lo que prepara el terreno para futuras funciones de edición de imagen (aún no implementadas en el motor).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües explícitas.
- No se documentan capacidades de audio, vídeo ni visión más allá de la generación de imágenes.

## Casos de uso

- Generación de ilustraciones para prototipos y maquetas: el modelo produce imágenes de 1024×1024 en unos 7 segundos con la variante HQ44 en una RTX 4070 Ti, lo que permite iterar rápidamente sobre conceptos visuales en fases de diseño.
- Creación de carteles y material gráfico con texto integrado: la capacidad de renderizar texto legible dentro de la imagen lo hace adecuado para pósters, banners y portadas donde el texto forma parte de la composición.
- Investigación en modelos de difusión: al estar bajo licencia de investigación, es útil para experimentos académicos sobre cuantización, eficiencia de muestreo y calidad de generación en hardware limitado.
- Despliegue local en estaciones de trabajo con GPU de 12 GB: la variante HQ44 cabe en GPUs de consumo y permite generar imágenes sin conexión a servicios en la nube, útil en entornos con requisitos de privacidad.
- Evaluación de motores de inferencia alternativos: sirve para comparar el rendimiento del motor Héctor frente a pipelines estándar (diffusers, ComfyUI) en términos de latencia y calidad.
- Generación de assets para videojuegos o contenido editorial en fase de preproducción: la velocidad de generación permite producir variaciones de un mismo concepto para selección posterior.
- Pruebas de robustez de cuantización: comparar las variantes HQ44 y HQ8 permite estudiar el impacto de la cuantización agresiva en la calidad visual percibida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente incluye mediciones de latencia realizadas con el motor Héctor en una RTX 4070 Ti (12 GB), a 1024×1024 y a partir de la segunda imagen:

| Variante | VRAM objetivo | Tiempo por imagen (RTX 4070 Ti) | Observaciones |
|---|---|---|---|
| HQ44 (10,6 GB) | 12 GB | ~7 s | Text encoder y transformer en HQ44; resto en HQ8; vision tower y VAE en FP16 |
| HQ8 (17,5 GB) | 24 GB (o 12 GB por turnos) | ~18 s | Text encoder y transformer en HQ8; en 12 GB, text encoder y transformer no caben juntos y se alternan |

Ambas variantes producen resultados visualmente equivalentes según el autor.

## Requisitos de hardware

- VRAM estimada: 12 GB para la variante HQ44; 24 GB para la variante HQ8 (o 12 GB con ejecución por turnos, a costa de mayor latencia).
- GPU recomendadas: RTX 4070 Ti (medida por el autor), RTX 4090, A100, H100. Cualquier GPU con al menos 12 GB de VRAM puede ejecutar la variante HQ44.
- Cabe en GPU de consumo: sí, en GPUs de 12 GB o más (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090).
- Opciones de despliegue: motor Héctor (C++/CUDA), compilado desde la rama `main` del repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato HNF es específico del motor Héctor.
- Latencia y throughput: aproximadamente 7 s por imagen con HQ44 y 18 s con HQ8 en una RTX 4070 Ti, a 1024×1024 y a partir de la segunda imagen (la primera incluye la carga del modelo).
- Comando de ejemplo: `qimage21_generate hex-image-2.1-turbo-hq44.v10.hnf "..." out.png --size 1024`.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con alternativas concretas, ya que la información proporcionada no incluye especificaciones del modelo base Qwen-Image-2.1-Turbo ni de otros modelos de la misma categoría. Se indica "no disponible".

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| hex-image (HQ44/HQ8) | no disponible | no disponible | Qwen Research (no comercial) | HNF v10 | Hugging Face |
| Qwen-Image-2.1-Turbo | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de difusión text-to-image | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia estrictamente no comercial: la Qwen Research License Agreement solo permite uso para investigación o evaluación. Cualquier uso comercial requiere una licencia separada de los autores del modelo.
- La edición de imágenes a partir de fotos de referencia no está implementada en el motor Héctor, aunque el vision tower ya está incluido en los archivos.
- El formato HNF v10 es propietario del motor Héctor; no es compatible con pipelines estándar como diffusers, ComfyUI o Automatic1111, lo que limita la portabilidad.
- La variante HQ8 en GPUs de 12 GB obliga a alternar text encoder y transformer, lo que multiplica la latencia (18 s frente a 7 s).
- No se documentan sesgos conocidos, pero al ser un modelo de difusión entrenado con datos no especificados, es probable que herede sesgos de representación del dataset original.
- Riesgo de alucinación visual: como todo modelo generativo de imágenes, puede producir contenido incoherente o inexacto respecto a la descripción, especialmente en composiciones complejas o con texto largo.
- No se especifican los idiomas soportados; la model card está en inglés y no aclara si el text encoder maneja otros idiomas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026, por lo que la validación comunitaria es inexistente.
- No se dispone de información sobre el número de parámetros, la longitud de contexto ni los datos de entrenamiento, lo que dificulta evaluar su calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hex-community/hex-image
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Motor Héctor: https://github.com/andres-agv/Hector-engine-v1.1
- Licencia (referenciada en el repo): LICENSE
- Aviso de atribución y cambios (referenciado en el repo): NOTICE

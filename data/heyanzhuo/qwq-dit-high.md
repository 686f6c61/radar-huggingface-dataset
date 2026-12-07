# heyanzhuo/qwq-dit-high

## Resumen

Legit-DiT es un modelo de generación de imágenes por difusión especializado en la síntesis de retratos de 192 × 288 píxeles a partir de atributos de vestimenta, medias, calzado y pose. Lo publica el usuario heyanzhuo en Hugging Face bajo el identificador `heyanzhuo/qwq-dit-high`, con un repositorio de 4,2 GB que incluye pesos en formato safetensors y la librería diffusers como dependencia de despliegue.

La familia se organiza en torno a tres checkpoints: Willow, el modelo profesor de referencia muestreado con Heun a 24 pasos, y dos estudiantes densos destilados llamados Aspen 8 y Aspen 4, que reducen el número de pasos de muestreo a 8 y 4 respectivamente. Aspen es un estudiante denso de 61,1 millones de parámetros, inicializado mediante poda de Willow, recuperado sobre los datos de entrenamiento y posteriormente destilado sobre 32.768 trayectorias del profesor. Todos los ficheros publicados contienen pesos de inferencia con media móvil exponencial (EMA).

El modelo incorpora un modo de control de pose mediante una máscara de silueta en escala de grises sobre lienzo 2:3, lo que permite guiar la generación con un boceto dibujado a mano o extraído de una imagen. La relevancia actual reside en su enfoque de destilación por pasos reducidos: Aspen 8 alcanza un MSE latente de 0,09722 y Aspen 4 de 0,10545 sobre 768 trayectorias retenidas de Willow, lo que acerca la calidad del muestreo de 4-8 pasos a la referencia de 24 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (DiT, Diffusion Transformer) con destilación de pasos |
| Parametros totales | 61,1 M (Aspen, estudiante denso); Willow (profesor) no disponible |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (modelo de imagen, sin contexto de texto medido) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en BF16 y el demo web opera en FP32 |
| Idiomas soportados | No disponible (las etiquetas de atributos están en inglés) |
| Licencia | No disponible para el modelo; el VAE incluido procede de FLUX.2 Klein 4B bajo Apache 2.0 |
| Formato de pesos | safetensors (con configuraciones JSON y caché de atributos) |

## Arquitectura y entrenamiento

Legit-DiT es un transformer de difusión (DiT) orientado a la generación condicionada por atributos y por máscara de pose. Willow, el modelo profesor, se entrenó durante tres pasadas completas sobre 1.159.690 imágenes por pasada, distribuidas en ocho conjuntos de datos de alta calidad ("High datasets"). El muestreo por defecto de Willow emplea el integrador Heun con 24 pasos.

Aspen es el estudiante denso de 61,1 M de parámetros. Su construcción sigue tres fases: inicialización por poda de Willow, recuperación sobre los datos de entrenamiento y destilación sobre 32.768 trayectorias generadas por Willow. Existen dos variantes, Aspen 8 (8 pasos) y Aspen 4 (4 pasos por defecto, admite `--steps 8`), con la guía de atributos (CFG 3.0) y la guía de pose (1.5) integradas directamente en los pesos, de modo que no requieren ajuste en tiempo de inferencia. Willow, en cambio, acepta `--guidance` y `--pose-guidance` para modular ambas intensidades. Los pesos publicados incorporan EMA. El VAE empaquetado proviene de Black Forest Labs FLUX.2 Klein 4B.

## Capacidades

- Generación de retratos de 192 × 288 píxeles condicionada por atributos de vestimenta, medias, calzado y pose.
- Control de pose mediante máscara de silueta en escala de grises sobre lienzo 2:3, con bordes ligeramente difuminados (el ejemplo usa un desenfoque gaussiano de 5 píxeles).
- Generación solo por atributos, omitiendo la máscara de pose.
- Inicialización imagen-a-imagen mediante `--init-image` y `--strength` (por ejemplo, 0,75) con una referencia 2:3.
- Modos de muestreo diferenciados: Willow con 24 pasos y Heun; Aspen 8 con 8 pasos; Aspen 4 con 4 pasos.
- Vocabulario de atributos ampliado con campos `global` y `local` documentados en `mask-refine/cache/attributes.json`.
- Herramientas auxiliares de máscara de pierna y pie que renderizan una pose o extraen una máscara desde una imagen sobre fondo gris neutro.
- Demo web LiteRT WebGPU en FP32 disponible en legit-dit.vercel.app.
- Soporte de tool calling, agentes, razonamiento o capacidades multilingües: no disponible (no es un modelo de lenguaje).

## Casos de uso

- Previsualización de moda y catálogo: el modelo genera retratos de 192 × 288 a partir de atributos de prenda, medias y calzado, lo que permite iterar combinaciones de producto sin sesión fotográfica y con 4-8 pasos por muestra en Aspen.
- Prototipado de poses para ilustración: con una silueta dibujada a mano sobre lienzo 2:3 y un desenfoque ligero, el modelo respeta la pose indicada y rellena el resto a partir de los atributos, útil para bocetos rápidos de personajes.
- Edición guiada por referencia: usando `--init-image` con una imagen 2:3 y una fuerza de 0,75, se puede partir de una referencia existente y regenerar variaciones manteniendo la composición, adecuado para explorar alternativas de vestuario.
- Extracción y reutilización de máscaras: las herramientas de máscara de pierna y pie permiten derivar una silueta desde una imagen sobre fondo gris neutro y reutilizarla como condición de pose en nuevas generaciones.
- Despliegue web ligero: el demo LiteRT WebGPU en FP32 demuestra que el estudiante Aspen puede ejecutarse en navegador, lo que habilita experiencias interactivas de generación sin backend GPU dedicado.
- Evaluación de técnicas de destilación: al publicar el profesor Willow, los estudiantes Aspen y las métricas de MSE latente sobre 768 trayectorias retenidas, el repositorio sirve como banco de pruebas reproducible para estudiar destilación de pasos en DiT.
- Generación por lotes en pipelines de contenido: con Aspen 4 y pesos BF16 en GPU CUDA, se pueden producir lotes de retratos a bajo coste computacional para pruebas A/B de atributos.

## Benchmarks y rendimiento

| Modelo | Pasos | MSE latente de punto final (768 trayectorias retenidas de Willow) |
|---|---|---|
| Willow (referencia) | 24 (Heun) | Referencia (valor no publicado) |
| Aspen 8 | 8 | 0,09722 |
| Aspen 4 | 4 | 0,10545 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, al tratarse de un modelo de generación de imágenes.

## Requisitos de hardware

- GPU CUDA con soporte BF16 y una instalación de PyTorch con CUDA habilitado, según indica la model card.
- El demo LiteRT WebGPU opera en FP32, lo que sugiere que el estudiante Aspen (61,1 M de parámetros) es lo bastante pequeño para ejecutarse en navegador.
- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 4,2 GB, pero el peso del estudiante de 61,1 M de parámetros es muy reducido en comparación.
- GPU recomendadas: no disponible; la model card solo exige CUDA con BF16, sin modelos concretos.
- ¿Cabe en GPU de consumo? No disponible de forma explícita, aunque el tamaño del estudiante y el demo web apuntan a que sí; no se confirma en la información proporcionada.
- Opciones de despliegue: script propio `python -m qwq_high.sample` con configuraciones JSON y caché de atributos; demo LiteRT WebGPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; solo se documenta el número de pasos de muestreo (24 en Willow, 8 y 4 en Aspen).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Legit-DiT (Aspen) | 61,1 M (estudiante denso) | Retratos 192 × 288 | MSE latente 0,09722 (8 pasos) y 0,10545 (4 pasos) | No disponible | Hugging Face, demo web |
| FLUX.2 Klein 4B (origen del VAE) | 4B (según nombre) | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Otros DiT de destilación | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría en parámetros, contexto o rendimiento; la única referencia documentada es FLUX.2 Klein 4B, del que solo se reutiliza el VAE.

## Limitaciones y advertencias

- Resolución fija de 192 × 288 píxeles y proporción 2:3; no se documenta soporte para otras resoluciones o proporciones.
- El condicionamiento es por atributos y máscara de pose, no por prompts de texto libre; el vocabulario aceptado está limitado a `mask-refine/cache/attributes.json`.
- La licencia del modelo no está disponible, lo que impide confirmar si se permite uso comercial; solo el VAE incluido tiene licencia Apache 2.0 heredada de FLUX.2 Klein 4B.
- No hay información sobre sesgos demográficos, de género o culturales en el dataset de 1.159.690 imágenes por pasada; el dominio parece centrado en retratos con vestimenta, medias y calzado.
- Riesgo de alucinación visual: no se documentan métricas de fidelidad semántica más allá del MSE latente frente a Willow, que mide proximidad al profesor, no corrección del contenido.
- Los estudiantes Aspen llevan CFG 3.0 y guía de pose 1.5 fijas en los pesos; no se pueden ajustar como en Willow, lo que reduce el control fino.
- Los modelos destilados "snap" el inicio imagen-a-imagen al paso de muestreo más cercano, lo que puede limitar la precisión de la fuerza aplicada.
- Idiomas soportados no disponibles; las etiquetas de atributos están en inglés.
- Se recomienda usar una ruta de salida nueva en cada ejecución, según la model card.
- El repositorio incluye checkpoints anteriores en la raíz; para reproducibilidad de Feather Mix V2 se indica fijar una revisión concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heyanzhuo/qwq-dit-high
- Repositorio Legit-DiT referenciado: https://huggingface.co/heyanzhuo/Legit-DiT
- Demo LiteRT WebGPU: https://legit-dit.vercel.app/
- Revisión anterior de Mask Refine: https://huggingface.co/heyanzhuo/Legit-DiT/tree/51ddd3bfcc784b0f73afe86d3a35e94dbec73b1a
- VAE de origen (FLUX.2 Klein 4B): https://huggingface.co/black-forest-labs/FLUX.2-klein-4B

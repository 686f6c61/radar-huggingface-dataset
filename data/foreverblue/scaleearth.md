# ForeverBlue/ScaleEarth

## Resumen

ScaleEarth es un modelo de visión-lenguaje (VLM) especializado en teledetección y observación de la Tierra, desarrollado por ForeverBlue y presentado en el artículo "One Adapter, Every Resolution: GSD-Conditioned Hierarchical Low-Rank Adaptation for Remote Sensing VLMs" (arXiv:2605.07562). Se construye sobre el backbone Qwen3-VL-8B, adaptado al dominio de imágenes satelitales mediante un esquema de adaptación de bajo rango condicionado por la resolución de suelo (GSD, ground sample distance), lo que permite procesar escenas con resoluciones espaciales muy distintas con un único conjunto de adaptadores.

El modelo resuelve el problema de la variabilidad de escala en imágenes de satélite: una misma escena puede capturarse a 0,3 m/píxel o a 10 m/píxel, y los VLM genéricos rinden de forma desigual en esos regímenes. ScaleEarth incorpora una cabeza de escala (SSE-U) y adaptadores CS-HLoRA de rango 64 sobre todas las proyecciones de atención y FFN del LLM, entrenados en dos etapas con datos de teledetección (RS-GPT4V y GeoScale-VQA) y refinados con preguntas de los benchmarks XLRS-Bench y OmniEarth-Bench.

Con 8.767 millones de parámetros y licencia MIT, es relevante para equipos que necesitan responder preguntas visuales sobre imágenes satelitales (conteo de edificios, detección de cambios, análisis de uso del suelo) sin depender de APIs propietarias. Su tamaño lo hace desplegable en GPUs de gama alta de consumo con cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basado en Qwen3-VL-8B, con adaptadores CS-HLoRA y cabeza de escala SSE-U |
| Parametros totales | 8.767.123.696 (~8,77 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; se asume compatibilidad con cuantizacion estandar al derivar de Qwen3-VL) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (backbone en la raiz, adaptadores en `adapter/`) |

## Arquitectura y entrenamiento

ScaleEarth parte de un backbone Qwen3-VL-8B adaptado a teledetección (Stage 1). Sobre el LLM se aplican adaptadores CS-HLoRA (GSD-Conditioned Hierarchical Low-Rank Adaptation) de rango 64 en todas las proyecciones de atención y FFN, junto con una cabeza de escala SSE-U y un vision tower propio (`adapter/vit.safetensors`). El mecanismo clave es la condicionalidad por GSD: el adaptador ajusta su comportamiento según la resolución de suelo de la imagen de entrada, de modo que un único conjunto de pesos cubre múltiples regímenes de escala en lugar de requerir un modelo por resolución.

El entrenamiento se realizó en dos etapas: Stage 1 con el dataset RS-GPT4V y Stage 2 con GeoScale-VQA (publicado por el mismo autor en `ForeverBlue/GeoScale-VQA`). Posteriormente se refinó con preguntas de XLRS-Bench y OmniEarth-Bench manteniendo el vision tower descongelado. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y respuesta a preguntas visuales (VQA) sobre imágenes de satélite y teledetección.
- Razonamiento sobre escenas a múltiples resoluciones espaciales gracias a la condicionalidad por GSD.
- Conteo y localización de objetos en imágenes aéreas (edificios, vehículos, infraestructura).
- Análisis de uso del suelo y cobertura terrestre.
- Detección de cambios entre imágenes de una misma zona (implícito en el dominio de teledetección).
- Procesamiento image-text-to-text conversacional (pipeline declarado).
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio especial: no disponible más allá de la entrada de imagen.

## Casos de uso

- Conteo de edificios e infraestructura: el modelo responde a preguntas como "¿cuántos edificios son visibles?" sobre una escena, siendo adecuado para inventarios urbanos rápidos a partir de imágenes satelitales.
- Monitorización de cambios en el territorio: comparar imágenes de una misma zona en fechas distintas y describir diferencias en cobertura o construcción, aprovechando su adaptación a distintas resoluciones.
- Análisis de uso del suelo para agricultura: clasificar parcelas y cultivos a partir de imágenes de resolución variable, donde la condicionalidad por GSD evita degradación al cambiar de sensor.
- Respuesta a emergencias y desastres: evaluar daños en infraestructura tras un evento a partir de imágenes de satélite, con preguntas en lenguaje natural que reducen la necesidad de analistas expertos.
- Generación de informes geoespaciales: producir descripciones textuales de escenas para documentación cartográfica o auditoría ambiental.
- Asistencia a analistas GIS: integrar el modelo como copiloto que responde preguntas sobre imágenes dentro de flujos de trabajo de sistemas de información geográfica.
- Investigación en VLM de teledetección: servir como base reproducible (licencia MIT, código y datos publicados) para experimentos de adaptación de bajo rango condicionada por escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~17-18 GB en FP16/BF16 para los 8,77 mil millones de parámetros (más overhead del vision tower y del contexto); ~9-10 GB en cuantización de 8 bits; ~5-6 GB en 4 bits (estimaciones teóricas, no verificadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en producción; RTX 4090 (24 GB) para FP16 con margen ajustado.
- Cabe en GPU de consumo: sí, en RTX 4090 en FP16 y en GPUs de 12-16 GB con cuantización (RTX 4080, 4070 Ti, etc.).
- Opciones de despliegue: el repositorio oficial proporciona un script de inferencia (`python -m scaleearth.infer`); al derivar de Qwen3-VL-8B, es previsible compatibilidad con vLLM o TGI, aunque no está confirmado en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScaleEarth | ~8,77 B | no disponible | Teledetección (GSD-condicionado) | MIT | Hugging Face |
| Qwen3-VL-8B (base) | ~8 B | no disponible | VLM generalista | según Qwen | Hugging Face |
| Otros VLM de teledetección | no disponible | no disponible | Teledetección | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de ScaleEarth frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo especializado: su rendimiento fuera del dominio de teledetección puede ser inferior al de VLM generalistas, ya que el backbone ha sido adaptado a imágenes satelitales.
- Riesgo de alucinación: como todo VLM, puede inventar objetos o conteos en escenas complejas; no debe usarse como única fuente en decisiones críticas (catastro, emergencias).
- Idiomas soportados no documentados: no hay confirmación explícita de cobertura multilingüe, por lo que conviene validar el comportamiento en castellano antes de producción.
- Longitud de contexto no disponible: se desconoce el límite de tokens y su impacto en escenas de alta resolución o conversaciones largas.
- Sesgos geográficos: los datasets de entrenamiento (RS-GPT4V, GeoScale-VQA) pueden sobrerrepresentar ciertas regiones o tipos de paisaje, con degradación en áreas poco representadas.
- Licencia MIT: permite uso comercial sin restricciones, pero el autor no ofrece garantías; verificar también las licencias de los datasets de entrenamiento si se redistribuye el modelo.
- Trazabilidad limitada: solo 42 descargas y 1 like en el momento de la consulta; ecosistema pequeño y poca validación independiente.
- Dependencia de código propio: la inferencia oficial requiere clonar el repositorio `deep-efficiency-ntu/ScaleEarth`, lo que añade fricción frente a pipelines estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ForeverBlue/ScaleEarth
- Paper (arXiv): https://arxiv.org/abs/2605.07562
- Código: https://github.com/deep-efficiency-ntu/ScaleEarth
- Dataset GeoScale-VQA: https://huggingface.co/datasets/ForeverBlue/GeoScale-VQA
- Logo del proyecto: https://raw.githubusercontent.com/deep-efficiency-ntu/ScaleEarth/main/assets/logo.png

# Lucifee/Krea2_MuseYogi_V4_6-20step

## Resumen

Krea2 MuseYogi V4 (6-20step) es una cuantización GGUF del modelo de difusión text-to-image Krea2 MuseYogi V4, publicada por el usuario Lucifee. El repositorio no contiene un modelo entrenado desde cero, sino una versión comprimida y calibrada del checkpoint original, empaquetada específicamente para inferencia en dispositivos móviles. El modelo base pertenece a la familia Krea 2, orientada a generación fotorrealista, y la variante MuseYogi se presenta como un ajuste enfocado en retrato realista, con atención particular al detalle de la piel y a la estructura facial de rasgos de Asia Oriental.

El paquete incluye un único archivo GGUF híbrido Q8/Q4 calibrado mediante una Importance Matrix (iMatrix) orientada a realismo. La propuesta técnica es conservar en Q8 las capas sensibles a la degradación de baja precisión y comprimir a Q4 las capas generales, de modo que el modelo quepa en dispositivos con 16 GB de RAM o más sin incurrir en artefactos típicos de la cuantización agresiva, como la piel con aspecto plástico. El resultado declarado son 12.820.073.036 parámetros y un repositorio de 7,7 GB.

La relevancia actual del modelo es acotada pero concreta: cubre el nicho de generación de imagen fotorrealista ejecutable en hardware móvil, un espacio donde la mayoría de los modelos de difusión de gran tamaño requieren GPU de escritorio. No obstante, la información publicada es escasa: no hay datos de entrenamiento, benchmarks, idiomas ni documentación sobre el modelo base más allá de la atribución genérica a los creadores de Krea 2 y Stable Yogi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) de la familia Krea 2; detalles no disponibles |
| Parametros totales | 12.820.073.036 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | GGUF híbrido Q8/Q4 con calibración iMatrix |
| Idiomas soportados | no disponible (los prompts se procesan mediante el text encoder del modelo base, no documentado aquí) |
| Licencia | openrail |
| Formato de pesos | GGUF (archivo `Krea2_MuseYogi_V4_6-20step_Q8_Q4_imat.gguf`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura del checkpoint original Krea2 MuseYogi V4, que la model card describe como un modelo de difusión con pipeline text-to-image y que los tags identifican como DiT (diffusion transformer). No se proporciona información sobre el número de bloques, la dimensión de las activaciones, el text encoder utilizado ni el esquema de atención. El repositorio no documenta el proceso de entrenamiento del modelo base: no hay datos sobre volumen de tokens de texto, número de imágenes, composición del dataset, ni sobre si se aplicaron técnicas de alineación como RLHF o DPO (poco habituales en difusión, pero no descartables en forma de preference tuning).

La aportación técnica propia de este repositorio es la cuantización. El autor aplica una Importance Matrix (iMatrix) que pondera los pesos según su importancia de activación durante la inferencia, combinada con una retención en Q8 de las capas sensibles y compresión Q4 en las capas generales. Según la model card, esta estrategia reduce la degradación de baja precisión y preserva poros de la piel, dispersión subsuperficial y transiciones de iluminación. El modelo está pensado para ejecutarse con 6 a 20 pasos de muestreo (recomendado 8-12 en móvil), con samplers `er_sde` o `euler` y schedulers `bong_tangent`, `simple` o `beta`, con CFG 1.0 siguiendo las recomendaciones de Krea 2 Turbo.

## Capacidades

- Generación de imágenes fotorrealistas a partir de prompts de texto (text-to-image).
- Retrato realista con énfasis declarado en textura de piel, poros y dispersión subsuperficial.
- Reproducción de estructura facial de rasgos de Asia Oriental, según la model card.
- Generación rápida en pocos pasos (6-20, óptimo 8-12), adecuada para hardware limitado.
- Inferencia en dispositivos móviles con 16 GB de RAM o más mediante runners compatibles con GGUF y DiT.
- Compatibilidad con samplers y schedulers estándar de la familia Krea 2 (`er_sde`, `euler`, `bong_tangent`, `simple`, `beta`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada, audio ni modo thinking; son capacidades ajenas al propósito del modelo.

## Casos de uso

- Generación de retratos fotorrealistas en aplicaciones móviles: el modelo está empaquetado para runners móviles con 16 GB de RAM, de modo que una app de edición fotográfica podría ofrecer generación de retratos sin conexión a servidores.
- Prototipado rápido de personajes para ilustración y cómic: con 8-12 pasos y CFG 1.0, un artista puede iterar decenas de variaciones en minutos sobre un portátil o un dispositivo de gama alta.
- Creación de avatares y fotos de perfil sintéticas: el ajuste orientado a realismo facial y piel lo hace adecuado para generar retratos consistentes en estudios de identidad visual.
- Pruebas de concepto de pipelines text-to-image en local: sirve para validar integraciones con loaders GGUF y DiT antes de escalar a modelos mayores en GPU.
- Generación de material visual para marketing de bajo coste: banners y retratos de producto con iluminación natural, ejecutables en hardware consumer sin infraestructura cloud.
- Investigación sobre cuantización de modelos de difusión: el archivo híbrido Q8/Q4 con iMatrix es un caso de estudio útil para medir el impacto de la compresión selectiva en la calidad perceptual.
- Demostraciones educativas de difusión en el aula: el tamaño de 7,7 GB y los pocos pasos requeridos permiten ejecutar ejemplos en equipos de estudiantes con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas (FID, CLIP score, SSIM, evaluación humana) ni comparaciones numéricas con el checkpoint original sin cuantizar.

## Requisitos de hardware

- VRAM/RAM estimada: al menos 16 GB de RAM para la variante móvil, según la model card; el archivo GGUF ocupa 7,7 GB.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en GPUs consumer con 12-16 GB de VRAM (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) y en GPUs de datacenter (A100, H100) sin problema, aunque el objetivo declarado es móvil.
- Compatibilidad con GPU consumer: probable en tarjetas de 12 GB o más, aunque no está verificada en la documentación.
- Opciones de despliegue: runner Nightmare (móvil) y loaders GGUF compatibles con DiT; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de difusión de imagen.
- Latencia y throughput: no disponibles. El autor solo indica que 8-12 pasos ofrecen el mejor equilibrio velocidad/calidad en móvil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea2 MuseYogi V4 6-20step (este) | 12,82 B | no aplica | Text-to-image fotorrealista, GGUF móvil | openrail | Hugging Face |
| Krea 2 Turbo (modelo base referenciado) | no disponible | no aplica | Text-to-image rápido | no disponible | no disponible en la información |
| SDXL | ~2,6 B (UNet) + encoders | no aplica | Text-to-image generalista | openrail (CreativeML) | Amplia, ecosistema maduro |
| FLUX.1 [dev] | ~12 B | no aplica | Text-to-image de alta calidad | no comercial | Hugging Face |

La comparación con SDXL y FLUX.1 se ofrece como referencia de categoría; no se dispone de datos de rendimiento del modelo evaluado para establecer una comparación cuantitativa. El modelo base Krea 2 Turbo se menciona en la model card como referencia de parámetros de muestreo, pero no se aportan sus especificaciones.

## Limitaciones y advertencias

- Información muy escasa: no hay documentación sobre el dataset de entrenamiento, el text encoder ni el proceso de ajuste, lo que dificulta evaluar sesgos y calidad real.
- Riesgo de alucinación visual: como todo modelo generativo de imagen, puede producir anatomía incorrecta, manos deformadas o texto ilegible en la imagen.
- Sesgo demográfico: el ajuste declarado hacia estructura facial de Asia Oriental puede reducir la diversidad de rostros generados para otras poblaciones.
- Degradación por cuantización: aunque la iMatrix mitiga artefactos, la compresión Q4 en capas generales puede afectar al detalle fino en escenas complejas; no hay métricas que lo cuantifiquen.
- Licencia openrail: permite uso comercial con condiciones, pero conviene revisar las restricciones del modelo base Krea 2 y de Stable Yogi, cuyos términos no se detallan en el repositorio.
- Sin garantías de producción: el autor no documenta pruebas de estabilidad, latencia ni calidad en distintos dispositivos; el soporte del runner Nightmare es específico y poco extendido.
- Idiomas: no se especifica qué idiomas entiende el text encoder, por lo que los prompts en castellano podrían funcionar peor que en inglés.
- Atribución: el repositorio es una cuantización de terceros, no el modelo original; la responsabilidad sobre los pesos originales recae en los creadores de Krea 2 y Stable Yogi.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucifee/Krea2_MuseYogi_V4_6-20step
- Modelo base y creadores de Krea 2: no disponible en la información proporcionada
- Stable Yogi: no disponible en la información proporcionada
- Runner Nightmare (mobile inference): no disponible en la información proporcionada
- Paper o blog técnico del modelo: no disponible en la información proporcionada

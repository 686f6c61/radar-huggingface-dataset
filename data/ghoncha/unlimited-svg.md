# ghoncha/Unlimited-SVG

## Resumen

Unlimited-SVG es un modelo multimodal vision-language desarrollado por Baidu que convierte cualquier imagen en un SVG estructurado y editable. Se construye sobre DeepSeek-OCR y emplea una arquitectura de mezcla de expertos (MoE) que activa aproximadamente 0,5B parámetros por token, lo que le permite mantener generación en tiempo real incluso cuando la salida supera los 10.000 tokens, un regimen de contexto largo donde los modelos densos se vuelven lentos y costosos.

El modelo aborda un cuello de botella concreto: la generación de SVG completos para imágenes complejas suele exceder los 10.000 tokens. Unlimited-SVG lo resuelve por dos vías. En la entrada, DeepEncoder comprime una imagen completa de 2048 × 2048 píxeles en solo 1024 tokens visuales, preservando texto pequeño, trazos finos y coordenadas espaciales exactas. En la decodificación, la arquitectura MoE activa solo ~0,5B parámetros por token, combinando un prefijo visual mínimo con cómputo disperso.

El resultado es un modelo compacto y desplegable localmente que compite con APIs frontera pesadas para conversión de imágenes a SVG. El repositorio de Hugging Face ocupa 6,7 GB y los metadatos del Hub indican 3.336.106.240 parámetros totales en pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language basada en DeepSeek-OCR con backbone MoE (deepseek_vl_v2) |
| Parametros totales | 3.336.106.240 (~3,34B) |
| Parametros activos | ~0,5B por token |
| Longitud de contexto | No disponible (el modelo sostiene generaciones de más de 10.000 tokens) |
| Tipos de cuantizacion | No disponible (inferencia documentada en BF16; vLLM y Transformers) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (custom_code, requiere trust_remote_code) |

## Arquitectura y entrenamiento

Unlimited-SVG se apoya en DeepSeek-OCR y en el tipo de modelo `deepseek_vl_v2` de la librería Transformers. La parte visual, DeepEncoder, comprime una imagen de 2048 × 2048 píxeles en 1024 tokens visuales, manteniendo detalles finos como texto pequeño, trazos finos y coordenadas espaciales exactas. La parte de lenguaje es un transformer con mezcla de expertos que activa aproximadamente 0,5B parámetros por token, lo que reduce el coste computacional por token en generaciones largas.

El entrenamiento se orienta a la tarea de redibujar imágenes como SVG estructurado y editable. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esos datos no están disponibles en la información proporcionada. Como innovación destacable, el modelo combina un prefijo visual muy reducido con cómputo disperso MoE, lo que permite sostener generación de más de 10.000 tokens en tiempo real sobre hardware local. La inferencia documentada admite inferencia global a 2048 × 2048 sin tiling, con reescalado por `ImageOps.pad` y composición de píxeles transparentes sobre blanco.

## Capacidades

- Conversión de imagen a SVG: redibuja cualquier imagen como SVG estructurado y editable.
- Generación de secuencias largas: sostiene salidas de más de 10.000 tokens en tiempo real.
- Comprensión visual de alta resolución: procesa imágenes de hasta 2048 × 2048 píxeles en 1024 tokens visuales.
- Preservación de detalle fino: texto pequeño, trazos finos y coordenadas espaciales exactas.
- Control de temperatura por tipo de imagen: valores bajos (0–0,3) para CAD, diagramas y gráficos; valores altos (0,5–0,8) para escenas naturales y fotos.
- Modo greedy determinista por defecto (`do_sample=False` en Transformers, `temperature=0` en vLLM).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de planos y diagramas CAD: con temperatura baja (0–0,3) el modelo preserva geometría y texto exactos, lo que permite convertir planos técnicos en SVG editables para su posterior modificación en herramientas vectoriales.
- Conversión de gráficos y charts a SVG: los gráficos con ejes, etiquetas y leyendas se redibujan como vectores editables, útiles para informes y publicaciones donde se necesita escalado sin pérdida.
- Vectorización de logotipos e iconos: imágenes con transparencia se componen sobre blanco y se convierten a SVG, facilitando la reutilización en webs y aplicaciones.
- Reconstrucción de ilustraciones y escenas naturales: con temperatura más alta (0,5–0,8) se evitan bucles repetitivos y se generan trazos más variados, adecuado para ilustraciones artísticas.
- Extracción de diagramas de documentación técnica: el modelo puede procesar páginas completas de hasta 2048 × 2048 y devolver el diagrama como SVG editable, integrándose en pipelines de documentación.
- Despliegue local en hardware compacto: al activar solo ~0,5B parámetros por token, es viable ejecutar la conversión en GPUs consumer con BF16, sin depender de APIs externas.
- Procesamiento por lotes de activos gráficos: la inferencia determinista con modo greedy permite generar SVG reproducibles en pipelines automatizados de conversión de imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 3,34B parámetros totales en BF16, el peso del modelo ronda los 6,7 GB, por lo que se necesita una GPU con al menos ~8 GB de VRAM libre para cargar los pesos, más overhead de activaciones y del encoder visual.
- GPU recomendadas: no se especifican modelos concretos; la model card indica una GPU compatible con BF16 y driver NVIDIA en Linux x86-64.
- Cabe en GPU consumer: sí, previsiblemente en GPUs consumer con BF16 y al menos ~8 GB de VRAM, aunque no se detalla una lista concreta.
- Opciones de despliegue: Transformers (con `trust_remote_code=True`) y vLLM; existe una demo en Hugging Face Spaces (ZeroGPU).
- Latencia y throughput estimados: no se publican cifras; la model card afirma generación en tiempo real más allá de 10.000 tokens gracias a los ~0,5B parámetros activos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. La model card menciona como alternativas de referencia a APIs frontera como GPT-6.2 Astra y Claude Fable 5.2, pero sin cifras comparativas. No se dispone de una comparativa cuantitativa con modelos open source de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se documenta; en tareas de reconstrucción visual puede introducir o omitir elementos del original, aunque no hay datos al respecto.
- Limitaciones de contexto o idioma: la longitud de contexto no está especificada y los idiomas soportados no están disponibles.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución y sin garantías; conviene revisar los términos completos del repositorio.
- Requiere `trust_remote_code=True` y código personalizado (`custom_code`), lo que implica ejecutar código del autor y revisar su procedencia antes de producción.
- La inferencia documentada exige BF16 y Linux x86-64 con `uv` y driver NVIDIA; no se documentan alternativas cuantizadas.
- El modelo está pensado para conversión imagen-SVG; su uso fuera de esa tarea no está documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación/actualización es 2026-12-16, lo que sugiere un lanzamiento muy reciente sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ghoncha/Unlimited-SVG
- Modelo oficial en Hugging Face: https://huggingface.co/baidu/Unlimited-SVG
- GitHub: https://github.com/baidu/Unlimited-SVG
- ModelScope: https://modelscope.cn/models/baidu/Unlimited-SVG
- Blog: https://Unlimited-SVG.github.io
- Technical Report (PDF): https://huggingface.co/baidu/Unlimited-SVG/blob/main/Unlimited_SVG.pdf
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/akhaliq/Unlimited-SVG-ZeroGPU
- Twitter de Baidu: https://x.com/Baidu_Inc

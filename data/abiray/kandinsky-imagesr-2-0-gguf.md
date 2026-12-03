# Abiray/Kandinsky-ImageSR-2.0-GGUF

## Resumen

Kandinsky-ImageSR-2.0-GGUF es una conversión cuantizada en formato GGUF del modelo de superresolución de imagen kandinskylab/Kandinsky-ImageSR-2.0, desarrollado originalmente por Kandinsky Lab y empaquetado por el usuario Abiray. Se trata de un modelo de difusión basado en transformer (DiT) que realiza superresolución de un solo paso con factores nativos de 2x y 4x, partiendo de una imagen de baja resolución y generando una versión de alta fidelidad. El repositorio incluye además un paquete de nodos personalizados para ComfyUI y un flujo de trabajo listo para arrastrar y soltar.

El interés de esta versión reside en su empaquetado para consumo práctico: frente al checkpoint original en BF16, estas cuantizaciones K-quant de precisión mixta reducen el peso de 3,3 GB (Q6_K) hasta 2,04 GB (Q3_K_M), permitiendo ejecutar el modelo en GPUs de consumo con 4-8 GB de VRAM. El modelo cuenta con aproximadamente 3.950 millones de parámetros totales y una licencia MIT que facilita su uso comercial.

La relevancia actual del modelo está en su enfoque de superresolución de un solo paso: en lugar de requerir un proceso iterativo de muestreo con decenas de pasos, utiliza un pipeline de flow-matching con tablas de condicionamiento precalculadas, lo que reduce drásticamente la latencia de inferencia y lo hace viable para procesamiento por lotes o integración en flujos de trabajo de edición de imagen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con 50 bloques, flow-matching de un solo paso |
| Parámetros totales | 3.950.136.384 (~3,95 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantización | Q6_K, Q5_K_M, Q4_K_M, Q3_K_M (K-quant de precisión mixta) |
| Idiomas soportados | No disponible (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | GGUF (con 305 tensores en FP32 sin pérdida y 200 matrices lineales cuantizadas) |

## Arquitectura y entrenamiento

El modelo base es un Diffusion Transformer (DiT) con 50 bloques que opera mediante un pipeline de flow-matching de un solo paso para superresolución de imagen. Emplea tablas de condicionamiento de timestep precalculadas (19 tablas "pre-baked") que permiten seleccionar el nivel de "creatividad" de la restauración mediante un parámetro entero de 0 a 8. La arquitectura incluye mecanismos de atención con sesgos (`xattn_bias_table`), embeddings visuales, RMSNorms QK y una capa de salida (`out_layer`), todos ellos preservados en FP32 en las versiones cuantizadas.

El entrenamiento se realizó con tiles de salida de 1024 píxeles y un solapamiento de 0,25, con mezcla mediante ventana de Hanning consciente de los bordes. El modelo utiliza el VAE estándar de FLUX.1-schnell (`ae.safetensors`, ~335 MB) para la codificación y decodificación de imágenes. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO, ya que la model card proporcionada no incluye esos datos. La innovación técnica destacable es el enfoque de un solo paso con tablas de condicionamiento precalculadas, que evita el muestreo iterativo típico de los modelos de difusión.

## Capacidades

- Superresolución de imagen con factores nativos de 2x y 4x en un solo paso.
- Restauración fiel de retratos, texto y detalles finos con el parámetro `creativity` bajo (0-4), preservando la identidad facial.
- Síntesis de texturas finas en paisajes, tejidos e imágenes muy degradadas con `creativity` alto (5-8).
- Procesamiento por tiles con tamaños de 256 a 1024 píxeles y solapamiento configurable (0,0-0,75) para imágenes de gran resolución.
- Integración con ComfyUI mediante nodos personalizados (`Kandinsky ImageSR 2.0 Loader (GGUF)` y `Kandinsky ImageSR 2.0 Upscale`).
- Compatibilidad con el ecosistema GGUF de ComfyUI a través de `city96/ComfyUI-GGUF`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo exclusivamente de imagen).

## Casos de uso

- Restauración de fotografías antiguas o degradadas: el modelo puede recuperar detalle y textura en imágenes de baja calidad con el parámetro `creativity` ajustado a 5-8, útil en flujos de digitalización de archivos fotográficos.
- Mejora de imágenes para impresión: la superresolución 4x permite generar versiones de alta resolución a partir de originales de baja resolución, adecuada para preparar material gráfico para impresión física.
- Preprocesamiento en pipelines de visión por computador: aumentar la resolución de imágenes de entrada antes de tareas de detección, segmentación u OCR, mejorando la precisión de modelos downstream.
- Generación de assets para videojuegos y diseño gráfico: escalar texturas y sprites de baja resolución a resoluciones superiores manteniendo coherencia visual, con procesamiento por tiles para texturas grandes.
- Restauración de capturas de pantalla y documentos: el modo de baja creatividad (0-4) preserva texto y bordes nítidos, útil para digitalización de documentos escaneados o capturas de interfaz.
- Integración en flujos de trabajo de ComfyUI para edición de imagen: al estar empaquetado como nodo personalizado, se puede encadenar con otros nodos de generación o edición para pipelines completos de restauración y mejora.
- Procesamiento por lotes en GPUs de consumo: las cuantizaciones Q4_K_M (2,71 GB) y Q3_K_M (2,04 GB) permiten ejecutar el modelo en GPUs con 4-6 GB de VRAM, habilitando su uso en estaciones de trabajo modestas.

## Benchmarks y rendimiento

La model card proporciona métricas de similitud coseno frente al checkpoint BF16 original para cada cuantización, que sirven como indicador de fidelidad de la cuantización:

| Cuantización | Tamaño | Similitud coseno vs BF16 | Uso recomendado |
|---|---|---|---|
| Q6_K | 3,3 GB | 0,98915 | Máxima fidelidad (casi indistinguible de BF16) |
| Q5_K_M | 3,02 GB | 0,98259 | Equilibrio de alta precisión para GPUs de 6-8 GB+ |
| Q4_K_M | 2,71 GB | 0,94121 | Uso diario recomendado, 4-6 GB de VRAM |
| Q3_K_M | 2,04 GB | 0,74441 | VRAM ultrabaja / alternativa ligera |

No se han publicado resultados de benchmarks estándar (como métricas PSNR, SSIM o LPIPS) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-6 GB con Q4_K_M (2,71 GB de pesos más overhead del VAE y del pipeline), 6-8 GB+ con Q5_K_M, y 3-4 GB con Q3_K_M.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A100, H100. Cualquier GPU con al menos 4-6 GB de VRAM puede ejecutar las cuantizaciones más pequeñas.
- Cabe en GPU de consumo: sí, desde GPUs con 4 GB de VRAM (Q3_K_M) hasta 8 GB+ (Q5_K_M/Q6_K).
- Opciones de despliegue: ComfyUI con el nodo `city96/ComfyUI-GGUF` y el paquete `ComfyUI-Kandinsky-ImageSR2-GGUF` incluido en el repositorio. Requiere el VAE de FLUX.1-schnell (`ae.safetensors`).
- Latencia y throughput estimados: no disponibles en la información proporcionada. Al ser un modelo de un solo paso, la latencia debería ser significativamente menor que la de modelos de difusión iterativos, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kandinsky-ImageSR-2.0-GGUF | ~3,95 mil millones | No aplica | Superresolución DiT de un paso, 2x/4x | MIT | Hugging Face (GGUF) |
| Kandinsky-ImageSR-2.0 (original) | ~3,95 mil millones | No aplica | Superresolución DiT de un paso, 2x/4x | MIT | Hugging Face (BF16) |
| Modelos de superresolución GAN (p. ej., Real-ESRGAN) | No disponible | No aplica | GAN de superresolución | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de superresolución en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- El modelo está diseñado específicamente para superresolución de imagen; no soporta generación de texto, código, razonamiento ni otras capacidades de los modelos de lenguaje.
- La cuantización Q3_K_M presenta una similitud coseno de solo 0,74441 frente a BF16, lo que indica una pérdida de fidelidad significativa; no se recomienda para producción donde la calidad sea crítica.
- El parámetro `creativity` alto (5-8) puede sintetizar texturas que no existen en la imagen original, lo que puede introducir artefactos o detalles inventados en la restauración.
- Requiere el VAE de FLUX.1-schnell (`ae.safetensors`) como dependencia externa, lo que añade un paso adicional de configuración.
- No se dispone de información sobre sesgos del modelo, ya que la model card no documenta sesgos conocidos en el dataset de entrenamiento.
- Riesgo de alucinación visual: al ser un modelo generativo, puede inventar detalles plausibles pero incorrectos en zonas degradadas de la imagen.
- La licencia MIT permite uso comercial, pero se recomienda verificar la licencia del modelo base original y del VAE de FLUX.1-schnell, que puede tener sus propias restricciones.
- No se documentan limitaciones de idioma porque el modelo no procesa texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Abiray/Kandinsky-ImageSR-2.0-GGUF
- Modelo base original: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- ComfyUI-GGUF (dependencia): https://github.com/city96/ComfyUI-GGUF
- VAE FLUX.1-schnell (ae.safetensors): https://huggingface.co/Comfy-Org/Lumina-Image-2/resolve/main/split_files/vae/ae.safetensors
- Flujo de trabajo ComfyUI: https://huggingface.co/Abiray/Kandinsky-ImageSR-2.0-GGUF/resolve/main/workflows/kandinsky_imagesr2_gguf_workflow.json

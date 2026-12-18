# KyawSu/Myanmar-Z-Image-LoRA-v1

## Resumen

Myanmar Z-Image LoRA v1 es un adaptador LoRA experimental para generación de imágenes texto-a-imagen, desarrollado por Kyaw Su Thway (Myanmar AI Studio) sobre el modelo base Tongyi-MAI/Z-Image. Su objetivo es mejorar la representación visual de la vestimenta tradicional birmana (taikpon, paso, htamein) y otros detalles culturales de Myanmar en sistemas generativos existentes.

El proyecto investiga si el ajuste fino con parámetros eficientes (LoRA) puede corregir sesgos de representación cultural en modelos difusores entrenados predominantemente con datos occidentales. El repositorio contiene únicamente los adaptadores (81,153 MiB por checkpoint, seis checkpoints entre los pasos 250 y 1500), no los pesos del modelo base.

La relevancia actual reside en su enfoque de investigación abierta sobre representación cultural en IA generativa, con una configuración de evaluación reproducible y checkpoints intermedios preservados para comparación. El adaptador se distribuye bajo licencia Apache 2.0, aunque el autor advierte que la licencia final y los permisos de los datos de entrenamiento están pendientes de revisión antes de una publicación definitiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base de difusión Tongyi-MAI/Z-Image |
| Parametros totales | No disponible (adaptador de 81,153 MiB por checkpoint; parámetros del modelo base no especificados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo texto-a-imagen) |
| Tipos de cuantizacion | No disponible (la evaluación usa BF16) |
| Idiomas soportados | Inglés (prompts visuales); soporte de birmano indirecto mediante un modelo de lenguaje complementario |
| Licencia | Apache 2.0 (sujeta a revisión final de permisos de datos) |
| Formato de pesos | safetensors (adaptadores LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante LoRA sobre Tongyi-MAI/Z-Image, un modelo de difusión para generación de imágenes texto-a-imagen. El repositorio incluye seis checkpoints correspondientes a los pasos 250, 500, 750, 1000, 1250 y 1500, todos de 81,153 MiB, preservados para permitir comparación, reproducibilidad e investigación adicional. No se especifican detalles del rango LoRA, la tasa de aprendizaje ni la composición exacta del dataset.

Los datos de entrenamiento consisten en imágenes y descripciones curadas centradas en vestimenta tradicional de Myanmar (ropa masculina y femenina, chaquetas taikpon, construcción de paso y htamein, accesorios). El autor indica que la procedencia de los datos, los recuentos exactos del subconjunto de entrenamiento y los permisos de redistribución requieren revisión adicional, y que las fotografías y descripciones no se distribuyen con el adaptador. La configuración de evaluación emplea resolución 720x1280, semilla 42, 20 pasos de inferencia, guidance scale 4.0, fuerza LoRA 1.0 y precisión BF16 sobre una GPU NVIDIA L4.

## Capacidades

- Generación de imágenes fotorrealistas de retratos de cuerpo completo con vestimenta tradicional birmana.
- Representación de prendas específicas: chaquetas taikpon, paso masculino, htamein y accesorios tradicionales.
- Ajuste de construcción y color de las prendas gracias al ajuste fino LoRA.
- Compatibilidad con el pipeline `ZImagePipeline` de la librería Diffusers.
- Carga y combinación de adaptadores mediante `load_lora_weights` y `set_adapters`.
- Evaluación con prompts en inglés; el soporte de prompts directos en birmano no ha demostrado precisión fiable.
- Conversión de instrucciones en birmano a prompts en inglés mediante el modelo complementario Myanmar-Gemma-Prompt-Assistant-v1.

## Casos de uso

- Investigación sobre representación cultural en IA generativa: el adaptador permite estudiar cómo el ajuste fino LoRA afecta a la fidelidad de prendas tradicionales birmanas en un modelo base entrenado con datos mayoritariamente occidentales.
- Generación de material editorial y divulgativo: creación de ilustraciones fotorrealistas de vestimenta tradicional para artículos, museos o proyectos educativos, con revisión humana de la precisión cultural.
- Diseño de indumentaria y prototipado visual: exploración de variaciones de color y construcción de taikpon, paso y htamein antes de la confección física.
- Evaluación comparativa de checkpoints: los seis checkpoints permiten analizar el compromiso entre pasos de entrenamiento y precisión de objetos, útil para metodologías de investigación reproducibles.
- Integración en pipelines de Diffusers: el adaptador se carga sobre `ZImagePipeline` con `enable_model_cpu_offload`, lo que facilita su incorporación en flujos de generación existentes.
- Generación de retratos culturales para proyectos comunitarios: creación de imágenes de referencia para comunidades birmanas, siempre identificadas como generadas por IA.
- Estudio de sesgos y alucinaciones visuales: análisis de artefactos anatómicos y omisión de accesorios según el checkpoint y la semilla empleados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor únicamente reporta observaciones preliminares cualitativas: el ajuste fino mejora la construcción y el color de las prendas tradicionales, pero un mayor número de pasos puede reducir la precisión de ciertos objetos o accesorios solicitados. El paso 750 se señala como candidato preliminar de rendimiento equilibrado, pendiente de evaluación multi-prompt y multi-semilla.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; la evaluación se realizó en BF16 sobre una NVIDIA L4 (24 GB). El ejemplo de uso emplea `enable_model_cpu_offload`, lo que reduce la VRAM necesaria a costa de velocidad.
- GPU recomendadas: NVIDIA L4 (configuración de evaluación documentada); GPUs con al menos 24 GB de VRAM para inferencia en BF16 sin offload.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el offload a CPU podría permitir ejecución en GPUs de consumo, pero no se documenta.
- Opciones de despliegue: Diffusers (`ZImagePipeline`), con carga de adaptadores LoRA mediante `load_lora_weights`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión).
- Latencia y throughput: no disponibles; la configuración de evaluación usa 20 pasos de inferencia a 720x1280.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de adaptadores LoRA para representación cultural de Myanmar ni resultados de benchmarks frente a alternativas.

## Limitaciones y advertencias

- La vestimenta generada puede seguir siendo culturalmente inexacta.
- Pueden aparecer artefactos faciales y anatómicos.
- Es posible que falten objetos o accesorios solicitados en el prompt.
- La generación directa con prompts en birmano no ha establecido una precisión fiable; se recomienda usar el modelo complementario para traducir a inglés.
- Los resultados varían según el prompt, la semilla y el checkpoint elegido; el checkpoint final no es necesariamente el mejor para todas las instrucciones visuales.
- Las imágenes generadas no constituyen evidencia histórica; la precisión cultural debe ser verificada por revisores humanos con conocimiento del tema.
- La procedencia de los datos de entrenamiento y los permisos de redistribución requieren revisión adicional; la licencia final del adaptador está pendiente de confirmación antes de la publicación definitiva.
- El repositorio contiene solo adaptadores, no los pesos del modelo base Z-Image.
- Uso responsable: evitar suplantación engañosa, representaciones históricas erróneas y violaciones de privacidad; identificar las imágenes como generadas por IA cuando corresponda.
- El ejemplo de uso del repositorio está marcado por el autor como no probado hasta la subida completa del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/KyawSu/Myanmar-Z-Image-LoRA-v1
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image
- Modelo complementario de prompts: https://huggingface.co/KyawSu/Myanmar-Gemma-Prompt-Assistant-v1

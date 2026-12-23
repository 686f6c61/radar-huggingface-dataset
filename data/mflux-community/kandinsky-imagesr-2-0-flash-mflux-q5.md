# mflux-community/kandinsky-imagesr-2.0-flash-mflux-q5

## Resumen

`mflux-community/kandinsky-imagesr-2.0-flash-mflux-q5` es una conversión comunitaria cuantizada a 5 bits (Q5) del modelo de superresolución de imagen **Kandinsky-ImageSR-2.0-Flash**, desarrollado por Kandinsky Lab. El modelo original resuelve la tarea de *image-to-image* consistente en ampliar imágenes manteniendo detalle y coherencia visual, y esta variante lo adapta al formato nativo MLX para ejecutarse localmente en Macs con Apple Silicon a través de la herramienta open source MFlux.

La relevancia de esta ficha radica en que permite ejecutar un modelo de superresolución de última generación en hardware de consumo Apple sin necesidad de GPUs dedicadas NVIDIA, con un peso de repositorio de solo 1,6 GB (frente a los 4,2 GB de la versión BF16). La conversión fue realizada con MFlux 0.25.0 el 23 de diciembre de 2026 y mantiene la licencia MIT del modelo original, aunque el VAE incluido proviene de FLUX.1-schnell y está sujeto a Apache 2.0.

No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso. Es exclusivamente un modelo de visión para ampliación de imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para superresolucion de imagen (transformer + VAE), convertido a MLX |
| Parametros totales | No disponible (no se indica el numero de parametros en la model card) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | Q5 (MLX affine quantization, 5 bits) sobre transformer y VAE; el repo ofrece tambien BF16, Q8, Q6, Q4 y Q3 |
| Idiomas soportados | No disponible (modelo de imagen, sin capacidades linguisticas) |
| Licencia | MIT (modelo original); VAE incluido bajo Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Libreria | mflux |
| Tamano del repositorio | 1,6 GB |
| Pipeline | image-to-image |
| Factor de escalado | Soportado hasta 4x segun el ejemplo de uso (`--upscale-factor 4`) |
| Modelo base | kandinskylab/Kandinsky-ImageSR-2.0-Flash |

## Arquitectura y entrenamiento

La model card de esta conversión no detalla la arquitectura interna del modelo original ni sus datos de entrenamiento. Lo que sí se indica es que el modelo es un sistema de superresolución de imagen que combina un transformer de difusión con un VAE, y que la conversión a MLX aplica cuantización afín de 5 bits tanto al transformer como al VAE. El nivel de cuantización queda almacenado en los pesos, por lo que no es necesario pasar el flag `--quantize` en tiempo de inferencia.

El VAE incluido en este repositorio proviene de `black-forest-labs/FLUX.1-schnell` y está licenciado bajo Apache 2.0, mientras que los pesos del transformer derivan del modelo original de Kandinsky Lab bajo MIT. La conversión se realizó con MFlux 0.25.0 y no introduce modificaciones más allá de la conversión de formato a MLX y la cuantización. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO, porque la model card de esta variante no los documenta.

## Capacidades

- Superresolución de imágenes (*upscaling*) con factor configurable, incluyendo 4x según el ejemplo oficial de uso.
- Procesamiento *image-to-image*: recibe una imagen de entrada y devuelve una versión ampliada y reconstruida.
- Ejecución local en Apple Silicon mediante MLX, sin dependencia de CUDA ni de GPUs NVIDIA.
- Integración con la CLI de MFlux (`mflux-upscale-kandinsky-imagesr`) y descarga automática de pesos desde Hugging Face.
- Compatibilidad con cuantización almacenada en pesos: no requiere flags adicionales de cuantización en inferencia.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso, visión por comprensión (VQA) ni audio.

## Casos de uso

- **Ampliación de fotografías para impresión**: el modelo permite escalar imágenes de baja resolución hasta 4x antes de enviarlas a imprenta, evitando el uso de interpoladores clásicos (bicúbico, Lanczos) que producen bordes blandos. Su naturaleza de modelo de difusión reconstruye detalle plausible en texturas y bordes.
- **Restauración de material de archivo digitalizado**: digitalizaciones antiguas de baja resolución pueden pasarse por el pipeline `mflux-upscale-kandinsky-imagesr` para obtener versiones ampliadas con mayor nitidez, ejecutándose íntegramente en un Mac sin subir las imágenes a servicios en la nube.
- **Preprocesado de datasets de visión por computador**: en pipelines de entrenamiento o evaluación, este modelo puede ampliar imágenes de entrada de baja resolución para igualar la resolución esperada por otros modelos, manteniendo coherencia visual.
- **Mejora de miniaturas y assets web**: generación de versiones de alta resolución de miniaturas o imágenes de producto para catálogos, con un coste de cómputo local y sin dependencias de API externas.
- **Prototipado en investigación de superresolución**: al ofrecer variantes Q3 a BF16 en el mismo repositorio comunitario, permite comparar el impacto de la cuantización en la calidad perceptual de la superresolución en un entorno reproducible sobre Apple Silicon.
- **Flujos creativos locales en Mac**: artistas y diseñadores que trabajan con MFlux pueden encadenar generación de imagen y superresolución en el mismo entorno MLX, sin cambiar de stack ni recurrir a servicios cloud.
- **Evaluación de modelos de difusión en hardware de consumo**: investigadores pueden medir latencia y calidad de un modelo de superresolución de última generación en un MacBook o Mac Studio, usando el formato Q5 como compromiso entre tamaño (1,6 GB) y fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de esta conversión no incluye métricas cuantitativas (PSNR, SSIM, LPIPS, FID ni comparativas con otros modelos de superresolución).

## Requisitos de hardware

- **VRAM/unified memory estimada**: el repositorio Q5 ocupa 1,6 GB en disco; en ejecución, MLX carga los pesos en memoria unificada de Apple Silicon, por lo que se recomienda al menos 8 GB de RAM unificada para el modelo Q5 y margen adicional para la imagen de entrada y la salida ampliada.
- **GPU recomendadas**: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No está diseñado para GPUs NVIDIA, AMD ni CPU x86.
- **¿Cabe en consumer GPU?**: sí, en el sentido de que cabe en cualquier Mac con Apple Silicon y 8 GB o más de memoria unificada. No aplica a GPUs de consumo NVIDIA porque el formato es MLX, no CUDA.
- **Opciones de despliegue**: MFlux (CLI `mflux-upscale-kandinsky-imagesr`), descarga local con `hf download`, o integración programática mediante la librería MFlux. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que son herramientas para modelos de lenguaje.
- **Latencia y throughput**: no disponibles en la información proporcionada. Dependerán del chip Apple Silicon concreto, del factor de escalado y de la resolución de entrada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mflux-community/kandinsky-imagesr-2.0-flash-mflux-q5 (este) | Superresolucion de imagen, cuantizado Q5 | 1,6 GB | MLX safetensors | MIT (VAE Apache 2.0) | Hugging Face, solo Apple Silicon |
| mflux-community/kandinsky-imagesr-2.0-flash-mflux-bf16 | Superresolucion de imagen, BF16 | 4,2 GB | MLX safetensors | MIT (VAE Apache 2.0) | Hugging Face, solo Apple Silicon |
| kandinskylab/Kandinsky-ImageSR-2.0-Flash | Superresolucion de imagen, original | No disponible | No disponible en esta ficha | MIT | Hugging Face, formato original |
| black-forest-labs/FLUX.1-schnell | Generacion de imagen (no superresolucion) | No disponible | safetensors | Apache 2.0 | Hugging Face, multiplataforma |

La comparativa con modelos de superresolución de otros ecosistemas (por ejemplo, Real-ESRGAN o SwinIR) no está disponible en la información proporcionada, ya que la model card no menciona alternativas ni métricas comparativas.

## Limitaciones y advertencias

- **Conversión comunitaria, no oficial**: este repositorio es una conversión de MFlux-Community y no una release oficial de Kandinsky Lab. La reproducibilidad y el soporte dependen de la comunidad.
- **Exclusivo Apple Silicon**: los pesos están en formato MLX y solo se ejecutan en Macs con Apple Silicon. No hay soporte para CUDA, ROCm ni CPU x86 en este repositorio.
- **Riesgo de artefactos de superresolución**: como todo modelo de difusión para *upscaling*, puede inventar detalle plausible en zonas con poca información (texto pequeño, caras, texturas repetitivas). No debe usarse en contextos forenses o médicos donde la fidelidad literal sea crítica.
- **Cuantización Q5**: la cuantización a 5 bits reduce el tamaño pero puede introducir pérdida de calidad perceptual frente a BF16. Para aplicaciones sensibles a la fidelidad, se recomienda evaluar las variantes Q8 o BF16 del mismo repositorio comunitario.
- **Sin datos de benchmarks**: no hay métricas publicadas que permitan comparar objetivamente la calidad de esta variante Q5 frente a BF16 o frente a modelos de superresolución de otros ecosistemas.
- **Licencia del VAE**: aunque el modelo original es MIT, el VAE incluido proviene de FLUX.1-schnell y está bajo Apache 2.0; conviene revisar ambas licencias antes de uso comercial.
- **Sin capacidades lingüísticas ni de razonamiento**: no es apto para tareas de texto, agentes, tool calling ni comprensión visual. Solo superresolución.
- **Fecha de creación futura**: el repositorio figura creado el 23 de diciembre de 2026, lo que puede indicar una fecha de conversión planificada o un artefacto de metadatos; conviene verificar la integridad de los pesos antes de usarlos en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-flash-mflux-q5
- Modelo original: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-Flash
- MFlux (implementación MLX): https://github.com/filipstrand/mflux
- Comunidad MFlux en Hugging Face: https://huggingface.co/mflux-community
- Variante BF16: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-flash-mflux-bf16
- Variante Q8: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-flash-mflux-q8
- Variante Q6: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-flash-mflux-q6
- Variante Q4: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-flash-mflux-q4
- Variante Q3: https://huggingface.co/mflux-community/kandinsky-imagesr-2.0-flash-mflux-q3
- VAE de origen (FLUX.1-schnell): https://huggingface.co/black-forest-labs/FLUX.1-schnell

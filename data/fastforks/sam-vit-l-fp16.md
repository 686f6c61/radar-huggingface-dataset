# fastforks/sam-vit-l-fp16

## Resumen

`fastforks/sam-vit-l-fp16` es una conversión a FP16 del checkpoint oficial `sam_vit_l_0b3195.pth` de Segment Anything (SAM), el modelo de segmentación de imágenes desarrollado por Meta AI. Lo publica el usuario `fastforks` dentro de su propio formato de empaquetado (`library_name: fastforks`), no como un modelo nuevo ni reentrenado: se trata de una redistribución optimizada en tamaño del ViT-L original.

La conversión extrae los 482 tensores del checkpoint fuente y pasa a FP16 los pesos seleccionados, manteniendo en FP32 el `prompt_encoder` y el `mask_decoder` para preservar los resultados de inferencia. El resultado reduce el peso de 1249,52 MB a 642,17 MB, lo que facilita el despliegue en GPUs con poca VRAM.

Su relevancia es práctica: SAM ViT-L es un modelo de referencia para segmentación zero-shot con prompts (puntos, cajas, máscaras), y esta versión permite ejecutarlo con menor huella de memoria sin cambiar la salida. No es un modelo de lenguaje: no genera texto ni soporta chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L) con prompt encoder y mask decoder (SAM) |
| Parametros totales | no disponible (482 tensores en el checkpoint; ViT-L de SAM, del orden de 300 M, cifra no confirmada en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | FP16 (pesos seleccionados); FP32 retenido en prompt_encoder y mask_decoder |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | Apache 2.0 (segun metadatos de HF); la model card remite a la licencia del repositorio de Segment Anything de Meta |
| Formato de pesos | safetensors (checkpoint plano `sam-vit-l-fp16.safetensors`) |

## Arquitectura y entrenamiento

El modelo es el Segment Anything Model (SAM) en variante ViT-L de Meta AI: un encoder de imagen basado en Vision Transformer que produce embeddings, un prompt encoder que codifica puntos, cajas o máscaras, y un mask decoder que genera las máscaras de segmentación. La conversión no implica entrenamiento ni ajuste: la model card indica explícitamente "There was no retraining".

La única modificación respecto al checkpoint original es la precisión numérica. FastForks extrajo los 482 tensores del `.pth` oficial y convirtió a FP16 los pesos del encoder de imagen, dejando en FP32 `mask_decoder.` y `prompt_encoder.` mediante la opción `--keep` del script de conversión. La validación en una NVIDIA RTX 5060 Ti reporta tensores materializados y salidas de referencia idénticos entre el checkpoint original y el convertido, en dos modos (portable: 556 tensores, 1 llamada de referencia; kernels: 508 tensores, 1 llamada de referencia).

## Capacidades

- Segmentación de imágenes zero-shot a partir de prompts: puntos, cajas delimitadoras y máscaras.
- Generación de múltiples máscaras candidatas por prompt con puntuaciones de confianza.
- Segmentación automática de toda la imagen (modo "everything") mediante generación de rejilla de puntos.
- Integración con pipelines de visión por computador para extracción de objetos y regiones.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de audio.
- No dispone de modo "thinking" ni etiquetas think.

## Casos de uso

- Segmentación interactiva en herramientas de edición de imagen: el usuario hace clic en un objeto y el modelo devuelve la máscara; la versión FP16 reduce la VRAM necesaria para ejecutarlo en estaciones de trabajo con GPU consumer.
- Anotación automática de datasets: generar máscaras preliminares sobre imágenes para acelerar el etiquetado manual en proyectos de visión.
- Recorte y extracción de objetos en pipelines de e-commerce: separar productos del fondo usando cajas o puntos como prompt.
- Segmentación en imágenes médicas o de microscopía (con validación adicional): obtener regiones de interés iniciales para revisión posterior.
- Análisis de imágenes satelitales o aéreas: delimitar edificios, parcelas o vehículos mediante prompts por caja.
- Preprocesado para modelos downstream: usar las máscaras de SAM como entrada de clasificadores, detectores o modelos de captioning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única validación reportada es de equivalencia numérica: en una NVIDIA RTX 5060 Ti, los modos CUDA FP16 `portable` y `kernels` produjeron tensores materializados y salidas de referencia idénticos entre el checkpoint original y el convertido.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 642,17 MB en FP16; con activaciones y buffers de inferencia, el consumo típico de SAM ViT-L ronda los 2-4 GB, aunque la cifra exacta no está publicada en la información disponible.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; la validación se realizó en una NVIDIA RTX 5060 Ti.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o RTX 5060 Ti.
- Opciones de despliegue: el formato es específico de FastForks (`library_name: fastforks`); la model card indica usar una versión de FastForks que liste este archivo y que una descarga CUDA FP16 selecciona esta copia automáticamente. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI (son herramientas de modelos de lenguaje y no aplican).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| sam-vit-l-fp16 (este) | no disponible (ViT-L) | no aplica | Apache 2.0 (metadatos HF) | safetensors FP16 | Conversión de SAM ViT-L, 642 MB |
| SAM ViT-L original (`sam_vit_l_0b3195.pth`) | no disponible (ViT-L) | no aplica | Licencia de Segment Anything (Meta) | PyTorch `.pth` FP32 | 1249,52 MB, referencia oficial |
| SAM ViT-B | no disponible | no aplica | Licencia de Segment Anything (Meta) | `.pth` | Variante más pequeña y rápida, menor precisión |
| SAM ViT-H | no disponible | no aplica | Licencia de Segment Anything (Meta) | `.pth` | Variante más grande, mayor precisión y coste |

## Limitaciones y advertencias

- Es una conversión de precisión, no un modelo nuevo: cualquier limitación de SAM ViT-L (sesgos en la segmentación de ciertos dominios, sensibilidad a la calidad del prompt) se mantiene.
- La model card remite a la licencia del repositorio de Segment Anything de Meta, que puede no coincidir con el campo `license: apache-2.0` de los metadatos de Hugging Face; conviene revisar ambas antes de uso comercial.
- El formato es propietario de FastForks: no es un safetensors estándar cargable directamente con `transformers` o `segment-anything` sin adaptación.
- El modelo no incluye imágenes de entrenamiento ni anotaciones; solo pesos.
- Riesgo de alucinación no aplica en el sentido de texto, pero sí puede producir máscaras incorrectas o incompletas en objetos ambiguos o de bajo contraste.
- No hay información sobre idiomas, benchmarks ni latencias publicadas; la validación se limita a una GPU concreta y a una prueba de equivalencia.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en 2026-12-17; es un artefacto reciente y sin adopción verificada.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/sam-vit-l-fp16
- Checkpoint original de SAM ViT-L: https://dl.fbaipublicfiles.com/segment_anything/sam_vit_l_0b3195.pth
- Repositorio Segment Anything (Meta): https://github.com/facebookresearch/segment-anything
- Licencia de Segment Anything: https://raw.githubusercontent.com/facebookresearch/segment-anything/dca509fe793f601edb92606367a655c15ac00fdf/LICENSE
- Repositorio FastForks: https://github.com/kleinicke/fastforks
- Script de conversión: https://github.com/kleinicke/fastforks/blob/47dd4043046cfa45de29d74bea052a6264776a14/tools/flatten_checkpoint.py

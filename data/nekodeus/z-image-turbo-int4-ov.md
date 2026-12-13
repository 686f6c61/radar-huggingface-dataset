# Nekodeus/z-image-turbo-int4-ov

## Resumen

Z-Image-Turbo INT4 OV es una conversión a formato OpenVINO IR con cuantización INT4 del modelo de generación de imágenes Tongyi-MAI/Z-Image-Turbo, un Diffusion Transformer (DiT) de 6.000 millones de parámetros en configuración single-stream que genera imágenes en 8 pasos de muestreo. La conversión la publica el usuario Nekodeus y su objetivo principal es eliminar la dependencia de CUDA/NVIDIA, permitiendo la inferencia tanto en CPU como en GPU de Intel, AMD y NVIDIA a través del runtime OpenVINO.

El interés de esta variante radica en la reducción de requisitos de hardware: los pesos INT4 del transformer pasan de aproximadamente 6,2 GB en BF16 a unos 3,1 GB, lo que permite ejecutar el modelo en tarjetas gráficas con 8 GB de VRAM. El repositorio ocupa 5,7 GB en total y se distribuye bajo licencia Apache 2.0, heredada del modelo original.

Se trata de un artefacto de conversión, no de un modelo entrenado desde cero: no aporta mejoras de calidad respecto al original, sino que prioriza portabilidad y huella de memoria reducida. La model card declara el idioma inglés y no proporciona datos de benchmarks ni de evaluación cualitativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) single-stream, 8 pasos de muestreo |
| Parametros totales | 6.000 millones (modelo base Z-Image-Turbo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | INT4 con group-size 64 (pesos); formato OpenVINO IR |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (.xml / .bin) |

## Arquitectura y entrenamiento

El modelo subyacente es un Diffusion Transformer de flujo único (single-stream) de 6.000 millones de parámetros, diseñado para generación texto-a-imagen en 8 pasos de denoising, lo que lo sitúa en la categoría de modelos "turbo" o destilados para inferencia rápida. La conversión se realizó con `optimum-cli export openvino --weight-format int4`, sin pases específicos de fabricante, lo que produce un grafo neutro respecto al dispositivo y ejecutable en CPU o GPU mediante el plugin AUTO de OpenVINO.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens de imagen-texto, ni sobre si el modelo original empleó RLHF, DPO u otras técnicas de alineación. Tampoco se documentan innovaciones adicionales más allá de la destilación implícita en el modo de 8 pasos y de la propia cuantización INT4 con group-size 64 aplicada en esta conversión.

## Capacidades

- Generación de imágenes a partir de descripciones textuales en inglés (text-to-image).
- Inferencia en 8 pasos de muestreo, orientada a baja latencia.
- Ejecución en CPU sin dependencia de CUDA ni de hardware NVIDIA.
- Aceleración por GPU en dispositivos Intel, AMD y NVIDIA mediante OpenVINO.
- Ajuste en GPUs con 8 GB de VRAM gracias a los pesos INT4 del transformer (~3,1 GB).
- No se documenta soporte de tool calling, agentes, visión de entrada, audio ni modos de razonamiento extendido.
- No se documenta soporte multilingüe más allá del inglés.

## Casos de uso

- Generación de imágenes en equipos sin GPU NVIDIA: el modelo se compila con el plugin AUTO de OpenVINO y se ejecuta íntegramente en CPU, lo que permite desplegarlo en portátiles, servidores sin acelerador o entornos de desarrollo convencionales.
- Prototipado rápido en estaciones de trabajo con GPU de 8 GB: al ocupar el transformer INT4 unos 3,1 GB, cabe en tarjetas de gama media junto con el resto de componentes del pipeline, facilitando pruebas locales de generación de imágenes.
- Generación de assets para interfaces y documentación: con 8 pasos de muestreo y pesos reducidos, es adecuado para producir ilustraciones o placeholders de forma iterativa en flujos de diseño.
- Despliegue en hardware Intel con iGPU o NPU: el formato OpenVINO IR permite aprovechar la aceleración integrada de plataformas Intel sin cambiar de runtime.
- Servicios de generación de imágenes de bajo coste: la combinación de cuantización INT4 y 8 pasos reduce el coste por imagen frente a checkpoints BF16 de mayor precisión.
- Pruebas de integración en pipelines OpenVINO existentes: sirve como componente de referencia para validar flujos de exportación, compilación y ejecución con `optimum-cli` y el runtime de OpenVINO.
- Generación de imágenes en entornos con restricciones de descarga: el repositorio de 5,7 GB es más ligero que los checkpoints BF16 equivalentes, lo que simplifica su distribución en redes limitadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo afirma que el modo Turbo de 8 pasos se mantiene "sub-second" en las condiciones del autor, sin especificar hardware, resolución ni métricas de calidad (FID, CLIP score u otras).

## Requisitos de hardware

- VRAM estimada: el transformer INT4 ocupa aproximadamente 3,1 GB (frente a ~6,2 GB en BF16); el total del pipeline requiere espacio adicional para el codificador de texto y el VAE, no cuantificado en la información disponible.
- GPU recomendadas: no se especifican modelos concretos; la model card indica compatibilidad con GPU Intel, AMD y NVIDIA mediante OpenVINO.
- GPU de consumo: cabe en tarjetas con 8 GB de VRAM según la propia model card.
- CPU: ejecutable en cualquier CPU x86 compatible con OpenVINO, sin CUDA.
- Opciones de despliegue: runtime OpenVINO (API Python `openvino.Core`, `read_model`, `compile_model` con dispositivo `AUTO`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles; solo la afirmación cualitativa de latencia sub-segundo en 8 pasos sin detallar hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Z-Image-Turbo INT4 OV (este) | 6B (DiT) | OpenVINO IR INT4 | no aplica | Apache 2.0 | Hugging Face, 0 descargas |
| Tongyi-MAI/Z-Image-Turbo | 6B (DiT) | BF16 (formato original) | no aplica | Apache 2.0 | Hugging Face |
| Otros modelos text-to-image de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de conversión: la calidad de imagen depende del modelo original Z-Image-Turbo y de la pérdida introducida por la cuantización INT4, no evaluada en la model card.
- Solo soporta inglés como idioma de prompt según los metadatos; los prompts en castellano pueden degradar el resultado.
- No se han publicado evaluaciones cualitativas ni cuantitativas de la versión INT4 frente a la BF16.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción ni validación por la comunidad.
- La model card marca `inference: false`, lo que puede indicar que la inferencia no está habilitada en el Hub o que el autor no la ha verificado en ese entorno.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo original y de las dependencias del pipeline (codificador de texto y VAE) antes de desplegar.
- Riesgo de alucinación visual: como todo modelo generativo de imágenes, puede producir contenido incoherente, artefactos o sesgos heredados de los datos de entrenamiento del modelo base, no documentados.
- No se especifican requisitos de memoria total del pipeline ni resoluciones de salida soportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nekodeus/z-image-turbo-int4-ov
- Modelo original: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Documentación de OpenVINO: https://docs.openvino.ai
- Optimum Intel (exportación a OpenVINO): https://github.com/huggingface/optimum-intel

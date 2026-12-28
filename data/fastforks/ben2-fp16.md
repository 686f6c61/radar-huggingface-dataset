# fastforks/ben2-fp16

## Resumen

ben2-fp16 es una conversión a float16 de los pesos del modelo BEN2 (Background Erase Network), desarrollado por Prama LLC (Meyer y Spruyt), especializado en matting de imagen, es decir, en la separación de primer plano y fondo con canal alfa. El modelo original se distribuye en float32 y esta versión, publicada por el proyecto fastforks, reduce el tamaño del checkpoint de 380,6 MB a 193,7 MB sin reentrenar ningún parámetro, manteniendo en float32 las estadísticas de normalización, embeddings y las capas `shallow.`, `upsample1.` y `upsample2.`.

La relevancia de esta ficha es doble: por un lado, BEN2 es una alternativa abierta bajo licencia MIT para tareas de segmentación y matting que normalmente requieren modelos propietarios; por otro, la conversión de fastforks muestra una metodología reproducible de cuantización a fp16 con verificación byte a byte frente al original en CUDA. El repo ocupa 0,6 GB y el archivo de pesos pesa 193,7 MB, lo que facilita su despliegue en GPU de consumo.

La información disponible no incluye detalles sobre arquitectura interna, contexto, idiomas ni benchmarks, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de matting de imagen, BEN2_Base) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | float16 (con tensores selectos retenidos en float32) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`ben2-fp16.safetensors`, 193,7 MB) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo (tipo de backbone, número de capas, mecanismo de atención o decodificador). La model card indica que BEN2_Base es el modelo abierto de la familia BEN2 (Background Erase Network) de Prama LLC, orientado a matting de imagen. Los datos de entrenamiento citados por los autores son DIS5K más datos propios de Prama LLC, aunque no se especifica el número de imágenes, la composición detallada ni si hubo etapas de ajuste fino con supervisión humana.

La innovación técnica de esta versión concreta es el proceso de conversión a fp16 implementado en `convert_fp16.py`: de los 511 tensores en coma flotante, 176 se redondean a float16 y el resto permanece en float32 por criterios de seguridad numérica (valores con magnitud superior a 65504, error relativo superior a 1e-3, estadísticas de normalización, embeddings y tensores 0-d/1-d). Las capas `shallow.`, `upsample1.` y `upsample2.` se mantienen en float32 y se computan en float32 durante la carga. La verificación reportada compara el resultado en CUDA con el original en float32 y afirma que todos los tensores son idénticos byte a byte en modos `portable` y `kernels` (RTX 5060 Ti, torch 2.14.1+cu130, fastforks 0.5.1).

## Capacidades

- Matting de imagen: separación de primer plano y fondo con canal alfa, tarea principal del modelo.
- Segmentación de sujetos sobre fondos complejos (implícita en la tarea de matting).
- Inferencia en float16 sobre CUDA mediante la librería fastforks.
- Carga como safetensors estándar con `load_state_dict`, que convierte los tensores fp16 al dtype del modelo.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Eliminación de fondos en herramientas de diseño: el modelo genera una máscara alfa para recortar sujetos de fotografías de producto o retratos, aprovechando que el checkpoint fp16 de 193,7 MB cabe en cualquier GPU de consumo.
- Procesado por lotes de catálogos de e-commerce: al ser un modelo pequeño y determinista en la conversión, se puede integrar en pipelines que recortan miles de imágenes de producto para fichas de tienda.
- Composición de vídeo o streaming: la inferencia en fp16 reduce el uso de memoria y permite procesar fotogramas en tiempo real en GPU de gama media, siempre que la latencia medida en el entorno de destino sea aceptable.
- Edición fotográfica automatizada: integración en aplicaciones de escritorio o web que ofrecen cambio de fondo sin depender de servicios propietarios, gracias a la licencia MIT.
- Investigación en segmentación: uso como línea base reproducible para comparar técnicas de matting, ya que la conversión está documentada con SHA-256 y script determinista.
- Despliegue en entornos con VRAM limitada: la reducción de 380,6 MB a 193,7 MB permite cargar el modelo junto con otros componentes en GPUs de 8 GB o menos.
- Preprocesado para modelos generativos: generar máscaras alfa que alimenten pipelines de inpainting o composición de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el archivo de pesos ocupa 193,7 MB en fp16, por lo que el pico de memoria en inferencia será del orden de unos pocos cientos de MB más el overhead de activaciones, no cuantificado en la información.
- GPU recomendadas: no se especifican; la verificación se realizó en una NVIDIA GeForce RTX 5060 Ti.
- GPU de consumo: por el tamaño del checkpoint, es previsible que quepa en cualquier GPU consumer con al menos 2-4 GB de VRAM, aunque no hay medición publicada.
- Opciones de despliegue: librería fastforks (modos `portable` y `kernels`), carga directa con `load_state_dict` de safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ben2-fp16 (fastforks) | No disponible | No aplica | Matting | MIT | Hugging Face, 193,7 MB |
| PramaLLC/BEN2 (original fp32) | No disponible | No aplica | Matting | MIT | Hugging Face, 380,6 MB |
| Otras alternativas de matting | No disponible | No disponible | Matting | No disponible | No disponible |

La única comparación directa documentada es con el modelo base PramaLLC/BEN2 en float32: misma arquitectura y pesos (sin reentrenamiento), con la mitad de tamaño en disco y verificación de equivalencia numérica en CUDA.

## Limitaciones y advertencias

- No hay información sobre sesgos del modelo ni sobre su comportamiento en distintos tipos de imagen (piel, pelo, transparencias, fondos complejos).
- Riesgo de alucinación no aplica en el sentido de texto, pero no se documenta la calidad de las máscaras alfa en casos límite.
- La conversión a fp16 retiene ciertas capas en float32; usar el archivo fuera de fastforks con `load_state_dict` puede cambiar el dtype efectivo de esos tensores y alterar ligeramente los resultados.
- fastforks 0.5.0 y versiones anteriores fijan una revisión anterior del repo; conviene revisar la versión de la librería para reproducir la verificación reportada.
- Licencia MIT: permite uso comercial, pero el copyright de los pesos pertenece a Prama LLC (2025) y la conversión a los mantenedores de fastforks; conservar los avisos de licencia.
- Los datos de entrenamiento (DIS5K y datos propios de Prama LLC) se mencionan solo a título informativo y no forman parte de los términos de la licencia de los pesos.
- No se especifican idiomas ni contexto porque el modelo no es de texto; cualquier uso fuera de matting de imagen no está soportado por la documentación.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/ben2-fp16
- Modelo base: https://huggingface.co/PramaLLC/BEN2
- Revisión del modelo base citada: https://huggingface.co/PramaLLC/BEN2/tree/e48a20765fb421d19dcdb0bf3cc61e802ca5ec8f
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Código y licencia de Prama LLC: https://github.com/PramaLLC/BEN2/blob/main/LICENSE

# fastforks/pe-core-s16-384-fp16

## Resumen

pe-core-s16-384-fp16 es una conversión a float16 del checkpoint `vit_pe_core_small_patch16_384.fb` publicado por timm, un Vision Transformer (ViT) de tipo "perception encoder" (PE) con parches de 16x16 y resolución de entrada de 384x384. No se trata de un modelo nuevo ni de un entrenamiento adicional: es una reempaquetadura de pesos en precisión reducida realizada por el proyecto fastforks, manteniendo nombres de claves, formas e índices originales. El modelo base pertenece a la familia de encoders visuales de Meta AI (Perception Encoder), reempaquetada por timm, y está pensado para extracción de características visuales (features) más que para generación de texto.

La relevancia de esta ficha es práctica: reduce el peso del repositorio de 95,1 MB a 48,2 MB (un 49,3 % menos) manteniendo verificada la equivalencia numérica frente al original en float32, con errores idénticos en `last_hidden_state` tanto en modo portable como en modo kernels. Es útil para quien despliegue el encoder visual en pipelines de inferencia con restricciones de memoria o ancho de banda.

No hay información sobre parámetros totales, longitud de contexto, idiomas ni benchmarks en la documentación proporcionada; los datos disponibles se limitan a la conversión, verificación y licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT), perception encoder, patch 16, resolución 384 |
| Parametros totales | no disponible (tamaño "small" según nomenclatura timm) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto de texto) |
| Tipos de cuantizacion | float16 (56 de 166 tensores en fp16; resto en float32) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`pe-core-s16-384-fp16.safetensors`, 48,2 MB) |

## Arquitectura y entrenamiento

El modelo subyacente es un Vision Transformer con parches de 16x16 sobre entradas de 384x384 píxeles, correspondiente a la variante "small" del Perception Encoder de Meta AI reempaquetada por timm. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicaron fases de RLHF o DPO; la model card de esta conversión no los detalla y no deben inferirse.

La innovación técnica de esta publicación concreta es el procedimiento de conversión de fastforks: cada valor float16 es el redondeo del float32 original, pero solo 56 de 166 tensores flotantes se convierten a fp16. Permanecen en float32 las estadísticas de normalización, los embeddings de posición y de token, los tensores 0-d y 1-d, y cualquier matriz que float16 alteraría de forma apreciable (|x| > 65504 o error relativo > 1e-3). Los nombres de claves, formas y tensores enteros no cambian. El script `convert_fp16.py` es determinista. La verificación se realizó en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130, comparando cada tensor retenido por el runner (parámetros, buffers, copias de kernel plegadas y reempaquetadas) en modo portable y kernels: byte-idénticos en ambos casos.

## Capacidades

- Extracción de características visuales (features) para imágenes de 384x384, orientada a tareas de visión por computador.
- Generación de embeddings de imagen para clasificación, recuperación o downstream tasks.
- Compatible con la librería fastforks para carga directa en float16 sobre CUDA.
- Compatible con `load_state_dict` estándar de PyTorch, que castea los tensores fp16 al dtype del modelo.
- No se documentan capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso, matemáticas, audio ni modo thinking.
- Capacidades multilingües: no disponible (modelo de visión, sin procesamiento de lenguaje).

## Casos de uso

- Extracción de embeddings visuales en producción: el modelo puede generar representaciones de imágenes de 384x384 para sistemas de búsqueda visual o recuperación por similitud, con un checkpoint de 48,2 MB que reduce el uso de memoria frente al original de 95,1 MB.
- Clasificación de imágenes por transferencia: se puede congelar el encoder y entrenar una cabeza de clasificación sobre los features extraídos, aprovechando la reducción de peso para iterar más rápido en experimentos.
- Pipelines de visión en GPUs de consumo: al ocupar aproximadamente la mitad del espacio del checkpoint original, encaja mejor en entornos con VRAM limitada (por ejemplo, una RTX 5060 Ti, la GPU usada en la verificación).
- Detección o segmentación como backbone: el encoder puede servir como extractor de características en arquitecturas de detección o segmentación que consuman features de un ViT.
- Servicio de inferencia de bajo ancho de banda: el archivo de 48,2 MB facilita el despliegue en contenedores o nodos edge donde el tamaño del artefacto importa.
- Validación de pipelines de cuantización: sirve como referencia para comprobar que una conversión a fp16 mantiene la salida idéntica al original, dado que la model card documenta los errores medios y máximos frente a la referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta métricas de verificación de la conversión:

| Modo | Este archivo: error medio / máximo | Original: error medio / máximo | Salida vs original | Resultado |
|---|---|---|---|---|
| portable | last_hidden_state: 0,01026 / 0,08421 (límite 0,016 / 0,13) | last_hidden_state: 0,01026 / 0,08421 (límite 0,016 / 0,13) | idéntica | PASS |
| kernels | last_hidden_state: 0,014 / 0,1055 (límite 0,022 / 0,16) | last_hidden_state: 0,014 / 0,1055 (límite 0,022 / 0,16) | idéntica | PASS |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint ocupa 48,2 MB, por lo que la inferencia requiere muy poca memoria adicional más allá de activaciones y buffers de entrada.
- GPU recomendadas: no disponible; la verificación se realizó en una NVIDIA GeForce RTX 5060 Ti.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con soporte CUDA y suficiente VRAM para el modelo y las activaciones; no se especifican mínimos.
- Opciones de despliegue: librería fastforks (carga en float16 sobre CUDA) o PyTorch estándar mediante `load_state_dict`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (son herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pe-core-s16-384-fp16 (este) | no disponible | no aplica (visión) | verificado idéntico al original en fp32 | Apache-2.0 | Hugging Face (fastforks) |
| timm/vit_pe_core_small_patch16_384.fb (original) | no disponible | no aplica (visión) | referencia float32 | Apache-2.0 | Hugging Face (timm) |
| Otras variantes fastforks del mismo modelo | no disponible | no aplica (visión) | no disponible | Apache-2.0 | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de parámetros para comparar con alternativas de la misma categoría; la comparación se limita al original en float32 y a las variantes del propio proyecto de conversión.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso; usarlo para esas tareas no es adecuado.
- La conversión a fp16 deja 110 de 166 tensores flotantes en float32; no es una cuantización completa y el ahorro de memoria es parcial (49,3 % del peso del archivo).
- Los sesgos del modelo base no están documentados en la información disponible; al ser un encoder visual, pueden heredarse sesgos de los datos de entrenamiento originales de Meta AI.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero los features pueden producir predicciones erróneas en dominios alejados de la distribución de entrenamiento, sin datos disponibles para cuantificarlo.
- Licencia Apache-2.0 permite uso comercial, pero los derechos de autor permanecen con los autores originales; la conversión fp16 es de los mantenedores de fastforks.
- fastforks no está afiliado a los autores del modelo base; la verificación se realizó en una única GPU (RTX 5060 Ti) y una única versión de torch (2.14.1+cu130), por lo que la equivalencia en otros entornos no está garantizada por la documentación.
- No se documentan limitaciones de idioma ni de contexto porque el modelo no procesa lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/pe-core-s16-384-fp16
- Modelo base en Hugging Face: https://huggingface.co/timm/vit_pe_core_small_patch16_384.fb
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversión: `tools/convert_fp16.py` del repositorio fastforks (commit `858bf2383`)

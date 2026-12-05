# chakibmed/jeveration-mlx

## Resumen

Jeveration MLX es una conversión de los pesos del modelo Jeveration (texto a imagen de paso único a 512 px) al formato MLX, pensada para ejecutarse íntegramente en Apple Silicon. El autor de la conversión es el usuario de Hugging Face chakibmed, mientras que el modelo original procede de linlinlinlinsdada/Jeveration. La relevancia principal no está en el modelo en sí, sino en la conversión: permite ejecutar toda la ruta de inferencia (backbone, muestreo de código, decodificador TA-TiTok y torre de texto CLIP) en MLX sobre un Mac, con una mejora medida de 1,41 s a 0,76 s por imagen y una reducción de memoria pico de 15,5 GB a 11,7 GB frente a la versión PyTorch con MPS en bf16.

El modelo se apoya en un backbone Qwen3.5-4B al que se le ha fusionado un LoRA de rango 256 del modelo Jeveration original. El repositorio ocupa 12,1 GB e incluye los pesos del backbone (7,9 GB), los módulos propios de Jeveration (1,8 GB), el decodificador TA-TiTok de 305M parámetros, la torre de texto CLIP ViT-L/14-336 de 123M parámetros y el codebook estandarizado.

Es importante señalar que el código de inferencia en MLX no está publicado todavía, por lo que el repositorio contiene pesos convertidos, no un pipeline listo para ejecutar. La licencia es Apache-2.0 y el repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer Qwen3.5-4B con LoRA rango 256 fusionado; decodificador TA-TiTok; torre de texto CLIP ViT-L/14-336 |
| Parametros totales | No disponible de forma agregada (backbone 4B, decodificador TA-TiTok 305M, torre CLIP 123M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W8 g64 y W4 g64 del backbone en carga (medidos); bf16 y fp32 en los pesos distribuidos |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), layouts propios de mlx-lm `qwen3_5` |
| Tamano del repositorio | 12,1 GB |
| Pipeline | text-to-image |
| Libreria | mlx |
| Modelo base | linlinlinlinsdada/Jeveration, Qwen/Qwen3.5-4B |

## Arquitectura y entrenamiento

La arquitectura combina un backbone de lenguaje Qwen3.5-4B con un LoRA de rango 256 del modelo Jeveration fusionado en fp32 y guardado en bf16, siguiendo el layout `qwen3_5` de mlx-lm. Sobre ese backbone se sitúan los módulos propios de Jeveration (incluida la cabeza de imagen), el decodificador TA-TiTok de 512 px con 305M parámetros y la torre de texto CLIP ViT-L/14-336 con 123M parámetros. El modelo original es un texto a imagen de paso único a 512 px, y el proceso de generación incluye muestreo de código sobre el codebook estandarizado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La conversión a MLX no reentrena el modelo: fusiona el LoRA en el backbone y reordena los pesos a los layouts de MLX. La verificación del decodificador indica que, sobre los códigos de la ejecución en PyTorch, el decodificador MLX y la torre CLIP reproducen las imágenes de PyTorch con 52,5 dB PSNR de media (mínimo 51,0), lo que corresponde al redondeo de bf16. MLX usa su propio generador aleatorio, por lo que una misma semilla no produce la misma imagen que en PyTorch.

## Capacidades

- Generación de imágenes a partir de texto en un solo paso, a resolución de 512 px.
- Muestreo de código sobre un codebook estandarizado como parte del pipeline de generación.
- Decodificación de imágenes mediante TA-TiTok de 512 px.
- Codificación de texto mediante la torre CLIP ViT-L/14-336.
- Ejecución íntegra en MLX sobre Apple Silicon (backbone, muestreo de código, decodificador y torre de texto).
- Cuantización del backbone en carga a W8 g64 y W4 g64 para reducir memoria.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada, audio ni modo thinking.

## Casos de uso

- Generación de imágenes en local en un Mac: el pipeline completo corre en MLX sobre Apple Silicon, con 0,76 s por imagen en bf16 y 11,7 GB de memoria pico, adecuado para prototipado sin GPU dedicada.
- Prototipado de texto a imagen con requisitos de memoria ajustados: con el backbone cuantizado a W4 g64, el pico baja a 6,6 GB, lo que permite trabajar en equipos con memoria unificada moderada.
- Evaluación comparativa de backends: útil para medir diferencias de latencia y memoria entre PyTorch MPS y MLX sobre el mismo modelo, con cifras de referencia ya publicadas (1,41 s frente a 0,76 s por imagen).
- Investigación sobre decodificadores de tokens visuales: el repositorio separa el decodificador TA-TiTok y el codebook, lo que facilita experimentar con la etapa de decodificación de forma aislada.
- Integración en aplicaciones macOS nativas: al estar en formato MLX, los pesos pueden cargarse desde código Swift o Python con MLX en aplicaciones de escritorio que generen imágenes bajo demanda.
- Reproducción y auditoría de conversiones de pesos: los ficheros separados por componente (backbone, módulos de Jeveration, decodificador, CLIP, codebook) permiten verificar cada etapa de la conversión de forma independiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score u otros) en la información disponible. Sí se han publicado mediciones de latencia y memoria en un Mac con 12 prompts, un calentamiento y salida de prompt a imagen uint8:

| Pipeline | Tiempo por imagen | Memoria pico |
|---|---|---|
| PyTorch MPS bf16 (original) | 1,41 s | 15,5 GB |
| MLX bf16 (estos pesos) | 0,76 s | 11,7 GB |
| MLX, backbone W8 g64 en carga | 0,73 s | 8,4 GB |
| MLX, backbone W4 g64 en carga | 0,72 s | 6,6 GB |

Verificación del decodificador: 52,5 dB PSNR de media (mínimo 51,0) frente a las imágenes de PyTorch sobre los mismos códigos.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 11,7 GB en bf16, 8,4 GB con backbone W8 g64 y 6,6 GB con backbone W4 g64 (cifras medidas en un Mac).
- Hardware objetivo: Apple Silicon con MLX; no se documentan requisitos para GPU NVIDIA.
- GPU consumer: no se proporcionan datos de ejecución en RTX 4090 u otras GPU consumer; el formato MLX está orientado a Apple Silicon.
- Despliegue: MLX y mlx-lm (la conversión se construyó sobre las capas Qwen3.5 de mlx-lm 0.32.2). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 0,72-0,76 s por imagen según cuantización, con memoria pico de 6,6-11,7 GB.
- Limitación operativa: el código de inferencia en MLX no está publicado, por lo que no existe un pipeline listo para ejecutar con estos pesos.

## Comparativa con modelos similares

No se dispone de datos suficientes para establecer una comparativa rigurosa con modelos comparables: la información proporcionada no incluye benchmarks de calidad de imagen ni especificaciones completas de alternativas de texto a imagen de paso único a 512 px. Como referencia, el propio repositorio compara la ejecución en MLX con la ejecución en PyTorch MPS del mismo modelo (ver tabla de rendimiento), pero no con otros modelos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Jeveration MLX (este) | Backbone 4B + 305M + 123M | No disponible | Apache-2.0 | Pesos en HF, sin código de inferencia |
| Jeveration (original) | No disponible | No disponible | No disponible | Pesos y código en GitHub |
| Alternativas de texto a imagen | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El código de inferencia en MLX no está publicado: los pesos están convertidos, pero no existe un pipeline listo para ejecutar.
- La generación no es determinista entre backends: MLX usa su propio generador aleatorio, por lo que una misma semilla no reproduce la imagen de PyTorch.
- Resolución fija de 512 px y generación de paso único; no se documentan otras resoluciones ni modos de edición.
- No se dispone de información sobre sesgos, riesgo de alucinación visual, idiomas soportados ni limitaciones de contexto.
- La licencia es Apache-2.0, pero el repositorio incorpora componentes de terceros (Qwen3.5-4B, CLIP de timm, TA-TiTok de Bytedance) cuyas condiciones deben revisarse en `LICENSE`, `NOTICE`, `THIRD_PARTY_NOTICES.md` y `third_party/tatitok/LICENSE`.
- El repositorio no registra descargas ni likes, y su fecha de creación es posterior a la de la mayoría de modelos de referencia; la madurez y el soporte de la comunidad son limitados.
- No se han publicado benchmarks de calidad de imagen, por lo que no es posible evaluar la fidelidad de las generaciones frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chakibmed/jeveration-mlx
- Modelo original Jeveration: https://huggingface.co/linlinlinlinsdada/Jeveration
- Código de Jeveration: https://github.com/Carol-lyh/Jeveration
- MLX: https://github.com/ml-explore/mlx
- Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Torre de texto CLIP ViT-L/14-336 (timm): https://huggingface.co/timm/vit_large_patch14_clip_336.openai
